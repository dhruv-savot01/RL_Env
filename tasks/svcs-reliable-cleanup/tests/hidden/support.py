"""Helpers shared by the hidden tests. Only public svcs API is used."""

import asyncio

from contextlib import asynccontextmanager, contextmanager


# Upper bound that turns a hang into a failure. It's never a performance limit.
HANG = 10


class A:
    pass


class B:
    pass


class C:
    pass


async def do_get(container, is_async, *svc_types):
    if is_async:
        return await container.aget(*svc_types)
    return container.get(*svc_types)


async def do_close(closeable, is_async):
    if is_async:
        await asyncio.wait_for(closeable.aclose(), HANG)
    else:
        closeable.close()


async def cancel_during(coro, started):
    """
    Run *coro* in a task, cancel it once *started* is set, and return the task
    after it's done.
    """
    task = asyncio.create_task(coro)
    await asyncio.wait_for(started.wait(), HANG)
    task.cancel()
    _, pending = await asyncio.wait([task], timeout=HANG)
    assert not pending, "closing hangs"

    return task


def make_factory(kind, log, name, needs=(), value=None):
    """
    Return a factory of *kind* that acquires *needs* and logs its cleanup.

    The kinds cover every way a service with a cleanup can be defined.
    """

    def sync_body(svcs_container):
        for need in needs:
            svcs_container.get(need)
        yield value or name
        log.append(name)

    async def async_body(svcs_container):
        for need in needs:
            await svcs_container.aget(need)
        yield value or name
        log.append(name)

    class SyncCM:
        def __init__(self, svcs_container):
            self.cm = contextmanager(sync_body)(svcs_container)

        def __enter__(self):
            return self.cm.__enter__()

        def __exit__(self, *exc):
            return self.cm.__exit__(*exc)

    class AsyncCM:
        def __init__(self, svcs_container):
            self.cm = asynccontextmanager(async_body)(svcs_container)

        async def __aenter__(self):
            return await self.cm.__aenter__()

        async def __aexit__(self, *exc):
            return await self.cm.__aexit__(*exc)

    async def coroutine_sync_cm(svcs_container):
        await asyncio.sleep(0)
        return SyncCM(svcs_container)

    async def coroutine_async_cm(svcs_container):
        await asyncio.sleep(0)
        return AsyncCM(svcs_container)

    return {
        "generator": sync_body,
        "class": lambda svcs_container: SyncCM(svcs_container),
        "async_generator": async_body,
        "async_class": lambda svcs_container: AsyncCM(svcs_container),
        "coroutine_sync_cm": coroutine_sync_cm,
        "coroutine_async_cm": coroutine_async_cm,
    }[kind]


SYNC_KINDS = ["generator", "class"]
ASYNC_KINDS = [
    *SYNC_KINDS,
    "async_generator",
    "async_class",
    "coroutine_sync_cm",
    "coroutine_async_cm",
]
# (kind of factory, use async API)
WAYS = [(k, False) for k in SYNC_KINDS] + [(k, True) for k in ASYNC_KINDS]
