# uvicorn-dynamic-workers: run-2

I'll start by exploring the relevant code.

**Bash**

    command: git log --oneline | head -3 && ls && cat uvicorn/supervisors/multiprocess.py && cat tests/supervisors/test_multiprocess.py && cat uvicorn/supervisors/__init__.py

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
    (supervisor.processes) == 1
    
            supervisor.signal_queue.append(signal.SIGTTOU)
            supervisor.handle_signals()
            assert len(supervisor.processes) == 1
        finally:
            supervisor.terminate_all()
            supervisor.join_all()
    from __future__ import annotations
    
    from typing import TYPE_CHECKING
    
    from uvicorn.supervisors.basereload import BaseReload
    from uvicorn.supervisors.multiprocess import Multiprocess
    
    if TYPE_CHECKING:
        ChangeReload: type[BaseReload]
    else:
        try:
            from uvicorn.supervisors.watchfilesreload import WatchFilesReload as ChangeReload
        except ImportError:  # pragma: no cover
            from uvicorn.supervisors.statreload import StatReload as ChangeReload
    
    __all__ = ["Multiprocess", "ChangeReload"]

**Bash**

    command: cat uvicorn/config.py | sed -n 1,400p

Result:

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
    from uvicorn.middleware.asgi2 import ASGI2Middleware
    from uvicorn.middleware.message_logger import MessageLoggerMiddleware
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware
    from uvic
    [... 13940 characters omitted ...]
    lf) -> bool:
            return bool(self.ssl_keyfile or self.ssl_certfile or self.ssl_context_factory)
    
        @property
        def use_subprocess(self) -> bool:
            return bool(self.reload or self.workers > 1)
    
        def configure_logging(self) -> None:
            logging.addLevelName(TRACE_LOG_LEVEL, "TRACE")
    
            if self.log_config is not None:
                if isinstance(self.log_config, os.PathLike):
                    self.log_config = os.fspath(self.log_config)
    
                if isinstance(self.log_config, dict):
                    if self.use_colors in (True, False):
                        self.log_config["formatters"]["default"]["use_colors"] = self.use_colors
                        self.log_config["formatters"]["access"]["use_colors"] = self.use_colors

**Bash**

    command: sed -n 400,700p uvicorn/config.py; cat uvicorn/main.py; cat uvicorn/_subprocess.py

Result:

    <persisted-output>
    Output too large (32.7KB). Full output saved to: /root/.claude/projects/-app-uvicorn/4863ab69-3a53-4aab-83bb-2aaf60198cec/tool-results/bevkt6lk1.txt
    
    Preview (first 2KB):
                        self.log_config["formatters"]["access"]["use_colors"] = self.use_colors
                    logging.config.dictConfig(self.log_config)
                elif isinstance(self.log_config, str) and self.log_config.endswith(".json"):
                    with open(self.log_config) as file:
                        loaded_config = json.load(file)
                        logging.config.dictConfig(loaded_config)
                elif isinstance(self.log_config, str) and self.log_config.endswith((".yaml", ".yml")):
                    try:
                        import yaml
       
    [... 704 characters omitted ...]
     if isinstance(self.log_level, str):
                    log_level = LOG_LEVELS[self.log_level.lower()]
                else:
                    log_level = self.log_level
                logging.getLogger("uvicorn.error").setLevel(log_level)
                logging.getLogger("uvicorn.access").setLevel(log_level)
                logging.getLogger("uvicorn.asgi").setLevel(log_level)
            if self.access_log is False:
                logging.getLogger("uvicorn.access").handlers = []
                logging.getLogger("uvicorn.access").propagate = False
    
        def load_app(self) -> Any:
            """Import the app and return it. Exits on failure."""
            try:
                return import_from_string(self.app)
            except ImportFromStringError as exc:
    ...
    </persisted-output>

**Read**

    file_path: /root/.claude/projects/-app-uvicorn/4863ab69-3a53-4aab-83bb-2aaf60198cec/tool-results/bevkt6lk1.txt
    offset: 38

