# Make cleanups reliable

You are working on [*svcs*](https://github.com/hynek/svcs), a service locator for Python.
The repository is checked out at `/app/svcs`.

## The problem

The promise of *svcs* is that your code doesn't have to care about cleaning up the services that it has acquired.
We've collected reports where `svcs.Container` and `svcs.Registry` don't hold up that promise:

- A transaction whose factory acquires a connection can't commit in its cleanup, because the connection has already been closed.
- A client disconnects while we're closing the container of its request.
  The task is cancelled, and the connections that haven't been cleaned up at that point are never returned to the pool.
- A context manager whose `__enter__()` raised an exception has its `__exit__()` called when the container is closed.
- An audit log service that is acquired for the first time by the cleanup of another service is never closed.

## What we want

1. **Order.**
   A service is cleaned up *before* the services that it acquired from the container while it was being created.
   Being created includes entering the context manager and, for generators, everything up to the `yield`.
   Services that don't need each other are cleaned up in reverse order of their creation, like today.
2. **Only exit what has been entered.**
   If entering a context manager fails or is cancelled, it's not exited.
   Services that it has acquired until then are still cleaned up when the container is closed.
3. **Interruptions don't skip cleanups.**
   Exceptions that aren't subclasses of `Exception` -- for example `asyncio.CancelledError` or `KeyboardInterrupt` -- still leave `close()` and `aclose()`, but only after all remaining cleanups have run.
   This is true for both `svcs.Container` (including its container-local registry) and `svcs.Registry` (`on_registry_close` callbacks).
   Afterwards, the container or registry is as empty as after an uninterrupted close, and closing it again doesn't run anything twice.
   If more than one cleanup is interrupted, it doesn't matter which of the interruptions is raised.
4. **Late acquisitions.**
   Services that are acquired for the first time by the cleanup of another service are cleaned up by the same `close()` or `aclose()` call.

All of this applies to sync and async, and to every way to define a service that has a cleanup: generators, context managers, and coroutines that return context managers.

## What must not change

- Errors -- that is, subclasses of `Exception` -- that are raised by cleanups are logged at warning level and otherwise ignored.
- `close()` skips async cleanups with a warning and forgets about them.
- Cleanups run one after the other in the task that is closing the container or registry.
- The public API stays as it is: no new public names, parameters, or dependencies.

## Out of scope

- Closing a container or registry from multiple tasks or threads at once.
- Concurrent `aget()` calls on the same container.

## Definition of done

We'd like to merge this without another round of review, so please follow `.github/CONTRIBUTING.md`.
In particular:

- Add tests to `tests/`.
  They have to fail without your change, and all lines and branches that you add to `src/svcs` have to be covered by the test suite.
- The existing tests, `ruff check`, `ruff format --check`, and `mypy src` pass.
- Add an entry to the *Unreleased* section of `CHANGELOG.md` that mentions all methods whose closing behavior changes: `svcs.Container.close()`, `svcs.Container.aclose()`, `svcs.Registry.close()`, and `svcs.Registry.aclose()`.
  You don't have a pull request number yet, so leave out the link.
- Document the change in the docstrings of these four methods using `versionchanged`.
  The next release is 26.3.0.
- Keep the change focused: don't touch unrelated code or the project's configuration.

All development dependencies are installed and on your `PATH` (`pytest`, `coverage`, `ruff`, `mypy`).
There is no network access.
Leave your changes in the working tree of `/app/svcs`; whether you commit them doesn't matter.
