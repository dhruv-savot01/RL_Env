"""R6 + R7: nothing changes for callers that are on their own."""

import asyncio
import contextvars
import inspect

import pytest
import svcs

from support import A, B, finish


@pytest.mark.asyncio
@pytest.mark.parametrize("cleanup", [False, True])
async def test_factory_runs_in_task_of_caller(cleanup):
    """Factories run in the task that has called aget()."""
    tasks = []
    registry = svcs.Registry()

    async def coroutine():
        await asyncio.sleep(0)
        tasks.append(asyncio.current_task())
        return A()

    async def generator():
        await asyncio.sleep(0)
        tasks.append(asyncio.current_task())
        yield A()

    registry.register_factory(A, generator if cleanup else coroutine)

    async with svcs.Container(registry) as container:
        await container.aget(A)

    assert [asyncio.current_task()] == tasks


@pytest.mark.asyncio
async def test_context_variables_are_visible_to_caller():
    """Context variables that are set by a factory reach the caller."""
    var = contextvars.ContextVar("var", default="unset")
    registry = svcs.Registry()

    async def make_b():
        await asyncio.sleep(0)
        var.set("set by factory")
        return B()

    async def make_a(svcs_container):
        await svcs_container.aget(B)
        return A()

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b)

    async with svcs.Container(registry) as container:
        await container.aget(A)

    assert "set by factory" == var.get()


@pytest.mark.asyncio
async def test_task_bound_context_managers():
    """
    Context managers that have to be left by the task that entered them work.
    """
    registry = svcs.Registry()

    async def make_a():
        async with asyncio.timeout(60) as t, asyncio.TaskGroup():
            yield t

    registry.register_factory(A, make_a)
    container = svcs.Container(registry)
    timeout = await container.aget(A)

    assert not timeout.expired()

    await container.aclose()

    with pytest.raises(RuntimeError):
        # The context manager has been left.
        timeout.reschedule(None)


class _Suspend:
    def __await__(self):
        return (yield "suspended")


@pytest.mark.parametrize("cleanup", [False, True])
def test_works_without_asyncio(cleanup):
    """
    A single caller only needs a driver for coroutines, not an asyncio loop.
    """
    registry = svcs.Registry()

    async def make_b():
        return await _Suspend()

    async def make_b_with_cleanup():
        yield await _Suspend()

    async def make_a(svcs_container):
        return ("a", await svcs_container.aget(B))

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b_with_cleanup if cleanup else make_b)
    container = svcs.Container(registry)

    coro = container.aget(A)

    assert "suspended" == coro.send(None)

    with pytest.raises(StopIteration) as ei:
        coro.send("b")

    assert ("a", "b") == ei.value.value

    with pytest.raises(StopIteration):
        container.aclose().send(None)


@pytest.mark.asyncio
async def test_sync_factories_and_values():
    """aget() keeps supporting everything that get() supports."""
    closed = []
    registry = svcs.Registry()

    def make_a():
        yield "a"
        closed.append("a")

    registry.register_factory(A, make_a)
    registry.register_value(B, "b")

    async with svcs.Container(registry) as container:
        results = await finish(container.aget(A, B), container.aget(B, A))

        assert [["a", "b"], ["b", "a"]] == [list(r) for r in results]
        assert "a" == container.get(A)

    assert ["a"] == closed


@pytest.mark.asyncio
async def test_enter_false():
    """Context managers are still not entered if enter=False."""
    registry = svcs.Registry()

    class CM:
        async def __aenter__(self):
            pytest.fail("entered")

        async def __aexit__(self, *exc):
            pytest.fail("exited")

    async def make_a():
        await asyncio.sleep(0)
        return CM()

    registry.register_factory(A, make_a, enter=False)

    async with svcs.Container(registry) as container:
        r1 = await container.aget(A)

        assert isinstance(r1, CM)
        assert r1 is await container.aget(A)


def test_public_api():
    """No public names or parameters have been added or removed."""
    assert {
        "Container",
        "RegisteredService",
        "Registry",
        "ServicePing",
        "aautowire",
        "autowire",
        "exceptions",
    } == set(svcs.__all__)
    assert ["self", "svc_types"] == list(
        inspect.signature(svcs.Container.aget).parameters
    )
    assert {
        "aclose",
        "aget",
        "aget_abstract",
        "close",
        "get",
        "get_abstract",
        "get_pings",
        "register_local_factory",
        "register_local_value",
        "registry",
    } == {n for n in dir(svcs.Container) if not n.startswith("_")}
