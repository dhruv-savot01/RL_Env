# svcs-concurrent-aget: run-5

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

**Read**

    file_path: /app/svcs/src/svcs/_autowire.py

Result:

    1	# SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    2	#
    3	# SPDX-License-Identifier: MIT
    4	
    5	from __future__ import annotations
    6	
    7	
    8	# dataclasses is only needed to unwrap InitVars.
    9	__lazy_modules__ = ["dataclasses"]
    10	
    11	import dataclasses
    12	import inspect
    13	import sys
    14	
    15	from collections.abc import Awaitable, Callable, Iterator
    16	from contextlib import AbstractAsyncContextManager, AbstractContextManager
    17	from typing import Any, ForwardRef, TypeVar, overload
    18	
    19	from ._core import Container, _robust_signature
    20	from .exceptions import ServiceNotFoundError
    21	
    22	
    23	if sys.version_info >= (3, 14):
    24	    from typing import evaluate_forward_ref
    25	else:
    26	    _A = TypeVar("_A")
    27	
    28	    def evaluate_forward_r
    [... 8128 characters omitted ...]
    IONAL_ONLY:
    251	                posargs.append(resolved)
    252	            else:
    253	                kwargs[name] = resolved
    254	
    255	        result = fn_or_cls(*posargs, **kwargs)
    256	        # Mirror Container.aget's semantics: context managers take
    257	        # precedence over awaitables and are left for the container to
    258	        # enter. Everything else awaitable is awaited, so coroutine
    259	        # functions, partials, and instances with an async __call__ all
    260	        # work.
    261	        if not isinstance(
    262	            result, (AbstractContextManager, AbstractAsyncContextManager)
    263	        ) and inspect.isawaitable(result):
    264	            result = await result
    265	
    266	        return result
    267	
    268	    return wrapper
    269	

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

**Read**

    file_path: /app/svcs/tests/test_container.py

Result:

    1	# SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    2	#
    3	# SPDX-License-Identifier: MIT
    4	
    5	import gc
    6	
    7	from collections.abc import Callable
    8	from contextlib import asynccontextmanager, contextmanager
    9	from unittest.mock import Mock
    10	
    11	import pytest
    12	
    13	import svcs
    14	
    15	from .fake_factories import (
    16	    async_bool_cm_factory,
    17	    async_str_gen_factory,
    18	    bool_cm_factory,
    19	    str_gen_factory,
    20	)
    21	from .ifaces import AnotherService, Service, YetAnotherService
    22	
    23	
    24	class TestContainer:
    25	    def test_get_pings_empty(self, container):
    26	        """
    27	        get_pings returns an empty list if there are no pings.
    28	        """
    29	        assert [] == container.get_pings()
    30	
    31	    @pytest.mar
    [... 10922 characters omitted ...]
         )
    372	
    373	        (svc_ping,) = container.get_pings()
    374	        svc_ping.ping()
    375	
    376	        service_ping.assert_not_called()
    377	        local_service_ping.assert_called_once()
    378	
    379	    def test_local_services_without_pings_discard_global_pings(
    380	        self, registry, container, make_ping_stub
    381	    ):
    382	        """
    383	        If a local factory overwrites an existing, global one, but the local
    384	        factory does not have a ping defined, the global ping is not returned
    385	        either.
    386	        """
    387	        registry.register_factory(Service, Service, ping=make_ping_stub())
    388	        container.register_local_factory(Service, Service, ping=None)
    389	
    390	        assert not container.get_pings()
    391	

**Bash**

    command: head -60 CHANGELOG.md && cat conftest.py tests/helpers.py && sed -n '/\[tool.pytest/,/^\[tool.ruff/p' pyproject.toml && cat tox.ini | head -60 && cat .python-version-default && python --version && ls tests/integrations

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
    [... 5692 characters omitted ...]
    ined data file ..." output.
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
    __init__.py
    __pycache__
    test_aiohttp.py
    test_fastapi.py
    test_flask.py
    test_starlette.py

**Bash**

    command: coverage erase; coverage run -m pytest -q 2>&1 | tail -5; coverage combine -q; coverage report 2>&1 | tail -8; ruff check . ; ruff format --check .; mypy src | tail -2; pip list 2>/dev/null | grep -i -E "anyio|trio|pytest|asyncio"

