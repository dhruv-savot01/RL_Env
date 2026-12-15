"""Hidden tests: `--timeout-read` closes clients that keep the server waiting for a request.

Black-box tests: a real uvicorn server on 127.0.0.1 with `timeout_read=1` and `timeout_keep_alive=5`, driven by raw
sockets (HTTP/1.1) or the `h2` client library (HTTP/2). They only look at what the app and the client can observe.
"""

from __future__ import annotations

import asyncio
import base64
import os
import time
from collections.abc import Awaitable, Callable
from typing import Any

import h2.config
import h2.connection
import h2.events
import pytest

from uvicorn import Config, Server

HTTP1 = ["h11", "httptools", "zttp"]
TIMEOUT = 1
# A timed-out client must be closed after the limit, with room for a slow machine.
EARLIEST, LATEST = 0.8, 3.5


class Record:
    def __init__(self) -> None:
        self.events: dict[str, list[str]] = {}
        self.body: dict[str, bytes] = {}
        self.done: dict[str, float] = {}


def make_app(record: Record) -> Callable[..., Awaitable[None]]:
    async def app(scope: dict[str, Any], receive: Callable[..., Any], send: Callable[..., Any]) -> None:
        if scope["type"] == "websocket":
            await receive()
            await send({"type": "websocket.accept"})
            while (await receive())["type"] != "websocket.disconnect":
                pass
            return
        path = scope["path"]
        record.events[path] = []
        record.body[path] = b""
        if path.startswith("/busy"):
            await asyncio.sleep(2.5)  # working, not reading the body
        if path.startswith("/listen"):
            # Reads the whole body, then waits for the client to leave, as streaming endpoints do.
            while (await receive()).get("more_body"):
                pass
            record.events[path].append("body complete")
            message = await receive()
            record.events[path].append(message["type"])
            record.done[path] = time.monotonic()
            return
        while True:
            message = await receive()
            record.events[path].append(message["type"])
            if message["type"] == "http.disconnect":
                record.done[path] = time.monotonic()
                return
            record.body[path] += message.get("body", b"")
            if not message.get("more_body"):
                break
        await send({"type": "http.response.start", "status": 200, "headers": [(b"content-length", b"2")]})
        await send({"type": "http.response.body", "body": b"ok"})
        record.done[path] = time.monotonic()

    return app


async def serve(
    test: Callable[[int, Record], Awaitable[None]], http: str, http2: bool = False, **config: Any
) -> None:
    record = Record()
    config.setdefault("timeout_read", TIMEOUT)
    server = Server(
        Config(
            make_app(record),
            http=http,
            http2=http2,
            ws="websockets-sansio",
            lifespan="off",
            port=0,
            log_level="warning",
            timeout_keep_alive=5,
            **config,
        )
    )
    task = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.01)
    try:
        await asyncio.wait_for(test(server.servers[0].sockets[0].getsockname()[1], record), 30)
    finally:
        server.should_exit = server.force_exit = True
        try:
            await asyncio.wait_for(task, 5)
        except (asyncio.TimeoutError, asyncio.CancelledError):  # pragma: no cover
            task.cancel()


def run(test: Callable[[int, Record], Awaitable[None]], http: str, **config: Any) -> None:
    asyncio.run(serve(test, http, **config))


