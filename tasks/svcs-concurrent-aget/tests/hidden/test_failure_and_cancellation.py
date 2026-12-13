"""R2 + R3: failed and cancelled creations."""

import asyncio

import pytest
import svcs

from support import A, B, Recorder, finish, settle


pytestmark = pytest.mark.asyncio


class Boom(Exception):
    pass


def _flaky(failures):
    """
    Return a factory that fails *failures* times and a list of its attempts.
    """
    attempts = []
    gate = asyncio.Event()

    async def factory():
        attempts.append(None)
        nr = len(attempts)
        await gate.wait()
        if nr <= failures:
            raise Boom(nr)
        yield A()

    return factory, attempts, gate


async def test_failure_reaches_all_waiting_callers():
    """Waiting callers get the error without running the factory again."""
    factory, attempts, gate = _flaky(1)
    registry = svcs.Registry()
    registry.register_factory(A, factory)

    async with svcs.Container(registry) as container:
        tasks = [asyncio.create_task(container.aget(A)) for _ in range(3)]
        await settle()
        gate.set()
        results = await finish(*tasks)

        assert [Boom] * 3 == [type(r) for r in results]
        assert 1 == len(attempts)
        assert A not in container


async def test_failure_is_not_cached():
    """The next call after a failure tries again."""
    factory, attempts, gate = _flaky(1)
    registry = svcs.Registry()
    registry.register_factory(A, factory)

    async with svcs.Container(registry) as container:
        tasks = [asyncio.create_task(container.aget(A)) for _ in range(2)]
        await settle()
        gate.set()
        await finish(*tasks)

        r1, r2 = await finish(container.aget(A), container.aget(A))

        assert isinstance(r1, A)
        assert r1 is r2
        assert 2 == len(attempts)


async def test_unregistered_service():
    """Missing services still raise ServiceNotFoundError every time."""
    container = svcs.Container(svcs.Registry())

    for _ in range(2):
        results = await finish(container.aget(A), container.aget(A))

        assert [svcs.exceptions.ServiceNotFoundError] * 2 == [
            type(r) for r in results
        ]


@pytest.mark.parametrize("kind", ["coroutine", "async_generator"])
async def test_first_caller_cancelled(kind):
    """If the first caller is cancelled, the others still get the service."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, getattr(rec, kind)(A))
    container = svcs.Container(registry)

    first = asyncio.create_task(container.aget(A))
    await rec.started.wait()
    others = [asyncio.create_task(container.aget(A)) for _ in range(3)]
    await settle()
    first.cancel()
    await settle()
    rec.gate.set()
    r_first, *rs = await finish(first, *others)

    assert isinstance(r_first, asyncio.CancelledError)
    assert isinstance(rs[0], A)
    assert all(r is rs[0] for r in rs)

    await container.aclose()

    assert ([rs[0]] if kind == "async_generator" else []) == rec.closed


async def test_waiting_caller_cancelled():
    """Cancelling a waiting caller affects neither creation nor others."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.coroutine(A))

    async with svcs.Container(registry) as container:
        first = asyncio.create_task(container.aget(A))
        await rec.started.wait()
        waiting = [asyncio.create_task(container.aget(A)) for _ in range(3)]
        await settle()
        waiting[1].cancel()
        await settle()
        rec.gate.set()
        r0, r1, r2, r3 = await finish(first, *waiting)

        assert isinstance(r2, asyncio.CancelledError)
        assert isinstance(r0, A)
        assert r0 is r1
        assert r0 is r3
        assert [r0] == rec.created


async def test_successive_cancellations():
    """Every caller but the last one is cancelled, one after the other."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.async_generator(A))

    async with svcs.Container(registry) as container:
        tasks = [asyncio.create_task(container.aget(A)) for _ in range(4)]
        await settle()
        for t in tasks[:-1]:
            t.cancel()
            await settle()
        rec.gate.set()
        *cancelled, last = await finish(*tasks)

        assert [asyncio.CancelledError] * 3 == [type(r) for r in cancelled]
        assert isinstance(last, A)
        assert await container.aget(A) is last


async def test_all_callers_cancelled():
    """Nothing keeps running in the background and the container's usable."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.coroutine(A))

    async with svcs.Container(registry) as container:
        before = asyncio.all_tasks()
        tasks = [asyncio.create_task(container.aget(A)) for _ in range(3)]
        await rec.started.wait()
        await settle()
        for t in tasks:
            t.cancel()
        await finish(*tasks)
        await settle()

        assert before == asyncio.all_tasks()
        assert A not in container

        rec.gate.set()
        (r,) = await finish(container.aget(A))

        assert [r] == rec.created


@pytest.mark.parametrize("cancel", ["dependent", "direct"])
async def test_cancellation_of_caller_sharing_a_dependency(cancel):
    """
    B needs A. One caller wants B, another one wants A directly. Cancelling the
    one that arrived first doesn't affect the other one.
    """
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.async_generator(A))

    async def make_b(svcs_container):
        return ("b", await svcs_container.aget(A))

    registry.register_factory(B, make_b)

    async with svcs.Container(registry) as container:
        doomed_type, other_type = (B, A) if cancel == "dependent" else (A, B)
        doomed = asyncio.create_task(container.aget(doomed_type))
        await rec.started.wait()
        other = asyncio.create_task(container.aget(other_type))
        await settle()
        doomed.cancel()
        await settle()
        rec.gate.set()
        r_doomed, r_other = await finish(doomed, other)

        assert isinstance(r_doomed, asyncio.CancelledError)

        a = r_other if cancel == "dependent" else r_other[1]

        assert isinstance(a, A)
        assert a is await container.aget(A)


async def test_timeout_of_one_caller():
    """asyncio.timeout() around one call only affects that call."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.coroutine(A))

    async def impatient(container):
        async with asyncio.timeout(0.01):
            return await container.aget(A)

    async with svcs.Container(registry) as container:
        first = asyncio.create_task(impatient(container))
        await rec.started.wait()
        second = asyncio.create_task(container.aget(A))
        (r1,) = await finish(first)
        rec.gate.set()
        (r2,) = await finish(second)

        assert isinstance(r1, TimeoutError)
        assert isinstance(r2, A)
