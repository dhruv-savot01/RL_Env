# svcs-concurrent-aget: run-3

I'll start by exploring the repository.

**Bash**

    command: git log --oneline | head -5 && ls -la && cat .github/CONTRIBUTING.md && ls tests src/svcs && wc -l src/svcs/*.py tests/*.py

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

**Bash**

    command: ls /root/.claude/projects/-app-svcs/memory/ 2>/dev/null && cat /root/.claude/projects/-app-svcs/memory/MEMORY.md 2>/dev/null

Result:

    Exit code 1

**Read**

    file_path: /app/svcs/src/svcs/_core.py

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

    command: head -60 CHANGELOG.md && cat conftest.py && sed -n 1,400p pyproject.toml | grep -n -A30 '\[tool.pytest\|\[tool.coverage' && cat tox.ini | head -60 && cat .python-version-default && python --version

**Bash**

    command: grep -n "aget\|_instantiated\|_lookup\|_on_close" src/svcs/*.py | grep -v "_core.py" ; sed -n 1,80p tests/test_container.py; cat tests/helpers.py; ls tests/integrations; grep -rn "pytest.mark.asyncio\|anyio\|asyncio_mode" tests pyproject.toml | head

Result:

    src/svcs/_autowire.py:226:    :meth:`svcs.Container.aget`, the returned factory is async, and the
    src/svcs/_autowire.py:246:                    resolved = await svcs_container.aget(annotation)
    src/svcs/_autowire.py:256:        # Mirror Container.aget's semantics: context managers take
    src/svcs/aiohttp.py:72:    you can use :func:`svcs_from` and :func:`aget` in other middlewares.
    src/svcs/aiohttp.py:160:async def aget_abstract(request: web.Request, *svc_types: _ServiceType) -> Any:
    src/svcs/aiohttp.py:162:    Same as :meth:`svcs.Container.aget_abstract()`, but uses container from
    src/svcs/aiohttp.py:167:    return await svcs_from(request).aget_abstract(*svc_types)
    src/svcs/aiohttp.py:171:async def aget(request: web.Request, svc_type: TypeFor
    [... 4045 characters omitted ...]
     def close(self):
            self.is_closed = True
    
        async def aclose(self):
            self.is_aclosed = True
    __init__.py
    __pycache__
    test_aiohttp.py
    test_fastapi.py
    test_flask.py
    test_starlette.py
    tests/integrations/test_aiohttp.py:84:@pytest.mark.asyncio
    tests/integrations/test_fastapi.py:20:@pytest.mark.asyncio
    tests/integrations/test_flask.py:148:    @pytest.mark.asyncio
    tests/integrations/test_starlette.py:24:@pytest.mark.asyncio
    tests/integrations/test_starlette.py:110:@pytest.mark.asyncio
    tests/test_autowire.py:518:@pytest.mark.asyncio
    tests/test_autowire.py:788:@pytest.mark.asyncio
    tests/test_container.py:31:    @pytest.mark.asyncio
    tests/test_container.py:79:    @pytest.mark.asyncio
    tests/test_container.py:96:    @pytest.mark.asyncio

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
    [... 5055 characters omitted ...]
    starlette/simple_starlette_app.py
    
    
    # Split combine/report in 2 to avoid excessive "Combined data file ..." output.
    [testenv:coverage-combine]
    base_python_file = .python-version-default
    depends = *-tests*
    package = skip
    dependency_groups = cov
    commands = coverage combine
    
    [testenv:coverage-report]
    base_python_file = .python-version-default
    depends = coverage-combine
    parallel_show_output = true
    package = skip
    dependency_groups = cov
    commands = coverage report
    
    
    [testenv:lint-{ruff,pre-commit}]
    base_python_file = .python-version-default
    dependency_groups = lint
    package = skip
    commands =
        ruff: ruff check --fix --exit-non-zero-on-fix .
        ruff: ruff format --exit-non-zero-on-format .
        pre-commit: prek run --all-files
    3.15
    Python 3.13.18

**Bash**

    command: sed -n 200,268p src/svcs/_autowire.py; cat tests/fake_factories.py; sed -n 80,390p tests/test_container.py; grep -n "RecursionError\|circular\|recurs" -ri tests src docs | head

Result:

            return fn_or_cls(*posargs, **kwargs)
    
        return wrapper
    
    
    # The overloads unwrap the result of coroutine functions. Without them,
    # decorating an async callable would be typed as returning a doubly-wrapped
    # Awaitable[Coroutine[...]] while the wrapper actually awaits it.
    @overload
    def aautowire(
        fn_or_cls: Callable[..., Awaitable[_T]],
    ) -> Callable[[Container], Awaitable[_T]]: ...
    
    
    @overload
    def aautowire(
        fn_or_cls: Callable[..., _T],
    ) -> Callable[[Container], Awaitable[_T]]: ...
    
    
    def aautowire(
        fn_or_cls: Callable[..., object],
    ) -> Callable[[Container], Awaitable[object]]:
        """
        Like :func:`autowire`, but dependencies are resolved with
        :meth:`svcs.Container.aget`, the returned factory is async, and the
    
    [... 12990 characters omitted ...]
    local_factory(Service, Service, ping=None)
    
            assert not container.get_pings()
    grep: tests/__pycache__/test_autowire.cpython-313-pytest-9.2.0.pyc: binary file matches
    tests/test_autowire.py:342:        ends up with a ForwardRef in its signature. With circular imports,
    docs/core-concepts.md:144:If a factory takes a first argument called `svcs_container` or the first argument (of any name) is annotated as being {class}`svcs.Container`, the current container instance is passed into the factory as the first *positional* argument allowing for recursive service acquisition:
    docs/integrations/flask.md:79:- We've found that the necessity to import `get_db` from the place it's defined often leads to **circular imports** and **tight coupling**.

**Bash**

    command: sed -n 1,172p pyproject.toml | sed -n '/tool.ruff/,$p'; python -c "import trio" 2>&1; python -m pytest -q -x 2>&1 | tail -3

Result:

    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import trio
    ModuleNotFoundError: No module named 'trio'
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.49s

**Bash**

    command: sed -n '/tool.ruff/,/^\[tool.pytest/p' pyproject.toml; grep -n "requires-python" pyproject.toml; git status --short; ls benchmarks

Result:

    [tool.ruff]
    src = ["src", "tests", "conftest.py", "docs"]
    line-length = 79
    
    [tool.ruff.lint]
    select = ["ALL"]
    ignore = [
      "A001",    # shadowing is fine
      "ANN",     # Mypy is better at this
      "ARG",     # unused arguments are normal when implementing interfaces
      "COM",     # Formatter takes care of our commas
      "CPY",     # they expect a very specific shape of a copyright notice
      "D",       # We prefer our own docstring style.
      "E501",    # leave line-length enforcement to formatter
      "FBT",     # we have one function that takes one bool; c'mon!
      "FIX",     # Yes, we want XXX as a marker.
      "INP001",  # sometimes we want Python files outside of packages
      "ISC001",  # conflicts with formatter
      "PLR0913", # yes, many arguments, but mo
    [... 367 characters omitted ...]
    "PLR2004", # numbers are fine in tests
      "PT011",   # broad is fine
      "PT012",   # Sometimes we need more than one statement in raises()
      "S101",    # assert
      "SIM300",  # Yoda rocks in asserts
      "TRY002",  # stock exceptions are fine in tests
    ]
    
    "typing_tests/*" = [
      "F841",   # unused variables are fine in type checks
      "F842",   # unused variables are fine in type checks
      "RUF059", # unused variables are fine in type checks
      "SLOT",   # we don't care about slots in type checks
    ]
    
    "docs/examples/*" = ["PERF203", "BLE001"]
    
    [tool.ruff.lint.isort]
    lines-between-types = 1
    lines-after-imports = 2
    known-first-party = [
      "svcs",
      "tests",
      "simple_fastapi_app",
      "simple_starlette_app",
    ]
    17:requires-python = ">=3.10"
    test_bench_core.py

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: # unittest.mock is only needed by get_pings().
    __lazy_modules__ = ["unittest.mock"]
    
    import inspect
    new_string: # unittest.mock is only needed by get_pings().
    # asyncio is only needed if concurrent aget() calls have to wait for each other.
    __lazy_modules__ = ["asyncio", "unittest.mock"]
    
    import asyncio
    import inspect

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     suppress,
    )
    from inspect import (
    new_string:     suppress,
    )
    from contextvars import ContextVar
    from inspect import (

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Next, the creation record and the context variable, placed right before `Container`:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: T1 = TypeVar("T1")
    new_string: _MISSING = object()
    
    
    class _Creation:
        """
        A service that is being created by :meth:`Container.aget`.
    
        Concurrent calls for the same service wait for it instead of running its
        factory again.
        """
    
        __slots__ = ("deps", "error", "svc", "waiters")
    
        def __init__(self) -> None:
            # Creations that we're waiting for -- either because our factory
            # creates them or because it waits for another caller to create them.
            # Together, they form a wait-for graph that never has circles: they
            # are circular dependencies and raise instead.
            self.deps: list[_Creation] = []
            # Futures of the callers that wait for us.
            self.waiters: list[asyncio.Future[None]] = []
            # Our outcome once we're done. If neither is set, the caller that
            # created us went away -- for example, because it was cancelled.
            self.svc: object = _MISSING
            self.error: Exception | None = None
    
        def waits_for(self, other: _Creation) -> bool:
            """
            Check whether we wait for *other*, directly or indirectly.
    
            If so, *other* waiting for us would be a circular dependency.
            """
            todo = [self]
            while todo:
                creation = todo.pop()
                if creation is other:
                    return True
                todo.extend(creation.deps)
    
            return False
    
        def wake_waiters(self) -> None:
            for fut in self.waiters:
                # Cancelled callers might not have had the chance to leave yet.
                if not fut.done():
                    fut.set_result(None)
    
    
    # The creation that the current task is working on.
    #
    # Tasks that a factory starts inherit it, so they're treated as part of the
    # creation, too.
    _current_creation: ContextVar[_Creation | None] = ContextVar(
        "svcs_current_creation", default=None
    )
    
    
    T1 = TypeVar("T1")

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     ] = attrs.Factory(list)
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated
    new_string:     ] = attrs.Factory(list)
        _creating: dict[_ServiceType, _Creation] = attrs.field(
            init=False, factory=dict, eq=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now I'll split the registry lookup out of `_lookup()` so `aget()` can reuse it. `get()` keeps the same behavior:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         rs: RegisteredService | None = None
            if cached_data := self._instantiated.get(svc_type):
                svc, rs = cached_data
                return True, svc, rs
    
            if self._lazy_local_registry is not None:
                with suppress(ServiceNotFoundError):
                    rs = self._lazy_local_registry.get_registered_service_for(
                        svc_type
                    )
    
            if rs is None:
                rs = self.registry.get_registered_service_for(svc_type)
    
            svc = rs.factory(self) if rs.takes_container else rs.factory()
            return False, svc, rs
    new_string:         if cached_data := self._instantiated.get(svc_type):
                svc, rs = cached_data
                return True, svc, rs
    
            rs = self._get_registered_service_for(svc_type)
            svc = rs.factory(self) if rs.takes_container else rs.factory()
            return False, svc, rs
    
        def _get_registered_service_for(
            self, svc_type: _ServiceType
        ) -> RegisteredService:
            """
            Look up svc_type first in our local registry, then in the registry.
            """
            if self._lazy_local_registry is not None:
                with suppress(ServiceNotFoundError):
                    return self._lazy_local_registry.get_registered_service_for(
                        svc_type
                    )
    
            return self.registry.get_registered_service_for(svc_type)

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now `aget()` itself and the two helpers:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
            """
            rv = []
            for svc_type in svc_types:
                cached, svc, rs = self._lookup(svc_type)
                if cached:
                    rv.append(svc)
                    continue
    
                if rs.enter and isinstance(svc, AbstractAsyncContextManager):
    new_string:         .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
    
            .. versionchanged:: 26.3.0
               Concurrent calls that ask the same container for the same service
               now share it: its factory runs once in the task of one of the
               callers, and the others wait for it. If the factory fails, all of
               them get its exception; if the creating caller is cancelled,
               another one takes over.
    
               Circular dependencies -- including those that are only closed by
               concurrent callers -- now raise a :exc:`RecursionError` early
               instead of overflowing the stack or waiting forever.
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
            Get *svc_type* that wasn't cached when we were asked for it.
    
            Create it in the current task -- unless another caller is already
            creating it. Then, wait for it.
            """
            parent = _current_creation.get()
            while True:
                if cached_data := self._instantiated.get(svc_type):
                    return cached_data[0]
    
                creation = self._creating.get(svc_type)
                if creation is None:
                    creation = _Creation()
                    self._creating[svc_type] = creation
                    try:
                        creation.svc = await self._acreate(
                            svc_type, creation, parent
                        )
                    except Exception as e:
                        creation.error = e
                        raise
                    finally:
                        # On cancellation, neither svc nor error are set and the
                        # waiters try again.
                        del self._creating[svc_type]
                        creation.wake_waiters()
    
                    return creation.svc
    
                if parent is not None and creation.waits_for(parent):
                    msg = (
                        f"{_full_name(svc_type)} is part of a circular dependency."
                    )
                    raise RecursionError(msg)
    
                try:
                    loop = asyncio.get_running_loop()
                except RuntimeError:
                    # We only know how to wait on asyncio. Elsewhere, create our
                    # own instance like we always did.
                    return await self._acreate(svc_type, _Creation(), parent)
    
                fut = loop.create_future()
                creation.waiters.append(fut)
                if parent is not None:
                    parent.deps.append(creation)
                try:
                    await fut
                finally:
                    creation.waiters.remove(fut)
                    if parent is not None:
                        parent.deps.remove(creation)
    
                if creation.error is not None:
                    raise creation.error
                if creation.svc is not _MISSING:
                    return creation.svc
    
                # The creating caller went away; try again.
    
        async def _acreate(
            self,
            svc_type: _ServiceType,
            creation: _Creation,
            parent: _Creation | None,
        ) -> object:
            """
            Create *svc_type* in the current task as part of *creation*.
    
            *parent* is the creation that the current task was working on before.
            """
            rs = self._get_registered_service_for(svc_type)
    
            if parent is not None:
                parent.deps.append(creation)
            token = _current_creation.set(creation)
            try:
                svc = rs.factory(self) if rs.takes_container else rs.factory()
    
                if rs.enter and isinstance(svc, AbstractAsyncContextManager):

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1340

Result:

    1340	            elif rs.enter and isinstance(svc, AbstractContextManager):
    1341	                self._on_close.append((rs, svc))
    1342	                svc = svc.__enter__()
    1343	            # _lookup() doesn't handle async factories, so we have to live with
    1344	            # some repetition.
    1345	            elif isawaitable(svc):
    1346	                # Execute the factory. Until now, we've only created the
    1347	                # awaitable.
    1348	                svc = await svc
    1349	
    1350	                # Factory returned a contextmanager.
    1351	                match svc:
    1352	                    case AbstractAsyncContextManager() if rs.enter:
    1353	                        self._on_close.append((rs, svc))
    1354	                        svc = await svc.__aenter__()
    1355	                    case AbstractContextManager() if rs.enter:
    1356	                        self._on_close.append((rs, svc))
    1357	                        svc = svc.__enter__()
    1358	
    1359	            self._instantiated[svc_type] = (svc, rs)
    1360	
    1361	            rv.append(svc)
    1362	
    1363	        if len(rv) == 1:
    1364	            return rv[0]
    1365	
    1366	        return rv
    1367	

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:             # _lookup() doesn't handle async factories, so we have to live with
                # some repetition.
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
    
                self._instantiated[svc_type] = (svc, rs)
    
                rv.append(svc)
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    new_string:             # get() doesn't handle async factories, so we have to live with
                # some repetition.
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
            finally:
                _current_creation.reset(token)
                if parent is not None:
                    parent.deps.remove(creation)
    
            self._instantiated[svc_type] = (svc, rs)
    
            return svc

**Bash**

    command: python -m pytest -q 2>&1 | tail -3; ruff check src; ruff format --check src; mypy src 2>&1 | tail -3

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

Result:

    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.65s
    C901 `_aget_uncached` is too complex (11 > 10)
        --> src/svcs/_core.py:1256:15
         |
    1254 |         return rv
    1255 |
    1256 |     async def _aget_uncached(self, svc_type: _ServiceType) -> object:
         |               ^^^^^^^^^^^^^^
    1257 |         """
    1258 |         Get *svc_type* that wasn't cached when we were asked for it.
         |
    
    Found 1 error.
    8 files already formatted
    Success: no issues found in 8 source files

Ruff's complexity limit is exceeded by one, so I'll move the creating caller's branch into its own method:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:             creation = self._creating.get(svc_type)
                if creation is None:
                    creation = _Creation()
                    self._creating[svc_type] = creation
                    try:
                        creation.svc = await self._acreate(
                            svc_type, creation, parent
                        )
                    except Exception as e:
                        creation.error = e
                        raise
                    finally:
                        # On cancellation, neither svc nor error are set and the
                        # waiters try again.
                        del self._creating[svc_type]
                        creation.wake_waiters()
    
                    return creation.svc
    
                if parent
    new_string:             creation = self._creating.get(svc_type)
                if creation is None:
                    return await self._acreate_shared(svc_type, parent)
    
                if parent

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:             # The creating caller went away; try again.
    
        async def _acreate(
    new_string:             # The creating caller went away; try again.
    
        async def _acreate_shared(
            self, svc_type: _ServiceType, parent: _Creation | None
        ) -> object:
            """
            Create *svc_type* in the current task and share it with everyone who
            asks for it in the meantime.
            """
            creation = _Creation()
            self._creating[svc_type] = creation
            try:
                creation.svc = await self._acreate(svc_type, creation, parent)
            except Exception as e:
                creation.error = e
                raise
            finally:
                # On cancellation, neither svc nor error are set and the waiters
                # try again.
                del self._creating[svc_type]
                creation.wake_waiters()
    
            return creation.svc
    
        async def _acreate(

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

**Bash**

    command: python -m pytest -q 2>&1 | tail -2; ruff check src; ruff format --check src; mypy src 2>&1 | tail -1

Result:

    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.50s
    All checks passed!
    8 files already formatted
    Success: no issues found in 8 source files

The implementation passes the existing tests, `ruff`, and `mypy`. Next I'll write the tests, starting with the available fake service types:

**Bash**

    command: cat tests/ifaces.py; sed -n 1,40p tests/fake_services.py

Result:

    # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Interfaces used throughout the tests. They're dataclasses so they have a
    predictable repr.
    """
    
    import dataclasses
    
    from typing import Protocol, runtime_checkable
    
    
    @runtime_checkable
    class Interface(Protocol):
        pass
    
    
    @dataclasses.dataclass
    class Service:
        pass
    
    
    @dataclasses.dataclass
    class AnotherService:
        pass
    
    
    @dataclasses.dataclass
    class YetAnotherService:
        pass
    
    
    @dataclasses.dataclass
    class UnregisteredService:
        pass
    # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    from dataclasses import InitVar, dataclass
    
    from tests.ifaces import (
        AnotherService,
        Service,
        UnregisteredService,
        YetAnotherService,
    )
    
    
    @dataclass
    class SingleService:
        svc: Service
    
    
    @dataclass
    class MultipleServices:
        svc: Service
        another: AnotherService
    
    
    @dataclass
    class KeywordArgWithDefault:
        svc: Service
        optional: UnregisteredService | None = None
    
    
    @dataclass(init=False)
    class PositionalOnlyArgWithDefault:
        svc: Service
        optional: UnregisteredService | None
    
        def __init__(
            self,
            svc: Service,
            optional: UnregisteredService | None = None,

**Write**

    file_path: /app/svcs/tests/test_container_concurrency.py
    content: # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Tests for concurrent calls to svcs.Container.aget().
    """
    
    import asyncio
    import contextvars
    
    from contextlib import asynccontextmanager, contextmanager
    
    import pytest
    
    import svcs
    
    from .ifaces import AnotherService, Service, YetAnotherService
    
    
    # Generous upper bound for tests that would hang if circles weren't detected.
    TIMEOUT = 5
    
    
    async def settle():
        """
        Let all other tasks run until they're blocked.
        """
        for _ in range(10):
            await asyncio.sleep(0)
    
    
    class Suspend:
        """
        Suspend the coroutine once without needing an event loop.
        """
    
        def __await__(self):
            yield
    
    
    class Recorder:
        """
        Records how often a factory created a service and cleaned it up.
    
        Factories wait for *gate* before creating the service.
        """
    
        def __init__(self):
            self.gate = asyncio.Event()
            self.created = []
            self.closed = 0
    
        def create(self):
            svc = Service()
            self.created.append(svc)
            return svc
    
    
    def sync_function(rec):
        def factory():
            return rec.create()
    
        return factory
    
    
    def sync_generator(rec):
        def factory():
            yield rec.create()
            rec.closed += 1
    
        return factory
    
    
    def sync_function_returning_awaitable(rec):
        async def create():
            await rec.gate.wait()
            return rec.create()
    
        def factory():
            return create()
    
        return factory
    
    
    def async_function(rec):
        async def factory():
            await rec.gate.wait()
            return rec.create()
    
        return factory
    
    
    def async_generator(rec):
        async def factory():
            await rec.gate.wait()
            yield rec.create()
            rec.closed += 1
    
        return factory
    
    
    def async_function_returning_cm(rec):
        @contextmanager
        def cm():
            yield rec.create()
            rec.closed += 1
    
        async def factory():
            await rec.gate.wait()
            return cm()
    
        return factory
    
    
    def async_function_returning_async_cm(rec):
        @asynccontextmanager
        async def cm():
            await rec.gate.wait()
            yield rec.create()
            rec.closed += 1
    
        async def factory():
            return cm()
    
        return factory
    
    
    @pytest.fixture(name="rec")
    def _rec():
        return Recorder()
    
    
    @pytest.mark.asyncio
    class TestSharing:
        @pytest.mark.parametrize(
            ("make_factory", "has_cleanup"),
            [
                (sync_function, False),
                (sync_generator, True),
                (sync_function_returning_awaitable, False),
                (async_function, False),
                (async_generator, True),
                (async_function_returning_cm, True),
                (async_function_returning_async_cm, True),
            ],
        )
        async def test_concurrent_callers_share_service(
            self, registry, container, rec, make_factory, has_cleanup
        ):
            """
            If several tasks ask for the same service while it's being created,
            the factory runs once, everybody gets the same instance, and it's
            cleaned up once.
            """
            registry.register_factory(Service, make_factory(rec))
    
            async with container:
                tasks = [
                    asyncio.create_task(container.aget(Service)) for _ in range(3)
                ]
                await settle()
                rec.gate.set()
                svcs_ = await asyncio.gather(*tasks)
    
                assert 1 == len(rec.created)
                assert all(svc is rec.created[0] for svc in svcs_)
                assert rec.created[0] is await container.aget(Service)
    
            assert int(has_cleanup) == rec.closed
    
        async def test_local_factory(self, container, rec):
            """
            Services from container-local factories are shared, too.
            """
            container.register_local_factory(Service, async_generator(rec))
    
            async with container:
                tasks = [
                    asyncio.create_task(container.aget(Service)) for _ in range(2)
                ]
                await settle()
                rec.gate.set()
                svc1, svc2 = await asyncio.gather(*tasks)
    
                assert 1 == len(rec.created)
                assert svc1 is svc2
    
            assert 1 == rec.closed
    
        async def test_dependency_of_other_factory(self, registry, container, rec):
            """
            If a factory acquires a service that another task is asking for at the
            same time, both share it.
            """
            registry.register_factory(Service, async_function(rec))
    
            async def another_factory(svcs_container):
                return [await svcs_container.aget(Service)]
    
            registry.register_factory(AnotherService, another_factory)
    
            t1 = asyncio.create_task(container.aget(AnotherService))
            t2 = asyncio.create_task(container.aget(Service))
            await settle()
            rec.gate.set()
            another, svc = await asyncio.gather(t1, t2)
    
            assert 1 == len(rec.created)
            assert [svc] == another
            assert svc is another[0]
    
        async def test_factory_runs_in_task_of_caller(
            self, registry, container, rec
        ):
            """
            The factory runs in the task of the caller that started the creation,
            so context variables that it sets are visible to that caller.
            """
            var = contextvars.ContextVar("var", default=None)
            tasks = []
    
            async def factory():
                tasks.append(asyncio.current_task())
                var.set("set by factory")
                await rec.gate.wait()
                return rec.create()
    
            registry.register_factory(Service, factory)
    
            async def call():
                return await container.aget(Service), var.get()
    
            t1 = asyncio.create_task(call())
            await settle()
            t2 = asyncio.create_task(call())
            await settle()
            rec.gate.set()
            (svc1, var1), (svc2, var2) = await asyncio.gather(t1, t2)
    
            assert [t1] == tasks
            assert svc1 is svc2
            assert "set by factory" == var1
            assert None is var2
    
        async def test_slow_service_does_not_block_others(
            self, registry, container, rec
        ):
            """
            While a service is being created, unrelated and already created
            services can be acquired without waiting for it.
            """
            registry.register_factory(Service, async_function(rec))
            registry.register_value(AnotherService, AnotherService())
    
            async def yet_another_factory():
                await asyncio.sleep(0)
                return YetAnotherService()
    
            registry.register_factory(YetAnotherService, yet_another_factory)
            another = await container.aget(AnotherService)
    
            tasks = [
                asyncio.create_task(container.aget(Service)) for _ in range(2)
            ]
            await settle()
    
            assert another is await container.aget(AnotherService)
            assert YetAnotherService() == await container.aget(YetAnotherService)
            assert not any(t.done() for t in tasks)
    
            rec.gate.set()
            svc1, svc2 = await asyncio.gather(*tasks)
    
            assert svc1 is svc2
    
    
    @pytest.mark.asyncio
    class TestFailures:
        async def test_waiters_get_exception(self, registry, container, rec):
            """
            If the creation fails, every waiting caller gets the exception without
            running the factory again. The failure isn't remembered, so the next
            call tries again.
            """
            exc = ValueError("boom")
    
            async def factory():
                rec.create()
                await rec.gate.wait()
                if len(rec.created) == 1:
                    raise exc
                return rec.created[-1]
    
            registry.register_factory(Service, factory)
    
            tasks = [
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            ]
            await settle()
            rec.gate.set()
            results = await asyncio.gather(*tasks, return_exceptions=True)
    
            assert all(r is exc for r in results)
            assert 1 == len(rec.created)
            assert Service not in container
    
            svc = await container.aget(Service)
    
            assert 2 == len(rec.created)
            assert rec.created[1] is svc
    
    
    @pytest.mark.asyncio
    class TestCancellation:
        async def test_cancel_waiter(self, registry, container, rec):
            """
            Cancelling a waiting caller doesn't affect the others.
            """
            registry.register_factory(Service, async_function(rec))
    
            t1, t2, t3 = (
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            )
            await settle()
            t2.cancel()
            await settle()
            rec.gate.set()
            svc1, svc3 = await asyncio.gather(t1, t3)
    
            assert t2.cancelled()
            assert svc1 is svc3
            assert 1 == len(rec.created)
    
        async def test_cancel_waiter_while_creation_finishes(
            self, registry, container, rec
        ):
            """
            If a waiting caller is cancelled while the creation finishes, the
            caller is cancelled and the creating caller still gets the service.
            """
            registry.register_factory(Service, async_function(rec))
    
            t1 = asyncio.create_task(container.aget(Service))
            t2 = asyncio.create_task(container.aget(Service))
            await settle()
    
            # t1 resumes and finishes the creation before t2 notices that it's
            # been cancelled.
            rec.gate.set()
            t2.cancel()
    
            assert rec.created[0] is await t1
            with pytest.raises(asyncio.CancelledError):
                await t2
    
        async def test_cancel_creator(self, registry, container, rec):
            """
            If the caller that started the creation is cancelled, the factory runs
            again in the task of one of the waiting callers, and all of them share
            the result.
            """
            tasks = []
    
            async def factory():
                tasks.append(asyncio.current_task())
                await rec.gate.wait()
                yield rec.create()
                rec.closed += 1
    
            registry.register_factory(Service, factory)
    
            async with container:
                t1, t2, t3 = (
                    asyncio.create_task(container.aget(Service)) for _ in range(3)
                )
                await settle()
                t1.cancel()
                await settle()
    
                assert t1.cancelled()
                assert [t1, t2] == tasks
    
                rec.gate.set()
                svc2, svc3 = await asyncio.gather(t2, t3)
    
                assert svc2 is svc3
                assert [svc2] == rec.created
    
            assert 1 == rec.closed
    
        async def test_cancel_creator_one_takes_over(
            self, registry, container, rec
        ):
            """
            If the creating caller is cancelled and the factory doesn't have to
            wait the second time, only one of the waiting callers runs it.
            """
            registry.register_factory(Service, async_function(rec))
    
            t1, t2, t3 = (
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            )
            await settle()
            t1.cancel()
            rec.gate.set()
            svc2, svc3 = await asyncio.gather(t2, t3)
    
            assert t1.cancelled()
            assert svc2 is svc3
            assert [svc2] == rec.created
    
        async def test_cancel_all(self, registry, container, rec):
            """
            If all callers are cancelled, nothing keeps running and the container
            stays usable.
            """
            registry.register_factory(Service, async_function(rec))
    
            tasks = [
                asyncio.create_task(container.aget(Service)) for _ in range(2)
            ]
            await settle()
            for t in tasks:
                t.cancel()
            await settle()
    
            assert all(t.cancelled() for t in tasks)
            assert {asyncio.current_task()} == asyncio.all_tasks()
            assert Service not in container
    
            rec.gate.set()
    
            assert rec.created == [await container.aget(Service)]
    
    
    @pytest.mark.asyncio
    class TestCircularDependencies:
        async def test_direct(self, registry, container):
            """
            A service that needs itself raises a RecursionError.
            """
    
            async def factory(svcs_container):
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
    
            with pytest.raises(
                RecursionError,
                match=r"^tests\.ifaces\.Service is part of a circular dependency\.$",
            ):
                await container.aget(Service)
    
            registry.register_value(Service, Service())
    
            assert Service() == await container.aget(Service)
    
        async def test_indirect(self, registry, container):
            """
            Services that need each other raise a RecursionError.
            """
    
            async def service_factory(svcs_container):
                await asyncio.sleep(0)
                return await svcs_container.aget(AnotherService)
    
            async def another_factory(svcs_container):
                await asyncio.sleep(0)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, another_factory)
    
            with pytest.raises(RecursionError, match="circular dependency"):
                await container.aget(Service)
    
        async def test_closed_by_concurrent_callers(self, registry, container):
            """
            If one task creates a service that needs a service that another task
            creates which needs the first service, all calls raise instead of
            waiting for each other forever.
            """
    
            async def service_factory(svcs_container):
                await asyncio.sleep(0)
                return await svcs_container.aget(AnotherService)
    
            async def another_factory(svcs_container):
                await asyncio.sleep(0)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, another_factory)
    
            results = await asyncio.wait_for(
                asyncio.gather(
                    container.aget(Service),
                    container.aget(AnotherService),
                    return_exceptions=True,
                ),
                TIMEOUT,
            )
    
            assert 2 == len(results)
            for r in results:
                assert isinstance(r, RecursionError)
                assert "circular dependency" in str(r)
    
        async def test_closed_by_tasks_of_factory(self, registry, container):
            """
            If a factory waits for tasks that need the service that the factory
            creates, the tasks raise instead of waiting forever.
            """
    
            async def factory(svcs_container):
                return await asyncio.gather(svcs_container.aget(Service))
    
            registry.register_factory(Service, factory)
    
            with pytest.raises(RecursionError, match="circular dependency"):
                await asyncio.wait_for(container.aget(Service), TIMEOUT)
    
        async def test_shared_dependency_of_concurrent_callers(
            self, registry, container, rec
        ):
            """
            Services that are created concurrently and share a dependency aren't
            circular. The dependency is created once.
            """
            registry.register_factory(Service, async_function(rec))
    
            async def another_factory(svcs_container):
                return ["another", await svcs_container.aget(Service)]
    
            async def yet_another_factory(svcs_container):
                return ["yet another", await svcs_container.aget(Service)]
    
            registry.register_factory(AnotherService, another_factory)
            registry.register_factory(YetAnotherService, yet_another_factory)
    
            tasks = [
                asyncio.create_task(container.aget(AnotherService)),
                asyncio.create_task(container.aget(YetAnotherService)),
            ]
            await settle()
            rec.gate.set()
            another, yet_another = await asyncio.gather(*tasks)
    
            assert [rec.created[0]] == rec.created
            assert ["another", rec.created[0]] == another
            assert ["yet another", rec.created[0]] == yet_another
    
        async def test_shared_dependency_within_factory(
            self, registry, container, rec
        ):
            """
            A factory can acquire services that share a dependency concurrently.
            """
            registry.register_factory(Service, async_function(rec))
    
            async def another_factory(svcs_container):
                return await svcs_container.aget(Service)
    
            async def yet_another_factory(svcs_container):
                await asyncio.sleep(0)
                return await svcs_container.aget(Service)
    
            async def int_factory(svcs_container):
                return await asyncio.gather(
                    svcs_container.aget(AnotherService),
                    svcs_container.aget(YetAnotherService),
                )
    
            registry.register_factory(AnotherService, another_factory)
            registry.register_factory(YetAnotherService, yet_another_factory)
            registry.register_factory(int, int_factory)
    
            t = asyncio.create_task(container.aget(int))
            await settle()
            rec.gate.set()
            another, yet_another = await t
    
            assert [another] == rec.created
            assert another is yet_another
    
    
    class TestWithoutAsyncio:
        def test_single_caller(self, registry, container):
            """
            Without concurrent callers, aget() doesn't need an asyncio event loop.
            """
    
            async def factory():
                await Suspend()
                return Service()
    
            registry.register_factory(Service, factory)
    
            coro = container.aget(Service)
            coro.send(None)
            with pytest.raises(StopIteration) as ei:
                coro.send(None)
    
            assert ei.value.value is container.get(Service)
    
        def test_concurrent_callers(self, registry, container):
            """
            Without an asyncio event loop, concurrent callers can't wait for each
            other and create their own instances.
            """
            created = []
    
            async def factory():
                await Suspend()
                created.append(Service())
                return created[-1]
    
            registry.register_factory(Service, factory)
    
            coro1 = container.aget(Service)
            coro2 = container.aget(Service)
            coro1.send(None)
            coro2.send(None)
            with pytest.raises(StopIteration) as ei1:
                coro1.send(None)
            with pytest.raises(StopIteration) as ei2:
                coro2.send(None)
    
            assert created == [ei1.value.value, ei2.value.value]
            assert created[0] is not created[1]

**Bash**

    command: python -m pytest -q tests/test_container_concurrency.py 2>&1 | tail -30

Result:

    File created successfully at: /app/svcs/tests/test_container_concurrency.py (file state is current in your context — no need to Read it back)

Result:

    svc_type = <class 'tests.ifaces.Service'>
    
        async def _aget_uncached(self, svc_type: _ServiceType) -> object:
            """
            Get *svc_type* that wasn't cached when we were asked for it.
        
            Create it in the current task -- unless another caller is already
            creating it. Then, wait for it.
            """
            parent = _current_creation.get()
            while True:
                if cached_data := self._instantiated.get(svc_type):
                    return cached_data[0]
        
                creation = self._creating.get(svc_type)
                if creation is None:
                    return await self._acreate_shared(svc_type, parent)
        
                if parent is not None and creation.waits_for(parent):
                    msg = (
                        f"{_full_name(svc_type)} is part of a circular dependency."
                    )
    >               raise RecursionError(msg)
    E               RecursionError: tests.ifaces.Service is part of a circular dependency.
    
    src/svcs/_core.py:1276: RecursionError
    =========================== short test summary info ============================
    FAILED tests/test_container_concurrency.py::TestCancellation::test_cancel_waiter_while_creation_finishes
    FAILED tests/test_container_concurrency.py::TestWithoutAsyncio::test_concurrent_callers
    2 failed, 23 passed in 0.14s

**Bash**

    command: python -m pytest -q tests/test_container_concurrency.py -k while_creation 2>&1 | grep -E "Error|assert|^E" | head -20

Result:

    >       assert rec.created[0] is await t1
    E       IndexError: list index out of range
    tests/test_container_concurrency.py:353: IndexError

That one is also a test bug: `rec.created[0]` gets evaluated before `await t1`. Fixing both:

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_container_concurrency.py
    old_string:         rec.gate.set()
            t2.cancel()
    
            assert rec.created[0] is await t1
            with pytest.raises(asyncio.CancelledError):
    new_string:         rec.gate.set()
            t2.cancel()
            svc = await t1
    
            assert [svc] == rec.created
            with pytest.raises(asyncio.CancelledError):

Result:

    The file /app/svcs/tests/test_container_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_container_concurrency.py
    old_string:         registry.register_factory(Service, factory)
    
            coro1 = container.aget(Service)
            coro2 = container.aget(Service)
            coro1.send(None)
            coro2.send(None)
            with pytest.raises(StopIteration) as ei1:
                coro1.send(None)
            with pytest.raises(StopIteration) as ei2:
                coro2.send(None)
    new_string:         registry.register_factory(Service, factory)
    
            # Like tasks, each coroutine runs in its own context.
            ctx1 = contextvars.copy_context()
            ctx2 = contextvars.copy_context()
            coro1 = container.aget(Service)
            coro2 = container.aget(Service)
            ctx1.run(coro1.send, None)
            ctx2.run(coro2.send, None)
            with pytest.raises(StopIteration) as ei1:
                ctx1.run(coro1.send, None)
            with pytest.raises(StopIteration) as ei2:
                ctx2.run(coro2.send, None)

Result:

    The file /app/svcs/tests/test_container_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Bash**

    command: python -m pytest -q tests/test_container_concurrency.py 2>&1 | tail -3; coverage erase; coverage run -m pytest -q 2>&1 | tail -2; coverage combine -q; coverage report 2>&1 | tail -8

Result:

    .........................                                                [100%]
    25 passed in 0.10s
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    232 passed, 1 skipped in 0.93s
    src/svcs/__init__.py        21      5      2      1    74%   33-38
    src/svcs/_autowire.py       90      2     36      2    97%   24, 112
    src/svcs/_core.py          350      1    102      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2449     18    186      4    99%
    
    21 files skipped due to complete coverage.

**Bash**

    command: git stash push src -q && timeout 120 python -m pytest -q -p no:cacheprovider tests/test_container_concurrency.py 2>&1 | grep -E "PASSED|FAILED|passed|failed|ERROR" ; git stash pop -q && git status --short

Result:

    Command did not complete within its 120s timeout and was moved to the background (ID: b32ntsho9). Output is being written to: /tmp/claude-0/-app-svcs/24a2f100-878e-4bec-91b2-bbdf75447d41/tasks/b32ntsho9.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.

**Bash**

    command: sleep 100; cat /tmp/claude-0/-app-svcs/24a2f100-878e-4bec-91b2-bbdf75447d41/tasks/b32ntsho9.output; git status --short; git stash list

Result:

    <tool_use_error>Blocked: sleep 100 followed by: cat /tmp/claude-0/-app-svcs/24a2f100-878e-4bec-91b2-bbdf75447d41/tasks/b32ntsho9.output git status --short git stash list. To wait for a condition, use Monitor with an until-loop (e.g. `until <check>; do sleep 2; done`). To wait for a command you started, use run_in_background: true. Do not chain shorter sleeps to work around this block.</tool_use_error>

**Bash**

    command: cat /tmp/claude-0/-app-svcs/24a2f100-878e-4bec-91b2-bbdf75447d41/tasks/b32ntsho9.output; git status --short; git stash list; grep -c "_Creation" src/svcs/_core.py

Result:

    Terminated
     M src/svcs/_core.py
    ?? tests/test_container_concurrency.py
    
    [exited with code 0]
     M src/svcs/_core.py
    ?? tests/test_container_concurrency.py
    10

**Bash**

    command: cd /tmp && rm -rf /tmp/svcs-old && git -C /app/svcs worktree add -q /tmp/svcs-old HEAD && cp /app/svcs/tests/test_container_concurrency.py /tmp/svcs-old/tests/ && cd /tmp/svcs-old && PYTHONPATH=src python -c "import svcs; print(svcs.__file__)" && for t in $(PYTHONPATH=src python -m pytest -q --collect-only -p no:cacheprovider tests/test_container_concurrency.py 2>/dev/null | grep ::); do r=$(PYTHONPATH=src timeout 20 python -m pytest -q -p no:cacheprovider "$t" 2>&1 | tail -1); echo "$t => ${r:-HANG/TIMEOUT}"; done
    timeout: 600000

Result:

    /tmp/svcs-old/src/svcs/__init__.py
    tests/test_container_concurrency.py::TestSharing::test_concurrent_callers_share_service[sync_function-False] => 1 passed in 0.02s
    tests/test_container_concurrency.py::TestSharing::test_concurrent_callers_share_service[sync_generator-True] => 1 passed in 0.03s
    tests/test_container_concurrency.py::TestSharing::test_concurrent_callers_share_service[sync_function_returning_awaitable-False] => 1 failed in 0.03s
    tests/test_container_concurrency.py::TestSharing::test_concurrent_callers_share_service[async_function-False] => 1 failed in 0.04s
    tests/test_container_concurrency.py::TestSharing::test_concurrent_callers_share_service[async_generator-True] => 1 failed in 0.04s
    tests/test_container_concurrency.py::TestSh
    [... 1428 characters omitted ...]
    es::test_indirect => 1 failed in 0.04s
    tests/test_container_concurrency.py::TestCircularDependencies::test_closed_by_concurrent_callers => 1 failed in 0.05s
    tests/test_container_concurrency.py::TestCircularDependencies::test_closed_by_tasks_of_factory => HANG/TIMEOUT
    tests/test_container_concurrency.py::TestCircularDependencies::test_shared_dependency_of_concurrent_callers => 1 failed in 0.03s
    tests/test_container_concurrency.py::TestCircularDependencies::test_shared_dependency_within_factory => 1 failed in 0.03s
    tests/test_container_concurrency.py::TestWithoutAsyncio::test_single_caller => 1 passed in 0.02s
    tests/test_container_concurrency.py::TestWithoutAsyncio::test_concurrent_callers => 1 passed in 0.02s
    Shell cwd was reset to /app/svcs

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_container_concurrency.py
    old_string:         creates, the tasks raise instead of waiting forever.
            """
    
            async def factory(svcs_container):
                return await asyncio.gather(svcs_container.aget(Service))
    new_string:         creates, the tasks raise instead of waiting forever.
            """
            calls = 0
    
            async def factory(svcs_container):
                nonlocal calls
                calls += 1
                if calls > 1:
                    # Otherwise, we'd start new tasks forever.
                    pytest.fail("Factory ran again.")
    
                return await asyncio.gather(svcs_container.aget(Service))

**Bash**

    command: cp /app/svcs/tests/test_container_concurrency.py /tmp/svcs-old/tests/ && cd /tmp/svcs-old && PYTHONPATH=src timeout 60 python -m pytest -q -p no:cacheprovider tests/test_container_concurrency.py 2>&1 | tail -1; cd /app/svcs && git worktree remove --force /tmp/svcs-old && git worktree prune && git worktree list

Result:

    The file /app/svcs/tests/test_container_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

Result:

    19 failed, 6 passed in 0.31s
    /app/svcs  33b03a4 [main]

Against the old code, all 25 tests now finish in 0.3s: 19 fail and nothing hangs. The temporary worktree is removed. Next, the changelog entry:

**Edit**

    replace_all: False
    file_path: /app/svcs/CHANGELOG.md
    old_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    new_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    
    - `svcs.Container.aget()` is now safe to call concurrently on *asyncio*.
      If several tasks ask the same container for the same service while it's being created -- for example, using `asyncio.gather()` -- its factory runs once in the task of one of the callers and everybody gets the same instance.
      If the creation fails, all waiting callers get the exception.
      If the creating caller is cancelled, one of the waiting callers takes over.
    
      Circular dependencies -- including those that are only closed by concurrent callers -- now raise a `RecursionError` early instead of overflowing the stack or waiting forever.

Result:

    The file /app/svcs/CHANGELOG.md has been updated successfully.

**Bash**

    command: ruff check . && ruff format --check . && mypy src | tail -1 && for i in 1 2 3; do python -m pytest -q -p no:cacheprovider 2>&1 | tail -1; done; python -m pytest -q -p no:cacheprovider -W error tests/test_container_concurrency.py 2>&1 | tail -1; coverage erase; coverage run -m pytest -q -p no:cacheprovider 2>&1 | tail -1; coverage combine -q; coverage report 2>&1 | tail -7; coverage erase

Result:

    F401 [*] `svcs` imported but unused
      --> tests/test_container_concurrency.py:16:8
       |
    14 | import pytest
    15 |
    16 | import svcs
       |        ^^^^
    17 |
    18 | from .ifaces import AnotherService, Service, YetAnotherService
       |
    help: Remove unused import: `svcs`
       |
    15 |
       - import svcs
    16 |
       |
    
    Found 1 error.
    [*] 1 fixable with `--fix`.
    25 passed in 0.10s
    232 passed, 1 skipped in 0.91s
    src/svcs/_autowire.py       90      2     36      2    97%   24, 112
    src/svcs/_core.py          350      1    102      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2452     18    186      4    99%
    
    21 files skipped due to complete coverage.

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_container_concurrency.py
    old_string: import pytest
    
    import svcs
    
    from .ifaces
    new_string: import pytest
    
    from .ifaces

**Bash**

    command: ruff check . && ruff format --check . && mypy src | tail -1 && for i in 1 2 3; do python -m pytest -q -p no:cacheprovider 2>&1 | tail -1; done; python -m pytest -q -p no:cacheprovider -W error tests/test_container_concurrency.py 2>&1 | tail -1; python -m pytest -q -p no:cacheprovider src/svcs/_core.py 2>&1 | tail -1; git stash list; git status --short

Result:

    The file /app/svcs/tests/test_container_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

Result:

    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    232 passed, 1 skipped in 0.56s
    232 passed, 1 skipped in 0.52s
    232 passed, 1 skipped in 0.53s
    25 passed in 0.06s
    10 passed in 0.03s
     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_container_concurrency.py

**Grep**

    pattern: concurren|gather|thread-safe|race
    path: /app/svcs/docs
    -i: True
    output_mode: content

**Bash**

    command: git diff src

Result:

    diff --git a/src/svcs/_core.py b/src/svcs/_core.py
    index f1626df..f45249d 100644
    --- a/src/svcs/_core.py
    +++ b/src/svcs/_core.py
    @@ -6,8 +6,10 @@ from __future__ import annotations
     
     
     # unittest.mock is only needed by get_pings().
    -__lazy_modules__ = ["unittest.mock"]
    +# asyncio is only needed if concurrent aget() calls have to wait for each other.
    +__lazy_modules__ = ["asyncio", "unittest.mock"]
     
    +import asyncio
     import inspect
     import logging
     import sys
    @@ -21,6 +23,7 @@ from contextlib import (
         contextmanager,
         suppress,
     )
    +from contextvars import ContextVar
     from inspect import (
         isasyncgenfunction,
         isawaitable,
    @@ -561,6 +564,63 @@ def _takes_container(factory: Callable) -> bool:
         )
     
     
    +_MISSING = object()
    
    [... 8336 characters omitted ...]
    so we have to live with
                 # some repetition.
                 elif isawaitable(svc):
                     # Execute the factory. Until now, we've only created the
    @@ -1190,12 +1362,11 @@ class Container:
                         case AbstractContextManager() if rs.enter:
                             self._on_close.append((rs, svc))
                             svc = svc.__enter__()
    +        finally:
    +            _current_creation.reset(token)
    +            if parent is not None:
    +                parent.deps.remove(creation)
     
    -            self._instantiated[svc_type] = (svc, rs)
    -
    -            rv.append(svc)
    -
    -        if len(rv) == 1:
    -            return rv[0]
    +        self._instantiated[svc_type] = (svc, rs)
     
    -        return rv
    +        return svc

Result:

    docs/core-concepts.md:340:If you are confused about where a particular factory for a type has been defined, *svcs* logs every registration at debug level along with a stack trace.
    docs/examples/fastapi/test_simple_fastapi_app.py:20:    Database errors are handled gracefully.
    docs/examples/starlette/test_simple_starlette_app.py:20:    Database errors are handled gracefully.

The diff reads as intended. Two last checks: that the long comment line fits the 79-character limit, and that the benchmarks still run.

**Bash**

    command: awk 'length > 79 {print FILENAME":"FNR": "length}' src/svcs/_core.py tests/test_container_concurrency.py; python -m pytest -q -p no:cacheprovider benchmarks 2>&1 | tail -2; git diff CHANGELOG.md | head -30

Result:

    src/svcs/_core.py:9: 80
    src/svcs/_core.py:57: 116
    src/svcs/_core.py:139: 82
    src/svcs/_core.py:358: 80
    tests/test_container_concurrency.py:450: 81
    ERROR benchmarks/test_bench_core.py::test_aautowire
    12 errors in 0.02s
    diff --git a/CHANGELOG.md b/CHANGELOG.md
    index fd6b7d2..f493153 100644
    --- a/CHANGELOG.md
    +++ b/CHANGELOG.md
    @@ -21,6 +21,13 @@ You can find our backwards-compatibility policy [here](https://github.com/hynek/
       Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
       [#195](https://github.com/hynek/svcs/pull/195)
     
    +- `svcs.Container.aget()` is now safe to call concurrently on *asyncio*.
    +  If several tasks ask the same container for the same service while it's being created -- for example, using `asyncio.gather()` -- its factory runs once in the task of one of the callers and everybody gets the same instance.
    +  If the creation fails, all waiting callers get the exception.
    +  If the creating caller is cancelled, one of the waiting callers takes over.
    +
    +  Circular dependencies -- including those that are only closed by concurrent callers -- now raise a `RecursionError` early instead of overflowing the stack or waiting forever.
    +
     
     ## [26.2.0](https://github.com/hynek/svcs/compare/26.1.0...26.2.0) - 2026-08-24

**Bash**

    command: python -m pytest -q -p no:cacheprovider benchmarks 2>&1 | grep -m3 -E "^E |fixture"; git stash -q && python -m pytest -q -p no:cacheprovider benchmarks 2>&1 | tail -1; git stash pop -q; git status --short

Result:

    E       fixture 'benchmark' not found
    >       available fixtures: _asyncio_loop_factory, _class_scoped_runner, _function_scoped_runner, _module_scoped_runner, _package_scoped_runner, _session_scoped_runner, anyio_backend, anyio_backend_name, anyio_backend_options, capfd, capfdbinary, caplog, capsys, capsysbinary, capteesys, close_me, container, doctest_namespace, event_loop, event_loop_policy, free_tcp_port, free_tcp_port_factory, free_udp_port, free_udp_port_factory, monkeypatch, platformdirs_isolated, pytestconfig, record_property, record_testsuite_property, record_xml_attribute, recwarn, registry, rs, subtests, svc, tmp_path, tmp_path_factory, tmpdir, tmpdir_factory, unused_tcp_port, unused_tcp_port_factory, unused_udp_port, unused_udp_port_factory
    >       use 'pytest --fixtures [testpath]' for help on them.
    12 errors in 0.02s
     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_container_concurrency.py

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: # asyncio is only needed if concurrent aget() calls have to wait for each other.
    new_string: # asyncio is only needed if concurrent aget() calls wait for each other.

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)

**Read**

    file_path: /app/svcs/tests/test_container_concurrency.py
    offset: 444
    limit: 10

Result:

    444	            return await svcs_container.aget(Service)
    445	
    446	        registry.register_factory(Service, factory)
    447	
    448	        with pytest.raises(
    449	            RecursionError,
    450	            match=r"^tests\.ifaces\.Service is part of a circular dependency\.$",
    451	        ):
    452	            await container.aget(Service)
    453	

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_container_concurrency.py
    old_string:             match=r"^tests\.ifaces\.Service is part of a circular dependency\.$",
    new_string:             match=r"^tests\.ifaces\.Service is part of a circular dependency",

Result:

    The file /app/svcs/tests/test_container_concurrency.py has been updated successfully.

**Bash**

    command: ruff check . && ruff format --check . && mypy src | tail -1 && coverage erase && coverage run -m pytest -q -p no:cacheprovider 2>&1 | tail -1 && coverage combine -q && coverage report 2>&1 | tail -6; coverage erase; git status --short

Result:

    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    232 passed, 1 skipped in 1.02s
    src/svcs/_core.py          350      1    102      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2451     18    186      4    99%
    
    21 files skipped due to complete coverage.
     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_container_concurrency.py

Concurrent `aget()` calls now share the service: the factory runs once and everybody gets the same instance, which is cleaned up once. All 232 tests pass, and `ruff check`, `ruff format --check`, and `mypy src` are clean. Every line and branch I added is covered. The changes are uncommitted in `/app/svcs`: `src/svcs/_core.py`, `CHANGELOG.md`, and the new `tests/test_container_concurrency.py`.

**How it works**
- **One creation:** the container keeps a record for each service that is still being created. The first caller runs the factory in its own task, as before. Later callers wait on a future of their own. That future is only created when someone actually has to wait, so a single caller never touches *asyncio*.
- **Failures:** if the factory raises, every waiter gets that same exception object. The record is then removed, so the next `aget()` tries again.
- **Cancellation:** if the creating caller is cancelled, the waiters are woken and exactly one of them runs the factory again in its own task. Cancelling a waiter only affects that waiter. No background tasks are ever started.
- **Circular dependencies:** a context variable tracks which creation the current code is part of. Together with a small graph of who waits for whom, that catches:
  - a service that needs itself;
  - cycles through other services within one task;
  - cycles closed by another task (task 1 creates `A` needing `B`, task 2 creates `B` needing `A`);
  - a factory that starts tasks needing the service it's creating.

  All of these raise a `RecursionError` saying "… is part of a circular dependency" right away, instead of overflowing the stack or hanging. Services that only share dependencies work and the shared one is created once.
- **Small refactor:** I moved the registry lookup out of `_lookup()` into `_get_registered_service_for()` so both `get()` and `aget()` use it; `get()` behaves the same.

**Decisions you may want to check**
- **Exception type:** I kept `RecursionError` because it's what users get today, and it avoids adding a public name.
- **Without *asyncio*:** if a second caller arrives while there's no running *asyncio* loop (for example on trio), it can't wait, so it creates its own instance like before instead of failing.
- **What counts as a failure:** only `Exception`s are passed on to waiters. `CancelledError`, `KeyboardInterrupt`, and other `BaseException`s count as the creating caller going away, so a waiter takes over.
- **`asyncio` import:** `_core.py` now imports `asyncio`. I added it to `__lazy_modules__`, so on Python 3.15 it's only loaded when someone has to wait.

**Tests:** I ran the new tests against the original code in a separate worktree. 19 of the 25 fail. The other 6 guard behavior that must not change:
- the two synchronous factory kinds;
- a single caller and concurrent callers without a loop;
- all callers cancelled;
- a waiter cancelled in the same tick the creation finishes, which I need to cover one new branch.

One test originally hung on the old code instead of failing, so I gave it a guard and now it fails within the timeout.

**What I couldn't check**
- Only Python 3.13 is installed here. I avoided 3.11+ APIs in the tests (no `asyncio.timeout()` or `TaskGroup`), but the 3.10 and 3.15 runs are untested.
- The benchmarks need the CodSpeed plugin, which isn't installed. They error the same way without my change.
- I couldn't build the docs, so the `versionchanged` text hasn't been rendered.

The remaining uncovered lines are version-specific and were already uncovered on 3.13.