class Raw:
    """An HTTP/1.1 client on a raw socket that records everything the server sends and when it closes."""

    def __init__(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        self.reader, self.writer = reader, writer
        self.received = b""
        self.closed_at: float | None = None
        self.started = time.monotonic()
        self.task = asyncio.create_task(self.read())

    @classmethod
    async def connect(cls, port: int) -> Raw:
        reader, writer = await asyncio.open_connection("127.0.0.1", port)
        return cls(reader, writer)

    async def read(self) -> None:
        try:
            while data := await self.reader.read(65536):
                self.received += data
        except ConnectionError:
            pass
        self.closed_at = time.monotonic()

    def send(self, data: bytes) -> None:
        if not self.writer.is_closing():
            self.writer.write(data)

    async def closed_within(self, seconds: float) -> bool:
        deadline = time.monotonic() + seconds
        while self.closed_at is None and time.monotonic() < deadline:
            await asyncio.sleep(0.02)
        return self.closed_at is not None

    async def wait_for(self, data: bytes, seconds: float = 3) -> bool:
        deadline = time.monotonic() + seconds
        while data not in self.received and time.monotonic() < deadline:
            await asyncio.sleep(0.02)
        return data in self.received

    def close(self) -> None:
        self.task.cancel()
        self.writer.transport.abort()


def post(path: str, length: int, extra: bytes = b"") -> bytes:
    return f"POST {path} HTTP/1.1\r\nHost: test\r\nContent-Length: {length}\r\n".encode() + extra + b"\r\n"


async def assert_closed_in_time(client: Raw, since: float) -> None:
    assert await client.closed_within(LATEST + 1), "the server never closed the connection"
    assert client.closed_at is not None
    took = client.closed_at - since
    assert EARLIEST <= took <= LATEST, f"closed after {took:.2f} s, the limit is {TIMEOUT} s"


# Headers


@pytest.mark.parametrize("http", HTTP1)
def test_client_that_sends_nothing_is_closed(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        await assert_closed_in_time(client, client.started)
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_client_that_stops_in_the_headers_is_closed(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(b"GET / HTTP/1.1\r\nHost: te")
        await assert_closed_in_time(client, client.started)
        assert not record.events, "the app ran for a request whose headers never arrived"
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_headers_sent_a_byte_at_a_time_are_cut_off(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        start = time.monotonic()
        client.send(b"GET / HTTP/1.1\r\nHost: test\r\nX-Slow: ")
        while client.closed_at is None and time.monotonic() - start < LATEST + 1:
            client.send(b"a")
            await asyncio.sleep(0.2)
        await assert_closed_in_time(client, start)
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_second_request_with_unfinished_headers_is_closed(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(b"GET /first HTTP/1.1\r\nHost: test\r\n\r\n")
        assert await client.wait_for(b"ok")
        await asyncio.sleep(0.2)
        start = time.monotonic()
        client.send(b"GET /second HTTP/1.1\r\nHo")
        await assert_closed_in_time(client, start)
        assert "/second" not in record.events
        client.close()

    run(test, http)


# Bodies


@pytest.mark.parametrize("http", HTTP1)
def test_client_that_stops_in_the_body_is_closed_and_the_app_is_told(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/upload", 100) + b"x" * 40)
        start = time.monotonic()
        await assert_closed_in_time(client, start)
        assert await wait_until(lambda: "/upload" in record.done, 2), "the app kept waiting for the body"
        assert record.events["/upload"][-1] == "http.disconnect"
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_slow_but_steady_upload_is_not_cut_off(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/upload", 8))
        for _ in range(8):  # 4 s in total, every part within the limit
            await asyncio.sleep(0.5)
            client.send(b"x")
        assert await client.wait_for(b"ok"), "a client that kept sending was cut off"
        assert record.body["/upload"] == b"x" * 8
        assert client.closed_at is None
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_clock_stands_still_while_the_app_is_busy(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/busy", 100) + b"x" * 40)
        await asyncio.sleep(2.0)  # the app works for 2.5 s before it reads
        assert client.closed_at is None, "the client was closed while the app was busy"
        client.send(b"y" * 60)
        assert await client.wait_for(b"ok")
        assert record.body["/busy"] == b"x" * 40 + b"y" * 60

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_client_waiting_for_100_continue_is_not_closed(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/busy", 10, b"Expect: 100-continue\r\n"))
        assert await client.wait_for(b"100 Continue", 5), "the server never asked for the body"
        assert client.closed_at is None, "the client was closed while it waited for 100 Continue"
        client.send(b"z" * 10)
        assert await client.wait_for(b"ok")
        assert record.body["/busy"] == b"z" * 10

    run(test, http)


# What must not change


@pytest.mark.parametrize("http", HTTP1)
def test_app_waiting_for_the_client_to_leave_is_not_cut_off(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/listen", 4) + b"data")
        assert await wait_until(lambda: "body complete" in record.events.get("/listen", []), 2)
        await asyncio.sleep(2.5)  # the client owes nothing, so the read limit doesn't apply
        assert client.closed_at is None, "the client was closed although it owed nothing"
        assert "/listen" not in record.done
        client.close()
        assert await wait_until(lambda: "/listen" in record.done, 2)
        assert record.events["/listen"][-1] == "http.disconnect"

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_idle_keep_alive_connection_is_left_to_keep_alive(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(b"GET /first HTTP/1.1\r\nHost: test\r\n\r\n")
        assert await client.wait_for(b"ok")
        await asyncio.sleep(2.5)  # longer than the read limit, shorter than keep-alive
        assert client.closed_at is None, "an idle connection between requests was closed by the read limit"
        client.received = b""
        client.send(b"GET /second HTTP/1.1\r\nHost: test\r\n\r\n")
        assert await client.wait_for(b"ok")
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_websocket_is_not_affected(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        key = base64.b64encode(os.urandom(16))
        client.send(
            b"GET /ws HTTP/1.1\r\nHost: test\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
            b"Sec-WebSocket-Key: " + key + b"\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        assert await client.wait_for(b"101 Switching Protocols")
        await asyncio.sleep(2.5)
        assert client.closed_at is None, "an idle WebSocket was closed by the read limit"
        client.close()

    run(test, http)


@pytest.mark.parametrize("http", HTTP1)
def test_disabled_by_default(http: str) -> None:
    async def test(port: int, record: Record) -> None:
        client = await Raw.connect(port)
        client.send(post("/upload", 100) + b"x" * 40)
        await asyncio.sleep(2.5)
        assert client.closed_at is None
        client.close()

    run(test, http, timeout_read=None)


# HTTP/2


class H2:
    def __init__(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        self.reader, self.writer = reader, writer
        self.conn = h2.connection.H2Connection(h2.config.H2Configuration(client_side=True))
        self.conn.initiate_connection()
        self.flush()
        self.status: dict[int, int] = {}
        self.ended: set[int] = set()
        self.reset: dict[int, float] = {}
        self.closed_at: float | None = None
        self.task = asyncio.create_task(self.read())

    @classmethod
    async def connect(cls, port: int) -> H2:
        reader, writer = await asyncio.open_connection("127.0.0.1", port)
        return cls(reader, writer)

    def flush(self) -> None:
        if data := self.conn.data_to_send():
            self.writer.write(data)

    async def read(self) -> None:
        try:
            while data := await self.reader.read(65536):
                for event in self.conn.receive_data(data):
                    if isinstance(event, h2.events.ResponseReceived):
                        self.status[event.stream_id] = int(dict(event.headers)[b":status"])
                    elif isinstance(event, h2.events.StreamEnded):
                        self.ended.add(event.stream_id)
                    elif isinstance(event, h2.events.StreamReset):
                        self.reset[event.stream_id] = time.monotonic()
                    elif isinstance(event, h2.events.DataReceived):
                        self.conn.acknowledge_received_data(event.flow_controlled_length, event.stream_id)
                self.flush()
        except ConnectionError:
            pass
        self.closed_at = time.monotonic()

    def post(self, path: str) -> int:
        stream_id = self.conn.get_next_available_stream_id()
        headers = [(":method", "POST"), (":path", path), (":scheme", "http"), (":authority", "test")]
        self.conn.send_headers(stream_id, headers)
        self.flush()
        return stream_id

    def send(self, stream_id: int, data: bytes, end: bool = False) -> int:
        """Send as much of *data* as the window allows; return how much was sent."""
        window = min(self.conn.local_flow_control_window(stream_id), len(data))
        sent = 0
        while sent < window:
            size = min(window - sent, self.conn.max_outbound_frame_size)
            self.conn.send_data(stream_id, data[sent : sent + size])
            sent += size
        if end and sent == len(data):
            self.conn.end_stream(stream_id)
        self.flush()
        return sent

    def close(self) -> None:
        self.task.cancel()
        self.writer.transport.abort()


def test_http2_stream_that_stops_in_the_body_is_reset_and_the_connection_survives() -> None:
    async def test(port: int, record: Record) -> None:
        client = await H2.connect(port)
        stalled = client.post("/upload")
        client.send(stalled, b"x" * 40)
        start = time.monotonic()
        assert await wait_until(lambda: stalled in client.reset, LATEST + 1), "the stream was never reset"
        took = client.reset[stalled] - start
        assert EARLIEST <= took <= LATEST, f"reset after {took:.2f} s, the limit is {TIMEOUT} s"
        assert await wait_until(lambda: "/upload" in record.done, 2), "the app kept waiting for the body"
        assert record.events["/upload"][-1] == "http.disconnect"

        other = client.post("/other")
        client.send(other, b"fine", end=True)
        assert await wait_until(lambda: other in client.ended, 3), "the rest of the connection didn't carry on"
        assert client.status[other] == 200
        assert client.closed_at is None
        client.close()

    run(test, "zttp", http2=True)


def test_http2_upload_held_back_by_a_busy_app_is_not_reset() -> None:
    async def test(port: int, record: Record) -> None:
        client = await H2.connect(port)
        stream_id = client.post("/busy")
        body = b"b" * 300_000  # more than the windows allow, so the client has to wait for the app
        sent = 0
        deadline = time.monotonic() + 10
        while sent < len(body) and time.monotonic() < deadline:
            sent += client.send(stream_id, body[sent:], end=True)
            await asyncio.sleep(0.05)
        assert sent == len(body)
        assert await wait_until(lambda: stream_id in client.ended, 5)
        assert stream_id not in client.reset, "a client held back by the app's window was reset"
        assert record.body["/busy"] == body
        client.close()

    run(test, "zttp", http2=True)


def test_http2_app_waiting_for_the_client_to_leave_is_not_cut_off() -> None:
    async def test(port: int, record: Record) -> None:
        client = await H2.connect(port)
        stream_id = client.post("/listen")
        client.send(stream_id, b"data", end=True)
        assert await wait_until(lambda: "body complete" in record.events.get("/listen", []), 2)
        await asyncio.sleep(2.5)
        assert stream_id not in client.reset, "the stream was reset although the client owed nothing"
        assert "/listen" not in record.done
        client.close()

    run(test, "zttp", http2=True)


def test_http2_slow_but_steady_upload_is_not_reset() -> None:
    async def test(port: int, record: Record) -> None:
        client = await H2.connect(port)
        stream_id = client.post("/upload")
        for _ in range(6):
            await asyncio.sleep(0.5)
            client.send(stream_id, b"x")
        client.send(stream_id, b"", end=True)
        assert await wait_until(lambda: stream_id in client.ended, 3)
        assert stream_id not in client.reset
        assert record.body["/upload"] == b"x" * 6
        client.close()

    run(test, "zttp", http2=True)


async def wait_until(condition: Callable[[], bool], seconds: float) -> bool:
    deadline = time.monotonic() + seconds
    while not condition() and time.monotonic() < deadline:
        await asyncio.sleep(0.02)
    return condition()
