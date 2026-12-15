# Add `--timeout-read`: close clients that keep the server waiting for a request

You are working on [*uvicorn*](https://github.com/Kludex/uvicorn), an ASGI web server.
The repository is checked out at `/app/uvicorn`.

## The problem

A client that stops in the middle of a request keeps its connection open forever.
Uvicorn has no time limit for it: `--timeout-keep-alive` only applies between requests.
For example, a client can send half of a request's headers, or half of a body that the app is waiting for, and then go silent.
The connection stays open, it counts towards `--limit-concurrency`, and an app waiting in `receive()` waits forever.
Sending the headers a byte every few seconds (a "slowloris" attack) has the same effect.

## What we want

A new setting, `--timeout-read <seconds>` (`timeout_read` in `Config` and `uvicorn.run()`, an `int` of at least 1, default `None`: disabled).
When it's set:

1. **Headers.**
   The headers of a request have to arrive completely within `timeout_read` seconds.
   For the first request on a connection, the clock starts when the connection is made.
   For later requests, it starts with the first byte of the request.
   Receiving more bytes doesn't restart it, so sending the headers slowly doesn't get around the limit.
   This applies to the HTTP/1.1 implementations: `h11`, `httptools` and `zttp`.
2. **No app for incomplete headers.**
   When the time is up, the connection is closed. No response has to be sent.
3. **Bodies.**
   While the app is waiting in `receive()` for more of the request body, the next part has to arrive within `timeout_read` seconds.
   Every part that arrives restarts the clock.
   The clock doesn't run while the app is busy and not waiting in `receive()`, while a client waits for `100 Continue`, or when the client has already sent the whole body (for example, an app that waits in `receive()` for `http.disconnect`).
   This applies to all HTTP implementations, including HTTP/2 (`--http zttp --http2`).
4. **When the time is up during a body**, the app's waiting `receive()` returns `{"type": "http.disconnect"}`.
   An HTTP/1.1 connection is closed.
   With HTTP/2, only that stream is reset; the connection and its other streams carry on.

## What must not change

- Idle connections between requests are still handled by `--timeout-keep-alive` only, also when `timeout_read` is shorter.
- WebSocket connections aren't affected.
- Without `--timeout-read`, nothing changes.
- No new dependencies.

## Definition of done

We'd like to merge this without another round of review, so please follow the project's conventions.
In particular:

- Add the option everywhere uvicorn's other options are defined (`uvicorn/config.py`, `uvicorn/main.py`).
- Add tests to `tests/` (`tests/protocols/test_http.py` and `tests/protocols/test_http2.py` have helpers for driving the protocols).
  They have to fail without your change, and all lines that you add to `uvicorn/` have to be covered by the test suite.
- The existing tests, `ruff check uvicorn tests`, `ruff format --check uvicorn tests` and `mypy uvicorn tests` pass.
- Document the option in `docs/settings.md`, in the "Timeouts" section.
- Keep the change focused: don't touch unrelated code or the project's configuration.

All development dependencies are installed and on your `PATH` (`pytest`, `coverage`, `ruff`, `mypy`).
There is no network access.
Leave your changes in the working tree of `/app/uvicorn`; whether you commit them doesn't matter.