Result:

    ........................................................................ [ 69%]
    ................................................................         [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.82s
    src/svcs/__init__.py        21      5      2      1    74%   33-38
    src/svcs/_autowire.py       90      2     36      2    97%   24, 112
    src/svcs/_core.py          278      1     78      1    99%   43
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2042     18    154      4    99%
    
    20 files skipped due to complete coverage.
    All checks passed!
    65 files already formatted
    Success: no issues found in 8 source files

**Bash**

    command: python -X importtime -c "import svcs" 2>&1 | grep -E "asyncio|contextvars|svcs" | head; python -c "import svcs, sys; print('asyncio' in sys.modules)"; pip list 2>/dev/null | head -50; python -m pip --version

Result:

    Exit code 1
    import time:       552 |        552 |   svcs.exceptions
    import time:       999 |        999 |             asyncio.constants
    import time:       652 |        652 |             asyncio.coroutines
    import time:       803 |        803 |                 _contextvars
    import time:      1529 |       2331 |               contextvars
    import time:       735 |        735 |               asyncio.format_helpers
    import time:       848 |        848 |                 asyncio.base_futures
    import time:       688 |        688 |                 asyncio.exceptions
    import time:       733 |        733 |                 asyncio.base_tasks
    import time:      4369 |       6636 |               _asyncio
    True
    Package Version
    ------- -------
    pip     26.2.2
    uv      0.11.32
    /opt/venv/bin/python: No module named pip

**Bash**

    command: python -X importtime -c "import svcs" 2>&1 | grep -B3 -A3 "  asyncio$" ; which python; uv pip list 2>/dev/null | grep -i -E "anyio|trio|pytest|asyncio|attrs"

Result:

    import time:      1069 |       1069 |             asyncio.base_subprocess
    import time:      2246 |       2246 |             asyncio.selector_events
    import time:      2069 |       5382 |           asyncio.unix_events
    import time:       800 |     153060 |         asyncio
    import time:      1781 |       1781 |             importlib._abc
    import time:       221 |       2002 |           importlib.util
    import time:      2283 |       4285 |         pkgutil
    /opt/venv/bin/python

**Bash**

    command: python -X importtime -c "import svcs" 2>&1 | awk -F'|' '{print $3}' | grep -n -E "^ {1,12}[a-z]" | head -30; ls /opt/venv/lib/python3.13/site-packages | grep -i -E "anyio|trio|pytest|asyncio"

Result:

    1: imported package
    3:   marshal
    4:   posix
    6:   time
    7: zipimport
    9:   codecs
    10:   encodings.aliases
    11: encodings
    12: encodings.utf_8
    15:   abc
    16: io
    18:     stat
    20:       errno
    21:       genericpath
    22:     posixpath
    23:   os
    25:   encodings.utf_8_sig
    26:         itertools
    27:         keyword
    29:         operator
    30:         reprlib
    32:       collections
    34:       functools
    35:       types
    36:     contextlib
    38:   sitecustomize
    39: site
    40: linecache
    42:   svcs.exceptions
    43:         enum
    _pytest
    anyio
    anyio-4.16.0.dist-info
    pytest
    pytest-9.2.0.dist-info
    pytest_asyncio
    pytest_asyncio-1.5.0.dist-info

**Bash**

    command: ls benchmarks docs; grep -rn -i "recursion\|concurren\|circular\|gather" docs/*.md docs/**/*.md README.md src 2>/dev/null | head -20

Result:

    benchmarks:
    test_bench_core.py
    
    docs:
    _static
    autowiring.md
    conf.py
    core-concepts.md
    credits.md
    examples
    glossary.md
    index.md
    integrations
    typing-caveats.md
    why.md
    docs/integrations/flask.md:79:- We've found that the necessity to import `get_db` from the place it's defined often leads to **circular imports** and **tight coupling**.

Nothing in the docs needs updating apart from the docstring. Now I'll write the implementation.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: # unittest.mock is only needed by get_pings().
    __lazy_modules__ = ["unittest.mock"]
    
    import inspect
    import logging
    import sys
    import warnings
    
    from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (
        AbstractAsyncContextManager,
        AbstractContextManager,
        asynccontextmanager,
        contextmanager,
        suppress,
    )
    new_string: # unittest.mock is only needed by get_pings(), asyncio only by concurrent
    # Container.aget() calls for the same service.
    __lazy_modules__ = ["asyncio", "unittest.mock"]
    
    import asyncio
    import inspect
    import logging
    import sys
    import warnings
    
    from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (
        AbstractAsyncContextManager,
        AbstractContextManager,
        asynccontextmanager,
        contextmanager,
        suppress,
    )
    from contextvars import ContextVar

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Let me keep the existing comment untouched so the diff stays small.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: # unittest.mock is only needed by get_pings(), asyncio only by concurrent
    # Container.aget() calls for the same service.
    __lazy_modules__
    new_string: # unittest.mock is only needed by get_pings().
    # asyncio is only needed when concurrent Container.aget() calls have to wait.
    __lazy_modules__

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the private helper types, placed right before the `TypeVar`s and `Container`:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     return name == "svcs_container" or p.annotation in (
            Container,
            "svcs.Container",
            "Container",
        )
    
    new_string:     return name == "svcs_container" or p.annotation in (
            Container,
            "svcs.Container",
            "Container",
        )
    
    
    # What Container.aget() calls that wait for a creation get: the service and
    # None on success, None and the exception on failure, or just None if the
    # creating call went away (for example, because it was cancelled) and the
    # waiting calls have to try again.
    _Outcome: TypeAlias = tuple[object, BaseException | None] | None
    
    
    @attrs.define(eq=False)
    class _Creation:
        """
        A service that is being created by a call to :meth:`Container.aget`.
    
        Attributes:
            svc_type: The type of the service that is being created.
    
            waiters: Futures of the ``aget()`` calls that wait for this creation.
    
            dependencies:
                What the ``aget()`` calls on behalf of this creation -- that is,
                from its factory -- are busy with. Together, all dependencies
                form a wait-for graph that is used to detect circular
                dependencies.
        """
    
        svc_type: _ServiceType
        waiters: set[asyncio.Future[_Outcome]] = attrs.Factory(set)
        dependencies: set[_Dependency] = attrs.Factory(set)
    
    
    @attrs.define(eq=False)
    class _Dependency:
        """
        A call to :meth:`Container.aget` that is busy with *creation*.
    
        If *waiter* is None, the call is running the creation itself, otherwise
        it's waiting for it using *waiter*.
        """
    
        creation: _Creation
        waiter: asyncio.Future[_Outcome] | None = None
    
    
    # The creation that the current Container.aget() call works on behalf of.
    # Tasks inherit it from the task that spawns them, so it also follows
    # factories that fan out.
    _current_creation: ContextVar[_Creation | None] = ContextVar(
        "svcs_current_creation", default=None
    )
    
    
    def _find_dependency_path(
        start: _Creation, goal: _Creation
    ) -> list[_Dependency] | None:
        """
        Return the dependencies that lead from *start* to *goal*, or None if
        *start* doesn't depend on *goal*.
        """
        stack: list[tuple[_Creation, list[_Dependency]]] = [(start, [])]
        seen = set()
        while stack:
            creation, path = stack.pop()
            if creation is goal:
                return path
    
            if creation in seen:
                continue
    
            seen.add(creation)
            stack.extend(
                (dep.creation, [*path, dep]) for dep in creation.dependencies
            )
    
        return None
    

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Next, the container field. I'm using `init=False` and `eq=False` so it adds no constructor parameter and doesn't affect equality.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     ] = attrs.Factory(list)
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated=
    new_string:     ] = attrs.Factory(list)
        _creations: dict[_ServiceType, _Creation] = attrs.field(
            factory=dict, init=False, eq=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated=

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the core: replace the body of `aget()` with an owner/waiter protocol. The old per-service body moves unchanged into `_ainstantiate()`.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         Also works with synchronous services, so in an async application, just
            use this.
    
            .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
            """
            rv = []
            for svc_type in svc_types:
                cached, svc, rs = self._lookup(svc_type)
                if cached:
                    rv.append(svc)
                    continue
    
                if rs.enter and isinstance(svc, AbstractAsyncContextManager):
    new_string:         Also works with synchronous services, so in an async application, just
            use this.
    
            It's safe to call concurrently -- for example, from tasks that are
            spawned using :func:`asyncio.gather`: if another call is already
            creating a service, ``aget()`` waits for it and returns the same
            instance. Factories run in the task of the call that creates the
            service.
    
            Raises:
                RecursionError: If services depend on each other.
    
            .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
    
            .. versionchanged:: 26.3.0
               Concurrent calls for the same service now share it: its factory
               runs only once and if it fails, all waiting calls get the
               exception. Circular dependencies -- including those that are
               closed by concurrent calls -- raise a :exc:`RecursionError` right
               away.
            """
            rv = []
            for svc_type in svc_types:
                rv.append(await self._aget_one(svc_type))
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            """
            Get *svc_type* from the cache, create it, or wait for the concurrent
            call that's already creating it.
            """
            while True:
                if cached_data := self._instantiated.get(svc_type):
                    return cached_data[0]
    
                if (creation := self._creations.get(svc_type)) is None:
                    return await self._acreate(svc_type)
    
                outcome = await self._await_creation(creation)
                if outcome is not None:
                    svc, exc = outcome
                    if exc is not None:
                        raise exc
    
                    return svc
    
                # The creating call went away without a result, so we try again.
    
        async def _acreate(self, svc_type: _ServiceType) -> object:
            """
            Create *svc_type* in the current task and share the outcome with the
            calls that have been waiting for it.
            """
            creation = _Creation(svc_type)
            self._creations[svc_type] = creation
            if (parent := _current_creation.get()) is not None:
                dep = _Dependency(creation)
                parent.dependencies.add(dep)
            token = _current_creation.set(creation)
    
            # If the creation is interrupted by a BaseException like
            # asyncio.CancelledError, the outcome remains None and the waiting
            # calls try again.
            outcome: _Outcome = None
            try:
                svc = await self._ainstantiate(svc_type)
                outcome = (svc, None)
            except Exception as e:
                outcome = (None, e)
                raise
            finally:
                _current_creation.reset(token)
                if parent is not None:
                    parent.dependencies.discard(dep)
                del self._creations[svc_type]
    
                for waiter in creation.waiters:
                    # Waiters whose calls have been cancelled are done already.
                    if not waiter.done():
                        waiter.set_result(outcome)
    
            return svc
    
        async def _await_creation(self, creation: _Creation) -> _Outcome:
            """
            Wait for *creation*, which is run by another call.
    
            Raises:
                RecursionError:
                    If waiting would close a circle of calls that wait for each
                    other. All other waiting calls in the circle raise, too.
            """
            parent = _current_creation.get()
            if (
                parent is not None
                and (path := _find_dependency_path(creation, parent)) is not None
            ):
                circle = " -> ".join(
                    _full_name(c.svc_type)
                    for c in (parent, creation, *(dep.creation for dep in path))
                )
                msg = f"Circular dependency: {circle}."
                for dep in path:
                    if dep.waiter is not None and not dep.waiter.done():
                        dep.waiter.set_result((None, RecursionError(msg)))
    
                raise RecursionError(msg)
    
            waiter: asyncio.Future[_Outcome] = (
                asyncio.get_running_loop().create_future()
            )
            creation.waiters.add(waiter)
            if parent is not None:
                dep = _Dependency(creation, waiter)
                parent.dependencies.add(dep)
    
            try:
                return await waiter
            finally:
                creation.waiters.discard(waiter)
                if parent is not None:
                    parent.dependencies.discard(dep)
    
        async def _ainstantiate(self, svc_type: _ServiceType) -> object:
            """
            Instantiate *svc_type* using its factory, enter it if necessary, and
            cache it.
            """
            _, svc, rs = self._lookup(svc_type)
    
            if rs.enter and isinstance(svc, AbstractAsyncContextManager):

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now I'll fix up the tail of the moved body, which still has the old loop's indentation and return logic.

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1385

Result:

    1385	                # awaitable.
    1386	                svc = await svc
    1387	
    1388	                # Factory returned a contextmanager.
    1389	                match svc:
    1390	                    case AbstractAsyncContextManager() if rs.enter:
    1391	                        self._on_close.append((rs, svc))
    1392	                        svc = await svc.__aenter__()
    1393	                    case AbstractContextManager() if rs.enter:
    1394	                        self._on_close.append((rs, svc))
    1395	                        svc = svc.__enter__()
    1396	
    1397	            self._instantiated[svc_type] = (svc, rs)
    1398	
    1399	            rv.append(svc)
    1400	
    1401	        if len(rv) == 1:
    1402	            return rv[0]
    1403	
    1404	        return rv
    1405	

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1366
    limit: 20

Result:

    1366	                parent.dependencies.discard(dep)
    1367	
    1368	    async def _ainstantiate(self, svc_type: _ServiceType) -> object:
    1369	        """
    1370	        Instantiate *svc_type* using its factory, enter it if necessary, and
    1371	        cache it.
    1372	        """
    1373	        _, svc, rs = self._lookup(svc_type)
    1374	
    1375	        if rs.enter and isinstance(svc, AbstractAsyncContextManager):
    1376	                self._on_close.append((rs, svc))
    1377	                svc = await svc.__aenter__()
    1378	            elif rs.enter and isinstance(svc, AbstractContextManager):
    1379	                self._on_close.append((rs, svc))
    1380	                svc = svc.__enter__()
    1381	            # _lookup() doesn't handle async factories, so we have to live with
    1382	            # some repetition.
    1383	            elif isawaitable(svc):
    1384	                # Execute the factory. Until now, we've only created the
    1385	                # awaitable.

I'll rewrite that block with the right indentation and keep its logic verbatim.

**Bash**

    command: python - <<'EOF'
    import pathlib
    p = pathlib.Path("src/svcs/_core.py")
    lines = p.read_text().splitlines(keepends=True)
    # lines index 1375..1404 (1-based 1376..1405): dedent by 4, and replace tail
    start = 1375  # 0-based index of line 1376
    head, body = lines[:start], lines[start:]
    new = []
    for l in body:
        new.append(l[4:] if l.startswith("            ") or l.startswith("                ") else l)
    p.write_text("".join(head + new))
    EOF
    sed -n 1368,1405p src/svcs/_core.py

Result:

        async def _ainstantiate(self, svc_type: _ServiceType) -> object:
            """
            Instantiate *svc_type* using its factory, enter it if necessary, and
            cache it.
            """
            _, svc, rs = self._lookup(svc_type)
    
            if rs.enter and isinstance(svc, AbstractAsyncContextManager):
                self._on_close.append((rs, svc))
                svc = await svc.__aenter__()
            elif rs.enter and isinstance(svc, AbstractContextManager):
                self._on_close.append((rs, svc))
                svc = svc.__enter__()
            # _lookup() doesn't handle async factories, so we have to live with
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

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         self._instantiated[svc_type] = (svc, rs)
    
            rv.append(svc)
    
            if len(rv) == 1:
            return rv[0]
    
            return rv
    new_string:         self._instantiated[svc_type] = (svc, rs)
    
            return svc

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)

