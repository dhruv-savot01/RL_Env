"""R3: interrupting one cleanup doesn't skip the others."""

import asyncio
import gc
import warnings

import pytest
import svcs

from support import HANG, A, B, C, cancel_during, do_close, make_factory


pytestmark = pytest.mark.asyncio


class Interrupt(BaseException):
    """
    An interruption that nobody can special-case.
    """


INTERRUPTIONS = [KeyboardInterrupt, Interrupt]


@pytest.mark.parametrize("is_async", [False, True])
@pytest.mark.parametrize("interruption", INTERRUPTIONS)
async def test_container(is_async, interruption):
    """Remaining cleanups run, the container is reset, nothing runs twice."""
    log = []
    registry = svcs.Registry()

    def interrupted():
        yield "b"
        log.append("b")
        raise interruption

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(B, interrupted)
    registry.register_factory(C, make_factory("generator", log, "c"))
    container = svcs.Container(registry)
    container.register_local_value(
        int, 42, on_registry_close=lambda: log.append("local registry")
    )
    container.get(A, B, C, int)

    with pytest.raises(interruption):
        await do_close(container, is_async)

    assert ["c", "b", "a", "local registry"] == log
    assert not any(t in container for t in (A, B, C, int))

    await do_close(container, is_async)

    assert ["c", "b", "a", "local registry"] == log

    with warnings.catch_warnings(record=True) as warned:
        warnings.simplefilter("always")
        del container
        gc.collect()

    assert [] == [w for w in warned if w.category is ResourceWarning]


@pytest.mark.parametrize("is_async", [False, True])
@pytest.mark.parametrize("interruption", INTERRUPTIONS)
async def test_registry(is_async, interruption):
    """Remaining callbacks run, the registry is reset, nothing runs twice."""
    log = []
    registry = svcs.Registry()

    def interrupted():
        log.append("b")
        raise interruption

    registry.register_value(A, 1, on_registry_close=lambda: log.append("a"))
    registry.register_value(B, 2, on_registry_close=interrupted)
    registry.register_value(C, 3, on_registry_close=lambda: log.append("c"))

    with pytest.raises(interruption):
        await do_close(registry, is_async)

    assert ["c", "b", "a"] == log
    assert not any(t in registry for t in (A, B, C))

    await do_close(registry, is_async)

    assert ["c", "b", "a"] == log


@pytest.mark.parametrize("is_async", [False, True])
async def test_local_registry(is_async):
    """The container is also reset if its local registry is interrupted."""
    log = []
    container = svcs.Container(svcs.Registry())

    def interrupted():
        raise Interrupt

    container.register_local_value(
        A, 1, on_registry_close=lambda: log.append("a")
    )
    container.register_local_value(B, 2, on_registry_close=interrupted)
    container.get(A, B)

    with pytest.raises(Interrupt):
        await do_close(container, is_async)

    assert ["a"] == log
    assert A not in container
    assert B not in container


async def test_cancel_container_aclose():
    """Remaining cleanups can still await after a cancellation."""
    log = []
    started = asyncio.Event()
    registry = svcs.Registry()

    async def make_a():
        yield "a"
        await asyncio.sleep(0)
        log.append("a")

    async def make_b():
        yield "b"
        started.set()
        try:
            await asyncio.Event().wait()
        finally:
            log.append("b")

    async def on_close():
        await asyncio.sleep(0)
        log.append("local registry")

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b)
    container = svcs.Container(registry)
    container.register_local_value(int, 42, on_registry_close=on_close)
    await container.aget(A, B, int)

    task = await cancel_during(container.aclose(), started)

    assert task.cancelled()
    assert ["b", "a", "local registry"] == log
    assert A not in container
    assert B not in container


async def test_cancel_registry_aclose():
    """Same for registries."""
    log = []
    started = asyncio.Event()

    async def close_a():
        await asyncio.sleep(0)
        log.append("a")

    async def close_b():
        started.set()
        await asyncio.Event().wait()

    registry = svcs.Registry()
    registry.register_value(A, 1, on_registry_close=close_a)
    registry.register_value(B, 2, on_registry_close=close_b)

    task = await cancel_during(registry.aclose(), started)

    assert task.cancelled()
    assert ["a"] == log
    assert A not in registry


async def test_timeout_around_context_manager():
    """asyncio.timeout() still sees the cancellation that it has caused."""
    log = []
    registry = svcs.Registry()

    async def make_b():
        yield "b"
        await asyncio.Event().wait()

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(B, make_b)

    async def use():
        async with asyncio.timeout(None) as t:
            async with svcs.Container(registry) as container:
                await container.aget(A, B)
                t.reschedule(asyncio.get_running_loop().time())

    with pytest.raises(TimeoutError):
        await asyncio.wait_for(use(), HANG)

    assert ["a"] == log


@pytest.mark.parametrize("is_async", [False, True])
async def test_more_than_one_interruption(is_async):
    """Nothing is skipped even if several cleanups are interrupted."""
    log = []
    registry = svcs.Registry()

    def interrupted():
        yield "x"
        raise Interrupt

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(B, interrupted)
    registry.register_factory(C, interrupted)
    container = svcs.Container(registry)
    container.get(A, B, C)

    with pytest.raises(Interrupt):
        await do_close(container, is_async)

    assert ["a"] == log
