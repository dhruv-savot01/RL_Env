"""Hidden tests: `--dynamic` adjusts the number of worker processes to the load.

Black-box tests: uvicorn runs as a real command line process; the tests count its worker processes in /proc and load
it with concurrent requests that each take a while.
"""

from __future__ import annotations

import asyncio
import os
import signal
import socket
import subprocess
import sys
import textwrap
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="counts processes in /proc")

APP = textwrap.dedent(
    """
    import asyncio, os

    async def app(scope, receive, send):
        if scope["type"] != "http":
            return
        seconds = float(scope["query_string"].decode() or 0)
        await asyncio.sleep(seconds)
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": str(os.getpid()).encode()})
    """
)


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def workers(parent: int) -> set[int]:
    """The live worker processes of *parent*."""
    found = set()
    for entry in os.listdir("/proc"):
        if not entry.isdigit():
            continue
        try:
            stat = Path(f"/proc/{entry}/stat").read_text()
            cmdline = Path(f"/proc/{entry}/cmdline").read_bytes()
        except OSError:
            continue
        fields = stat.rsplit(")", 1)[1].split()
        state, ppid = fields[0], int(fields[1])
        if ppid == parent and state not in ("Z", "X") and b"spawn_main" in cmdline:
            found.add(int(entry))
    return found


class Uvicorn:
    def __init__(self, process: subprocess.Popen[bytes], port: int) -> None:
        self.process = process
        self.port = port

    def workers(self) -> set[int]:
        return workers(self.process.pid)

    def count(self) -> int:
        return len(self.workers())

    def wait_for_count(self, expected: int, seconds: float) -> bool:
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            if self.count() == expected:
                return True
            time.sleep(0.1)
        return self.count() == expected


@contextmanager
def uvicorn(tmp_path: Path, *args: str) -> Iterator[Uvicorn]:
    (tmp_path / "slow_app.py").write_text(APP)
    port = free_port()
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "slow_app:app", "--port", str(port), "--log-level", "warning", *args],
        cwd=tmp_path,
        env={**os.environ, "PYTHONPATH": os.pathsep.join([str(tmp_path), os.environ.get("PYTHONPATH", "")])},
    )
    server = Uvicorn(process, port)
    try:
        deadline = time.monotonic() + 20
        while True:
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=1) as sock:
                    sock.sendall(b"GET / HTTP/1.1\r\nHost: test\r\nConnection: close\r\n\r\n")
                    if sock.recv(100).startswith(b"HTTP/1.1 200"):
                        break
            except OSError:
                pass
            assert process.poll() is None, "uvicorn exited"
            assert time.monotonic() < deadline, "uvicorn didn't start"
            time.sleep(0.2)
        yield server
    finally:
        process.send_signal(signal.SIGINT)
        try:
            process.wait(15)
        except subprocess.TimeoutExpired:  # pragma: no cover
            process.kill()
            process.wait()


async def request(port: int, seconds: float) -> int:
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    writer.write(f"GET /?{seconds} HTTP/1.1\r\nHost: test\r\nConnection: close\r\n\r\n".encode())
    response = await reader.read()
    writer.close()
    return int(response.split(b" ", 2)[1])


async def load(port: int, concurrent: int, seconds: float, each: float = 0.5) -> list[int]:
    """Keep *concurrent* requests running for *seconds*; return their status codes."""
    statuses: list[int] = []
    end = time.monotonic() + seconds

    async def client() -> None:
        while time.monotonic() < end:
            statuses.append(await request(port, each))

    await asyncio.gather(*(client() for _ in range(concurrent)))
    return statuses


def test_starts_with_min_workers(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "2", "--max-workers", "4") as server:
        assert server.wait_for_count(2, 5)
        time.sleep(2)
        assert server.count() == 2, "workers were added without load"