**Bash**

    command: ruff check src; ruff format --check src; mypy src; python -m pytest -q 2>&1 | tail -3

Result:

    PERF401 Use a list comprehension to create a transformed list
        --> src/svcs/_core.py:1264:13
         |
    1262 |         rv = []
    1263 |         for svc_type in svc_types:
    1264 |             rv.append(await self._aget_one(svc_type))
         |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1265 |
    1266 |         if len(rv) == 1:
         |
    help: Replace for loop with list comprehension
    
    Found 1 error.
    8 files already formatted
    Success: no issues found in 8 source files
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.49s

Existing tests pass. I'll switch to the list comprehension ruff suggests; it still awaits each service in order.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         rv = []
            for svc_type in svc_types:
                rv.append(await self._aget_one(svc_type))
    
            if len(rv) == 1:
    new_string:         rv = [await self._aget_one(svc_type) for svc_type in svc_types]
    
            if len(rv) == 1:

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

Lint and types pass. Next, the tests. I'll put them in a new `tests/test_concurrency.py`. Let me look at the existing fixtures and interfaces so I can reuse them.

**Bash**

    command: cat tests/ifaces.py; sed -n 1,40p tests/fake_factories.py; grep -n "asyncio_mode\|anyio" pyproject.toml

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
    
    import asyncio
    
    from contextlib import asynccontextmanager, contextmanager
    
    from tests.ifaces import (
        AnotherService,
        Service,
        UnregisteredService,
        YetAnotherService,
    )
    
    
    def int_factory():
        return 42
    
    
    def str_gen_factory():
        yield "foo"
    
    
    @contextmanager
    def bool_cm_factory():
        yield True
    
    
    async def async_int_factory():
        await asyncio.sleep(0)
        return 42
    
    
    async def async_str_gen_factory():
        await asyncio.sleep(0)
        yield str(42)
        await asyncio.sleep(0)

