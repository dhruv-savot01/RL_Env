"""Helpers shared by the hidden tests. Only public svcs API is used."""

import asyncio


# Upper bound that turns a deadlock into a failure. It's never a performance
# limit: every scenario completes within milliseconds when it doesn't hang.
HANG = 10


class A:
    pass


class B:
    pass


class C:
    pass


class D:
    pass


async def settle():
    """
    Let all runnable tasks advance until they're blocked.

    No assertion depends on this being long enough: it only makes it likely
    that a concurrent caller is already waiting when the scenario goes on.
    """
    for _ in range(50):
        await asyncio.sleep(0)


async def finish(*aws):
    """
    Wait for all *aws* and return results and exceptions. Fail if they hang.
    """
    tasks = [asyncio.ensure_future(aw) for aw in aws]
    _, pending = await asyncio.wait(tasks, timeout=HANG)
    for t in pending:
        t.cancel()
    assert not pending, f"{len(pending)} of {len(tasks)} aget() calls hang"

    return [
        asyncio.CancelledError()
        if t.cancelled()
        else (t.exception() or t.result())
        for t in tasks
    ]


class Recorder:
    """
    Builds factories that block on a gate and record what happens to them.
    """

    def __init__(self):
        self.created = []
        self.closed = []
        self.started = asyncio.Event()
        self.gate = asyncio.Event()

    async def _make(self, cls):
        self.started.set()
        await self.gate.wait()
        obj = cls()
        self.created.append(obj)
        return obj

    def coroutine(self, cls):
        async def factory():
            return await self._make(cls)

        return factory

    def async_generator(self, cls):
        async def factory():
            obj = await self._make(cls)
            yield obj
            self.closed.append(obj)

        return factory

    def returns_async_cm(self, cls):
        rec = self

        class CM:
            async def __aenter__(self):
                self.obj = await rec._make(cls)
                return self.obj

            async def __aexit__(self, *exc):
                rec.closed.append(self.obj)

        async def factory():
            await asyncio.sleep(0)
            return CM()

        return factory

    def returns_sync_cm(self, cls):
        rec = self

        class CM:
            def __init__(self, obj):
                self.obj = obj

            def __enter__(self):
                return self.obj

            def __exit__(self, *exc):
                rec.closed.append(self.obj)

        async def factory():
            return CM(await rec._make(cls))

        return factory
