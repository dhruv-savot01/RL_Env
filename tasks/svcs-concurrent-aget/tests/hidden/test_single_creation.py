"""R1: concurrent callers share one instance that's cleaned up once."""

import asyncio

import pytest
import svcs

from support import A, B, C, D, Recorder, finish, settle


pytestmark = pytest.mark.asyncio

WITH_CLEANUP = ["async_generator", "returns_async_cm", "returns_sync_cm"]


@pytest.mark.parametrize("kind", ["coroutine", *WITH_CLEANUP])
@pytest.mark.parametrize("local", [False, True])
async def test_shared_instance(kind, local):
    """All kinds of async factories run once for any number of callers."""
    rec = Recorder()
    factory = getattr(rec, kind)(A)
    registry = svcs.Registry()
    container = svcs.Container(registry)
    if local:
        container.register_local_factory(A, factory)
    else:
        registry.register_factory(A, factory)

    tasks = [asyncio.create_task(container.aget(A)) for _ in range(5)]
    await settle()
    rec.gate.set()
    results = await finish(*tasks)

    assert 1 == len(rec.created)
    assert all(r is rec.created[0] for r in results)
    assert await container.aget(A) is rec.created[0]

    await container.aclose()

    assert (rec.created if kind in WITH_CLEANUP else []) == rec.closed


async def test_late_caller_joins():
    """A caller that arrives while the creation is under way joins it."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec.async_generator(A))

    async with svcs.Container(registry) as container:
        first = asyncio.create_task(container.aget(A))
        await rec.started.wait()
        second = asyncio.create_task(container.aget(A))
        await settle()
        rec.gate.set()
        r1, r2 = await finish(first, second)

        assert r1 is r2


async def test_shared_dependency():
    """Two services created concurrently share their common dependency."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(D, rec.async_generator(D))

    async def make_b(svcs_container):
        return ("b", await svcs_container.aget(D))

    async def make_c(svcs_container):
        return ("c", await svcs_container.aget(D))

    registry.register_factory(B, make_b)
    registry.register_factory(C, make_c)

    async with svcs.Container(registry) as container:
        tasks = [
            asyncio.create_task(container.aget(B)),
            asyncio.create_task(container.aget(C)),
        ]
        await settle()
        rec.gate.set()
        (_, d1), (_, d2) = await finish(*tasks)

        assert d1 is d2
        assert 1 == len(rec.created)


async def test_multiple_types_in_opposite_order():
    """aget(A, B) and aget(B, A) can run concurrently."""
    rec_a, rec_b = Recorder(), Recorder()
    registry = svcs.Registry()
    registry.register_factory(A, rec_a.coroutine(A))
    registry.register_factory(B, rec_b.coroutine(B))

    async with svcs.Container(registry) as container:
        t1 = asyncio.create_task(container.aget(A, B))
        t2 = asyncio.create_task(container.aget(B, A))
        await settle()
        rec_a.gate.set()
        rec_b.gate.set()
        (a1, b1), (b2, a2) = await finish(t1, t2)

        assert a1 is a2
        assert b1 is b2


async def test_aautowire():
    """Autowired factories share instances, too."""
    rec = Recorder()
    registry = svcs.Registry()
    registry.register_factory(D, rec.coroutine(D))

    class Wired:
        def __init__(self, d: D):
            self.d = d

    registry.register_factory(Wired, svcs.aautowire(Wired))

    async with svcs.Container(registry) as container:
        tasks = [
            asyncio.create_task(container.aget(Wired)),
            asyncio.create_task(container.aget(Wired)),
            asyncio.create_task(container.aget(D)),
        ]
        await settle()
        rec.gate.set()
        w1, w2, d = await finish(*tasks)

        assert w1 is w2
        assert w1.d is d


async def test_containers_stay_separate():
    """Each container still gets its own instance."""
    rec = Recorder()
    rec.gate.set()
    registry = svcs.Registry()
    registry.register_factory(A, rec.coroutine(A))

    async with (
        svcs.Container(registry) as con1,
        svcs.Container(registry) as con2,
    ):
        r1, r2 = await finish(con1.aget(A), con2.aget(A))

        assert r1 is not r2


async def test_closed_container_creates_anew():
    """Closing still resets the container."""
    rec = Recorder()
    rec.gate.set()
    registry = svcs.Registry()
    registry.register_factory(A, rec.async_generator(A))
    container = svcs.Container(registry)

    r1, r2 = await finish(container.aget(A), container.aget(A))
    await container.aclose()
    r3, r4 = await finish(container.aget(A), container.aget(A))
    await container.aclose()

    assert r1 is r2
    assert r3 is r4
    assert r1 is not r3
    assert [r1, r3] == rec.closed