**Write**

    file_path: /app/svcs/tests/test_concurrency.py
    content: # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Tests for concurrent calls to svcs.Container.aget().
    """
    
    import asyncio
    import contextvars
    import types
    
    from contextlib import asynccontextmanager, contextmanager
    
    import pytest
    
    import svcs
    
    from .ifaces import AnotherService, Service, YetAnotherService
    
    
    async def settle():
        """
        Give all runnable tasks plenty of opportunities to make progress.
        """
        for _ in range(20):
            await asyncio.sleep(0)
    
    
    async def gather(*aws):
        """
        Like asyncio.gather(*aws, return_exceptions=True), but never hangs.
        """
        return await asyncio.wait_for(
            asyncio.gather(*aws, return_exceptions=True), timeout=5
        )
    
    
    class Recorder:
        """
        Records how often services have been created and cleaned up.
        """
    
        def __init__(self):
            self.created = []
            self.cleanups = 0
    
        def create(self):
            svc = Service()
            self.created.append(svc)
            return svc
    
        def clean_up(self):
            self.cleanups += 1
    
    
    def make_async_function(rec):
        async def factory():
            await asyncio.sleep(0)
            return rec.create()
    
        return factory
    
    
    def make_async_function_with_container(rec):
        async def factory(svcs_container):
            await asyncio.sleep(0)
            return rec.create()
    
        return factory
    
    
    def make_async_generator(rec):
        async def factory():
            await asyncio.sleep(0)
            yield rec.create()
            rec.clean_up()
    
        return factory
    
    
    def make_async_function_returning_async_cm(rec):
        @asynccontextmanager
        async def cm():
            await asyncio.sleep(0)
            yield rec.create()
            rec.clean_up()
    
        async def factory():
            await asyncio.sleep(0)
            return cm()
    
        return factory
    
    
    def make_async_function_returning_sync_cm(rec):
        @contextmanager
        def cm():
            yield rec.create()
            rec.clean_up()
    
        async def factory():
            await asyncio.sleep(0)
            return cm()
    
        return factory
    
    
    def make_sync_function_returning_async_cm(rec):
        @asynccontextmanager
        async def cm():
            await asyncio.sleep(0)
            yield rec.create()
            rec.clean_up()
    
        def factory():
            return cm()
    
        return factory
    
    
    def make_sync_function_returning_awaitable(rec):
        async def create():
            await asyncio.sleep(0)
            return rec.create()
    
        def factory():
            return create()
    
        return factory
    
    
    ALL_ASYNC_FACTORY_KINDS = [
        make_async_function,
        make_async_function_with_container,
        make_async_generator,
        make_async_function_returning_async_cm,
        make_async_function_returning_sync_cm,
        make_sync_function_returning_async_cm,
        make_sync_function_returning_awaitable,
    ]
    
    
    @pytest.mark.asyncio
    class TestSharing:
        @pytest.mark.parametrize("make_factory", ALL_ASYNC_FACTORY_KINDS)
        async def test_one_creation(self, registry, container, make_factory):
            """
            Concurrent calls for the same service run its factory once, get the
            same instance, and it's cleaned up once.
            """
            rec = Recorder()
            registry.register_factory(Service, make_factory(rec))
    
            svcs = await gather(*(container.aget(Service) for _ in range(5)))
    
            assert 1 == len(rec.created)
            assert all(svc is rec.created[0] for svc in svcs)
    
            await container.aclose()
    
            assert rec.cleanups <= 1
    
        async def test_cleaned_up_once(self, registry, container):
            """
            A shared service with a cleanup is cleaned up exactly once.
            """
            rec = Recorder()
            registry.register_factory(Service, make_async_generator(rec))
    
            async with container:
                await gather(container.aget(Service), container.aget(Service))
    
            assert 1 == rec.cleanups
    
        async def test_local_factory(self, registry, container):
            """
            Services from container-local factories are shared too, and they take
            precedence over the global registry.
            """
            rec = Recorder()
            registry.register_factory(Service, Service)
            container.register_local_factory(Service, make_async_generator(rec))
    
            async with container:
                svc1, svc2 = await gather(
                    container.aget(Service), container.aget(Service)
                )
    
            assert [svc1] == rec.created
            assert svc1 is svc2
            assert 1 == rec.cleanups
    
        async def test_shared_dependency(self, registry, container):
            """
            A service that is acquired concurrently by the factories of other
            services is created once.
            """
            rec = Recorder()
            registry.register_factory(Service, make_async_generator(rec))
    
            async def another_factory(svcs_container):
                return AnotherService(), await svcs_container.aget(Service)
    
            async def yet_another_factory(svcs_container):
                return YetAnotherService(), await svcs_container.aget(Service)
    
            registry.register_factory(AnotherService, another_factory)
            registry.register_factory(YetAnotherService, yet_another_factory)
    
            async with container:
                (_, svc1), (_, svc2) = await gather(
                    container.aget(AnotherService),
                    container.aget(YetAnotherService),
                )
    
            assert [svc1] == rec.created
            assert svc1 is svc2
            assert 1 == rec.cleanups
    
        async def test_shared_dependency_aautowire(self, registry, container):
            """
            Factories created by svcs.aautowire() share dependencies, too.
            """
            rec = Recorder()
            registry.register_factory(Service, make_async_function(rec))
    
            def make_another(svc: Service) -> AnotherService:
                return AnotherService()
    
            def make_yet_another(svc: Service) -> YetAnotherService:
                return YetAnotherService()
    
            registry.register_factory(
                AnotherService, svcs.aautowire(make_another)
            )
            registry.register_factory(
                YetAnotherService, svcs.aautowire(make_yet_another)
            )
    
            await gather(
                container.aget(AnotherService),
                container.aget(YetAnotherService),
                container.aget(Service),
            )
    
            assert 1 == len(rec.created)
    
        async def test_multiple_types(self, registry, container):
            """
            aget() with multiple types shares each of them with concurrent calls.
            """
            rec = Recorder()
            another_rec = Recorder()
            registry.register_factory(Service, make_async_function(rec))
            registry.register_factory(
                AnotherService, make_async_generator(another_rec)
            )
    
            (svc1, another1), (another2, svc2) = await gather(
                container.aget(Service, AnotherService),
                container.aget(AnotherService, Service),
            )
    
            assert [svc1] == rec.created
            assert [another1] == another_rec.created
            assert svc1 is svc2
            assert another1 is another2
    
            await container.aclose()
    
        async def test_factory_runs_in_task_of_caller(self, registry, container):
            """
            The factory runs in the task of the call that creates the service, so
            context variables that it sets are visible to that call.
            """
            var = contextvars.ContextVar("var", default=None)
            factory_tasks = []
    
            async def factory():
                factory_tasks.append(asyncio.current_task())
                var.set("set by factory")
                await asyncio.sleep(0)
                return Service()
    
            registry.register_factory(Service, factory)
    
            async def get():
                svc = await container.aget(Service)
                return asyncio.current_task(), var.get(), svc
    
            (task1, var1, svc1), (task2, var2, svc2) = await gather(get(), get())
    
            assert [task1] == factory_tasks
            assert "set by factory" == var1
            assert None is var2
            assert svc1 is svc2
    
    
    @pytest.mark.asyncio
    class TestFailures:
        async def test_waiters_get_exception(self, registry, container):
            """
            If the creation fails, all waiting calls get the exception without
            running the factory again. The next call tries again.
            """
            calls = 0
            exc = ValueError("boom")
    
            async def factory():
                nonlocal calls
                calls += 1
                await asyncio.sleep(0)
                if calls == 1:
                    raise exc
    
                return Service()
    
            registry.register_factory(Service, factory)
    
            rvs = await gather(*(container.aget(Service) for _ in range(3)))
    
            assert [exc, exc, exc] == rvs
            assert all(rv is exc for rv in rvs)
            assert 1 == calls
    
            svc = await container.aget(Service)
    
            assert isinstance(svc, Service)
            assert 2 == calls
            assert svc is await container.aget(Service)
    
        async def test_failure_of_dependency(self, registry, container):
            """
            If a shared dependency fails, all services that need it fail.
            """
    
            async def factory():
                await asyncio.sleep(0)
                raise ValueError
    
            async def another_factory(svcs_container):
                await svcs_container.aget(Service)
    
            async def yet_another_factory(svcs_container):
                await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
            registry.register_factory(AnotherService, another_factory)
            registry.register_factory(YetAnotherService, yet_another_factory)
    
            rv1, rv2 = await gather(
                container.aget(AnotherService), container.aget(YetAnotherService)
            )
    
            assert isinstance(rv1, ValueError)
            assert rv1 is rv2
            assert not container._creations
            assert AnotherService not in container
            assert YetAnotherService not in container
    
    
    @pytest.mark.asyncio
    class TestCancellation:
        async def test_cancel_creator(self, registry, container):
            """
            If the call that creates a service is cancelled, the waiting calls
            still get a working service.
            """
            rec = Recorder()
            started = asyncio.Event()
    
            async def factory():
                if not started.is_set():
                    started.set()
                    await asyncio.Event().wait()  # never finishes
    
                await asyncio.sleep(0)
                yield rec.create()
                rec.clean_up()
    
            registry.register_factory(Service, factory)
    
            creator = asyncio.create_task(container.aget(Service))
            await started.wait()
            waiters = [
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            ]
            await settle()
            creator.cancel()
    
            svcs = await gather(*waiters)
    
            assert creator.cancelled()
            assert 1 == len(rec.created)
            assert all(svc is rec.created[0] for svc in svcs)
    
            await container.aclose()
    
            assert 1 == rec.cleanups
    
        async def test_cancel_creator_fast_retry(self, registry, container):
            """
            If the creating call is cancelled and one of the waiting calls creates
            the service before the others get to run, they use it, too.
            """
            rec = Recorder()
            started = asyncio.Event()
    
            async def factory():
                if not started.is_set():
                    started.set()
                    await asyncio.Event().wait()  # never finishes
    
                return rec.create()
    
            registry.register_factory(Service, factory)
    
            creator = asyncio.create_task(container.aget(Service))
            await started.wait()
            waiters = [
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            ]
            await settle()
            creator.cancel()
    
            svcs = await gather(*waiters)
    
            assert 1 == len(rec.created)
            assert all(svc is rec.created[0] for svc in svcs)
    
        async def test_cancel_waiter(self, registry, container):
            """
            Cancelling a waiting call doesn't affect the creating call or other
            waiting calls.
            """
            rec = Recorder()
            go = asyncio.Event()
    
            async def factory():
                await go.wait()
                return rec.create()
    
            registry.register_factory(Service, factory)
    
            creator = asyncio.create_task(container.aget(Service))
            cancelled = asyncio.create_task(container.aget(Service))
            waiter = asyncio.create_task(container.aget(Service))
            await settle()
            cancelled.cancel()
            await settle()
            go.set()
    
            svc1, svc2, exc = await gather(creator, waiter, cancelled)
    
            assert isinstance(exc, asyncio.CancelledError)
            assert [svc1] == rec.created
            assert svc1 is svc2
    
        async def test_cancel_waiter_while_finishing(self, registry, container):
            """
            If a waiting call is cancelled just as the creation finishes, the
            cancellation wins and the creating call isn't affected.
            """
            rec = Recorder()
            go = asyncio.Event()
    
            async def factory():
                await go.wait()
                return rec.create()
    
            registry.register_factory(Service, factory)
    
            creator = asyncio.create_task(container.aget(Service))
            waiter = asyncio.create_task(container.aget(Service))
            await settle()
            # The creator is woken up before the cancelled waiter gets to run.
            go.set()
            waiter.cancel()
    
            svc, exc = await gather(creator, waiter)
    
            assert isinstance(exc, asyncio.CancelledError)
            assert [svc] == rec.created
            assert svc is await container.aget(Service)
    
        async def test_cancel_all(self, registry, container):
            """
            If all calls are cancelled, nothing keeps running and the container
            remains usable.
            """
            rec = Recorder()
            started = asyncio.Event()
    
            async def factory():
                if not started.is_set():
                    started.set()
                    await asyncio.Event().wait()  # never finishes
    
                return rec.create()
    
            registry.register_factory(Service, factory)
    
            tasks = [
                asyncio.create_task(container.aget(Service)) for _ in range(3)
            ]
            await settle()
            for t in tasks:
                t.cancel()
    
            rvs = await gather(*tasks)
    
            assert all(isinstance(rv, asyncio.CancelledError) for rv in rvs)
            assert {asyncio.current_task()} == asyncio.all_tasks()
            assert [] == rec.created
            assert Service not in container
            assert not container._creations
    
            svc = await container.aget(Service)
    
            assert [svc] == rec.created
    
    
    @pytest.mark.asyncio
    class TestIndependence:
        async def test_slow_service_does_not_block(self, registry, container):
            """
            While a service is being created, other services -- whether already
            created or not -- can be acquired without waiting for it.
            """
            go = asyncio.Event()
    
            async def slow_factory():
                await go.wait()
                return Service()
    
            async def another_factory():
                await asyncio.sleep(0)
                return AnotherService()
    
            registry.register_factory(Service, slow_factory)
            registry.register_factory(AnotherService, another_factory)
            registry.register_value(YetAnotherService, YetAnotherService())
    
            yet_another = await container.aget(YetAnotherService)
            slow = asyncio.create_task(container.aget(Service))
            waiter = asyncio.create_task(container.aget(Service))
            await settle()
    
            assert isinstance(
                await asyncio.wait_for(container.aget(AnotherService), 5),
                AnotherService,
            )
            assert yet_another is await asyncio.wait_for(
                container.aget(YetAnotherService), 5
            )
            assert not slow.done()
            assert not waiter.done()
    
            go.set()
            svc1, svc2 = await gather(slow, waiter)
    
            assert svc1 is svc2
    
    
    class A:
        pass
    
    
    class B:
        pass
    
    
    class C:
        pass
    
    
    class D:
        pass
    
    
    class E:
        pass
    
    
    @pytest.mark.asyncio
    class TestCircularDependencies:
        async def test_self(self, registry, container):
            """
            A service that needs itself raises a RecursionError.
            """
    
            async def factory(svcs_container):
                await svcs_container.aget(A)
    
            registry.register_factory(A, factory)
    
            with pytest.raises(
                RecursionError,
                match=r"^Circular dependency: tests\.test_concurrency\.A -> "
                r"tests\.test_concurrency\.A\.$",
            ):
                await asyncio.wait_for(container.aget(A), 5)
    
            assert not container._creations
    
        async def test_sequential(self, registry, container):
            """
            Services that need each other raise a RecursionError.
            """
    
            async def a_factory(svcs_container):
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
    
            with pytest.raises(RecursionError, match="A -> B -> A"):
                await asyncio.wait_for(container.aget(A), 5)
    
            assert not container._creations
    
        async def test_concurrent(self, registry, container):
            """
            If one task creates A, which needs B, while another task creates B,
            which needs A, both calls raise a RecursionError instead of hanging.
            """
            a_started = asyncio.Event()
            b_started = asyncio.Event()
    
            async def a_factory(svcs_container):
                a_started.set()
                await b_started.wait()
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                b_started.set()
                await a_started.wait()
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
    
            rv1, rv2 = await gather(container.aget(A), container.aget(B))
    
            assert isinstance(rv1, RecursionError)
            assert isinstance(rv2, RecursionError)
            assert not container._creations
    
        async def test_concurrent_swallowed(self, registry, container):
            """
            All calls in a circle raise, even if the factory of the call that
            detects the circle swallows the exception.
            """
            a_started = asyncio.Event()
            b_started = asyncio.Event()
            errors = []
    
            async def a_factory(svcs_container):
                a_started.set()
                await b_started.wait()
                try:
                    await svcs_container.aget(B)
                except RecursionError as e:
                    errors.append(e)
    
                return A()
    
            async def b_factory(svcs_container):
                b_started.set()
                await a_started.wait()
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
    
            a, exc = await gather(container.aget(A), container.aget(B))
    
            assert isinstance(a, A)
            assert isinstance(exc, RecursionError)
            assert 1 == len(errors)
    
        async def test_concurrent_indirect(self, registry, container):
            """
            Circles are detected across services that are created on behalf of
            others.
            """
            x_started = asyncio.Event()
            b_started = asyncio.Event()
    
            async def a_factory(svcs_container):
                await svcs_container.aget(C)
    
            async def c_factory(svcs_container):
                x_started.set()
                await b_started.wait()
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                b_started.set()
                await x_started.wait()
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
            registry.register_factory(C, c_factory)
    
            rv1, rv2 = await gather(container.aget(A), container.aget(B))
    
            assert isinstance(rv1, RecursionError)
            assert isinstance(rv2, RecursionError)
            assert "B -> A -> C -> B" in str(rv1)
            assert not container._creations
    
        async def test_fan_out(self, registry, container):
            """
            Circles are detected even if a factory acquires its dependencies in
            tasks of its own.
            """
    
            async def a_factory(svcs_container):
                await asyncio.gather(svcs_container.aget(B), svcs_container.aget(C))
    
            async def b_factory(svcs_container):
                await asyncio.sleep(0)
                return B()
    
            async def c_factory(svcs_container):
                await asyncio.sleep(0)
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
            registry.register_factory(C, c_factory)
    
            (rv,) = await gather(container.aget(A))
    
            assert isinstance(rv, RecursionError)
    
        async def test_shared_dependencies(self, registry, container):
            """
            Services that merely share dependencies -- even while they are being
            created concurrently -- are not circular.
            """
            go = asyncio.Event()
            rec = Recorder()
    
            async def a_factory(svcs_container):
                b, c = await asyncio.gather(
                    svcs_container.aget(B), svcs_container.aget(C)
                )
                return A(), b, c
    
            async def b_factory(svcs_container):
                return B(), await svcs_container.aget(D)
    
            async def c_factory(svcs_container):
                return C(), await svcs_container.aget(D)
    
            async def d_factory():
                await go.wait()
                return rec.create()
    
            async def e_factory(svcs_container):
                return E(), await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
            registry.register_factory(C, c_factory)
            registry.register_factory(D, d_factory)
            registry.register_factory(E, e_factory)
    
            a_task = asyncio.create_task(container.aget(A))
            await settle()
            e_task = asyncio.create_task(container.aget(E))
            await settle()
            go.set()
    
            a, (_, a2) = await gather(a_task, e_task)
            (_, (_, d1), (_, d2)) = a
    
            assert a is a2
            assert [d1] == rec.created
            assert d1 is d2
    
    
    class TestWithoutEventLoop:
        """
        Without concurrent calls, aget() doesn't need an asyncio event loop.
        """
    
        @staticmethod
        def run(coro):
            """
            Run *coro* like a foreign event loop would and return its result.
            """
            traps = 0
            try:
                while True:
                    assert "trap" == coro.send(None)
                    traps += 1
            except StopIteration as e:
                return e.value, traps
    
        @staticmethod
        @types.coroutine
        def trap():
            """
            Suspend like a coroutine would that is waiting for a foreign event
            loop.
            """
            yield "trap"
    
        def test_aget(self, registry, container):
            """
            Async factories that depend on each other work without asyncio.
            """
    
            async def factory():
                await self.trap()
                yield Service()
    
            async def another_factory(svcs_container):
                await self.trap()
                return AnotherService(), await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
            registry.register_factory(AnotherService, another_factory)
    
            with pytest.raises(RuntimeError):
                asyncio.get_running_loop()
    
            (another, svc), traps = self.run(container.aget(AnotherService))
    
            assert isinstance(another, AnotherService)
            assert 2 == traps
            assert (svc, 0) == self.run(container.aget(Service))
    
            self.run(container.aclose())
    
        def test_circular(self, registry, container):
            """
            Circular dependencies raise a RecursionError without asyncio, too.
            """
    
            async def a_factory(svcs_container):
                await self.trap()
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
    
            with pytest.raises(RecursionError, match="A -> B -> A"):
                self.run(container.aget(A))
    
            assert not container._creations

Result:

    File created successfully at: /app/svcs/tests/test_concurrency.py (file state is current in your context — no need to Read it back)

I named some locals `svcs`, which shadows the module. I'll rename them, then run the new tests.

**Bash**

    command: sed -i 's/\bsvcs = await gather/rvs = await gather/; s/all(svc is rec.created\[0\] for svc in svcs)/all(svc is rec.created[0] for svc in rvs)/' tests/test_concurrency.py && grep -n "rvs\b" tests/test_concurrency.py | head; python -m pytest -q tests/test_concurrency.py 2>&1 | tail -30

Result:

    155:        rvs = await gather(*(container.aget(Service) for _ in range(5)))
    158:        assert all(svc is rec.created[0] for svc in rvs)
    321:        rvs = await gather(*(container.aget(Service) for _ in range(3)))
    323:        assert [exc, exc, exc] == rvs
    324:        assert all(rv is exc for rv in rvs)
    392:        rvs = await gather(*waiters)
    396:        assert all(svc is rec.created[0] for svc in rvs)
    427:        rvs = await gather(*waiters)
    430:        assert all(svc is rec.created[0] for svc in rvs)
    511:        rvs = await gather(*tasks)
    registry = <svcs.Registry(num_services=2)>
    container = <Container(instantiated=0, cleanups=0)>
    
        def test_circular(self, registry, container):
            """
            Circular dependencies raise a Recurs
    [... 470 characters omitted ...]
    ^^^^^^^^^^^^^^^^^^^
    E       AssertionError: Regex pattern did not match.
    E         Expected regex: 'A -> B -> A'
    E         Actual message: 'Circular dependency: tests.test_concurrency.B -> tests.test_concurrency.A -> tests.test_concurrency.B.'
    
    tests/test_concurrency.py:859: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_sequential
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_concurrent_indirect
    FAILED tests/test_concurrency.py::TestWithoutEventLoop::test_circular - Asser...
    3 failed, 27 passed in 0.15s
    [This command modified 1 file you've previously read: tests/test_concurrency.py. Call Read before editing.]

**Bash**

    command: wc -l tests/test_concurrency.py; grep -n "^class \|^    def test\|^    async def test" tests/test_concurrency.py | awk -F: '{print $2}' | sort | uniq -d

Result:

    862 tests/test_concurrency.py

**Bash**

    command: sed -n 600,640p tests/test_concurrency.py; git status --short

Result:

                match=r"^Circular dependency: tests\.test_concurrency\.A -> "
                r"tests\.test_concurrency\.A\.$",
            ):
                await asyncio.wait_for(container.aget(A), 5)
    
            assert not container._creations
    
        async def test_sequential(self, registry, container):
            """
            Services that need each other raise a RecursionError.
            """
    
            async def a_factory(svcs_container):
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                await svcs_container.aget(A)
    
            registry.register_factory(A, a_factory)
            registry.register_factory(B, b_factory)
    
            with pytest.raises(RecursionError, match="A -> B -> A"):
                await asyncio.wait_for(container.aget(A), 5)
    
            assert not container._creations
    
        async def test_concurrent(self, registry, container):
            """
            If one task creates A, which needs B, while another task creates B,
            which needs A, both calls raise a RecursionError instead of hanging.
            """
            a_started = asyncio.Event()
            b_started = asyncio.Event()
    
            async def a_factory(svcs_container):
                a_started.set()
                await b_started.wait()
                await svcs_container.aget(B)
    
            async def b_factory(svcs_container):
                b_started.set()
     M src/svcs/_core.py
    ?? tests/test_concurrency.py

