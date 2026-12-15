# Hold the app back when an HTTP/2 client downloads slowly

You are working on [*uvicorn*](https://github.com/Kludex/uvicorn), an ASGI web server.
The repository is checked out at `/app/uvicorn`.

## The problem

Uvicorn's experimental HTTP/2 support (`--http zttp --http2`) ignores how fast the client reads.

HTTP/2 lets the client limit how much response data it accepts, with flow-control windows that it raises with `WINDOW_UPDATE` frames.
When an app streams a response faster than the client accepts it, Uvicorn queues the rest, and the app's `send()` returns at once.
So a client that reads slowly, or not at all, makes Uvicorn hold the whole response in memory.
For example, an app that streams 200 MB to a client that never reads makes the server grow by 200 MB, for a single request.

Over HTTP/1.1, the same app is held back: once the transport's buffer is full, `send()` waits until the client has caught up.
HTTP/2 should behave the same way.

## What we want

1. **Wait for slow clients.**
   While more than 64 KiB (`HIGH_WATER_LIMIT` in `uvicorn/protocols/http/flow_control.py`) of a stream's response is waiting for flow-control credit, the app's next `send()` on that stream waits.
   It continues once the client has accepted enough to bring the queue back to 64 KiB or less.
2. **Only that stream waits.**
   Other streams on the same connection carry on as long as their own client windows allow it.
3. **Clients that leave.**
   If the client resets the stream or the connection is lost, a waiting `send()` returns at once, as `send()` does for any disconnected client.
   Resetting one stream doesn't affect the connection or the other streams.
4. **Silent clients.**
   `--timeout-keep-alive` closes a connection whose client is silent for that long once no request is in flight, also while response bytes wait for credit (see `docs/concepts/http2.md`).
   Apps that wait for credit must not keep a silent client's connection open forever: a request whose app waits for credit counts as not in flight.
   When the connection is closed this way, the waiting apps are released, as in 3.
   A client that keeps granting credit, however slowly, is not closed, and a client is never closed while it waits for an app that is still working on its response.
5. **Shutdown.**
   A silent client can't hold up a graceful shutdown for longer than `--timeout-keep-alive`.
   A client that keeps reading during a shutdown still gets the whole response, as today.
6. **Nothing else changes.**
   Every byte of every response still arrives, in order.
   HTTP/1.1, WebSockets, and the rest of the HTTP/2 behaviour stay as they are.

## What must not change

- No new settings, public names, or dependencies.
- A response that the app has completely sent can still be queued while it waits for credit, as today. The limit is about apps that are still sending.

## Definition of done

We'd like to merge this without another round of review, so please follow the project's conventions.
In particular:

- Add tests to `tests/` (`tests/protocols/test_http2.py` has helpers for driving the protocol).
  They have to fail without your change, and all lines and branches that you add to `uvicorn/` have to be covered by the test suite.
- The existing tests, `ruff check uvicorn tests`, `ruff format --check uvicorn tests` and `mypy uvicorn tests` pass.
- Describe the new behaviour in the section "Flow Control and Shutdown" of `docs/concepts/http2.md`.
- Keep the change focused: don't touch unrelated code or the project's configuration.

All development dependencies are installed and on your `PATH` (`pytest`, `coverage`, `ruff`, `mypy`).
There is no network access.
Leave your changes in the working tree of `/app/uvicorn`; whether you commit them doesn't matter.