def test_adds_workers_under_load_up_to_max(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "1", "--max-workers", "3") as server:
        assert server.wait_for_count(1, 5)
        counts: list[int] = []

        async def watch() -> list[int]:
            task = asyncio.create_task(load(server.port, concurrent=12, seconds=15))
            while not task.done():
                counts.append(server.count())
                await asyncio.sleep(0.2)
            return await task

        statuses = asyncio.run(watch())
        assert max(counts) == 3, f"the number of workers went up to {max(counts)}, the maximum is 3"
        reached = counts.index(3) * 0.2
        assert reached >= 4, f"3 workers after {reached:.1f} s: each worker needs 3 busy seconds first"
        assert set(statuses) == {200}


def test_short_burst_adds_no_worker(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "1", "--max-workers", "3") as server:
        assert server.wait_for_count(1, 5)
        asyncio.run(load(server.port, concurrent=12, seconds=1.0, each=0.2))
        time.sleep(3)
        assert server.count() == 1, "a worker was added after a burst shorter than 3 seconds"


def test_removes_workers_when_quiet(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "1", "--max-workers", "2") as server:
        assert server.wait_for_count(1, 5)

        async def until_two() -> list[int]:
            statuses: list[int] = []
            deadline = time.monotonic() + 20
            while server.count() < 2 and time.monotonic() < deadline:
                statuses += await load(server.port, concurrent=8, seconds=1)
            return statuses

        assert set(asyncio.run(until_two())) == {200}
        assert server.count() == 2, "no worker was added under load"
        quiet_since = time.monotonic()
        time.sleep(7)
        assert server.count() == 2, "a worker was stopped before 10 quiet seconds"
        assert server.wait_for_count(1, 12), "no worker was stopped after the load was gone"
        assert time.monotonic() - quiet_since <= 18
        # The server still answers.
        assert asyncio.run(request(server.port, 0)) == 200


def test_signals_stay_within_min_and_max(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "1", "--max-workers", "2") as server:
        assert server.wait_for_count(1, 5)
        for _ in range(3):
            server.process.send_signal(signal.SIGTTIN)
            time.sleep(0.5)
        time.sleep(1.5)
        assert server.count() == 2, "SIGTTIN went past --max-workers"
        for _ in range(3):
            server.process.send_signal(signal.SIGTTOU)
            time.sleep(0.5)
        assert server.wait_for_count(1, 5)
        time.sleep(1)
        assert server.count() == 1, "SIGTTOU went below --min-workers"
        assert asyncio.run(request(server.port, 0)) == 200


def test_crashed_worker_is_replaced(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--dynamic", "--min-workers", "2", "--max-workers", "3") as server:
        assert server.wait_for_count(2, 5)
        victim = min(server.workers())
        os.kill(victim, signal.SIGKILL)
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and (victim in server.workers() or server.count() != 2):
            time.sleep(0.2)
        assert victim not in server.workers()
        assert server.count() == 2, "the crashed worker wasn't replaced"


def test_without_dynamic_the_number_stays_fixed(tmp_path: Path) -> None:
    with uvicorn(tmp_path, "--workers", "2") as server:
        assert server.wait_for_count(2, 5)
        statuses = asyncio.run(load(server.port, concurrent=12, seconds=6))
        assert set(statuses) == {200}
        assert server.count() == 2


@pytest.mark.parametrize(
    "args",
    [
        ["--dynamic", "--max-workers", "2"],
        ["--dynamic", "--min-workers", "2"],
        ["--dynamic", "--min-workers", "3", "--max-workers", "2"],
    ],
)
def test_dynamic_needs_a_valid_range(tmp_path: Path, args: list[str]) -> None:
    (tmp_path / "slow_app.py").write_text(APP)
    result = subprocess.run(
        [sys.executable, "-m", "uvicorn", "slow_app:app", "--port", str(free_port()), *args],
        cwd=tmp_path,
        env={**os.environ, "PYTHONPATH": os.pathsep.join([str(tmp_path), os.environ.get("PYTHONPATH", "")])},
        capture_output=True,
        timeout=20,
    )
    assert result.returncode != 0, "uvicorn started with an invalid range"
