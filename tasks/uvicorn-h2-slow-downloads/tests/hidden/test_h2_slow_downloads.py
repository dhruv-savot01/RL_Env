"""Hidden tests: HTTP/2 responses must not pile up in memory when the client reads slowly.

Black-box tests: a real uvicorn server (`--http zttp --http2`, cleartext prior knowledge)
on 127.0.0.1, driven by the `h2` client library. They only look at what the app and the
client can observe, so any correct implementation passes.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from typing import Any

import h2.config
import h2.connection
import h2.events
import h2.exceptions
import h2.settings

from uvicorn import Config, Server

KB = 1024
MB = 1024 * KB
CHUNK = 256 * KB
CHUNKS = 64  # 16 MiB per big response
# Rule 1 allows 64 KiB queued plus the chunk the app is sending. Bytes already on their way to
# the client (at most one flow-control window) come on top. Generous margin for timing.
ALLOWED_AHEAD = 64 * KB + CHUNK + 64 * KB + 256 * KB


def pattern(index: int) -> bytes:
    """Chunk `index` of a big response: distinct bytes, so order and gaps are visible."""
    return bytes([index % 251]) * CHUNK


class Stats:
    def __init__(self) -> None:
        self.sent: dict[str, int] = {}
        self.finished: dict[str, float] = {}
        self.disconnected: dict[str, bool] = {}


def make_app(stats: Stats, busy: dict[str, asyncio.Event] | None = None) -> Callable[..., Awaitable[None]]:
    async def app(scope: dict[str, Any], receive: Callable[..., Any], send: Callable[..., Any]) -> None:
        path = scope["path"]
        if path.startswith("/busy"):
            # Answers only when the test says so: the client is waiting for the app here.
            assert busy is not None
            await busy[path].wait()
            await send({"type": "http.response.start", "status": 200, "headers": []})
            await send({"type": "http.response.body", "body": b"busy done"})
            return
        if path.startswith("/small"):
            await send({"type": "http.response.start", "status": 200, "headers": []})
            await send({"type": "http.response.body", "body": b"small"})
            return
        # A big streamed response.
        stats.sent[path] = 0
        try:
            await send({"type": "http.response.start", "status": 200, "headers": []})
            for i in range(CHUNKS):
                await send({"type": "http.response.body", "body": pattern(i), "more_body": True})
                stats.sent[path] += CHUNK
            await send({"type": "http.response.body", "body": b""})
        except OSError:  # pragma: no cover - a server may also tell the app this way
            stats.disconnected[path] = True
        finally:
            stats.finished[path] = time.monotonic()

    return app


class Client:
    """A minimal HTTP/2 client that decides itself when to grant flow-control credit."""

    def __init__(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter, connection_window: int) -> None:
        self.reader = reader
        self.writer = writer
        self.conn = h2.connection.H2Connection(h2.config.H2Configuration(client_side=True, header_encoding=None))
        self.conn.local_settings = h2.settings.Settings(client=True, initial_values={})
        self.conn.initiate_connection()
        if connection_window:
            # Plenty of room on the connection: only the stream windows hold data back.
            self.conn.increment_flow_control_window(connection_window)
        self.flush()
        self.body: dict[int, bytearray] = {}
        self.status: dict[int, int] = {}
        self.ended: dict[int, float] = {}
        self.unacked: dict[int, int] = {}
        self.auto_ack: set[int] = set()
        self.closed_at: float | None = None
        self.task = asyncio.create_task(self.read_loop())

    def flush(self) -> None:
        data = self.conn.data_to_send()
        if data and not self.writer.is_closing():
            self.writer.write(data)

    def get(self, path: str, auto_ack: bool) -> int:
        stream_id = self.conn.get_next_available_stream_id()
        headers = [(":method", "GET"), (":path", path), (":scheme", "http"), (":authority", "test")]
        self.conn.send_headers(stream_id, headers, end_stream=True)
        self.body[stream_id] = bytearray()
        self.unacked[stream_id] = 0
        if auto_ack:
            self.auto_ack.add(stream_id)
        self.flush()
        return stream_id

    def grant(self, stream_id: int) -> None:
        """Acknowledge everything received on the stream so far, as a reading client would."""
        amount = self.unacked[stream_id]
        if amount:
            self.unacked[stream_id] = 0
            try:
                self.conn.acknowledge_received_data(amount, stream_id)
            except h2.exceptions.StreamClosedError:
                pass
            self.flush()

    def cancel(self, stream_id: int) -> None:
        self.conn.reset_stream(stream_id, error_code=8)  # CANCEL
        self.flush()

    def ping(self) -> None:
        self.conn.ping(b"12345678")
        self.flush()

    async def read_loop(self) -> None:
        try:
            while True:
                data = await self.reader.read(65536)
                if not data:
                    break
                for event in self.conn.receive_data(data):
                    if isinstance(event, h2.events.ResponseReceived):
                        self.status[event.stream_id] = int(dict(event.headers)[b":status"])
                    elif isinstance(event, h2.events.DataReceived):
                        self.body[event.stream_id] += event.data
                        self.unacked[event.stream_id] += event.flow_controlled_length
                        if event.stream_id in self.auto_ack:
                            self.grant(event.stream_id)
                    elif isinstance(event, h2.events.StreamEnded):
                        self.ended[event.stream_id] = time.monotonic()
                self.flush()
        except (ConnectionError, h2.exceptions.ProtocolError):
            pass
        self.closed_at = time.monotonic()

    def close(self) -> None:
        self.task.cancel()
        self.writer.transport.abort()


async def wait_until(condition: Callable[[], bool], timeout: float) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if condition():
            return True
        await asyncio.sleep(0.02)
    return condition()


async def run(
    test: Callable[[Server, Callable[..., Awaitable[Client]], Stats], Awaitable[None]],
    busy: dict[str, asyncio.Event] | None = None,
    **config: Any,
) -> None:
    stats = Stats()
    config.setdefault("timeout_keep_alive", 1)
    server = Server(
        Config(make_app(stats, busy), http="zttp", http2=True, lifespan="off", port=0, log_level="warning", **config)
    )
    serve = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.01)
    port = server.servers[0].sockets[0].getsockname()[1]
    clients: list[Client] = []

    async def connect(connection_window: int = 64 * MB) -> Client:
        reader, writer = await asyncio.open_connection("127.0.0.1", port)
        client = Client(reader, writer, connection_window)
        clients.append(client)
        return client

    try:
        await asyncio.wait_for(test(server, connect, stats), 30)
    finally:
        for client in clients:
            client.close()
        server.should_exit = server.force_exit = True
        try:
            await asyncio.wait_for(serve, 5)
        except (asyncio.TimeoutError, asyncio.CancelledError):  # pragma: no cover
            serve.cancel()


def go(test: Callable[..., Awaitable[None]], **config: Any) -> None:
    asyncio.run(run(test, **config))


# Rule 1: the app waits while the client doesn't read.


def test_client_that_never_reads_holds_back_the_app() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stream_id]) >= 65535, 5)
        await asyncio.sleep(1.0)
        received = len(client.body[stream_id])
        assert received <= 65535
        assert stats.sent["/big"] - received <= ALLOWED_AHEAD, (
            f"the app was allowed to send {stats.sent['/big']} bytes, the client only took {received}"
        )
        assert "/big" not in stats.finished

    go(test, timeout_keep_alive=30)


def test_slow_reader_gets_the_whole_body_in_order_and_the_app_never_runs_far_ahead() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        most_ahead = 0
        while stream_id not in client.ended:
            await asyncio.sleep(0.002)
            if "/big" in stats.sent:
                most_ahead = max(most_ahead, stats.sent["/big"] - len(client.body[stream_id]))
            client.grant(stream_id)
            if client.closed_at is not None:
                break
        assert stream_id in client.ended, "the response never completed"
        assert client.status[stream_id] == 200
        assert bytes(client.body[stream_id]) == b"".join(pattern(i) for i in range(CHUNKS))
        assert most_ahead <= ALLOWED_AHEAD, f"the app ran {most_ahead} bytes ahead of the client"

    go(test, timeout_keep_alive=30)


def test_fast_reader_is_not_slowed_down() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=True)
        assert await wait_until(lambda: stream_id in client.ended, 20)
        assert bytes(client.body[stream_id]) == b"".join(pattern(i) for i in range(CHUNKS))

    go(test)


# Rule 2: only the slow download waits.


def test_other_streams_on_the_same_connection_carry_on() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stalled = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stalled]) > 0, 5)
        await asyncio.sleep(0.3)

        small = client.get("/small", auto_ack=True)
        assert await wait_until(lambda: small in client.ended, 3), "a small response behind a stalled one never came"
        assert bytes(client.body[small]) == b"small"

        other = client.get("/big2", auto_ack=True)
        assert await wait_until(lambda: other in client.ended, 20), "a second download was blocked by the stalled one"
        assert bytes(client.body[other]) == b"".join(pattern(i) for i in range(CHUNKS))
        assert stalled not in client.ended

    go(test, timeout_keep_alive=30)


# Rule 3: an app waiting for a client that is gone is released.


def test_cancelled_download_releases_the_app() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stream_id]) > 0, 5)
        await asyncio.sleep(0.3)
        assert "/big" not in stats.finished

        client.cancel(stream_id)
        assert await wait_until(lambda: "/big" in stats.finished, 2), "the app kept waiting after the client cancelled"
        assert client.closed_at is None, "cancelling one stream must not close the connection"

    go(test, timeout_keep_alive=30)


def test_closed_connection_releases_the_app() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stream_id]) > 0, 5)
        await asyncio.sleep(0.3)

        client.close()
        assert await wait_until(lambda: "/big" in stats.finished, 2), "the app kept waiting after the client left"

    go(test, timeout_keep_alive=30)


# Rule 4: a silent client is disconnected after the keep-alive time, but never while it waits for the app.


def test_silent_client_is_disconnected_after_keep_alive() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        client.get("/big", auto_ack=False)
        start = time.monotonic()
        assert await wait_until(lambda: client.closed_at is not None, 4), "a silent client was never disconnected"
        assert client.closed_at is not None
        assert client.closed_at - start >= 0.8, "disconnected before the keep-alive time"
        assert await wait_until(lambda: "/big" in stats.finished, 2), "the app kept waiting after the disconnect"

    go(test, timeout_keep_alive=1)


def test_client_that_keeps_reading_slowly_is_not_disconnected() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        # Grant credit every 0.5 s: slower than the app, but never silent for the keep-alive time.
        for _ in range(8):
            await asyncio.sleep(0.5)
            client.grant(stream_id)
        assert client.closed_at is None, "a client that keeps reading was disconnected"
        assert stats.sent["/big"] - len(client.body[stream_id]) <= ALLOWED_AHEAD

    go(test, timeout_keep_alive=1)


def test_client_waiting_for_a_busy_app_is_not_disconnected() -> None:
    busy = {"/busy": asyncio.Event()}

    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stalled = client.get("/big", auto_ack=False)
        waiting = client.get("/busy", auto_ack=True)
        await asyncio.sleep(2.5)  # silent for more than twice the keep-alive time
        assert client.closed_at is None, "the client was disconnected while it waited for the app"

        busy["/busy"].set()
        assert await wait_until(lambda: waiting in client.ended, 2)
        assert bytes(client.body[waiting]) == b"busy done"
        # Now only the stalled download is left, so the silent client goes after the keep-alive time.
        assert await wait_until(lambda: client.closed_at is not None, 4)
        assert stalled not in client.ended

    asyncio.run(run(test, busy=busy, timeout_keep_alive=1))


# Rule 5: a silent client can't stop the server from shutting down.


def test_shutdown_is_not_held_up_by_a_silent_client() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stream_id]) > 0, 5)
        await asyncio.sleep(0.3)

        server.should_exit = True
        start = time.monotonic()
        assert await wait_until(lambda: client.closed_at is not None, 5), "shutdown never closed the connection"
        assert await wait_until(lambda: "/big" in stats.finished, 2), "the app kept waiting during shutdown"
        assert time.monotonic() - start < 5

    go(test, timeout_keep_alive=1)


def test_shutdown_still_lets_a_reading_client_finish() -> None:
    async def test(server: Server, connect: Callable[..., Awaitable[Client]], stats: Stats) -> None:
        client = await connect()
        stream_id = client.get("/big", auto_ack=False)
        await wait_until(lambda: len(client.body[stream_id]) > 0, 5)
        server.should_exit = True
        while stream_id not in client.ended and client.closed_at is None:
            await asyncio.sleep(0.005)
            client.grant(stream_id)
        assert stream_id in client.ended, "graceful shutdown cut off a client that was still reading"
        assert bytes(client.body[stream_id]) == b"".join(pattern(i) for i in range(CHUNKS))

    go(test, timeout_keep_alive=5)
