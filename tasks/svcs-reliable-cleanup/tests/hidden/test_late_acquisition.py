"""R4: services that are first acquired by a cleanup are cleaned up, too."""

import pytest
import svcs

from support import A, B, C, do_close, make_factory


pytestmark = pytest.mark.asyncio


@pytest.mark.parametrize("is_async", [False, True])
async def test_late_acquisition(is_async):
    """Works transitively and leaves nothing behind."""
    log = []
    registry = svcs.Registry()

    def make_a(svcs_container):
        yield "a"
        svcs_container.get(B)
        log.append("a")

    def make_b(svcs_container):
        yield "b"
        svcs_container.get(C)
        log.append("b")

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_b)
    registry.register_factory(C, make_factory("generator", log, "c"))
    container = svcs.Container(registry)
    container.get(A)

    await do_close(container, is_async)

    assert ["a", "b", "c"] == log
    assert not any(t in container for t in (A, B, C))


async def test_late_async_acquisition():
    """Same for aget() in an async cleanup."""
    log = []
    registry = svcs.Registry()

    async def make_a(svcs_container):
        yield "a"
        await svcs_container.aget(B)
        log.append("a")

    registry.register_factory(A, make_a)
    registry.register_factory(B, make_factory("async_generator", log, "b"))

    async with svcs.Container(registry) as container:
        await container.aget(A)

    assert ["a", "b"] == log


@pytest.mark.parametrize("is_async", [False, True])
async def test_late_acquisition_does_not_hold_up_others(is_async):
    """Services that have been acquired before are cleaned up as well."""
    log = []
    registry = svcs.Registry()

    def make_b(svcs_container):
        yield "b"
        svcs_container.get(C)
        log.append("b")

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(B, make_b)
    registry.register_factory(C, make_factory("generator", log, "c"))
    container = svcs.Container(registry)
    container.get(A, B)

    await do_close(container, is_async)

    assert ["a", "b", "c"] == sorted(log)
    assert log.index("b") < log.index("c")