Result:

    38	            return import_from_string(self.app)
    39	        except ImportFromStringError as exc:
    40	            logger.error("Error loading ASGI app. %s" % exc)
    41	            sys.exit(STARTUP_FAILURE)
    42	
    43	    def load(self) -> None:
    44	        assert not self.loaded
    45	
    46	        if self.http2:
    47	            if self.http != "zttp":
    48	                raise ValueError(
    49	                    "HTTP/2 requires the `zttp` HTTP protocol. Install it with `pip install zttp`, then select it "
    50	                    "with `http='zttp'`. See https://uvicorn.dev/concepts/http2/ for more information."
    51	                )
    52	            http_protocol_class = import_from_string("uvicorn.protocols.http.auto_zttp_impl:AutoZttpProtocol")
    53	       
    [... 33919 characters omitted ...]
    hild processes.
    981	    * stdin_fileno - The file number of sys.stdin, so that it can be reattached
    982	                     to the child process.
    983	    """
    984	    # Re-open stdin.
    985	    if stdin_fileno is not None:
    986	        sys.stdin = os.fdopen(stdin_fileno)  # pragma: full coverage
    987	
    988	    # Logging needs to be setup again for each child.
    989	    config.configure_logging()
    990	
    991	    try:
    992	        # Now we can call into `Server.run(sockets=sockets)`
    993	        target(sockets=sockets)
    994	    except KeyboardInterrupt:  # pragma: no cover
    995	        # suppress the exception to avoid a traceback from subprocess.Popen
    996	        # the parent already expects us to end, so no vital information is lost
    997	        pass
    998	

**Bash**

    command: cat uvicorn/server.py | head -120; grep -n "tasks\|total_requests\|connections" uvicorn/server.py uvicorn/protocols/http/h11_impl.py | head -40; grep -n -B3 -A20 "workers" docs/settings.md; sed -n '/\[tool.coverage/,$p' pyproject.toml

Result:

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
    from collections.abc import Generator, Sequence
    from email.utils import formatdate
    from types import FrameType
    from typing import TYPE_CHECKING, TypeAlias
    
    from uvicorn._ansi import style
    from uvicorn._compat import asyncio_run
    from uvicorn.config import STARTUP_FAILURE, Config
    
    if TYPE_CHECKING:
        from uvicorn.protocols.http.auto_zttp_impl import AutoZttpProtocol
        from uvicorn.protocols.http.h11_impl import H11Protocol
        from uvicorn.protocols.http.httptools_impl import HttpToolsProtocol
        from uvicorn.protocols.http.zttp_h2_
    [... 13352 characters omitted ...]
    .py",
        "tests/supervisors/test_multiprocess.py",
    ]
    "sys_platform != 'win32'" = ["uvicorn/loops/asyncio.py"]
    "not is_installed('zttp')" = ["uvicorn/protocols/http/zttp_impl.py"]
    "not is_installed('zttp') or package_version('zttp') < (0, 0, 13)" = [
        "tests/protocols/test_http2.py",
        "uvicorn/protocols/http/auto_zttp_impl.py",
        "uvicorn/protocols/http/zttp_h2_impl.py",
    ]
    
    [tool.coverage.coverage_conditional_plugin.rules]
    no-zttp-h2 = "not is_installed('zttp') or package_version('zttp') < (0, 0, 13)"
    py-win32 = "sys_platform == 'win32'"
    py-lt-312 = "sys_version_info < (3, 12)"
    py-not-win32 = "sys_platform != 'win32'"
    py-linux = "sys_platform == 'linux'"
    py-not-linux = "sys_platform != 'linux'"
    py-darwin = "sys_platform == 'darwin'"

**Bash**

    command: grep -n "def handle_exit" -A12 uvicorn/server.py; grep -rn "use_subprocess" uvicorn | grep -v "^uvicorn/config.py"; grep -rn "tasks.add\|self.tasks = " uvicorn/protocols; grep -rn "import string to enable\|workers\" flag" tests

Result:

    365:    def handle_exit(self, sig: int, frame: FrameType | None) -> None:
    366-        self._captured_signals.append(sig)
    367-        if self.should_exit and sig == signal.SIGINT:
    368-            self.force_exit = True  # pragma: full coverage
    369-        else:
    370-            self.should_exit = True
    grep: uvicorn/__pycache__/config.cpython-312.pyc: binary file matches
    uvicorn/loops/auto.py:7:def auto_loop_factory(use_subprocess: bool = False) -> Callable[[], asyncio.AbstractEventLoop]:
    uvicorn/loops/auto.py:13:        return loop_factory(use_subprocess=use_subprocess)
    uvicorn/loops/auto.py:17:        return uvloop_loop_factory(use_subprocess=use_subprocess)
    uvicorn/loops/asyncio.py:8:def asyncio_loop_factory(use_subprocess: bool = False) ->
    [... 1004 characters omitted ...]
    protocols/websockets/wsproto_impl.py:89:        self.tasks = server_state.tasks
    uvicorn/protocols/websockets/wsproto_impl.py:258:        self.tasks.add(task)
    uvicorn/protocols/websockets/websockets_impl.py:85:        self.tasks = server_state.tasks
    uvicorn/protocols/websockets/websockets_impl.py:220:        self.tasks.add(task)
    uvicorn/protocols/websockets/websockets_sansio_impl.py:71:        self.tasks = server_state.tasks
    uvicorn/protocols/websockets/websockets_sansio_impl.py:271:        self.tasks.add(task)
    tests/test_config.py:643:    assert '"workers" flag is ignored when reloading is enabled.' in caplog.records[0].message
    tests/test_main.py:87:        "You must pass the application as an import string to enable 'reload' or 'workers'."

You've hit your 5-hour limit · resets 3:50pm (UTC)
