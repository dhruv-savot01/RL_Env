# Add `--dynamic`: adjust the number of worker processes to the load

You are working on [*uvicorn*](https://github.com/Kludex/uvicorn), an ASGI web server.
The repository is checked out at `/app/uvicorn`.

## The problem

`--workers` is a fixed number.
With too few workers the app gets slow when it's busy; with too many, memory is wasted when it's quiet.
Today the number can only be changed by hand, by sending `SIGTTIN` (one more worker) or `SIGTTOU` (one fewer) to the main process.
We want uvicorn to do this by itself.

## Settings

- `--dynamic` (`dynamic: bool = False` in `Config` and `uvicorn.run()`): switches the feature on.
- `--min-workers <int>` and `--max-workers <int>` (`min_workers` and `max_workers`, default `None`): the lowest and the highest number of worker processes.
  With `--dynamic`, both are required, and `1 <= min_workers <= max_workers`; otherwise uvicorn refuses to start.
- `--dynamic` replaces `--workers`. Like `--workers`, it needs the app as an import string and isn't valid with `--reload`.

## What we want

With `--dynamic`:

1. Uvicorn starts with `--min-workers` worker processes.
2. Once a second, the main process looks at how many requests are running in all workers together.
3. If there are more running requests than workers in 3 checks in a row, it starts one more worker.
4. If there are fewer running requests than half the number of workers in 10 checks in a row, it stops one worker.
   The stopped worker finishes the requests it is running first, like in a normal graceful shutdown, and the main process doesn't wait for it meanwhile.
   After a worker has been started or stopped, the counting begins again.
5. The number of workers always stays between `--min-workers` and `--max-workers`, also when it's changed by hand with `SIGTTIN` and `SIGTTOU`.
6. Crashed workers are still replaced, as today.

## What must not change

- Without `--dynamic`, nothing changes, including `--workers`, `SIGTTIN` and `SIGTTOU`.
- No new dependencies.

## Definition of done

We'd like to merge this without another round of review, so please follow the project's conventions.
In particular:

- Add the options everywhere uvicorn's other options are defined (`uvicorn/config.py`, `uvicorn/main.py`).
- Add tests to `tests/` (see `tests/supervisors/test_multiprocess.py`).
  They have to fail without your change, and all lines that you add to `uvicorn/` have to be covered by the test suite.
- The existing tests, `ruff check uvicorn tests`, `ruff format --check uvicorn tests` and `mypy uvicorn tests` pass.
- Document the options in `docs/settings.md`, next to `--workers`.
- Keep the change focused: don't touch unrelated code or the project's configuration.

All development dependencies are installed and on your `PATH` (`pytest`, `coverage`, `ruff`, `mypy`).
There is no network access.
Leave your changes in the working tree of `/app/uvicorn`; whether you commit them doesn't matter.
