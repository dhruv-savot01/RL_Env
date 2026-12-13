"""R5: documented behavior of closing that has to stay."""

import asyncio
import inspect
import logging

import pytest
import svcs

from support import A, B, C, do_close, make_factory


@pytest.mark.asyncio
@pytest.mark.parametrize("is_async", [False, True])
async def test_errors_are_logged_and_ignored(is_async, caplog):
    """Plain errors still don't leave close() or aclose()."""
    caplog.set_level(logging.WARNING, logger="svcs")
    log = []
    registry = svcs.Registry()

    def failing():
        yield "b"
        raise ValueError

    def failing_callback():
        raise ValueError

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(B, failing, on_registry_close=failing_callback)
    registry.register_value(
        C, 1, on_registry_close=lambda: log.append("registry")
    )
    container = svcs.Container(registry)
    container.get(A, B)

    await do_close(container, is_async)
    await do_close(registry, is_async)

    assert ["a", "registry"] == log
    assert 2 == len([r for r in caplog.records if r.name == "svcs"])


@pytest.mark.asyncio
async def test_sync_close_skips_async_cleanups():
    """Async cleanups are skipped with a warning and not retried."""
    log = []
    registry = svcs.Registry()

    async def on_close():
        log.append("registry")

    registry.register_factory(A, make_factory("generator", log, "a"))
    registry.register_factory(
        B, make_factory("async_generator", log, "b"), on_registry_close=on_close
    )
    container = svcs.Container(registry)
    await container.aget(A, B)

    with pytest.warns(UserWarning, match="Skipped async cleanup"):
        container.close()
    with pytest.warns(UserWarning, match="Skipped async cleanup"):
        registry.close()

    container.close()
    registry.close()

    assert ["a"] == log


@pytest.mark.asyncio
@pytest.mark.parametrize("is_async", [False, True])
@pytest.mark.parametrize("suppress", [False, True])
async def test_suppress_context_exit(is_async, suppress):
    """Exception information is only passed if asked for."""
    seen = []
    registry = svcs.Registry()

    class CM:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            seen.append(exc_type)

    registry.register_factory(A, CM, suppress_context_exit=suppress)

    with pytest.raises(LookupError):
        if is_async:
            async with svcs.Container(registry) as container:
                await container.aget(A)
                raise LookupError
        else:
            with svcs.Container(registry) as container:
                container.get(A)
                raise LookupError

    assert [None if suppress else LookupError] == seen


@pytest.mark.asyncio
@pytest.mark.parametrize("is_async", [False, True])
async def test_container_can_be_used_again(is_async):
    """Closing resets containers."""
    log = []
    registry = svcs.Registry()
    registry.register_factory(A, make_factory("generator", log, "a"))
    container = svcs.Container(registry)

    for _ in range(2):
        container.get(A)
        await do_close(container, is_async)

    assert ["a", "a"] == log


@pytest.mark.asyncio
async def test_enter_false():
    """Context managers are still left alone if enter=False."""

    class CM:
        def __enter__(self):
            pytest.fail("entered")

        def __exit__(self, *exc):
            pytest.fail("exited")

    registry = svcs.Registry()
    registry.register_factory(A, CM, enter=False)

    async with svcs.Container(registry) as container:
        assert isinstance(container.get(A), CM)


@pytest.mark.asyncio
async def test_cleanups_run_one_after_the_other():
    """Async cleanups run in the closing task and don't overlap."""
    log = []
    registry = svcs.Registry()

    def make(name):
        async def factory():
            yield name
            log.append((name, "start", asyncio.current_task()))
            await asyncio.sleep(0)
            log.append((name, "end", asyncio.current_task()))

        return factory

    registry.register_factory(A, make("a"))
    registry.register_factory(B, make("b"))

    async with svcs.Container(registry) as container:
        await container.aget(A, B)

    me = asyncio.current_task()

    assert [
        ("b", "start", me),
        ("b", "end", me),
        ("a", "start", me),
        ("a", "end", me),
    ] == log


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
    assert ["self", "exc_type", "exc_val", "exc_tb"] == list(
        inspect.signature(svcs.Container.close).parameters
    )
    assert ["self"] == list(inspect.signature(svcs.Registry.close).parameters)
