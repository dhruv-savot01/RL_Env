"""R1: a service is cleaned up before the services it was created from."""

import pytest
import svcs

from support import WAYS, A, B, C, do_close, do_get, make_factory


pytestmark = pytest.mark.asyncio


@pytest.mark.parametrize(("kind", "is_async"), WAYS)
@pytest.mark.parametrize("local", [False, True])
async def test_dependency_outlives_dependent(kind, is_async, local):
    """C needs B needs A; all ways to define a service with a cleanup."""
    log = []
    registry = svcs.Registry()
    container = svcs.Container(registry)
    register = (
        container.register_local_factory if local else registry.register_factory
    )
    # A sync context manager can only acquire sync services while entering.
    dep_kind = "generator" if kind == "coroutine_sync_cm" else kind
    register(A, make_factory(dep_kind, log, "a"))
    register(B, make_factory(dep_kind, log, "b", needs=[A]))
    register(C, make_factory(kind, log, "c", needs=[B]))

    await do_get(container, is_async, C)
    await do_close(container, is_async)

    assert ["c", "b", "a"] == log


@pytest.mark.parametrize("is_async", [False, True])
async def test_dependency_is_usable_in_cleanup(is_async):
    """The point of the whole exercise: a transaction on a connection."""

    class Connection:
        is_open = True
        committed = False

        def commit(self):
            assert self.is_open
            self.committed = True

    conns = []
    registry = svcs.Registry()

    def make_connection():
        conn = Connection()
        conns.append(conn)
        yield conn
        conn.is_open = False

    def make_transaction(svcs_container):
        conn = svcs_container.get(Connection)
        yield "transaction"
        conn.commit()

    registry.register_factory(Connection, make_connection)
    registry.register_factory(A, make_transaction)
    container = svcs.Container(registry)

    await do_get(container, is_async, A)
    await do_close(container, is_async)

    assert conns[0].committed
    assert not conns[0].is_open


@pytest.mark.parametrize("is_async", [False, True])
async def test_independent_services(is_async):
    """Services that don't need each other are closed in reverse order."""
    log = []
    registry = svcs.Registry()
    for t, name in ((A, "a"), (B, "b"), (C, "c")):
        registry.register_factory(t, make_factory("generator", log, name))
    container = svcs.Container(registry)

    await do_get(container, is_async, B, A, C)
    await do_close(container, is_async)

    assert ["c", "a", "b"] == log
