# Make `Container.aget()` safe to call concurrently

You are working on [*svcs*](https://github.com/hynek/svcs), a service locator for Python.
The repository is checked out at `/app/svcs`.

## The problem

A `svcs.Container` is supposed to hand out **one** instance per service type.
That breaks as soon as a request handler fans out:

```python
async with svcs.Container(registry) as container:
    await asyncio.gather(load_user(container), load_orders(container))
```

If both coroutines call `await container.aget(Connection)` and the factory has to wait for something, the factory runs twice.
The callers get two different connections, so they don't share a transaction, and we open more connections than we have to.

## What we want

Concurrent `aget()` calls on the same container share the service:

1. **One creation.**
   If several tasks ask a container for the same service while it's being created, its factory runs once, everybody gets the same object, and it's cleaned up once when the container is closed.
   This is true for every kind of factory that `aget()` supports, for container-local factories, and for services that are acquired by other factories.
2. **Failures.**
   If the creation raises an exception, every caller that has been waiting for it gets that exception; the factory is not run again on their behalf.
   Failures aren't remembered: the next `aget()` tries again.
3. **Cancellation.**
   Cancelling one caller only affects that caller.
   In particular, if the cancelled caller is the one whose call started the creation, the others still get a working service.
   It's fine to run the factory again in that case.
   If all callers are cancelled, nothing keeps running in the background, and the container remains usable.
4. **Independence.**
   Callers only ever wait for services that they need.
   A service that is slow to create must not delay `aget()` calls for unrelated or already created services.
5. **Circular dependencies.**
   Today, services that need each other fail with a `RecursionError`.
   They must keep failing with an exception and must never hang.
   That includes circles that are only closed by concurrent callers: for example, one task creates `A`, which needs `B`, while another task creates `B`, which needs `A`.
   In that case, all calls involved raise.
   Services that merely share dependencies aren't circular and must work.

## What must not change

- Factories and context managers run **in the task of a caller** that's asking for the service, like today.
  Cancel scopes, `asyncio.timeout()`, and task groups have to be exited by the task that entered them, and context variables that are set by a factory have to be visible to its caller.
  For a single caller, nothing changes at all.
- *svcs* doesn't depend on an event loop.
  Without concurrent calls for the same service, `aget()` must keep working without a running *asyncio* loop.
  Sharing between concurrent callers only has to work on *asyncio*.
- The public API stays as it is: no new public names, parameters, or dependencies.

## Out of scope

- `Container.get()`: it's synchronous and can't wait for anyone.
- Closing a container while `aget()` calls are still running.
- Sharing a container between threads.

## Definition of done

We'd like to merge this without another round of review, so please follow `.github/CONTRIBUTING.md`.
In particular:

- Add tests to `tests/`.
  They have to fail without your change, and all lines and branches that you add to `src/svcs` have to be covered by the test suite.
- The existing tests, `ruff check`, `ruff format --check`, and `mypy src` pass.
- Add an entry that mentions `svcs.Container.aget()` to the *Unreleased* section of `CHANGELOG.md`.
  You don't have a pull request number yet, so leave out the link.
- Document the change in the docstring of `Container.aget()` using `versionchanged`.
  The next release is 26.3.0.
- Keep the change focused: don't touch unrelated code or the project's configuration.

All development dependencies are installed and on your `PATH` (`pytest`, `coverage`, `ruff`, `mypy`).
There is no network access.
Leave your changes in the working tree of `/app/svcs`; whether you commit them doesn't matter.
