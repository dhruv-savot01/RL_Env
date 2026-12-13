"""R4 + R5: unrelated services don't wait; circles fail instead of hanging."""

import asyncio

import pytest
import svcs

from support import A, B, C, D, Recorder, finish, settle


pytestmark = pytest.mark.asyncio


async def test_unrelated_service_is_not_held_up():
    """A slow creation only delays callers that need that service."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.coroutine(A))

    async def make_b():
        await asyncio.sleep(0)
        return B()

    registry.register_factory(B, make_b)

    async with svcs.Container(registry) as container:
        slow = asyncio.create_task(container.aget(A))
        await rec.started.wait()
        (b,) = await finish(container.aget(B))

        assert isinstance(b, B)
        assert not slow.done()

        # Cached services are available, too.
        (b2,) = await finish(container.aget(B))

        assert b is b2

        rec.gate.set()
        await finish(slow)


async def test_unrelated_creations_overlap():
    """Two services are created at the same time, not one after the other."""
    rec_a, rec_b = Recorder(), Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec_a.coroutine(A))
    registry.register_factory(B, rec_b.coroutine(B))

    async with svcs.Container(registry) as container:
        tasks = [
            asyncio.create_task(container.aget(A)),
            asyncio.create_task(container.aget(B)),
        ]
        await finish(rec_a.started.wait(), rec_b.started.wait())

        assert not any(t.done() for t in tasks)

        rec_a.gate.set()
        rec_b.gate.set()
        await finish(*tasks)


def _register_needs(registry, svc_type, *needs, sync_point=None):
    """
    Register a factory for *svc_type* that acquires *needs*.
    """

    async def factory(svcs_container):
        if sync_point is not None:
            await sync_point()
        else:
            await asyncio.sleep(0)
        for need in needs:
            await svcs_container.aget(need)
        return svc_type()

    registry.register_factory(svc_type, factory)


def _rendezvous(n):
    """
    Return a function that blocks until it has been called *n* times.
    """
    arrived = 0
    everyone = asyncio.Event()

    async def sync_point():
        nonlocal arrived
        arrived += 1
        if arrived >= n:
            everyone.set()
        await everyone.wait()

    return sync_point


@pytest.mark.parametrize("length", [1, 2, 3])
async def test_circle_single_caller(length):
    """A circle that's closed by one caller raises."""
    types = [A, B, C][:length]
    registry = svcs.Registry()
    for i, t in enumerate(types):
        _register_needs(registry, t, types[(i + 1) % length])

    async with svcs.Container(registry) as container:
        (r,) = await finish(container.aget(A))

        assert isinstance(r, Exception)
        assert not any(t in container for t in types)


@pytest.mark.parametrize("length", [2, 3])
async def test_circle_concurrent_callers(length):
    """
    Every caller starts creating a different service of the circle before any of
    them asks for the next one.
    """
    types = [A, B, C][:length]
    registry = svcs.Registry()
    sync_point = _rendezvous(length)
    for i, t in enumerate(types):
        _register_needs(
            registry, t, types[(i + 1) % length], sync_point=sync_point
        )

    async with svcs.Container(registry) as container:
        results = await finish(*[container.aget(t) for t in types])

        assert all(isinstance(r, Exception) for r in results)
        assert not any(t in container for t in types)


async def test_circle_fan_out():
    """The circle goes through a task that has been started by a factory."""
    registry = svcs.Registry()

    async def make_a(svcs_container):
        await asyncio.gather(svcs_container.aget(B), svcs_container.aget(C))
        return A()

    registry.register_factory(A, make_a)
    _register_needs(registry, B)
    _register_needs(registry, C, A)

    async with svcs.Container(registry) as container:
        (r,) = await finish(container.aget(A))

        assert isinstance(r, Exception)


async def test_container_usable_after_circle():
    """A circle doesn't poison the container."""
    registry = svcs.Registry()
    sync_point = _rendezvous(2)
    _register_needs(registry, A, B, sync_point=sync_point)
    _register_needs(registry, B, A, sync_point=sync_point)
    _register_needs(registry, C)

    async with svcs.Container(registry) as container:
        await finish(container.aget(A), container.aget(B))
        (c,) = await finish(container.aget(C))

        assert isinstance(c, C)

        container.register_local_value(B, B())
        (a,) = await finish(container.aget(A))

        assert isinstance(a, A)


async def test_diamond_is_not_a_circle():
    """A needs B and C at the same time; both need D."""
    rec = Recorder()
    registry = svcs.Registry()

    async def make_a(svcs_container):
        return await asyncio.gather(
            svcs_container.aget(B), svcs_container.aget(C)
        )

    async def make_b(svcs_container):
        return ("b", await svcs_container.aget(D))

    async def make_c(svcs_container):
        return ("c", await svcs_container.aget(D))

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b)
    registry.register_factory(C, make_c)
    registry.register_factory(D, rec.async_generator(D))

    async with svcs.Container(registry) as container:
        tasks = [asyncio.create_task(container.aget(t)) for t in (A, C, B, A)]
        await settle()
        rec.gate.set()
        results = await finish(*tasks)

        assert not any(isinstance(r, BaseException) for r in results)
        assert 1 == len(rec.created)


async def test_opposite_waiting_is_not_a_circle():
    """
    B waits for a service that is being created by A's caller, and A waits for
    one that is being created by B's caller. Nobody needs each other.
    """
    registry = svcs.Registry()
    rec_c, rec_d = Recorder(), Recorder()
    registry.register_factory(C, rec_c.coroutine(C))
    registry.register_factory(D, rec_d.coroutine(D))

    async def make_a(svcs_container):
        return await asyncio.gather(
            svcs_container.aget(C), svcs_container.aget(D)
        )

    async def make_b(svcs_container):
        return await asyncio.gather(
            svcs_container.aget(D), svcs_container.aget(C)
        )

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b)

    async with svcs.Container(registry) as container:
        tasks = [
            asyncio.create_task(container.aget(A)),
            asyncio.create_task(container.aget(B)),
        ]
        await settle()
        rec_c.gate.set()
        await settle()
        rec_d.gate.set()
        (c1, d1), (d2, c2) = await finish(*tasks)

        assert c1 is c2
        assert d1 is d2
