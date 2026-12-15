# uvicorn-dynamic-workers: run-1

I'll start by exploring the relevant code.

**Bash**

    command: git log --oneline | head -3 && ls && cat uvicorn/supervisors/multiprocess.py && cat uvicorn/supervisors/__init__.py && cat tests/supervisors/test_multiprocess.py

Result:

    7da6fc8 uvicorn at e6a0beeff64f1ebb94f68d98069b1e8d37045827
    AI_POLICY.md
    CHANGELOG.md
    CITATION.cff
    LICENSE.md
    README.md
    docs
    mkdocs.yml
    pyproject.toml
    scripts
    tests
    uv.lock
    uvicorn
    wrangler.toml
    from __future__ import annotations
    
    import logging
    import os
    import pickle
    import signal
    import threading
    import time
    from multiprocessing import Pipe
    from socket import socket
    
    from uvicorn._ansi import style
    from uvicorn._subprocess import get_subprocess
    from uvicorn.config import STARTUP_FAILURE, Config
    from uvicorn.server import Server
    
    SIGNALS = {
        getattr(signal, f"SIG{x}"): x
        for x in "INT TERM BREAK HUP QUIT TTIN TTOU USR1 USR2 WINCH".split()
        if hasattr(signal, f"SIG{x}")
    }
    
    logger = logging.getLogger("uvicorn.error")
    
    
    class Proc
    [... 18035 characters omitted ...]
    ou() -> None:
        """
        Ensure that the SIGTTOU signal is handled as expected.
        """
        config = Config(app=app, workers=2)
        supervisor = Multiprocess(config, sockets=[])
        try:
            supervisor.init_processes()
            # A worker that hasn't exec'd yet swallows SIGTERM, so wait for every worker to answer a ping.
            assert all(process.ping() for process in supervisor.processes)
            supervisor.signal_queue.append(signal.SIGTTOU)
            supervisor.handle_signals()
            assert len(supervisor.processes) == 1
    
            supervisor.signal_queue.append(signal.SIGTTOU)
            supervisor.handle_signals()
            assert len(supervisor.processes) == 1
        finally:
            supervisor.terminate_all()
            supervisor.join_all()

**Bash**

    command: cat uvicorn/config.py; cat uvicorn/main.py; grep -n "running\|tasks\|connections\|server_state\|class Server\|def \|started" uvicorn/server.py | head -80