The file is just long, with no duplicates, so that's fine. Now I'll fix the message order.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:             circle = " -> ".join(
                    _full_name(c.svc_type)
                    for c in (parent, creation, *(dep.creation for dep in path))
                )
    new_string:             # The path leads from creation to parent, which needs creation.
                circle = " -> ".join(
                    _full_name(c.svc_type)
                    for c in (creation, *(dep.creation for dep in path), creation)
                )

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

**Bash**

    command: python -m pytest -q tests/test_concurrency.py 2>&1 | tail -5; coverage erase; coverage run -m pytest -q 2>&1 | tail -2; coverage combine -q; coverage report 2>&1 | tail -8

Result:

    =========================== short test summary info ============================
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_sequential
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_concurrent_indirect
    FAILED tests/test_concurrency.py::TestWithoutEventLoop::test_circular - Asser...
    3 failed, 27 passed in 0.11s
    FAILED tests/test_concurrency.py::TestWithoutEventLoop::test_circular - Asser...
    3 failed, 234 passed, 1 skipped in 0.98s
    src/svcs/_autowire.py          90      2     36      2    97%   24, 112
    src/svcs/_core.py             354      1    104      1    99%   46
    tests/test_autowire.py        272     10      0      0    96%   347-382
    tests/test_concurrency.py     484      3     12      0    99%   624, 716, 862
    -----------------------------------------------------------------------
    TOTAL                        2602     21    192      4    99%
    
    20 files skipped due to complete coverage.

