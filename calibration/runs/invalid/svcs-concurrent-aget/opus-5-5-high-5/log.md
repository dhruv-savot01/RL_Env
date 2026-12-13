# svcs-concurrent-aget: opus-5-5-high-5

I'll start by exploring the repository.

**Bash**

    command: git log --oneline | head -5 && ls -la && cat .github/CONTRIBUTING.md && ls src/svcs tests && wc -l src/svcs/*.py tests/*.py

**Bash**

    command: ls /root/.claude/projects/-app-svcs/memory/ 2>/dev/null && cat /root/.claude/projects/-app-svcs/memory/MEMORY.md 2>/dev/null

Result:

    33b03a4 svcs at 39bafc76243668cbcc1e484ab06ab067268cdefb
    total 912
    drwxr-xr-x 1 root root     61 Dec 13 01:21 .
    drwxr-xr-x 1 root root     18 Dec 13 01:18 ..
    drwxr-xr-x 1 root root     19 Dec 13 01:21 .git
    -rw-r--r-- 1 root root    102 Dec 13 01:18 .git_archival.txt
    -rw-r--r-- 1 root root    131 Dec 13 01:18 .gitattributes
    drwxr-xr-x 4 root root   4096 Dec 13 01:18 .github
    -rw-r--r-- 1 root root    112 Dec 13 01:18 .gitignore
    -rw-r--r-- 1 root root    499 Dec 13 01:18 .pre-commit-config.yaml
    -rw-r--r-- 1 root root      5 Dec 13 01:18 .python-version-default
    -rw-r--r-- 1 root root    515 Dec 13 01:18 .readthedocs.yaml
    -rw-r--r-- 1 root root  16978 Dec 13 01:18 CHANGELOG.md
    -rw-r--r-- 1 root root   1098 Dec 13 01:18 LICENSE
    -rw-r--r-- 1 root 
    [... 10322 characters omitted ...]
    __.py
    __pycache__
    fake_factories.py
    fake_services.py
    helpers.py
    ifaces.py
    integrations
    test_autowire.py
    test_container.py
    test_fake_factories.py
    test_integration.py
    test_registry.py
    test_typing.py
        50 src/svcs/__init__.py
       268 src/svcs/_autowire.py
      1201 src/svcs/_core.py
       295 src/svcs/aiohttp.py
        11 src/svcs/exceptions.py
       166 src/svcs/fastapi.py
       334 src/svcs/flask.py
       308 src/svcs/starlette.py
         3 tests/__init__.py
       132 tests/fake_factories.py
        98 tests/fake_services.py
        20 tests/helpers.py
        37 tests/ifaces.py
       906 tests/test_autowire.py
       390 tests/test_container.py
        72 tests/test_fake_factories.py
       568 tests/test_integration.py
       473 tests/test_registry.py
        26 tests/test_typing.py
      5358 total

Result:

    Exit code 1

**Read**

    file_path: /app/svcs/src/svcs/_core.py

**Read**

    file_path: /app/svcs/.github/AI_POLICY.md

Result:

    1	# Generative AI / LLM Policy
    2	
    3	We appreciate that we can't realistically police how you author your pull requests, which includes whether you employ large-language model (LLM)-based development tools.
    4	So, we don't.
    5	
    6	However, due to both legal and human reasons, we have to establish boundaries.
    7	
    8	> [!CAUTION]
    9	> **TL;DR:**
    10	> - We take the responsibility for this project very seriously and we expect you to take your responsibility for your contributions seriously, too.
    11	>   This used to be a given, but it changed now that a pull request is just one prompt away.
    12	>
    13	> - Do not poison human interactions with LLM-generated text.
    14	>   Write it yourself, or don't post it at all.
    15	>   Broken English is better than LLM wo
    [... 3360 characters omitted ...]
    /feature request instead.
    75	
    76	- Accounts that exercise bot-like behavior – like automated mass pull requests – will be permanently banned, whether they belong to a human or not.
    77	
    78	- Do **not** post LLM-generated review comments – we can prompt LLMs ourselves should we desire their wisdom.
    79	  Remember that *all* LLM output *looks* **plausible**.
    80	  When using these tools, it's **your** responsibility to **verify** the findings and present them in a **correct** and **readable** form.
    81	
    82	- Do **not** post LLM-generated text in issues and comments.
    83	  Open source is a social endeavor to us, so poisoning the conversation with LLM slop runs contrary to why we do what we do.
    84	  As such, posting LLM word salad leads to bans.
    85	

Result:

    1	# SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    2	#
    3	# SPDX-License-Identifier: MIT
    4	
    5	from __future__ import annotations
    6	
    7	
    8	# unittest.mock is only needed by get_pings().
    9	__lazy_modules__ = ["unittest.mock"]
    10	
    11	import inspect
    12	import logging
    13	import sys
    14	import warnings
    15	
    16	from collections.abc import Awaitable, Callable, Iterator
    17	from contextlib import (
    18	    AbstractAsyncContextManager,
    19	    AbstractContextManager,
    20	    asynccontextmanager,
    21	    contextmanager,
    22	    suppress,
    23	)
    24	from inspect import (
    25	    isasyncgenfunction,
    26	    isawaitable,
    27	    iscoroutine,
    28	    iscoroutinefunction,
    29	    isgeneratorfunction,
    30	)
    31	from types import TracebackType
    32	from typing import Any
    [... 38566 characters omitted ...]
    ed the
    1182	                # awaitable.
    1183	                svc = await svc
    1184	
    1185	                # Factory returned a contextmanager.
    1186	                match svc:
    1187	                    case AbstractAsyncContextManager() if rs.enter:
    1188	                        self._on_close.append((rs, svc))
    1189	                        svc = await svc.__aenter__()
    1190	                    case AbstractContextManager() if rs.enter:
    1191	                        self._on_close.append((rs, svc))
    1192	                        svc = svc.__enter__()
    1193	
    1194	            self._instantiated[svc_type] = (svc, rs)
    1195	
    1196	            rv.append(svc)
    1197	
    1198	        if len(rv) == 1:
    1199	            return rv[0]
    1200	
    1201	        return rv
    1202	

**Bash**

    command: head -60 CHANGELOG.md && cat conftest.py tests/helpers.py tests/fake_factories.py && sed -n 1,80p tests/test_container.py && grep -n "def test\|^class\|asyncio\|mark" tests/test_container.py | head -80

Result:

    # Changelog
    
    All notable changes to this project will be documented in this file.
    
    The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and this project adheres to [Calendar Versioning](https://calver.org/).
    
    The **first number** of the version is the year.
    The **second number** is incremented with each release, starting at 1 for each year.
    The **third number** is for emergencies when we need to start branches for older releases.
    
    You can find our backwards-compatibility policy [here](https://github.com/hynek/svcs/blob/main/.github/SECURITY.md).
    
    <!-- changelog follows -->
    
    
    ## [Unreleased](https://github.com/hynek/svcs/compare/26.2.0...HEAD)
    
    ### Changed
    
    - On Python 3.15 and later, *svcs* now uses [PEP 810](http
    [... 9245 characters omitted ...]
    4:    def test_suppress_context_exit_suppress(self, container, close_me):
    203:    def test_suppress_context_exit_no_suppress_handled(
    234:    @pytest.mark.asyncio
    235:    async def test_async_suppress_context_exit_async_factory_suppress(
    256:    @pytest.mark.asyncio
    257:    async def test_async_suppress_context_exit_async_factory_no_suppress(
    289:    @pytest.mark.asyncio
    290:    async def test_async_suppress_context_exit_sync_factory_no_suppress(
    313:class TestServicePing:
    318:    def test_ping(self, registry, container, close_me, make_ping_stub):
    345:    def test_local_pings_are_retrieved(self, container, make_ping_stub):
    358:    def test_local_pings_override_global_pings(
    379:    def test_local_services_without_pings_discard_global_pings(

**Bash**

    command: sed -n '/\[tool.pytest/,/^\[tool.mypy/p;/\[tool.coverage/,/^\[tool.ruff/p' pyproject.toml; grep -n "requires-python\|anyio\|trio\|pytest-asyncio\|^dependencies" -A0 pyproject.toml; python --version; cat .python-version-default; ls tests/integrations; grep -rn "aget\|RecursionError\|recurs" tests/*.py docs/*.md | grep -v "^tests/test_autowire" | head -40

Result:

    [tool.pytest]
    strict = true
    testpaths = ["tests"]
    addopts = ["-ra"]
    filterwarnings = ["once::Warning"]
    asyncio_default_fixture_loop_scope = "function"
    
    
    [tool.coverage.run]
    [tool.coverage.run]
    branch = true
    branch = true
    parallel = true
    parallel = true
    source = ["svcs", "tests"]
    source = ["svcs", "tests"]
    
    
    [tool.coverage.paths]
    [tool.coverage.paths]
    source = ["src", ".tox/3.*-tests*/**/site-packages"]
    source = ["src", ".tox/3.*-tests*/**/site-packages"]
    
    
    [tool.coverage.report]
    [tool.coverage.report]
    show_missing = true
    show_missing = true
    skip_covered = true
    skip_covered = true
    exclude_also = [
    exclude_also = [
      # Typing
      # Typing
      "if TYPE_CHECKING:",
      "if TYPE_CHECKING:",
      ": +\\.\\.\\.$",
      ": +\\.\\.\\.$",
      # Tests
      # Tests
      '
    [... 4252 characters omitted ...]
    await container.aget(Service)
    tests/test_integration.py:566:            assert 42 == await container.aget(int)
    docs/autowiring.md:81:and uses {meth}`svcs.Container.aget()` instead of {meth}`svcs.Container.get()`.
    docs/core-concepts.md:117:A **{class}`svcs.Container`** uses a {class}`svcs.Registry` to lookup registered types and uses that information to create instances and to take care of their life cycles when you call its {meth}`~svcs.Container.get` or {meth}`~svcs.Container.aget` method:
    docs/core-concepts.md:139:Our {doc}`integrations/index` offer a `svcs_from()` function to extract the container from the current environment, and a `get()` (and/or `aget()`) function that transparently gets the service from the current container for you.

**Bash**

    command: sed -n 320,568p tests/test_integration.py; cat tests/ifaces.py; sed -n 1,80p src/svcs/_autowire.py; grep -n "aget\|async def" src/svcs/_autowire.py

Result:

        The local registry is created on first use and then kept using.
        """
        assert container._lazy_local_registry is None
    
        container.register_local_value(int, 1)
    
        reg = container._lazy_local_registry
    
        container.register_local_value(int, 2)
    
        assert reg is container._lazy_local_registry
    
    
    @pytest.mark.asyncio
    class TestAsync:
        async def test_async_factory(self, registry, container):
            """
            A factory can be async.
            """
    
            async def factory():
                await asyncio.sleep(0)
                return Service()
    
            registry.register_factory(Service, factory)
    
            svc = await container.aget(Service)
    
            assert isinstance(svc, Service)
            assert svc is (await container.aget(Service))
    
    [... 8447 characters omitted ...]
       context-manager conversion of generator factories never kicks in and
        their cleanup would be silently lost.
        """
        if inspect.isgeneratorfunction(fn_or_cls):
            msg = (
                f"Cannot autowire the generator function {fn_or_cls!r}: its "
                f"cleanup would be lost. Decorate it with "
                f"contextlib.contextmanager instead."
            )
            raise TypeError(msg)
    
        if inspect.isasyncgenfunction(fn_or_cls):
            msg = (
    226:    :meth:`svcs.Container.aget`, the returned factory is async, and the
    237:    async def wrapper(svcs_container: Container) -> object:
    246:                    resolved = await svcs_container.aget(annotation)
    256:        # Mirror Container.aget's semantics: context managers take

Now I understand the current `aget()`. Before designing, a few environment checks: whether anything already imports `asyncio`, what's installed, and whether the docs already mention concurrency.

**Bash**

    command: cd /app/svcs; python -X importtime -c "import svcs" 2>&1 | grep -c asyncio; python -c "import trio" 2>&1 | tail -1; python -c "import anyio; print(anyio.__version__)" 2>&1 | tail -1; grep -rn -i "concurren\|asyncio\|recursion\|circular" docs/*.md docs/**/*.md README.md | head -20; grep -rn "lazy" tests/*.py | head; ls ~/.local/share/uv/python 2>/dev/null; which python3.10 python3.11 python3.12 python3.14 python3.15 2>/dev/null

Result:

    Exit code 1
    30
    ModuleNotFoundError: No module named 'trio'
    AttributeError: module 'anyio' has no attribute '__version__'
    docs/why.md:134:## asyncio
    docs/integrations/flask.md:79:- We've found that the necessity to import `get_db` from the place it's defined often leads to **circular imports** and **tight coupling**.
    tests/test_integration.py:304:    assert container._lazy_local_registry is None
    tests/test_integration.py:309:    assert container._lazy_local_registry._on_close
    tests/test_integration.py:314:    assert not container._lazy_local_registry._on_close
    tests/test_integration.py:318:def test_local_registry_is_lazy_but_only_once(container):
    tests/test_integration.py:322:    assert container._lazy_local_registry is None
    tests/test_integration.py:326:    reg = container._lazy_local_registry
    tests/test_integration.py:330:    assert reg is container._lazy_local_registry
    /usr/bin/python3.11

**Bash**

    command: cd /app/svcs; python -X importtime -c "import svcs" 2>&1 | grep -B2 -A0 "asyncio$\| asyncio.base_events" | head; python -X importtime -c "import svcs" 2>&1 | grep -E "\| +(asyncio|svcs|svcs\._core|attrs|unittest.mock)$"; sed -n 125,160p docs/why.md; /usr/bin/python3.11 -c "import pytest, attrs" 2>&1

Result:

    Exit code 1
    import time:       251 |        251 |                 asyncio.exceptions
    import time:       158 |        158 |                 asyncio.base_tasks
    import time:       310 |        882 |               _asyncio
    --
    import time:       227 |       2288 |             asyncio.staggered
    import time:       191 |        191 |             asyncio.trsock
    import time:      1467 |      23280 |           asyncio.base_events
    --
    import time:       901 |        901 |             asyncio.selector_events
    import time:       907 |       2119 |           asyncio.unix_events
    import time:       295 |      28668 |         asyncio
    import time:      1954 |      39770 |       unittest.mock
    import time:       414 |      16150 |       attrs
    import time:      24
    [... 1123 characters omitted ...]
    hey usually think of _dependency injection frameworks_ that use decorators, parameter inspection, and other magic to inject services automatically into their code.
    But that's **not** what dependency injection means.
    It means that a piece of code doesn't instantiate its dependencies itself and is called with all services it needs to do its job (also known as {term}`Inversion of Control`).
    
    Therefore, if you use _svcs_ in your web view to look up a database connection and pass the database connection into your {term}`service layer`, you're doing _dependency injection_ for the arguably most important part of your application.
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
    ModuleNotFoundError: No module named 'pytest'

**Bash**

    command: python - <<'EOF'
    import re, pathlib
    p = pathlib.Path("src/svcs/_core.py")
    s = p.read_text()
    
    def sub(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    
    sub('''# unittest.mock is only needed by get_pings().
    __lazy_modules__ = ["unittest.mock"]
    
    import inspect
    ''', '''# asyncio is only needed if concurrent aget() calls have to wait for each
    # other and unittest.mock is only needed by get_pings().
    __lazy_modules__ = ["asyncio", "unittest.mock"]
    
    import asyncio
    import inspect
    ''')
    
    sub('''from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (''', '''from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (''')
    
    sub('''    suppress,
    )
    from inspect import (''', '''    suppress,
    )
    from contextvars import ContextVar
    from inspect import (''')
    
    sub('''T1 = TypeVar("T1")
    ''', '''@attrs.define(eq=False)
    class _Creation:
        """
        A service that is being created by :meth:`Container.aget`.
    
        Concurrent ``aget()`` calls for the same service wait for it instead of
        running the factory again.
    
        *deps* are the creations that this one can't finish without: services that
        are created by its factory and services that its factory is waiting for.
        They form a waits-for graph that we use to detect circular dependencies.
        Since we never add an edge that would close a cycle, it's acyclic.
        """
    
        deps: list[_Creation] = attrs.Factory(list)
        waiters: list[asyncio.Future[None]] = attrs.Factory(list)
        succeeded: bool = False
        svc: object = None
        error: Exception | None = None
    
        def depends_on(self, other: _Creation) -> bool:
            """
            Whether *other* has to finish before *self* can.
            """
            todo = {self}
            while todo:
                if other in todo:
                    return True
                todo = {dep for creation in todo for dep in creation.deps}
    
            return False
    
        def wake_waiters(self) -> None:
            for waiter in self.waiters:
                # Cancelled waiters are done already.
                if not waiter.done():
                    waiter.set_result(None)
    
    
    # The creation whose factory the current context is running, if any.
    _current_creation: ContextVar[_Creation | None] = ContextVar(
        "svcs_current_creation", default=None
    )
    
    
    T1 = TypeVar("T1")
    ''')
    
    sub('''    ] = attrs.Factory(list)
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated=''', '''    ] = attrs.Factory(list)
        _creating: dict[_ServiceType, _Creation] = attrs.field(
            factory=dict, init=False, eq=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated=''')
    
    sub('''        rs: RegisteredService | None = None
            if cached_data := self._instantiated.get(svc_type):
                svc, rs = cached_data
                return True, svc, rs
    
            if self._lazy_local_registry is not None:''', '''        if cached_data := self._instantiated.get(svc_type):
                svc, rs = cached_data
                return True, svc, rs
    
            rs = self._get_registered_service(svc_type)
            svc = rs.factory(self) if rs.takes_container else rs.factory()
            return False, svc, rs
    
        def _get_registered_service(
            self, svc_type: _ServiceType
        ) -> RegisteredService:
            """
            Look up svc_type first in the local registry, then in the global one.
            """
            rs: RegisteredService | None = None
            if self._lazy_local_registry is not None:''')
    
    sub('''        if rs is None:
                rs = self.registry.get_registered_service_for(svc_type)
    
            svc = rs.factory(self) if rs.takes_container else rs.factory()
            return False, svc, rs
    ''', '''        if rs is None:
                rs = self.registry.get_registered_service_for(svc_type)
    
            return rs
    ''')
    
    old_aget = s[s.index('''        .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
            """
            rv = []'''):]
    new_aget = '''        It's safe to call concurrently: if multiple tasks ask for a service
            while it's being created, its factory runs only once -- in the task of
            the caller that started it -- and they all get the same instance. If
            the factory fails, they all get its exception. If the caller that
            started it is cancelled, the factory is run again in the task of one of
            the remaining callers.
    
            Raises:
                RecursionError: If services depend on each other in a circle.
    
            .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
    
            .. versionchanged:: 26.3.0
               Concurrent calls share services that are being created instead of
               creating them once per call. This requires *asyncio*. Circular
               dependencies -- including those that are only closed by concurrent
               calls -- now raise a :exc:`RecursionError` immediately.
            """
            rv = []
            for svc_type in svc_types:
                if cached_data := self._instantiated.get(svc_type):
                    rv.append(cached_data[0])
                else:
                    rv.append(await self._aget_uncached(svc_type))
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    
        async def _aget_uncached(self, svc_type: _ServiceType) -> object:
            """
            Wait for a concurrent creation of *svc_type* or create it ourselves.
            """
            parent = _current_creation.get()
            while (creation := self._creating.get(svc_type)) is not None:
                if parent is not None and creation.depends_on(parent):
                    msg = f"Circular dependency on {_full_name(svc_type)}."
                    raise RecursionError(msg)
    
                try:
                    waiter = asyncio.get_running_loop().create_future()
                except RuntimeError:
                    # We can only wait on asyncio. Elsewhere, create our own
                    # instance like we always did.
                    return await self._acreate(svc_type, parent, shared=False)
    
                creation.waiters.append(waiter)
                if parent is not None:
                    parent.deps.append(creation)
                try:
                    await waiter
                finally:
                    if parent is not None:
                        parent.deps.remove(creation)
    
                if creation.error is not None:
                    raise creation.error
                if creation.succeeded:
                    return creation.svc
    
                # The caller that was creating it has been cancelled; try again.
    
            return await self._acreate(svc_type, parent, shared=True)
    
        async def _acreate(
            self,
            svc_type: _ServiceType,
            parent: _Creation | None,
            *,
            shared: bool,
        ) -> object:
            """
            Create *svc_type* in the current task and let concurrent callers wait
            for it if *shared* is True.
            """
            rs = self._get_registered_service(svc_type)
            creation = _Creation()
            if shared:
                self._creating[svc_type] = creation
            if parent is not None:
                parent.deps.append(creation)
            token = _current_creation.set(creation)
            try:
                svc = rs.factory(self) if rs.takes_container else rs.factory()
    
                if rs.enter and isinstance(svc, AbstractAsyncContextManager):
                    self._on_close.append((rs, svc))
                    svc = await svc.__aenter__()
                elif rs.enter and isinstance(svc, AbstractContextManager):
                    self._on_close.append((rs, svc))
                    svc = svc.__enter__()
                # The factory is sync but returned an awaitable or it is async.
                elif isawaitable(svc):
                    # Execute the factory. Until now, we've only created the
                    # awaitable.
                    svc = await svc
    
                    # Factory returned a contextmanager.
                    match svc:
                        case AbstractAsyncContextManager() if rs.enter:
                            self._on_close.append((rs, svc))
                            svc = await svc.__aenter__()
                        case AbstractContextManager() if rs.enter:
                            self._on_close.append((rs, svc))
                            svc = svc.__enter__()
            except Exception as e:
                creation.error = e
                raise
            else:
                self._instantiated[svc_type] = (svc, rs)
                creation.svc = svc
                creation.succeeded = True
    
                return svc
            finally:
                # If neither succeeded nor error are set, a BaseException like
                # asyncio.CancelledError aborted the creation and waiters retry.
                _current_creation.reset(token)
                if parent is not None:
                    parent.deps.remove(creation)
                if shared:
                    del self._creating[svc_type]
                creation.wake_waiters()
    '''
    s = s.replace(old_aget, new_aget)
    p.write_text(s)
    EOF
    git diff --stat && ruff check src && ruff format --check src && mypy src && python -m pytest -q -x 2>&1 | tail -3

Result:

    Exit code 1
     src/svcs/_core.py | 183 ++++++++++++++++++++++++++++++++++++++++++++++++------
     1 file changed, 164 insertions(+), 19 deletions(-)
    C901 `_acreate` is too complex (12 > 10)
        --> src/svcs/_core.py:1288:15
         |
    1286 |         return await self._acreate(svc_type, parent, shared=True)
    1287 |
    1288 |     async def _acreate(
         |               ^^^^^^^^
    1289 |         self,
    1290 |         svc_type: _ServiceType,
         |
    
    Found 1 error.

You've hit your 5-hour limit · resets 2:20am (UTC)
