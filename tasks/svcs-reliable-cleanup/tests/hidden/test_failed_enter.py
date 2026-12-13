"""R2: what hasn't been entered isn't exited."""

import asyncio

import pytest
import svcs

from support import A, B, cancel_during, do_close, do_get, make_factory


pytestmark = pytest.mark.asyncio


class Boom(Exception):
    pass


def _failing_cm(kind, calls, enter):
    """
    Return a factory of *kind* whose context manager calls *enter* on entering.
    """

    class SyncCM:
        def __init__(self, svcs_container):
            self.container = svcs_container

        def __enter__(self):
            calls.append("enter")
            enter(self.container)

        def __exit__(self, *exc):
            calls.append("exit")

    class AsyncCM(SyncCM):
        __enter__ = __exit__ = None

        async def __aenter__(self):
            calls.append("enter")
            enter(self.container)

        async def __aexit__(self, *exc):
            calls.append("exit")

    async def coroutine_sync(svcs_container):
        return SyncCM(svcs_container)

    async def coroutine_async(svcs_container):
        return AsyncCM(svcs_container)

    return {
        "sync": lambda svcs_container: SyncCM(svcs_container),
        "async": lambda svcs_container: AsyncCM(svcs_container),
        "coroutine_sync": coroutine_sync,
        "coroutine_async": coroutine_async,
    }[kind]


@pytest.mark.parametrize(
    ("kind", "is_async"),
    [
        ("sync", False),
        ("sync", True),
        ("coroutine_sync", True),
        ("coroutine_async", True),
    ],
)
async def test_not_exited(kind, is_async):
    """
    The context manager isn't exited, but what it acquired is cleaned up.
    """
    calls, log = [], []
    registry = svcs.Registry()
    registry.register_factory(A, make_factory("generator", log, "a"))

    def enter(container):
        container.get(A)
        raise Boom

    registry.register_factory(B, _failing_cm(kind, calls, enter))
    container = svcs.Container(registry)

    with pytest.raises(Boom):
        await do_get(container, is_async, B)

    assert B not in container

    await do_close(container, is_async)

    assert ["enter"] == calls
    assert ["a"] == log


async def test_cancelled_while_entering():
    """Same if entering has been cancelled."""
    calls = []
    entering = asyncio.Event()

    class CM:
        async def __aenter__(self):
            entering.set()
            await asyncio.Event().wait()

        async def __aexit__(self, *exc):
            calls.append("exit")

    registry = svcs.Registry()
    registry.register_factory(A, CM)
    container = svcs.Container(registry)

    task = await cancel_during(container.aget(A), entering)

    assert task.cancelled()

    await container.aclose()

    assert [] == calls


@pytest.mark.parametrize("is_async", [False, True])
async def test_retry_after_failure(is_async):
    """Only the successful attempt is cleaned up."""
    calls = []
    attempts = []

    def enter(container):
        attempts.append(None)
        if len(attempts) == 1:
            raise Boom

    registry = svcs.Registry()
    registry.register_factory(A, _failing_cm("sync", calls, enter))
    container = svcs.Container(registry)

    with pytest.raises(Boom):
        await do_get(container, is_async, A)
    await do_get(container, is_async, A)
    await do_close(container, is_async)

    assert ["enter", "enter", "exit"] == calls