**Bash**

    command: python -m pytest -q tests/test_concurrency.py 2>&1 | grep -E "^E  " | head

Result:

    E       AssertionError: Regex pattern did not match.
    E         Expected regex: 'A -> B -> A'
    E         Actual message: 'Circular dependency: tests.test_concurrency.A -> tests.test_concurrency.B -> tests.test_concurrency.A.'
    E       AssertionError: assert 'B -> A -> C -> B' in 'Circular dependency: tests.test_concurrency.B -> tests.test_concurrency.A -> tests.test_concurrency.C -> tests.test_concurrency.B.'
    E        +  where 'Circular dependency: tests.test_concurrency.B -> tests.test_concurrency.A -> tests.test_concurrency.C -> tests.test_concurrency.B.' = str(RecursionError('Circular dependency: tests.test_concurrency.B -> tests.test_concurrency.A -> tests.test_concurrency.C -> tests.test_concurrency.B.'))
    E       AssertionError: Regex pattern did not match.
    E         Expected regex: 'A -> B -> A'
    E         Actual message: 'Circular dependency: tests.test_concurrency.A -> tests.test_concurrency.B -> tests.test_concurrency.A.'

The messages are right; my test expectations just ignored the fully qualified names. I'll add a helper that builds the expected message.

**Bash**

    command: python - <<'EOF'
    import pathlib, re
    p = pathlib.Path("tests/test_concurrency.py")
    s = p.read_text()
    s = s.replace("import asyncio\nimport contextvars\nimport types\n", "import asyncio\nimport contextvars\nimport re\nimport types\n")
    s = s.replace('''class Recorder:''', '''def circle(*svc_types):
        """
        Return the message of the RecursionError for *svc_types*.
        """
        names = " -> ".join(f"{t.__module__}.{t.__qualname__}" for t in svc_types)
    
        return f"Circular dependency: {names}."
    
    
    class Recorder:''', 1)
    s = s.replace('''        with pytest.raises(
                RecursionError,
                match=r"^Circular dependency: tests\\.test_concurrency\\.A -> "
                r"tests\\.test_concurrency\\.A\\.$",
            ):''', '''        with pytest.raises(RecursionError, match=re.escape(circle(A, A))):''')
    s = s.replace('''pytest.raises(RecursionError, match="A -> B -> A")''', '''pytest.raises(RecursionError, match=re.escape(circle(A, B, A)))''')
    s = s.replace('''        assert "B -> A -> C -> B" in str(rv1)''', '''        assert circle(B, A, C, B) == str(rv1)''')
    p.write_text(s)
    EOF
    grep -n "circle(" tests/test_concurrency.py; ruff format tests/test_concurrency.py; ruff check tests/test_concurrency.py; python -m pytest -q tests/test_concurrency.py 2>&1 | tail -2