Result:

    <persisted-output>
    Output too large (48.2KB). Full output saved to: /root/.claude/projects/-app-uvicorn/24087ff4-78e1-4214-b634-03be25e4d07c/tool-results/btp1oni0b.txt
    
    Preview (first 2KB):
    from __future__ import annotations
    
    import asyncio
    import inspect
    import json
    import logging
    import logging.config
    import os
    import socket
    import ssl
    import sys
    from collections.abc import Awaitable, Callable
    from configparser import RawConfigParser
    from pathlib import Path
    from typing import IO, Any, Literal
    
    from uvicorn._ansi import style
    from uvicorn._compat import iscoroutinefunction
    from uvicorn._types import ASGIApplication
    from uvicorn.importer import ImportFromStringError, import_from_string
    from uvicorn.logging import TRACE_LOG_LEVEL
    from uvico
    [... 682 characters omitted ...]
    , "httptools", "zttp"]
    WSProtocolType = Literal["auto", "none", "websockets", "websockets-sansio", "wsproto"]
    LifespanType = Literal["auto", "on", "off"]
    LoopFactoryType = Literal["none", "auto", "asyncio", "uvloop", "zuvloop"]
    InterfaceType = Literal["auto", "asgi3", "asgi2", "wsgi"]
    
    LOG_LEVELS: dict[str, int] = {
        "critical": logging.CRITICAL,
        "error": logging.ERROR,
        "warning": logging.WARNING,
        "info": logging.INFO,
        "debug": logging.DEBUG,
        "trace": TRACE_LOG_LEVEL,
    }
    HTTP_PROTOCOLS: dict[str, str] = {
        "auto": "uvicorn.protocols.http.auto:AutoHTTPProtocol",
        "h11": "uvicorn.protocols.http.h11_impl:H11Protocol",
        "httptools": "uvicorn.protocols.http.httptools_impl:HttpToolsProtocol",
    ...
    </persisted-output>

**Read**

    file_path: /app/uvicorn/uvicorn/config.py
    offset: 180
    limit: 400

Result:

    180	
    181	    directories = list(kept)
    182	
    183	    return list(set(patterns)), directories
    184	
    185	
    186	def _normalize_dirs(dirs: list[str] | str | None) -> list[str]:
    187	    if dirs is None:
    188	        return []
    189	    if isinstance(dirs, str):
    190	        return [dirs]
    191	    return list(set(dirs))
    192	
    193	
    194	class Config:
    195	    def __init__(
    196	        self,
    197	        app: ASGIApplication | Callable[..., Any] | str,
    198	        host: str = "127.0.0.1",
    199	        port: int = 8000,
    200	        uds: str | None = None,
    201	        fd: int | None = None,
    202	        loop: LoopFactoryType | str = "auto",
    203	        http: type[asyncio.Protocol] | HTTPProtocolType | str = "auto",
    204	        http2: bool = False,
    205	        ws: t
    [... 17299 characters omitted ...]
     import_from_string(self.loop)
    564	            except ImportFromStringError as exc:
    565	                logger.error("Error loading custom loop setup function. %s" % exc)
    566	                sys.exit(STARTUP_FAILURE)
    567	        if loop_factory is None:
    568	            return None
    569	        return loop_factory(use_subprocess=self.use_subprocess)
    570	
    571	    def bind_socket(self) -> socket.socket:
    572	        logger_args: list[str | int]
    573	        if self.uds is not None:  # pragma: py-win32
    574	            path = self.uds
    575	            sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    576	            try:
    577	                sock.bind(path)
    578	                uds_perms = 0o666
    579	                os.chmod(self.uds, uds_perms)

**Bash**

    command: cd /app/uvicorn; cat uvicorn/main.py

Result:

    from __future__ import annotations
    
    import asyncio
    import logging
    import os
    import platform
    import ssl
    import sys
    import warnings
    from collections.abc import Callable
    from configparser import RawConfigParser
    from pathlib import Path
    from typing import IO, Any, get_args
    
    import click
    
    import uvicorn
    from uvicorn._types import ASGIApplication
    from uvicorn.config import (
        INTERFACES,
        LIFESPAN,
        LOG_LEVELS,
        LOGGING_CONFIG,
        SSL_PROTOCOL_VERSION,
        STARTUP_FAILURE,
        Config,
        HTTPProtocolType,
        InterfaceType,
        LifespanType,
        LoopFactoryType,
        WSProtocolType,
    )
    from uvicorn.server import Server
    from uvicorn.supervisors import ChangeReload, Multiprocess
    
    LEVEL_CHOICES = click.Choice(list(LOG_LEVELS.keys()))
    LIF
    [... 18834 characters omitted ...]
    Interrupt:  # pragma: full coverage
            pass
        finally:
            if config.uds and os.path.exists(config.uds) and Path(config.uds).is_socket():
                os.remove(config.uds)  # pragma: py-win32
    
        if not server.started and not config.should_reload and config.workers == 1:
            sys.exit(STARTUP_FAILURE)
    
    
    def __getattr__(name: str) -> Any:
        if name == "ServerState":
            warnings.warn(
                "uvicorn.main.ServerState is deprecated, use uvicorn.server.ServerState instead.",
                DeprecationWarning,
            )
            from uvicorn.server import ServerState
    
            return ServerState
        raise AttributeError(f"module {__name__} has no attribute {name}")
    
    
    if __name__ == "__main__":
        main()  # pragma: no cover

**Bash**

    command: cd /app/uvicorn; grep -n "should_reload" -A5 uvicorn/config.py | head; cat uvicorn/server.py | head -120; grep -n "tasks\|ServerState" -r uvicorn/server.py uvicorn/protocols/http/h11_impl.py | head -30; grep -n "workers" -B3 -A12 docs/settings.md

Result:

    313:        if (reload_dirs or reload_includes or reload_excludes) and not self.should_reload:
    314-            logger.warning(
    315-                "Current configuration will not reload as not all conditions are met, please refer to documentation."
    316-            )
    317-
    318:        if self.should_reload:
    319-            reload_dirs = _normalize_dirs(reload_dirs)
    320-            reload_includes = _normalize_dirs(reload_includes)
    321-            reload_excludes = _normalize_dirs(reload_excludes)
    322-
    from __future__ import annotations
    
    import asyncio
    import contextlib
    import functools
    import logging
    import os
    import platform
    import random
    import signal
    import socket
    import sys
    import threading
    import time
    from collections.abc import Generato
    [... 9141 characters omitted ...]
    d backlog](server-behavior.md#concurrency-and-backlog). Relevant for heavy incoming traffic. **Default:** *2048*.
    151-
    152-## Timeouts
    153-
    154-* `--timeout-keep-alive <int>` - Close Keep-Alive connections if no new data is received within this timeout (in seconds). **Default:** *5*.
    155-* `--timeout-graceful-shutdown <int>` - Maximum number of seconds to wait for graceful shutdown. After this timeout, the server will start terminating requests.
    156-* `--timeout-lame-duck <int>` - Number of seconds to keep accepting connections at shutdown, before the graceful shutdown starts. Meanwhile, HTTP/1.1 connections close after their next response, and HTTP/2 connections get `GOAWAY`. See [Lame duck](server-behavior.md#lame-duck). **Default:** *0*.

**Bash**

    command: cd /app/uvicorn; grep -rn "tasks.add\|tasks.discard" uvicorn/; grep -n "use_subprocess\|def should_reload" -A3 uvicorn/config.py uvicorn/loops/*.py | head -30; sed -n '/\[tool.coverage/,/^\[tool.[a-z]*\]$/p' pyproject.toml | head -50; grep -rn "workers" docs/ --include=*.md -l; grep -n "workers\|import string" tests/test_main.py tests/test_config.py | head -40

Result:

    uvicorn/protocols/http/zttp_impl.py:219:                task.add_done_callback(self.tasks.discard)
    uvicorn/protocols/http/zttp_impl.py:220:                self.tasks.add(task)
    uvicorn/protocols/http/zttp_h2_impl.py:269:        task.add_done_callback(self.tasks.discard)
    uvicorn/protocols/http/zttp_h2_impl.py:271:        self.tasks.add(task)
    uvicorn/protocols/http/httptools_impl.py:317:        task.add_done_callback(self.tasks.discard)
    uvicorn/protocols/http/httptools_impl.py:318:        self.tasks.add(task)
    uvicorn/protocols/http/h11_impl.py:265:                task.add_done_callback(self.tasks.discard)
    uvicorn/protocols/http/h11_impl.py:266:                self.tasks.add(task)
    uvicorn/protocols/websockets/wsproto_impl.py:228:        self.ta
    [... 5893 characters omitted ...]
    rkers)
    tests/test_config.py:622:    "reload, workers, expected",
    tests/test_config.py:629:        "--reload=True --workers=1",
    tests/test_config.py:630:        "--reload=False --workers=2",
    tests/test_config.py:631:        "--reload=False --workers=1",
    tests/test_config.py:634:def test_config_use_subprocess(reload: bool, workers: int, expected: bool):
    tests/test_config.py:635:    config = Config(app=asgi_app, reload=reload, workers=workers)
    tests/test_config.py:640:def test_warn_when_using_reload_and_workers(caplog: pytest.LogCaptureFixture) -> None:
    tests/test_config.py:641:    Config(app=asgi_app, reload=True, workers=2)
    tests/test_config.py:643:    assert '"workers" flag is ignored when reloading is enabled.' in caplog.records[0].message

**Bash**

    command: cd /app/uvicorn; sed -n 1,140p tests/test_main.py; grep -n "def test\|workers" tests/test_cli.py | head -40; sed -n 615,650p tests/test_config.py

Result:

    import importlib
    import inspect
    import socket
    import sys
    from logging import WARNING
    from pathlib import Path
    
    import httpx2
    import pytest
    
    import uvicorn.server
    from tests.utils import run_server
    from uvicorn import Server
    from uvicorn._types import ASGIReceiveCallable, ASGISendCallable, Scope
    from uvicorn.config import STARTUP_FAILURE, Config
    from uvicorn.main import run
    from uvicorn.supervisors import Multiprocess
    
    pytestmark = pytest.mark.anyio
    
    
    async def app(scope: Scope, receive: ASGIReceiveCallable, send: ASGISendCallable) -> None:
        assert scope["type"] == "http"
        await send({"type": "http.response.start", "status": 204, "headers": []})
        await send({"type": "http.response.body", "body": b"", "more_body": False})
    
    
    def _has_
    [... 6126 characters omitted ...]
         "--reload=True --workers=1",
            "--reload=False --workers=2",
            "--reload=False --workers=1",
        ],
    )
    def test_config_use_subprocess(reload: bool, workers: int, expected: bool):
        config = Config(app=asgi_app, reload=reload, workers=workers)
        config.load()
        assert config.use_subprocess == expected
    
    
    def test_warn_when_using_reload_and_workers(caplog: pytest.LogCaptureFixture) -> None:
        Config(app=asgi_app, reload=True, workers=2)
        assert len(caplog.records) == 1
        assert '"workers" flag is ignored when reloading is enabled.' in caplog.records[0].message
    
    
    @pytest.mark.parametrize(
        ("loop_type", "expected_loop_factory"),
        [
            ("none", None),
            ("asyncio", get_asyncio_default_loop_per_os()),

**Bash**

    command: cd /app/uvicorn; sed -n 1,125p tests/test_cli.py

Result:

    import contextlib
    import importlib
    import os
    import platform
    import sys
    from collections.abc import Iterator
    from pathlib import Path
    from textwrap import dedent
    from unittest import mock
    
    import pytest
    from click.testing import CliRunner
    
    import uvicorn
    from uvicorn.config import STARTUP_FAILURE, Config
    from uvicorn.main import main as cli
    from uvicorn.server import Server
    from uvicorn.supervisors import ChangeReload, Multiprocess
    from uvicorn.supervisors.basereload import BaseReload
    
    UDS_REQUIRED = pytest.mark.skipif(sys.platform == "win32", reason="require unix-like system")
    HEADERS = "Content-Security-Policy:default-src 'self'; script-src https://example.com"
    main = importlib.import_module("uvicorn.main")
    
    
    @contextlib.contextmanager
    de
    [... 2266 characters omitted ...]
    ind_socket:
            with mock.patch.object(ChangeReload, "run") as mock_run:
                result = runner.invoke(cli, ["tests.test_cli:App", "--reload"])
    
        assert result.exit_code == 0
        mock_bind_socket.assert_called_once()
        mock_run.assert_called_once()
    
    
    def test_cli_call_multiprocess_run() -> None:
        runner = CliRunner()
    
        with mock.patch.object(Config, "bind_socket") as mock_bind_socket:
            with mock.patch.object(Multiprocess, "run") as mock_run:
                result = runner.invoke(cli, ["tests.test_cli:App", "--workers=2"])
    
        assert result.exit_code == 0
        mock_bind_socket.assert_called_once()
        mock_run.assert_called_once()
    
    
    @UDS_REQUIRED
    @pytest.mark.parametrize("options", [[], ["--workers=2"], ["--reload"]])

Now the config changes.

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    import re
    p='uvicorn/config.py'; s=open(p).read()
    s=s.replace("""        workers: int | None = None,
            proxy_headers""","""        workers: int | None = None,
            dynamic: bool = False,
            min_workers: int | None = None,
            max_workers: int | None = None,
            proxy_headers""",1)
    s=s.replace("""        self.workers = workers or 1
    ""","""        self.workers = workers or 1
            self.dynamic = dynamic
            self.min_workers = min_workers
            self.max_workers = max_workers
    """,1)
    s=s.replace("""            logger.warning('"workers" flag is ignored when reloading is enabled.')
    ""","""            logger.warning('"workers" flag is ignored when reloading is enabled.')
            if self.reload and self.dynamic:
                logger.warning('"dynamic" flag is ignored when reloading is enabled.')
    """,1)
    s=s.replace("""        return bool(self.reload or self.workers > 1)""","""        return bool(self.reload or self.workers > 1 or self.dynamic)""",1)
    open(p,'w').write(s)
    EOF
    git diff --stat

Result:

     uvicorn/config.py | 10 +++++++++-
     1 file changed, 9 insertions(+), 1 deletion(-)

Now `uvicorn/main.py`: CLI options, `run()` parameters, validation, and dispatch to `Multiprocess`.

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='uvicorn/main.py'; s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    rep('''    " variable if available, or 1. Not valid with --reload.",
    )
    ''','''    " variable if available, or 1. Not valid with --reload.",
    )
    @click.option(
        "--dynamic",
        is_flag=True,
        default=False,
        help="Adjust the number of worker processes to the load, between --min-workers and --max-workers."
        " Replaces --workers. Not valid with --reload.",
        show_default=True,
    )
    @click.option(
        "--min-workers",
        type=int,
        default=None,
        help="Lowest number of worker processes. Required with --dynamic.",
    )
    @click.option(
        "--max-workers",
        type=int,
        default=None,
        help="Highest number of worker processes. Required with --dynamic.",
    )
    ''')
    rep('''    workers: int,
        env_file: str,''','''    workers: int,
        dynamic: bool,
        min_workers: int | None,
        max_workers: int | None,
        env_file: str,''')
    rep('''        workers=workers,
            proxy_headers=proxy_headers,''','''        workers=workers,
            dynamic=dynamic,
            min_workers=min_workers,
            max_workers=max_workers,
            proxy_headers=proxy_headers,''')
    rep('''    workers: int | None = None,
        env_file''','''    workers: int | None = None,
        dynamic: bool = False,
        min_workers: int | None = None,
        max_workers: int | None = None,
        env_file''')
    rep('''        workers=workers,
            env_file=env_file,''','''        workers=workers,
            dynamic=dynamic,
            min_workers=min_workers,
            max_workers=max_workers,
            env_file=env_file,''')
    rep('''    if config.reload or config.workers > 1:
            if''','''    if config.dynamic and not (
            config.min_workers is not None
            and config.max_workers is not None
            and 1 <= config.min_workers <= config.max_workers
        ):
            logger.error("'dynamic' requires 'min_workers' and 'max_workers', with 1 <= min_workers <= max_workers.")
            sys.exit(STARTUP_FAILURE)
        if config.reload or config.workers > 1 or config.dynamic:
            if''')
    rep('''        elif config.workers > 1:
                sock''','''        elif config.workers > 1 or config.dynamic:
                sock''')
    rep('''not config.should_reload and config.workers == 1:''','''not config.should_reload and config.workers == 1 and not config.dynamic:''')
    open(p,'w').write(s)
    EOF

Result:

    (Bash completed with no output)

Now the supervisor and the worker-side load reply.

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='uvicorn/supervisors/multiprocess.py'; s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    rep('''logger = logging.getLogger("uvicorn.error")
    ''','''logger = logging.getLogger("uvicorn.error")
    
    # With `--dynamic`, the load is checked once per `LOAD_CHECK_INTERVAL` seconds. A worker is started after
    # `SCALE_UP_CHECKS` checks in a row with more running requests than workers, and one is stopped after
    # `SCALE_DOWN_CHECKS` checks in a row with fewer running requests than half the number of workers.
    LOAD_CHECK_INTERVAL = 1.0
    SCALE_UP_CHECKS = 3
    SCALE_DOWN_CHECKS = 10
    ''')
    rep('''    def pong(self) -> None:
            """Receives one healthcheck ping and replies with whether the server has finished startup."""
            self.child_conn.recv()
            self.child_conn.send(self.server.started)
    ''','''    def running_requests(self, timeout: float = 5) -> int:
            """Receives a timeout and returns the number of requests the worker is running, or 0 if it does not answer."""
            try:
                self.parent_conn.send(b"load")
                if self.parent_conn.poll(timeout):
                    return int(self.parent_conn.recv())
            except (OSError, EOFError, pickle.UnpicklingError):
                pass
            return 0
    
        def pong(self) -> None:
            """Receives one ping and replies with the number of running requests to a load request,
            or with whether the server has finished startup to a healthcheck."""
            if self.child_conn.recv() == b"load":
                self.child_conn.send(len(self.server.server_state.tasks))
            else:
                self.child_conn.send(self.server.started)
    ''')
    rep('''        self.processes_num = config.workers
            self.processes: list[Process] = []
    ''','''        self.min_workers = config.min_workers or 1
            self.max_workers = config.max_workers or self.min_workers
            self.processes_num = self.min_workers if config.dynamic else config.workers
            self.processes: list[Process] = []
            # Workers stopped by `--dynamic` that are still finishing their requests.
            self.stopping: list[Process] = []
    
            self.busy_checks = 0
            self.idle_checks = 0
            self.next_load_check = 0.0
    ''')
    rep('''    def join_all(self) -> None:
            for process in self.processes:
                process.join()
    ''','''    def join_all(self) -> None:
            for process in self.processes + self.stopping:
                process.join()
    ''')
    rep('''        while not self.should_exit.wait(0.5):
                self.handle_signals()
                self.keep_subprocess_alive()
    ''','''        while not self.should_exit.wait(0.5):
                self.handle_signals()
                self.keep_subprocess_alive()
                if self.config.dynamic:
                    self.reap_stopped()
                    self.check_load()
    ''')
    rep('''    def handle_signals(self) -> None:''','''    def start_process(self) -> None:
            """Starts one more worker and begins counting the load checks again."""
            self.processes_num += 1
            process = Process(self.config, self.sockets)
            process.start()
            self.processes.append(process)
            self.busy_checks = self.idle_checks = 0
    
        def stop_process(self) -> None:
            """Stops one worker without waiting for it to finish its requests, and begins counting the load checks again."""
            self.processes_num -= 1
            process = self.processes.pop()
            process.terminate()
            self.stopping.append(process)
            self.busy_checks = self.idle_checks = 0
    
        def reap_stopped(self) -> None:
            """Forgets the stopped workers that have exited."""
            self.stopping = [process for process in self.stopping if process.exitcode is None]
    
        def check_load(self) -> None:
            """Once per `LOAD_CHECK_INTERVAL`, compares the running requests to the number of workers, and starts or
            stops one worker if the load stayed too high or too low for long enough."""
            now = time.monotonic()
            if now < self.next_load_check:
                return
            self.next_load_check = now + LOAD_CHECK_INTERVAL
    
            workers = len(self.processes)
            running = sum(process.running_requests(self.config.timeout_worker_healthcheck) for process in self.processes)
            self.busy_checks = self.busy_checks + 1 if running > workers else 0
            self.idle_checks = self.idle_checks + 1 if running < workers / 2 else 0
    
            if self.busy_checks >= SCALE_UP_CHECKS and workers < self.max_workers:
                logger.info(f"{running} running requests in {workers} processes, increasing the number of processes.")
                self.start_process()
            elif self.idle_checks >= SCALE_DOWN_CHECKS and workers > self.min_workers:
                logger.info(f"{running} running requests in {workers} processes, decreasing the number of processes.")
                self.stop_process()
    
        def handle_signals(self) -> None:''')
    rep('''        logger.info("Received SIGTTIN, increasing the number of processes.")
            self.processes_num += 1
            process = Process(self.config, self.sockets)
            process.start()
            self.processes.append(process)
    ''','''        logger.info("Received SIGTTIN, increasing the number of processes.")
            if self.config.dynamic and self.processes_num >= self.max_workers:
                logger.info("Already reached --max-workers, cannot increase the number of processes anymore.")
                return
            self.start_process()
    ''')
    rep('''        logger.info("Received SIGTTOU, decreasing number of processes.")
            if self.processes_num <= 1:''','''        logger.info("Received SIGTTOU, decreasing number of processes.")
            if self.config.dynamic:
                if self.processes_num <= self.min_workers:
                    logger.info("Already reached --min-workers, cannot decrease the number of processes anymore.")
                else:
                    self.stop_process()
                return
            if self.processes_num <= 1:''')
    open(p,'w').write(s)
    EOF

Result:

    (Bash completed with no output)

Code is in place. Checking the test helper before writing tests:

**Bash**

    command: cd /app/uvicorn; cat tests/utils.py | head -60

Result:

    from __future__ import annotations
    
    import asyncio
    import os
    import signal
    import sys
    from collections.abc import AsyncIterator
    from contextlib import asynccontextmanager, contextmanager
    from pathlib import Path
    from socket import socket
    
    from uvicorn import Config, Server
    
    
    @asynccontextmanager
    async def run_server(config: Config, sockets: list[socket] | None = None) -> AsyncIterator[Server]:
        server = Server(config=config)
        task = asyncio.create_task(server.serve(sockets=sockets))
        while not server.started:
            await asyncio.sleep(0.05)
        try:
            yield server
        finally:
            await server.shutdown()
            task.cancel()
    
    
    @asynccontextmanager
    async def run_lame_duck_server(config: Config) -> AsyncIterator[Server]:
    [... 114 characters omitted ...]
           await asyncio.sleep(0.05)
        try:
            yield server
        finally:
            server.should_exit = server.force_exit = True
            await task
    
    
    async def start_lame_duck(server: Server) -> None:
        server.should_exit = True
        while not server.server_state.lame_duck:
            await asyncio.sleep(0.01)
    
    
    @contextmanager
    def assert_signal(sig: signal.Signals):
        """Check that a signal was received and handled in a block"""
        seen: set[int] = set()
        prev_handler = signal.signal(sig, lambda num, frame: seen.add(num))
        try:
            yield
            assert sig in seen, f"process signal {signal.Signals(sig)!r} was not received or handled"
        finally:
            signal.signal(sig, prev_handler)
    
    
    @contextmanager
    def as_cwd(path: Path):

Adding a shutdown guard in the loop so the parent doesn't poll workers while exiting:

**Edit**

    replace_all: False
    file_path: /app/uvicorn/uvicorn/supervisors/multiprocess.py
    old_string:             if self.config.dynamic:
                    self.reap_stopped()
    new_string:             if self.config.dynamic and not self.should_exit.is_set():
                    self.reap_stopped()

Result:

    The file /app/uvicorn/uvicorn/supervisors/multiprocess.py has been updated successfully.

**Bash**

    command: cd /app/uvicorn; cat >> tests/supervisors/test_multiprocess.py <<'EOF'
    
    
    def test_process_running_requests() -> None:
        """A worker answers a load request with the number of requests it is running."""
        process = Process(Config(app=app), sockets=[])
        threading.Thread(target=process.always_pong, daemon=True).start()
    
        assert process.running_requests() == 0
        process.server.server_state.tasks.update({object(), object()})  # type: ignore[arg-type]
        assert process.running_requests() == 2
        assert process.ping()
    
    
    def test_process_running_requests_no_answer() -> None:
        process = Process(Config(app=app), sockets=[])
        assert process.running_requests(0.1) == 0
    
        process.parent_conn.close()
        process.child_conn.close()
        assert process.running_requests(0.1) == 0
    
    
    def dynamic_supervisor(monkeypatch: pytest.MonkeyPatch, load: list[int]) -> Multiprocess:
        """Returns a `--dynamic` supervisor whose workers don't start and report `load[0]` running requests in total."""
        monkeypatch.setattr(multiprocess, "LOAD_CHECK_INTERVAL", 0)
        monkeypatch.setattr(Process, "start", lambda self: None)
        monkeypatch.setattr(Process, "terminate", lambda self: None)
        monkeypatch.setattr(Process, "running_requests", lambda self, timeout=5: load[0] if self is supervisor.processes[0] else 0)
        supervisor = Multiprocess(Config(app=app, dynamic=True, min_workers=1, max_workers=3), sockets=[])
        supervisor.init_processes()
        return supervisor
    
    
    def test_multiprocess_dynamic_scales_up(monkeypatch: pytest.MonkeyPatch) -> None:
        """A worker is started after 3 checks in a row with more running requests than workers, up to `max_workers`."""
        load = [2]
        supervisor = dynamic_supervisor(monkeypatch, load)
        assert len(supervisor.processes) == 1
    
        supervisor.check_load()
        supervisor.check_load()
        load[0] = 1  # Not more running requests than workers: the counting begins again.
        supervisor.check_load()
        load[0] = 2
        supervisor.check_load()
        supervisor.check_load()
        assert len(supervisor.processes) == 1
        supervisor.check_load()
        assert len(supervisor.processes) == 2
    
        # The counting begins again after a worker is started.
        load[0] = 3
        supervisor.check_load()
        supervisor.check_load()
        assert len(supervisor.processes) == 2
        supervisor.check_load()
        assert len(supervisor.processes) == 3
    
        load[0] = 100
        for _ in range(10):
            supervisor.check_load()
        assert len(supervisor.processes) == 3
    
    
    def test_multiprocess_dynamic_scales_down(monkeypatch: pytest.MonkeyPatch) -> None:
        """A worker is stopped after 10 checks in a row with fewer running requests than half the workers,
        down to `min_workers`."""
        load = [0]
        supervisor = dynamic_supervisor(monkeypatch, load)
        supervisor.start_process()
        supervisor.start_process()
        assert len(supervisor.processes) == 3
    
        for _ in range(9):
            supervisor.check_load()
        load[0] = 2  # Not fewer running requests than half the workers: the counting begins again.
        supervisor.check_load()
        load[0] = 1
        for _ in range(9):
            supervisor.check_load()
        assert len(supervisor.processes) == 3
        supervisor.check_load()
        assert len(supervisor.processes) == 2
        assert len(supervisor.stopping) == 1
    
        # The counting begins again after a worker is stopped. 1 running request isn't fewer than half of 2 workers.
        for _ in range(20):
            supervisor.check_load()
        assert len(supervisor.processes) == 2
    
        load[0] = 0
        for _ in range(9):
            supervisor.check_load()
        assert len(supervisor.processes) == 2
        supervisor.check_load()
        assert len(supervisor.processes) == 1
    
        for _ in range(20):
            supervisor.check_load()
        assert len(supervisor.processes) == 1
        assert len(supervisor.stopping) == 2
    
    
    def test_multiprocess_dynamic_checks_load_once_a_second(monkeypatch: pytest.MonkeyPatch) -> None:
        calls: list[Process] = []
        monkeypatch.setattr(Process, "running_requests", lambda self, timeout=5: calls.append(self) or 0)
        supervisor = Multiprocess(Config(app=app, dynamic=True, min_workers=1, max_workers=2), sockets=[])
        supervisor.processes = [Process(supervisor.config, [])]
    
        supervisor.check_load()
        supervisor.check_load()
        assert len(calls) == 1
    
        supervisor.next_load_check = time.monotonic()
        supervisor.check_load()
        assert len(calls) == 2
    
    
    @pytest.mark.skipif(os.name == "nt", reason="test spawns real worker processes")
    def test_multiprocess_dynamic_run() -> None:
        """With `--dynamic`, the supervisor starts `min_workers` workers and checks their load."""
        config = Config(app=app, dynamic=True, min_workers=2, max_workers=4)
        supervisor = Multiprocess(config, sockets=[])
        thread = threading.Thread(target=supervisor.run, daemon=True)
        thread.start()
        deadline = time.monotonic() + 10
        while supervisor.next_load_check == 0:  # pragma: no cover
            assert time.monotonic() < deadline, "Timed out waiting for the supervisor to check the load"
            time.sleep(0.1)
        assert len(supervisor.processes) == 2
        supervisor.signal_queue.append(signal.SIGINT)
        thread.join()
    
    
    @pytest.mark.skipif(not hasattr(signal, "SIGTTIN"), reason="platform unsupports SIGTTIN")
    def test_multiprocess_dynamic_sigttin_sigttou() -> None:
        """With `--dynamic`, `SIGTTIN` and `SIGTTOU` keep the number of workers between `min_workers` and `max_workers`,
        and a stopped worker isn't waited for."""
        config = Config(app=app, dynamic=True, min_workers=1, max_workers=2)
        supervisor = Multiprocess(config, sockets=[])
        try:
            supervisor.init_processes()
            assert len(supervisor.processes) == 1
    
            supervisor.signal_queue.append(signal.SIGTTIN)
            supervisor.handle_signals()
            supervisor.signal_queue.append(signal.SIGTTIN)
            supervisor.handle_signals()
            assert len(supervisor.processes) == 2
            # A worker that hasn't exec'd yet swallows SIGTERM, so wait for every worker to answer a ping.
            assert all(process.ping() for process in supervisor.processes)
    
            supervisor.signal_queue.append(signal.SIGTTOU)
            supervisor.handle_signals()
            supervisor.signal_queue.append(signal.SIGTTOU)
            supervisor.handle_signals()
            assert len(supervisor.processes) == 1
            assert len(supervisor.stopping) == 1
    
            stopped = supervisor.stopping[0]
            stopped.process.join(10)
            supervisor.reap_stopped()
            assert supervisor.stopping == []
        finally:
            supervisor.terminate_all()
            supervisor.join_all()
    EOF
    sed -i 's/^from uvicorn.supervisors.multiprocess import Process$/from uvicorn.supervisors import multiprocess\nfrom uvicorn.supervisors.multiprocess import Process/' tests/supervisors/test_multiprocess.py
    timeout 300 python -m pytest tests/supervisors/test_multiprocess.py -q -x 2>&1 | tail -15

Result:

    bringing up nodes...
    bringing up nodes...
    
    s.....................                                                   [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/supervisors/test_multiprocess.py:141: platform unsupports SIGBREAK
    21 passed, 1 skipped in 3.78s

Supervisor tests pass. Now tests for config, `run()` validation and the CLI.

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='tests/test_config.py'; s=open(p).read()
    a='''def test_warn_when_using_reload_and_workers(caplog: pytest.LogCaptureFixture) -> None:
        Config(app=asgi_app, reload=True, workers=2)
        assert len(caplog.records) == 1
        assert '"workers" flag is ignored when reloading is enabled.' in caplog.records[0].message
    '''
    assert a in s
    s=s.replace(a,a+'''
    
    def test_config_use_subprocess_with_dynamic() -> None:
        config = Config(app=asgi_app, dynamic=True, min_workers=1, max_workers=2)
        config.load()
        assert config.use_subprocess
    
    
    def test_warn_when_using_reload_and_dynamic(caplog: pytest.LogCaptureFixture) -> None:
        Config(app=asgi_app, reload=True, dynamic=True, min_workers=1, max_workers=2)
        assert len(caplog.records) == 1
        assert '"dynamic" flag is ignored when reloading is enabled.' in caplog.records[0].message
    ''')
    open(p,'w').write(s)
    
    p='tests/test_main.py'; s=open(p).read()
    a='''def test_run_fails_fast_in_parent_on_bad_app_path('''
    s=s.replace(a,'''@pytest.mark.parametrize(
        "min_workers, max_workers",
        [(None, None), (None, 2), (2, None), (0, 2), (3, 2)],
    )
    def test_run_dynamic_invalid_workers(
        caplog: pytest.LogCaptureFixture, min_workers: int | None, max_workers: int | None
    ) -> None:
        with pytest.raises(SystemExit) as exit_exception:
            run("tests.test_main:app", dynamic=True, min_workers=min_workers, max_workers=max_workers)
        assert exit_exception.value.code == STARTUP_FAILURE
        assert caplog.records[-1].name == "uvicorn.error"
        assert caplog.records[-1].levelno == ERROR
        assert caplog.records[-1].message == (
            "'dynamic' requires 'min_workers' and 'max_workers', with 1 <= min_workers <= max_workers."
        )
    
    
    def test_run_dynamic_requires_import_string() -> None:
        with pytest.raises(SystemExit) as exit_exception:
            run(app, dynamic=True, min_workers=1, max_workers=2)
        assert exit_exception.value.code == STARTUP_FAILURE
    
    
    def test_run_dynamic_uses_multiprocess(monkeypatch: pytest.MonkeyPatch) -> None:
        supervisors: list[Multiprocess] = []
        with socket.socket() as sock:
            monkeypatch.setattr(Multiprocess, "run", lambda self: supervisors.append(self))
            monkeypatch.setattr(Config, "bind_socket", lambda self: sock)
    
            run("tests.test_main:app", dynamic=True, min_workers=2, max_workers=2)
    
        assert len(supervisors) == 1
        assert supervisors[0].processes_num == 2
    
    
    '''+a,1)
    s=s.replace("from logging import WARNING","from logging import ERROR, WARNING",1)
    open(p,'w').write(s)
    
    p='tests/test_cli.py'; s=open(p).read()
    a='''@UDS_REQUIRED
    @pytest.mark.parametrize("options", [[], ["--workers=2"], ["--reload"]])'''
    assert a in s
    s=s.replace(a,'''def test_cli_call_multiprocess_run_dynamic() -> None:
        runner = CliRunner()
    
        with mock.patch.object(Config, "bind_socket") as mock_bind_socket:
            with mock.patch.object(Multiprocess, "run") as mock_run:
                result = runner.invoke(cli, ["tests.test_cli:App", "--dynamic", "--min-workers=1", "--max-workers=4"])
    
        assert result.exit_code == 0
        mock_bind_socket.assert_called_once()
        mock_run.assert_called_once()
    
    
    def test_cli_dynamic_without_min_and_max_workers() -> None:
        runner = CliRunner()
    
        with mock.patch.object(Multiprocess, "run") as mock_run:
            result = runner.invoke(cli, ["tests.test_cli:App", "--dynamic"])
    
        assert result.exit_code == STARTUP_FAILURE
        mock_run.assert_not_called()
    
    
    '''+a,1)
    open(p,'w').write(s)
    EOF
    head -5 tests/test_main.py; timeout 300 python -m pytest tests/test_main.py tests/test_cli.py tests/test_config.py -q 2>&1 | tail -5

Result:

    import importlib
    import inspect
    import socket
    import sys
    from logging import ERROR, WARNING
                ^^^^^^
    E           UnboundLocalError: cannot access local variable 'logger' where it is not associated with a value
    
    uvicorn/main.py:685: UnboundLocalError
    6 failed, 168 passed in 3.00s

`run()` assigns a local `logger` further down, so the module-level name is shadowed. I'll follow the existing pattern there:

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='uvicorn/main.py'; s=open(p).read()
    a='''        logger.error("'dynamic' requires'''
    assert s.count(a)==1
    s=s.replace(a,'''        logging.getLogger("uvicorn.error").error("'dynamic' requires''')
    open(p,'w').write(s)
    EOF
    ruff format uvicorn tests; ruff check uvicorn tests; ruff format --check uvicorn tests; mypy uvicorn tests 2>&1 | tail -5; timeout 300 python -m pytest tests/test_main.py tests/test_cli.py tests/test_config.py -q 2>&1 | tail -3

Result:

    2 files reformatted, 82 files left unchanged
    I001 [*] Import block is un-sorted or un-formatted
      --> tests/supervisors/test_multiprocess.py:1:1
       |
     1 | / from __future__ import annotations
     2 | |
     3 | | import functools
     4 | | import os
     5 | | import signal
     6 | | import threading
     7 | | import time
     8 | | from collections.abc import Callable
     9 | | from typing import Any
    10 | |
    11 | | import pytest
    12 | |
    13 | | from uvicorn import Config
    14 | | from uvicorn._types import ASGIReceiveCallable, ASGISendCallable, Scope
    15 | | from uvicorn.supervisors import Multiprocess
    16 | | from uvicorn.supervisors import multiprocess
    17 | | from uvicorn.supervisors.multiprocess import Process
       | |____________________________________________________^
    
    [... 527 characters omitted ...]
    untyped-defs  [annotation-unchecked]
    tests/protocols/test_http2.py:127: note: By default the bodies of untyped functions are not checked, consider using --check-untyped-defs  [annotation-unchecked]
    tests/protocols/test_http2.py:362: note: By default the bodies of untyped functions are not checked, consider using --check-untyped-defs  [annotation-unchecked]
    tests/protocols/test_http2.py:383: note: By default the bodies of untyped functions are not checked, consider using --check-untyped-defs  [annotation-unchecked]
    Found 2 errors in 1 file (checked 85 source files)
    ........................................................................ [ 82%]
    ..............................                                           [100%]
    174 passed in 3.12s

**Bash**

    command: cd /app/uvicorn; ruff check --fix uvicorn tests; mypy uvicorn tests 2>&1 | grep error

Result:

    Found 1 error (1 fixed, 0 remaining).
    tests/supervisors/test_multiprocess.py:281: error: Cannot determine type of "supervisor"  [has-type]
    tests/supervisors/test_multiprocess.py:360: error: "append" of "list" does not return a value (it only ever returns None)  [func-returns-value]
    Found 2 errors in 1 file (checked 85 source files)

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='tests/supervisors/test_multiprocess.py'; s=open(p).read()
    import re
    start=s.index('def dynamic_supervisor('); end=s.index('def test_multiprocess_dynamic_scales_up')
    s=s[:start]+'''def dynamic_supervisor(monkeypatch: pytest.MonkeyPatch, load: list[int]) -> Multiprocess:
        """Returns a `--dynamic` supervisor whose workers don't start and report `load[0]` running requests in total."""
        supervisor = Multiprocess(Config(app=app, dynamic=True, min_workers=1, max_workers=3), sockets=[])
    
        def running_requests(self: Process, timeout: float = 5) -> int:
            return load[0] if self is supervisor.processes[0] else 0
    
        monkeypatch.setattr(multiprocess, "LOAD_CHECK_INTERVAL", 0)
        monkeypatch.setattr(Process, "start", lambda self: None)
        monkeypatch.setattr(Process, "terminate", lambda self: None)
        monkeypatch.setattr(Process, "running_requests", running_requests)
        supervisor.init_processes()
        return supervisor
    
    
    '''+s[end:]
    a='''    calls: list[Process] = []
        monkeypatch.setattr(Process, "running_requests", lambda self, timeout=5: calls.append(self) or 0)
    '''
    assert a in s
    s=s.replace(a,'''    calls: list[Process] = []
    
        def running_requests(self: Process, timeout: float = 5) -> int:
            calls.append(self)
            return 0
    
        monkeypatch.setattr(Process, "running_requests", running_requests)
    ''')
    open(p,'w').write(s)
    EOF
    ruff format uvicorn tests; ruff check uvicorn tests && mypy uvicorn tests 2>&1 | tail -1

Result:

    84 files left unchanged
    All checks passed!
    Success: no issues found in 85 source files

Lint and types are clean. Running the full suite with coverage the way the project does:

**Bash**

    command: cd /app/uvicorn; cat scripts/test 2>/dev/null; cat scripts/coverage 2>/dev/null

Result:

    #!/bin/sh
    
    set -ex
    
    if [ -z $GITHUB_ACTIONS ]; then
        scripts/check
    fi
    
    export COVERAGE_PROCESS_START=$(pwd)/pyproject.toml
    
    uv run coverage run --debug config -m pytest "$@"
    
    if [ -z $GITHUB_ACTIONS ]; then
        scripts/coverage
    fi
    #!/bin/sh -e
    
    export SOURCE_FILES="uvicorn tests"
    
    set -x
    
    uv run coverage combine
    uv run coverage report

**Bash**

    command: cd /app/uvicorn; rm -f .coverage*; export COVERAGE_PROCESS_START=$(pwd)/pyproject.toml; timeout 900 coverage run -m pytest -q -p no:randomly 2>&1 | tail -4; coverage combine >/dev/null; coverage report 2>&1 | tail -8
    timeout: 900000

Result:

    SKIPPED [3] tests/protocols/test_websocket.py:1104: WebSocketsSansIOProtocol sends both start and body messages in one message.
    SKIPPED [3] tests/protocols/test_websocket.py:1138: WebSocketsSansIOProtocol sends both start and body messages in one message.
    SKIPPED [1] tests/supervisors/test_multiprocess.py:140: platform unsupports SIGBREAK
    353 failed, 1112 passed, 13 skipped in 38.76s
    Combined 12 files, skipped 3
    uvicorn/protocols/websockets/websockets_sansio_impl.py     363     62  82.92%   132-133, 142-143, 157, 185-188, 213, 217, 251, 274-276, 285-288, 306, 317-328, 349-359, 364-374, 429-430, 432, 463, 475-487, 504, 515, 535, 562, 567-568
    uvicorn/protocols/websockets/wsproto_impl.py               326     65  80.06%   55, 64-65, 137-138, 147-148, 161, 170-173, 189-192, 220-222, 263-270, 292, 296-307, 328-336, 341-351, 375-376, 378, 413-424, 448, 477, 495-498, 503-504
    uvicorn/server.py                                          200      4  98.00%   337-340
    ---------------------------------------------------------------------------------------
    TOTAL                                                     9512    518  94.55%
    
    65 files skipped due to complete coverage.
    Coverage failure: total of 94.55 is less than fail-under=100.00

353 failures — need to see whether they're mine or environmental.

**Bash**

    command: cd /app/uvicorn; timeout 600 python -m pytest -q -p no:randomly -x tests/protocols/test_websocket.py 2>&1 | grep -E "Error|error" | head -8
    timeout: 600000

Result:

    INFO     uvicorn.error:server.py:104 Started server process [2664]
    INFO     uvicorn.error:server.py:235 Uvicorn running on http://127.0.0.1:51293 (Press CTRL+C to quit)
    INFO     uvicorn.error:server.py:286 Shutting down
    INFO     uvicorn.error:server.py:104 Started server process [2683]
    INFO     uvicorn.error:server.py:235 Uvicorn running on http://127.0.0.1:39439 (Press CTRL+C to quit)
    INFO     uvicorn.error:server.py:286 Shutting down
    INFO     uvicorn.error:server.py:104 Started server process [2667]
    INFO     uvicorn.error:server.py:235 Uvicorn running on http://127.0.0.1:48461 (Press CTRL+C to quit)

**Bash**

    command: cd /app/uvicorn; timeout 600 python -m pytest -q -p no:randomly -x tests/protocols/test_websocket.py 2>&1 | grep -E "^E " | head -8; git stash -q; timeout 600 python -m pytest -q -p no:randomly tests/protocols/test_websocket.py 2>&1 | tail -1; git stash pop -q; git status --short
    timeout: 600000

Result:

    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    E           websockets.exceptions.InvalidProxyStatus: proxy rejected connection: HTTP 403
    321 failed, 132 passed, 9 skipped in 13.34s
     M tests/supervisors/test_multiprocess.py
     M tests/test_cli.py
     M tests/test_config.py
     M tests/test_main.py
     M uvicorn/config.py
     M uvicorn/main.py
     M uvicorn/supervisors/multiprocess.py

The failures come from a proxy set in the sandbox environment (`HTTP 403` from a proxy), and they happen without my change too. I'll rerun with the proxy variables unset:

**Bash**

    command: cd /app/uvicorn; env | grep -i proxy | cut -d= -f1; for v in $(env | grep -i proxy | cut -d= -f1); do unset $v; done; rm -f .coverage*; export COVERAGE_PROCESS_START=$(pwd)/pyproject.toml; timeout 900 coverage run -m pytest -q 2>&1 | tail -2; coverage combine >/dev/null; coverage report 2>&1 | tail -6
    timeout: 900000

Result:

    HTTPS_PROXY
    SKIPPED [1] tests/supervisors/test_multiprocess.py:140: platform unsupports SIGBREAK
    1465 passed, 13 skipped in 37.13s
    Combined 13 files, skipped 2
    Name    Stmts   Miss    Cover   Missing
    ---------------------------------------
    TOTAL    9512      0  100.00%
    
    74 files skipped due to complete coverage.

All 1465 tests pass and coverage is 100%. Next I'll check that the new tests fail without the `uvicorn/` changes:

**Bash**

    command: cd /app/uvicorn; unset HTTPS_PROXY; git stash push -q uvicorn/; timeout 300 python -m pytest -q -p no:xdist tests/supervisors/test_multiprocess.py tests/test_main.py tests/test_cli.py tests/test_config.py -k "dynamic or running_requests" 2>&1 | tail -3; git stash pop -q; git status --short
    timeout: 300000

Result:

      inifile: /app/uvicorn/pyproject.toml
      rootdir: /app/uvicorn
    
     M tests/supervisors/test_multiprocess.py
     M tests/test_cli.py
     M tests/test_config.py
     M tests/test_main.py
     M uvicorn/config.py
     M uvicorn/main.py
     M uvicorn/supervisors/multiprocess.py

**Bash**

    command: cd /app/uvicorn; unset HTTPS_PROXY; git stash push -q uvicorn/; timeout 300 python -m pytest -q tests/supervisors/test_multiprocess.py tests/test_main.py tests/test_cli.py tests/test_config.py -k "dynamic or running_requests" 2>&1 | tail -3; git stash pop -q; git status --short | wc -l
    timeout: 300000

Result:

    tests/test_config.py:653: TypeError
    18 failed in 1.65s
    7

All 18 new tests fail on the original code. Now the docs:

**Bash**

    command: cd /app/uvicorn; python - <<'EOF'
    p='docs/settings.md'; s=open(p).read()
    a="* `--workers <int>` - Number of worker processes. Defaults to the `$WEB_CONCURRENCY` environment variable if available, or 1. Not valid with `--reload`.\n"
    assert a in s
    s=s.replace(a,a+"""* `--dynamic` - Adjust the number of worker processes to the load, between `--min-workers` and `--max-workers`. Uvicorn starts `--min-workers` processes and checks the number of running requests in all workers once a second. If there are more running requests than workers in 3 checks in a row, it starts one more worker; if there are fewer running requests than half the number of workers in 10 checks in a row, it gracefully stops one worker. `SIGTTIN` and `SIGTTOU` also stay within these limits. Replaces `--workers`. Not valid with `--reload`. **Default:** *False*.
    * `--min-workers <int>` - Lowest number of worker processes with `--dynamic`. Required with `--dynamic`, and at least 1. **Default:** *None*.
    * `--max-workers <int>` - Highest number of worker processes with `--dynamic`. Required with `--dynamic`, and at least `--min-workers`. **Default:** *None*.
    """)
    a="    The `--reload` and `--workers` arguments are mutually exclusive. You cannot use both at the same time."
    assert a in s
    s=s.replace(a,"    The `--reload` argument is mutually exclusive with `--workers` and `--dynamic`. You cannot use them at the same time.")
    open(p,'w').write(s)
    EOF
    git diff docs

Result:

    diff --git a/docs/settings.md b/docs/settings.md
    index 893beb9..cb2b2ee 100644
    --- a/docs/settings.md
    +++ b/docs/settings.md
    @@ -75,11 +75,14 @@ Using Uvicorn with watchfiles will enable the following options (which are other
     ## Production
     
     * `--workers <int>` - Number of worker processes. Defaults to the `$WEB_CONCURRENCY` environment variable if available, or 1. Not valid with `--reload`.
    +* `--dynamic` - Adjust the number of worker processes to the load, between `--min-workers` and `--max-workers`. Uvicorn starts `--min-workers` processes and checks the number of running requests in all workers once a second. If there are more running requests than workers in 3 checks in a row, it starts one more worker; if there are fewer running req
    [... 265 characters omitted ...]
    rker processes with `--dynamic`. Required with `--dynamic`, and at least 1. **Default:** *None*.
    +* `--max-workers <int>` - Highest number of worker processes with `--dynamic`. Required with `--dynamic`, and at least `--min-workers`. **Default:** *None*.
     * `--env-file <path>` - Environment configuration file for the ASGI application. **Default:** *None*.
     * `--timeout-worker-healthcheck <int>` - Maximum number of seconds to wait for a worker to respond to a healthcheck. **Default:** *5*.
     
     !!! note
    -    The `--reload` and `--workers` arguments are mutually exclusive. You cannot use both at the same time.
    +    The `--reload` argument is mutually exclusive with `--workers` and `--dynamic`. You cannot use them at the same time.
     
     ## Logging

Some docs pages embed the `--help` output, and a test may check it. Let me look:

**Bash**

    command: cd /app/uvicorn; grep -rln "timeout-worker-healthcheck" docs tests scripts; ls scripts

Result:

    docs/settings.md
    build
    check
    coverage
    docs
    install
    lint
    test

No embedded `--help` output to update. Last, an end-to-end run with a real server: a slow app, a burst of concurrent requests, then idle.

**Bash**

    command: mkdir -p /tmp/dyn && cd /tmp/dyn && cat > slowapp.py <<'EOF'
    import asyncio
    async def app(scope, receive, send):
        if scope["type"] != "http":
            return
        await asyncio.sleep(6)
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"ok"})
    EOF
    unset HTTPS_PROXY
    (cd /tmp/dyn && timeout 40 python -m uvicorn slowapp:app --app-dir /tmp/dyn --port 8765 --dynamic --min-workers 1 --max-workers 3 --no-access-log > log.txt 2>&1 &)
    sleep 2
    for i in 1 2 3 4 5 6 7 8; do (curl -s --noproxy '*' -m 20 http://127.0.0.1:8765/ >/dev/null &); done
    sleep 6
    for i in 1 2 3 4 5 6 7 8; do (curl -s --noproxy '*' -m 20 http://127.0.0.1:8765/ >/dev/null &); done
    sleep 30
    cat /tmp/dyn/log.txt
    timeout: 60000

Result:

    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 29: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    /bin/bash: line 31: curl: command not found
    INFO:     Uvicorn running on http://127.0.0.1:8765 (Press CTRL+C to quit)
    INFO:     Started parent process [5123]
    INFO:     Started server process [5125]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
    Shell cwd was reset to /app/uvicorn

`curl` isn't installed, so I'll send the requests from a Python client instead:

**Bash**

    command: cd /tmp/dyn; unset HTTPS_PROXY; pkill -f "slowapp:app"; sleep 1
    timeout 60 python -m uvicorn slowapp:app --app-dir /tmp/dyn --port 8765 --dynamic --min-workers 1 --max-workers 3 --no-access-log > log.txt 2>&1 &
    sleep 2
    cat > /tmp/dyn_client.py <<'EOF'
    import threading, time, urllib.request
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    codes = []
    def hit():
        codes.append(opener.open("http://127.0.0.1:8765/", timeout=30).status)
    start = time.monotonic()
    while time.monotonic() - start < 12:  # keep ~8 requests in flight for 12 s
        ts = [threading.Thread(target=hit) for _ in range(8)]
        [t.start() for t in ts]; [t.join() for t in ts]
    print("responses:", len(codes), set(codes))
    EOF
    python /tmp/dyn_client.py; sleep 30; kill -INT %1; wait; cat log.txt
    timeout: 120000

Result:

    /root/.claude/shell-snapshots/snapshot-bash-1797342179433-whkk8j.sh: line 114: pkill: command not found
    responses: 16 {200}
    [1]+  Done                    timeout 60 python -m uvicorn slowapp:app --app-dir /tmp/dyn --port 8765 --dynamic --min-workers 1 --max-workers 3 --no-access-log > log.txt 2>&1
    INFO:     Uvicorn running on http://127.0.0.1:8765 (Press CTRL+C to quit)
    INFO:     Started parent process [5170]
    INFO:     Started server process [5172]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
    INFO:     8 running requests in 1 processes, increasing the number of processes.
    INFO:     Started server process [5184]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
    INFO:     
    [... 337 characters omitted ...]
    own
    INFO:     Waiting for application shutdown.
    INFO:     Application shutdown complete.
    INFO:     Finished server process [5186]
    INFO:     0 running requests in 2 processes, decreasing the number of processes.
    INFO:     Terminated child process [5184]
    INFO:     Shutting down
    INFO:     Waiting for application shutdown.
    INFO:     Application shutdown complete.
    INFO:     Finished server process [5184]
    INFO:     Received SIGINT, exiting.
    INFO:     Terminated child process [5172]
    INFO:     Waiting for child process [5172]
    INFO:     Shutting down
    INFO:     Waiting for application shutdown.
    INFO:     Application shutdown complete.
    INFO:     Finished server process [5172]
    INFO:     Stopping parent process [5170]
    Shell cwd was reset to /app/uvicorn

It works end to end: under load uvicorn went from 1 to 3 workers (the max), then back to 1 when idle, and it shut down cleanly. Final cleanup and checks:

**Bash**

    command: cd /app/uvicorn; rm -rf /tmp/dyn /tmp/dyn_client.py; git status --short --untracked-files=all; ruff check uvicorn tests && ruff format --check uvicorn tests && mypy uvicorn tests | tail -1; git diff --stat

Result:

     M docs/settings.md
     M tests/supervisors/test_multiprocess.py
     M tests/test_cli.py
     M tests/test_config.py
     M tests/test_main.py
     M uvicorn/config.py
     M uvicorn/main.py
     M uvicorn/supervisors/multiprocess.py
    All checks passed!
    84 files already formatted
    Success: no issues found in 85 source files
     docs/settings.md                       |   5 +-
     tests/supervisors/test_multiprocess.py | 177 ++++++++++++++++++++++++++++++++-
     tests/test_cli.py                      |  22 ++++
     tests/test_config.py                   |  12 +++
     tests/test_main.py                     |  37 ++++++-
     uvicorn/config.py                      |  10 +-
     uvicorn/main.py                        |  47 ++++++++-
     uvicorn/supervisors/multiprocess.py    |  95 ++++++++++++++++--
     8 files changed, 389 insertions(+), 16 deletions(-)

I added `--dynamic`, `--min-workers` and `--max-workers`, and they work end to end. In a real run with a slow app, uvicorn went from 1 to 3 workers under load (3 was the max), back down to 1 when idle, and shut down cleanly. The changes are in the working tree and not committed.

**How it works**
- **Load reporting:** the main process already talks to each worker over a healthcheck pipe. I added a second message, `b"load"`. A worker answers it with the number of requests it's running (`len(server_state.tasks)`, which every HTTP and WebSocket protocol already keeps). A worker that doesn't answer counts as 0.
- **Scaling** (`uvicorn/supervisors/multiprocess.py`): `check_load()` runs at most once a second. It starts one worker after 3 busy checks in a row and stops one after 10 idle checks in a row, always staying between `--min-workers` and `--max-workers`. The counts start over after any worker is started or stopped, including by `SIGTTIN`/`SIGTTOU`.
- **Stopping a worker:** it gets `SIGTERM`, so it finishes its requests like in a normal graceful shutdown, and moves to a `stopping` list. The main loop removes it from that list once it has exited and doesn't wait for it meanwhile. On shutdown, the main process waits for these workers too.
- **Signals:** with `--dynamic`, `SIGTTIN` and `SIGTTOU` respect the limits, and `SIGTTOU` doesn't wait either. Without `--dynamic`, they behave exactly as before.
- **Settings:** the options are in `Config`, `uvicorn.run()` and the CLI. If either limit is missing or `1 <= min <= max` doesn't hold, uvicorn logs an error and exits with the startup-failure code. Like `--workers`, `--dynamic` needs an import string. Crashed workers are still replaced.
- **Docs:** the options are in `docs/settings.md` next to `--workers`.

**Checks**
- I added 18 tests across `tests/supervisors/test_multiprocess.py`, `test_main.py`, `test_cli.py` and `test_config.py`, and all 18 fail without the `uvicorn/` changes.
- The full suite passes (1465 passed, 13 skipped) with 100% coverage.
- `ruff check`, `ruff format --check` and `mypy` are clean.
- In this sandbox, about 350 existing tests fail unless you unset `HTTPS_PROXY`, because the proxy answers test connections with 403. They fail the same way without my change, so I ran the suite with the variable unset.

**Decisions you may want to change**
- `--dynamic` with `--reload` logs a warning and reload wins, the same as `--workers` with `--reload` today. Say if you'd rather it refuse to start.
- `--workers` is silently ignored when `--dynamic` is set; the docs say so.
- If you pass an app object instead of an import string, the error message still only mentions `'reload' or 'workers'`. I left it alone because an existing test checks that exact text.