Result:

    40:def circle(*svc_types):
    608:        with pytest.raises(RecursionError, match=re.escape(circle(A, A))):
    627:        with pytest.raises(RecursionError, match=re.escape(circle(A, B, A))):
    721:        assert circle(B, A, C, B) == str(rv1)
    865:        with pytest.raises(RecursionError, match=re.escape(circle(A, B, A))):
    1 file reformatted
    RUF059 Unpacked variable `task2` is never used
       --> tests/test_concurrency.py:300:31
        |
    298 |             return asyncio.current_task(), var.get(), svc
    299 |
    300 |         (task1, var1, svc1), (task2, var2, svc2) = await gather(get(), get())
        |                               ^^^^^
    301 |
    302 |         assert [task1] == factory_tasks
        |
    help: Prefix it with an underscore or any other dummy variable pattern
        |
    299 |
        -         (task1, var1, svc1), (task2, var2, svc2) = await gather(get(), get())
    300 +         (task1, var1, svc1), (_task2, var2, svc2) = await gather(get(), get())
    301 |
        |
    note: This is an unsafe fix and may change runtime behavior
    
    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    ..............................                                           [100%]
    30 passed in 0.12s
    [This command modified 1 file you've previously read: tests/test_concurrency.py. Call Read before editing.]

Every new test passes now. The file is longer than I expected, and I still need to tighten the weak `cleanups <= 1` assertion, so I'll read it through.

**Read**

    file_path: /app/svcs/tests/test_concurrency.py
    offset: 1
    limit: 180

Result:

    1	# SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    2	#
    3	# SPDX-License-Identifier: MIT
    4	
    5	"""
    6	Tests for concurrent calls to svcs.Container.aget().
    7	"""
    8	
    9	import asyncio
    10	import contextvars
    11	import re
    12	import types
    13	
    14	from contextlib import asynccontextmanager, contextmanager
    15	
    16	import pytest
    17	
    18	import svcs
    19	
    20	from .ifaces import AnotherService, Service, YetAnotherService
    21	
    22	
    23	async def settle():
    24	    """
    25	    Give all runnable tasks plenty of opportunities to make progress.
    26	    """
    27	    for _ in range(20):
    28	        await asyncio.sleep(0)
    29	
    30	
    31	async def gather(*aws):
    32	    """
    33	    Like asyncio.gather(*aws, return_exceptions=True), but never hangs.
    34	    """
    35	    return awa
    [... 3018 characters omitted ...]
    run its factory once, get the
    160	        same instance, and it's cleaned up once.
    161	        """
    162	        rec = Recorder()
    163	        registry.register_factory(Service, make_factory(rec))
    164	
    165	        rvs = await gather(*(container.aget(Service) for _ in range(5)))
    166	
    167	        assert 1 == len(rec.created)
    168	        assert all(svc is rec.created[0] for svc in rvs)
    169	
    170	        await container.aclose()
    171	
    172	        assert rec.cleanups <= 1
    173	
    174	    async def test_cleaned_up_once(self, registry, container):
    175	        """
    176	        A shared service with a cleanup is cleaned up exactly once.
    177	        """
    178	        rec = Recorder()
    179	        registry.register_factory(Service, make_async_generator(rec))
    180	

The file is as I wrote it, just long. I'll parametrize the expected cleanup count per factory kind so the assertion is exact, and fix the lint warning.

**Bash**

    command: python - <<'EOF'
    import pathlib
    p = pathlib.Path("tests/test_concurrency.py")
    s = p.read_text()
    old_kinds = s[s.index("ALL_ASYNC_FACTORY_KINDS = ["):s.index("]\n", s.index("ALL_ASYNC_FACTORY_KINDS = ["))+2]
    new_kinds = '''# Factory makers and how many cleanups their services have.
    ALL_ASYNC_FACTORY_KINDS = [
        (make_async_function, 0),
        (make_async_function_with_container, 0),
        (make_async_generator, 1),
        (make_async_function_returning_async_cm, 1),
        (make_async_function_returning_sync_cm, 1),
        (make_sync_function_returning_async_cm, 1),
        (make_sync_function_returning_awaitable, 0),
    ]
    '''
    s = s.replace(old_kinds, new_kinds)
    s = s.replace('''    @pytest.mark.parametrize("make_factory", ALL_ASYNC_FACTORY_KINDS)
        async def test_one_creation(self, registry, container, make_factory):''', '''    @pytest.mark.parametrize(
            ("make_factory", "cleanups"), ALL_ASYNC_FACTORY_KINDS
        )
        async def test_one_creation(
            self, registry, container, make_factory, cleanups
        ):''')
    s = s.replace("        assert rec.cleanups <= 1\n", "        assert cleanups == rec.cleanups\n")
    s = s.replace("(task1, var1, svc1), (task2, var2, svc2)", "(task1, var1, svc1), (_, var2, svc2)")
    p.write_text(s)
    EOF
    ruff format tests/test_concurrency.py; ruff check . && ruff format --check . && mypy src | tail -1; python -m pytest -q tests/test_concurrency.py 2>&1 | tail -2

Result:

    1 file left unchanged
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    ..............................                                           [100%]
    30 passed in 0.12s
    [This command modified 1 file you've previously read: tests/test_concurrency.py. Call Read before editing.]

Lint, format and mypy pass, and all 30 new tests pass. Next I'll check that the tests actually fail against the original `_core.py`.

**Bash**

    command: git stash push src/svcs/_core.py -q && timeout 300 python -m pytest -q -p no:cacheprovider tests/test_concurrency.py 2>&1 | grep -E "PASSED|FAILED|passed|failed" | tail -40; git stash pop -q && git status --short
    timeout: 320000

Result:

    Terminated
     M src/svcs/_core.py
    ?? tests/test_concurrency.py

Against the original code the run hung instead of failing. I'll run each test on its own with a timeout to see which ones fail and which ones hang.

**Bash**

    command: git stash push src/svcs/_core.py -q; for t in $(python -m pytest -q --collect-only tests/test_concurrency.py 2>/dev/null | grep "::"); do r=$(timeout 20 python -m pytest -q -p no:cacheprovider "$t" 2>&1 | tail -1); echo "$? ${t#tests/test_concurrency.py::} :: $r"; done; git stash pop -q && git status --short
    timeout: 600000

Result:

    0 TestSharing::test_one_creation[make_async_function-0] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_async_function_with_container-0] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_async_generator-1] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_async_function_returning_async_cm-1] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_async_function_returning_sync_cm-1] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_sync_function_returning_async_cm-1] :: 1 failed in 0.04s
    0 TestSharing::test_one_creation[make_sync_function_returning_awaitable-0] :: 1 failed in 0.04s
    0 TestSharing::test_cleaned_up_once :: 1 failed in 0.04s
    0 TestSharing::test_local_factory :: 1 failed in 0.04s
    0 TestSha
    [... 645 characters omitted ...]
     TestCancellation::test_cancel_all :: 1 failed in 0.04s
    0 TestIndependence::test_slow_service_does_not_block :: 1 failed in 0.05s
    0 TestCircularDependencies::test_self :: 1 failed in 0.05s
    0 TestCircularDependencies::test_sequential :: 1 failed in 0.04s
    0 TestCircularDependencies::test_concurrent :: 1 failed in 0.05s
    0 TestCircularDependencies::test_concurrent_swallowed :: 1 failed in 0.04s
    0 TestCircularDependencies::test_concurrent_indirect :: 1 failed in 0.05s
    0 TestCircularDependencies::test_fan_out :: 
    0 TestCircularDependencies::test_shared_dependencies :: 1 failed in 0.04s
    0 TestWithoutEventLoop::test_aget :: 1 passed in 0.03s
    0 TestWithoutEventLoop::test_circular :: 1 failed in 0.05s
     M src/svcs/_core.py
    ?? tests/test_concurrency.py

**Bash**

    command: grep -n "async def test_fan_out" -A 26 tests/test_concurrency.py

Result:

    727:    async def test_fan_out(self, registry, container):
    728-        """
    729-        Circles are detected even if a factory acquires its dependencies in
    730-        tasks of its own.
    731-        """
    732-
    733-        async def a_factory(svcs_container):
    734-            await asyncio.gather(
    735-                svcs_container.aget(B), svcs_container.aget(C)
    736-            )
    737-
    738-        async def b_factory(svcs_container):
    739-            await asyncio.sleep(0)
    740-            return B()
    741-
    742-        async def c_factory(svcs_container):
    743-            await asyncio.sleep(0)
    744-            await svcs_container.aget(A)
    745-
    746-        registry.register_factory(A, a_factory)
    747-        registry.register_factory(B, b_factory)
    748-        registry.register_factory(C, c_factory)
    749-
    750-        (rv,) = await gather(container.aget(A))
    751-
    752-        assert isinstance(rv, RecursionError)
    753-

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrency.py
    old_string:         tasks of its own.
            """
    
            async def a_factory(svcs_container):
                await asyncio.gather(
                    svcs_container.aget(B), svcs_container.aget(C)
                )
    new_string:         tasks of its own.
            """
            a_calls = 0
    
            async def a_factory(svcs_container):
                nonlocal a_calls
                a_calls += 1
                if a_calls > 1:
                    # Without circle detection, this would spawn tasks forever.
                    raise AssertionError
    
                await asyncio.gather(
                    svcs_container.aget(B), svcs_container.aget(C)
                )

Result:

    The file /app/svcs/tests/test_concurrency.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrency.py
    old_string:         (rv,) = await gather(container.aget(A))
    
            assert isinstance(rv, RecursionError)
    new_string:         (rv,) = await gather(container.aget(A))
    
            assert isinstance(rv, RecursionError)
            assert 1 == a_calls
            assert not container._creations

Result:

    The file /app/svcs/tests/test_concurrency.py has been updated successfully.

**Bash**

    command: python -m pytest -q tests/test_concurrency.py 2>&1 | tail -3; git stash push src/svcs/_core.py -q; timeout 60 python -m pytest -q -p no:cacheprovider tests/test_concurrency.py 2>&1 | tail -6; git stash pop -q; git status --short
    timeout: 120000

Result:

    ..............................                                           [100%]
    30 passed in 0.12s
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_concurrent_swallowed
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_concurrent_indirect
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_fan_out - as...
    FAILED tests/test_concurrency.py::TestCircularDependencies::test_shared_dependencies
    FAILED tests/test_concurrency.py::TestWithoutEventLoop::test_circular - Asser...
    27 failed, 3 passed, 1 warning in 0.40s
     M src/svcs/_core.py
    ?? tests/test_concurrency.py

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrency.py
    old_string:         assert 1 == a_calls
            assert not container._creations
    new_string:         assert 1 == a_calls

Result:

    The file /app/svcs/tests/test_concurrency.py has been updated successfully.

**Bash**

    command: coverage erase; coverage run -m pytest -q 2>&1 | tail -2; coverage combine -q; coverage report 2>&1 | tail -8; ruff check . && ruff format --check . && mypy src | tail -1

Result:

    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    237 passed, 1 skipped in 1.10s
    src/svcs/_autowire.py          90      2     36      2    97%   24, 112
    src/svcs/_core.py             354      1    104      1    99%   46
    tests/test_autowire.py        272     10      0      0    96%   347-382
    tests/test_concurrency.py     493      1     14      1    99%   739
    -----------------------------------------------------------------------
    TOTAL                        2611     19    194      5    99%
    
    20 files skipped due to complete coverage.
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrency.py
    old_string:             if a_calls > 1:
                    # Without circle detection, this would spawn tasks forever.
                    raise AssertionError
    new_string:             if a_calls > 1:
                    # Without circle detection, we'd spawn tasks forever.
                    pytest.fail("A's factory ran twice.")

Result:

    The file /app/svcs/tests/test_concurrency.py has been updated successfully.

**Bash**

    command: coverage erase; coverage run -m pytest -q 2>&1 | tail -1; coverage combine -q; coverage report 2>&1 | tail -6; git stash push src/svcs/_core.py -q; timeout 60 python -m pytest -q -p no:cacheprovider tests/test_concurrency.py 2>&1 | tail -1; git stash pop -q; git status --short
    timeout: 120000

Result:

    237 passed, 1 skipped in 1.28s
    src/svcs/_core.py          354      1    104      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2610     18    192      4    99%
    
    21 files skipped due to complete coverage.
    27 failed, 3 passed, 1 warning in 0.39s
     M src/svcs/_core.py
    ?? tests/test_concurrency.py

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:             for waiter in creation.waiters:
                    # Waiters whose calls have been cancelled are done already.
                    if not waiter.done():
                        waiter.set_result(outcome)
    
            return svc
    new_string:             for waiter in creation.waiters:
                    # Waiters whose calls have been cancelled are done already.
                    if not waiter.done():
                        waiter.set_result(outcome)
    
                # Like `except ... as e`, don't keep a reference cycle between the
                # exception's traceback and this frame.
                del outcome
    
            return svc

**Bash**

    command: git diff src/

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

Result:

    diff --git a/src/svcs/_core.py b/src/svcs/_core.py
    index f1626df..27015e9 100644
    --- a/src/svcs/_core.py
    +++ b/src/svcs/_core.py
    @@ -6,8 +6,10 @@ from __future__ import annotations
     
     
     # unittest.mock is only needed by get_pings().
    -__lazy_modules__ = ["unittest.mock"]
    +# asyncio is only needed when concurrent Container.aget() calls have to wait.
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
    @@ -561,6 +564,81 @@ def _takes_container(factory: Callable) -> bool:
         )
     
     
    +# What Container.aget()
    [... 9589 characters omitted ...]
    .__enter__()
    +        # _lookup() doesn't handle async factories, so we have to live with
    +        # some repetition.
    +        elif isawaitable(svc):
    +            # Execute the factory. Until now, we've only created the
    +            # awaitable.
    +            svc = await svc
    +
    +            # Factory returned a contextmanager.
    +            match svc:
    +                case AbstractAsyncContextManager() if rs.enter:
    +                    self._on_close.append((rs, svc))
    +                    svc = await svc.__aenter__()
    +                case AbstractContextManager() if rs.enter:
    +                    self._on_close.append((rs, svc))
    +                    svc = svc.__enter__()
    +
    +        self._instantiated[svc_type] = (svc, rs)
    +
    +        return svc

The diff looks right. Next, the changelog entry, which goes under *Fixed* after the existing *Changed* section, following the order in CONTRIBUTING.md.

**Edit**

    replace_all: False
    file_path: /app/svcs/CHANGELOG.md
    old_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    new_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    
    
    ### Fixed
    
    - `svcs.Container.aget()` is now safe to call concurrently.
      If multiple tasks ask a container for the same service at the same time -- for example, using `asyncio.gather()` -- its factory runs only once and they all get the same instance.
      If the creation fails, all of them get the exception.
    
      Services that depend on each other -- including circles that are only closed by concurrent calls -- now raise a `RecursionError` right away, instead of exhausting the recursion limit or hanging.

Result:

    The file /app/svcs/CHANGELOG.md has been updated successfully.

**Bash**

    command: ruff check . && ruff format --check . && mypy src | tail -1; coverage erase; coverage run -m pytest -q 2>&1 | tail -1; coverage combine -q; coverage report 2>&1 | tail -5; for i in 1 2 3 4 5; do python -m pytest -q -p no:randomly tests/test_concurrency.py 2>&1 | tail -1; done; python -W error::RuntimeWarning -m pytest -q tests/test_concurrency.py -W error 2>&1 | tail -2; uv python list --only-installed 2>/dev/null | head

Result:

    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    237 passed, 1 skipped in 0.91s
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2611     18    192      4    99%
    
    21 files skipped due to complete coverage.
    30 passed in 0.07s
    30 passed in 0.08s
    30 passed in 0.07s
    30 passed in 0.08s
    30 passed in 0.07s
    ..............................                                           [100%]
    30 passed in 0.07s
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python3.13
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python3 -> python3.13
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python -> python3
    cpython-3.11.2-linux-x86_64-gnu     /usr/bin/python3.11
    cpython-3.11.2-linux-x86_64-gnu     /usr/bin/python3 -> python3.11

**Bash**

    command: PYTHONPATH=/app/svcs/src:/opt/venv/lib/python3.13/site-packages timeout 120 /usr/bin/python3.11 -m pytest -q -p no:cacheprovider tests/test_concurrency.py tests/test_container.py tests/test_autowire.py 2>&1 | tail -4

Result:

    .............................................                            [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    116 passed, 1 skipped in 0.30s

Python 3.11 passes as well. A final check of the working tree:

**Bash**

    command: git status --short; git stash list; git diff --stat

Result:

     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_concurrency.py
     CHANGELOG.md      |   9 ++
     src/svcs/_core.py | 267 +++++++++++++++++++++++++++++++++++++++++++++++-------
     2 files changed, 243 insertions(+), 33 deletions(-)

Concurrent `Container.aget()` calls for the same service now share one instance, and every point in your spec is covered. The changes are uncommitted in `/app/svcs`: `src/svcs/_core.py`, `CHANGELOG.md` and the new `tests/test_concurrency.py`.

## How it works

- **One creation:** the container keeps a private table of services that are being created right now. The first caller creates the service in its own task, exactly as before. Later callers wait for it and get the same instance.
- **Failures:** if the factory raises an ordinary exception, every waiting caller gets that same exception object and the factory doesn't run again for them. Nothing is remembered, so the next `aget()` tries again.
- **Cancellation:** if the creating caller is cancelled, or stops with any other non-`Exception` error, the waiting callers wake up and one of them runs the factory again. A cancelled waiter just leaves. Once everyone is cancelled, nothing is left running and the container works normally.
- **Independence:** callers only wait for the service they asked for. There is no container-wide lock.
- **No event loop needed:** without concurrent calls for the same service, nothing touches asyncio. `asyncio` is only used when a caller actually has to wait, and it's lazily imported on 3.15.
- **Circular dependencies:** these now raise `RecursionError` straight away, with a message like `Circular dependency: …A -> …B -> …A.`. I kept `RecursionError` so existing `except RecursionError` code keeps working. This also catches circles closed by two tasks, and circles through tasks that a factory spawns itself. Every call in the circle raises, even if one factory swallows the error. Services that only share dependencies still work.
- **Public API:** unchanged. The new container field takes no constructor argument and doesn't affect equality. The old per-service code moved unchanged into `_ainstantiate()`.

## Tests

- **New tests:** 30, covering every factory kind `aget()` supports, local factories, dependencies acquired by other factories (including `aautowire`), failures, cancellation races, independence, circular dependencies, and running without an event loop.
- **Fail without the change:** 27 of the 30 fail against the original `_core.py`, with no hangs. The other 3 pass on purpose: they cover behaviour that was already correct and my change could have broken (running without a loop, and two cancellation edge cases).
- **Full suite:** 237 passed, 1 skipped (it needs Python 3.14+). `ruff check`, `ruff format --check` and `mypy src` pass.
- **Coverage:** every line and branch I added to `src/svcs` is covered. The only gaps are the ones that existed before (code that only runs on other Python versions).
- **Python 3.11:** the core test files also pass on the system Python 3.11. I couldn't test 3.10, 3.12, 3.14 or 3.15 because they aren't installed.

## Behaviour changes worth knowing

- **Single caller:** `aget()` behaves as before, except that circular dependencies fail fast instead of recursing until Python's limit.
- **What isn't shared:** context variables set by a factory are only visible to the caller that ran it, not to callers that waited.
- **Mixed with `get()`:** a synchronous `get()` called during an async creation can still create a second instance, because `get()` was out of scope.

The `versionchanged:: 26.3.0` note is in the `aget()` docstring, and the changelog entry is under *Fixed* in *Unreleased*, without a PR link.
