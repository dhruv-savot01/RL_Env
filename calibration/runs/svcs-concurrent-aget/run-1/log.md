# svcs-concurrent-aget: run-1

I'll start by exploring the repository.

**Bash**

    command: git log --oneline | head -5 && ls -la && cat .github/CONTRIBUTING.md && ls src/svcs tests && wc -l src/svcs/*.py tests/*.py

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

    command: cat conftest.py tests/helpers.py tests/fake_factories.py; sed -n 1,80p CHANGELOG.md; grep -n -A30 "^\[tool.pytest\|^\[tool.coverage" pyproject.toml; cat tox.ini | head -60; python --version; ls tests/integrations

Result:

    # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    import importlib
    
    from doctest import ELLIPSIS
    
    import pytest
    
    from sybil import Sybil
    from sybil.parsers import myst, rest
    
    import svcs
    
    from tests.helpers import CloseMe
    from tests.ifaces import Service
    
    
    markdown_examples = Sybil(
        parsers=[
            myst.DocTestDirectiveParser(optionflags=ELLIPSIS),
            myst.PythonCodeBlockParser(doctest_optionflags=ELLIPSIS),
            myst.SkipParser(),
        ],
        patterns=["*.md"],
    )
    
    rest_examples = Sybil(
        parsers=[
            rest.DocTestParser(optionflags=ELLIPSIS),
            rest.PythonCodeBlockParser(),
        ],
        patterns=["*.py"],
    )
    
    pytest_collect_file = (markdown_examples + rest_examples).pytest()
    
    [... 9070 characters omitted ...]
    "Combined data file ..." output.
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
    Python 3.13.18
    __init__.py
    __pycache__
    test_aiohttp.py
    test_fastapi.py
    test_flask.py
    test_starlette.py

**Bash**

    command: grep -n "requires-python\|dependencies\|^\[dependency-groups\]" -A12 pyproject.toml | head -70; pip list 2>/dev/null | grep -i -E "anyio|trio|pytest|asyncio|coverage"; coverage run -m pytest -q 2>&1 | tail -5; coverage combine -q; coverage report | tail -8

Result:

    17:requires-python = ">=3.10"
    18-classifiers = [
    19-  "Development Status :: 5 - Production/Stable",
    20-  "Programming Language :: Python :: 3.10",
    21-  "Programming Language :: Python :: 3.11",
    22-  "Programming Language :: Python :: 3.12",
    23-  "Programming Language :: Python :: 3.13",
    24-  "Programming Language :: Python :: 3.14",
    25-  "Programming Language :: Python :: 3.15",
    26-  "Typing :: Typed",
    27-]
    28-keywords = [
    29-  "service locator",
    --
    37:dependencies = [
    38-  "attrs>=21.3.0", # attrs namespace
    39-  "typing_extensions>=4.13.0; python_version < '3.15'", # TypeForm
    40-]
    41-
    42:[dependency-groups]
    43-docs = [
    44-  "sphinx>=7.2.2",
    45-  "sphinx-design",
    46-  "sphinx-copybutton",
    47-  "sphinx-notfound-page",
    48-  "sphinxext-opengr
    [... 373 characters omitted ...]
    ................................................ [ 69%]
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

**Bash**

    command: python -c "import pytest_asyncio, sys; print(pytest_asyncio.__version__)"; python -c "import anyio; print('anyio', anyio.__version__)"; python -c "import trio; print('trio')"; ls /usr/bin/python3* ~/.local/bin 2>/dev/null; which -a python3.10 python3.11 python3.12 python3.14 uv tox 2>/dev/null

Result:

    Exit code 1
    1.5.0
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import anyio; print('anyio', anyio.__version__)
                                     ^^^^^^^^^^^^^^^^^
      File "/opt/venv/lib/python3.13/site-packages/anyio/_lazyimport.py", line 43, in __getattr__
        raise AttributeError(
            f"module {module_name!r} has no attribute {name!r}"
        ) from None
    AttributeError: module 'anyio' has no attribute '__version__'
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import trio; print('trio')
        ^^^^^^^^^^^
    ModuleNotFoundError: No module named 'trio'
    /usr/bin/python3
    /usr/bin/python3.11
    /usr/bin/python3.11
    /bin/python3.11
    /usr/local/bin/uv
    /opt/venv/bin/tox

Now let me check the docs for anything relevant to `aget()` concurrency or circular dependencies.

**Grep**

    pattern: RecursionError|concurren|circular|gather
    path: /app/svcs
    -i: True
    glob: !uv.lock
    output_mode: content

Result:

    .github/workflows/ci.yml:11:concurrency:
    .github/workflows/codeql-analysis.yml:9:concurrency:
    .github/workflows/codspeed.yml:18:concurrency:
    .github/workflows/pypi-package.yml:13:concurrency:
    .github/workflows/verify-lockfile.yml:11:concurrency:
    .github/workflows/zizmor.yml:11:concurrency:
    docs/integrations/flask.md:79:- We've found that the necessity to import `get_db` from the place it's defined often leads to **circular imports** and **tight coupling**.
    tests/test_autowire.py:342:        ends up with a ForwardRef in its signature. With circular imports,

No docs to update beyond the docstring and changelog. Now the implementation:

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
    new_string: # unittest.mock is only needed by get_pings().
    # asyncio is only needed if concurrent aget() calls have to wait for each
    # other.
    __lazy_modules__ = ["unittest.mock", "asyncio"]
    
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
    
    
    @attrs.define(eq=False)
    class _Creation:
        """
        A service that is being created by :meth:`Container.aget`.
    
        Concurrent ``aget()`` calls for the same service wait for it instead of
        running the factory again.
        """
    
        finished: bool = False
        succeeded: bool = False
        svc: object = None
        exc: Exception | None = None
        # Creations that someone within this creation is waiting for. Used to
        # detect circular dependencies across tasks.
        waiting_for: list[_Creation] = attrs.Factory(list)
        # Created by the first waiter, so that creations without waiters don't
        # need an asyncio event loop.
        done: asyncio.Future[None] | None = None
    
        def depends_on(self, creations: tuple[_Creation, ...]) -> bool:
            """
            Whether this creation can't finish before one of *creations* does.
            """
            todo = [self]
            seen = set()
            while todo:
                creation = todo.pop()
                if creation.finished or creation in seen:
                    continue
                if creation in creations:
                    return True
    
                seen.add(creation)
                todo.extend(creation.waiting_for)
    
            return False
    
        def finish(self) -> None:
            self.finished = True
            if self.done is not None:
                self.done.set_result(None)
    
    
    # The creations that the current task is part of: the services whose
    # factories it's running and the ones that their factories are running in
    # turn. Child tasks inherit it.
    _creating: ContextVar[tuple[_Creation, ...]] = ContextVar(
        "svcs_creating", default=()
    )

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     ] = attrs.Factory(list)
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated={len(self._instantiated)}, "
    new_string:     ] = attrs.Factory(list)
        _creations: dict[_ServiceType, _Creation] = attrs.field(
            factory=dict, init=False, eq=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated={len(self._instantiated)}, "

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the `aget()` body:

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
    new_string:         .. versionchanged:: 25.1.0
               Synchronous context managers are now entered/exited, too.
    
            .. versionchanged:: 26.3.0
               Concurrent calls for the same service on *asyncio* now share it:
               its factory runs once in the task of one of the callers, and the
               others wait for it. If the factory raises an exception, all waiting
               callers get it. Circular dependencies -- including ones that are
               only closed by concurrent callers -- now raise a
               :exc:`RecursionError` right away.
            """
            rv = [await self._aget_one(svc_type) for svc_type in svc_types]
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            """
            Get a service of *svc_type*. Create it unless it's cached or another
            caller is already creating it -- in that case, wait for it.
            """
            while True:
                if cached := self._instantiated.get(svc_type):
                    return cached[0]
    
                creation = self._creations.get(svc_type)
                if creation is None:
                    creation = self._creations[svc_type] = _Creation()
                    try:
                        return await self._acreate(svc_type, creation)
                    finally:
                        del self._creations[svc_type]
    
                creating = _creating.get()
                if creation.depends_on(creating):
                    msg = (
                        f"Circular dependency: {_full_name(svc_type)} is needed "
                        "to create itself."
                    )
                    raise RecursionError(msg)
    
                if creation.done is None:
                    try:
                        loop = asyncio.get_running_loop()
                    except RuntimeError:
                        # Waiting for other callers only works on asyncio.
                        # Elsewhere, create our own service like we always did.
                        return await self._acreate(svc_type, _Creation())
    
                    creation.done = loop.create_future()
    
                for c in creating:
                    c.waiting_for.append(creation)
                try:
                    # Being cancelled must only affect us, not the other waiters.
                    await asyncio.shield(creation.done)
                finally:
                    for c in creating:
                        c.waiting_for.remove(creation)
    
                if creation.succeeded:
                    return creation.svc
                if creation.exc is not None:
                    raise creation.exc
    
                # Its creator has been cancelled: try again.
    
        async def _acreate(
            self, svc_type: _ServiceType, creation: _Creation
        ) -> object:
            """
            Create a service of *svc_type* in the current task, cache it, and
            report the outcome to *creation*'s waiters.
            """
            token = _creating.set((*_creating.get(), creation))
            try:
                # It's not cached: we've checked without awaiting in between.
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
            except Exception as e:
                creation.exc = e
                raise
            else:
                creation.succeeded = True
                creation.svc = svc
            finally:
                # If neither succeeded nor exc are set, we've been cancelled and
                # the waiters try again.
                _creating.reset(token)
                creation.finish()
    
            return svc

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Let me run the existing suite, linters, and mypy before writing new tests.

**Bash**

    command: python -m pytest -q -p no:cacheprovider 2>&1 | tail -3; ruff check src; ruff format --check src; mypy src 2>&1 | tail -3

Result:

    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.51s
    C901 `_aget_one` is too complex (11 > 10)
        --> src/svcs/_core.py:1239:15
         |
    1237 |         return rv
    1238 |
    1239 |     async def _aget_one(self, svc_type: _ServiceType) -> object:
         |               ^^^^^^^^^
    1240 |         """
    1241 |         Get a service of *svc_type*. Create it unless it's cached or another
         |
    
    Found 1 error.
    8 files already formatted
    Success: no issues found in 8 source files

Ruff flags complexity; I'll split the waiting part into its own method.

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:                 try:
                        return await self._acreate(svc_type, creation)
                    finally:
                        del self._creations[svc_type]
    
                creating = _creating.get()
                if creation.depends_on(creating):
                    msg = (
                        f"Circular dependency: {_full_name(svc_type)} is needed "
                        "to create itself."
                    )
                    raise RecursionError(msg)
    
                if creation.done is None:
                    try:
                        loop = asyncio.get_running_loop()
                    except RuntimeError:
                        # Waiting for other callers only works on asyncio.
                        # Elsewhere, create our own service like we always did.
                        return await self._acreate(svc_type, _Creation())
    
                    creation.done = loop.create_future()
    
                for c in creating:
                    c.waiting_for.append(creation)
                try:
                    # Being cancelled must only affect us, not the other waiters.
                    await asyncio.shield(creation.done)
                finally:
                    for c in creating:
                        c.waiting_for.remove(creation)
    
                if creation.succeeded:
                    return creation.svc
                if creation.exc is not None:
                    raise creation.exc
    
                # Its creator has been cancelled: try again.
    new_string:                 try:
                        return await self._acreate(svc_type, creation)
                    finally:
                        del self._creations[svc_type]
    
                if not await self._await_creation(svc_type, creation):
                    # Waiting for other callers only works on asyncio. Elsewhere,
                    # create our own service like we always did.
                    return await self._acreate(svc_type, _Creation())
    
                if creation.succeeded:
                    return creation.svc
                if creation.exc is not None:
                    raise creation.exc
    
                # Its creator has been cancelled: try again.
    
        async def _await_creation(
            self, svc_type: _ServiceType, creation: _Creation
        ) -> bool:
            """
            Wait until *creation* of a *svc_type* service by another caller is
            finished.
    
            Returns:
                False if we can't wait because there's no running asyncio loop.
    
            Raises:
                RecursionError: If *creation* is waiting for us.
            """
            creating = _creating.get()
            if creation.depends_on(creating):
                msg = (
                    f"Circular dependency: {_full_name(svc_type)} is needed to "
                    "create itself."
                )
                raise RecursionError(msg)
    
            if creation.done is None:
                try:
                    loop = asyncio.get_running_loop()
                except RuntimeError:
                    return False
    
                creation.done = loop.create_future()
    
            for c in creating:
                c.waiting_for.append(creation)
            try:
                # Being cancelled must only affect us, not the other waiters.
                await asyncio.shield(creation.done)
            finally:
                for c in creating:
                    c.waiting_for.remove(creation)
    
            return True

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the tests. Let me look at the test interfaces module first.

**Bash**

    command: cat tests/ifaces.py; sed -n 1,40p tests/test_autowire.py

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
    
    """
    Tests for svcs.autowire() and svcs.aautowire().
    """
    
    import functools
    import sys
    import textwrap
    
    from contextlib
    [... 189 characters omitted ...]
    wire, autowire
    from svcs._autowire import evaluate_forward_ref
    from svcs.exceptions import ServiceNotFoundError
    from tests.fake_factories import (
        async_list_ignores_variadic_args_factory,
        async_list_keyword_arg_with_default_factory,
        async_list_keyword_only_factory,
        async_list_multiple_dependencies_factory,
        async_list_positional_only_arg_with_default_factory,
        async_list_positional_only_factory,
        async_list_string_type_annotation_factory,
        list_ignores_variadic_args_factory,
        list_keyword_arg_with_default_factory,
        list_keyword_only_factory,
        list_multiple_dependencies_factory,
        list_positional_only_arg_with_default_factory,
        list_positional_only_factory,
        list_string_type_annotation_factory,
    )

Now the test module:

**Write**

    file_path: /app/svcs/tests/test_aget_concurrency.py
    content: # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Tests for concurrent svcs.Container.aget() calls.
    """
    
    import asyncio
    import contextvars
    
    from contextlib import asynccontextmanager, contextmanager
    
    import pytest
    
    import svcs
    
    from .ifaces import AnotherService, Service
    
    
    factory_var = contextvars.ContextVar("factory_var")
    
    
    class Connection:
        """
        A service that is compared by identity.
        """
    
    
    class Users:
        def __init__(self, conn: Connection):
            self.conn = conn
    
    
    class Orders:
        def __init__(self, conn: Connection):
            self.conn = conn
    
    
    class Dashboard:
        def __init__(self, users: Users, orders: Orders):
            self.users = users
            self.orders = orders
    
    
    class Recorder:
        """
        Creates connections once its gate is open and records what happens.
        """
    
        def __init__(self):
            self.gate = asyncio.Event()
            self.tasks = []
            self.created = []
            self.cleaned_up = []
    
        async def create(self):
            self.tasks.append(asyncio.current_task())
            await self.gate.wait()
    
            conn = Connection()
            self.created.append(conn)
    
            return conn
    
    
    async def settle():
        """
        Let all other tasks run until they're blocked.
        """
        for _ in range(20):
            await asyncio.sleep(0)
    
    
    def async_function(rec):
        async def factory():
            return await rec.create()
    
        return factory
    
    
    def async_generator(rec):
        async def factory():
            conn = await rec.create()
            yield conn
            rec.cleaned_up.append(conn)
    
        return factory
    
    
    def async_context_manager(rec):
        return lambda: asynccontextmanager(async_generator(rec))()
    
    
    def async_function_returning_async_context_manager(rec):
        async def factory():
            return asynccontextmanager(async_generator(rec))()
    
        return factory
    
    
    def async_function_returning_context_manager(rec):
        async def factory():
            conn = await rec.create()
    
            @contextmanager
            def cm():
                yield conn
                rec.cleaned_up.append(conn)
    
            return cm()
    
        return factory
    
    
    def sync_function_returning_awaitable(rec):
        return lambda: rec.create()
    
    
    FACTORIES = [
        pytest.param(async_function, False, id="async-function"),
        pytest.param(async_generator, True, id="async-generator"),
        pytest.param(async_context_manager, True, id="async-context-manager"),
        pytest.param(
            async_function_returning_async_context_manager,
            True,
            id="async-function-returning-async-context-manager",
        ),
        pytest.param(
            async_function_returning_context_manager,
            True,
            id="async-function-returning-context-manager",
        ),
        pytest.param(
            sync_function_returning_awaitable,
            False,
            id="sync-function-returning-awaitable",
        ),
    ]
    
    
    class TestOneCreation:
        @pytest.mark.asyncio
        @pytest.mark.parametrize(("make_factory", "cleans_up"), FACTORIES)
        async def test_factory_runs_once(self, registry, make_factory, cleans_up):
            """
            Concurrent callers share a service that is being created: its factory
            runs once, they all get the same object, and it's cleaned up once.
            """
            rec = Recorder()
            registry.register_factory(Connection, make_factory(rec))
    
            async with svcs.Container(registry) as container:
                tasks = [
                    asyncio.create_task(container.aget(Connection))
                    for _ in range(3)
                ]
                await settle()
                rec.gate.set()
                conns = await asyncio.gather(*tasks)
    
                (conn,) = rec.created
    
                assert [conn, conn, conn] == conns
    
            assert ([conn] if cleans_up else []) == rec.cleaned_up
    
        @pytest.mark.asyncio
        async def test_local_factory(self, container):
            """
            Container-local factories are run once for concurrent callers, too.
            """
            rec = Recorder()
            container.register_local_factory(Connection, async_generator(rec))
    
            async with container:
                tasks = [
                    asyncio.create_task(container.aget(Connection))
                    for _ in range(2)
                ]
                await settle()
                rec.gate.set()
                conns = await asyncio.gather(*tasks)
    
                (conn,) = rec.created
    
                assert [conn, conn] == conns
    
            assert [conn] == rec.cleaned_up
    
        @pytest.mark.asyncio
        async def test_shared_dependency(self, registry, container):
            """
            Factories that concurrently acquire the same service share it.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
            registry.register_factory(Users, svcs.aautowire(Users))
            registry.register_factory(Orders, svcs.aautowire(Orders))
    
            users_task = asyncio.create_task(container.aget(Users))
            orders_task = asyncio.create_task(container.aget(Orders))
            await settle()
            rec.gate.set()
            users, orders = await asyncio.gather(users_task, orders_task)
    
            (conn,) = rec.created
    
            assert conn is users.conn
            assert conn is orders.conn
    
        @pytest.mark.asyncio
        async def test_multiple_services_in_opposite_order(
            self, registry, container
        ):
            """
            Callers that ask for the same services in a different order share
            them and don't block each other forever.
            """
            users_rec, orders_rec = Recorder(), Recorder()
            registry.register_factory(Users, async_function(users_rec))
            registry.register_factory(Orders, async_function(orders_rec))
    
            t1 = asyncio.create_task(container.aget(Users, Orders))
            t2 = asyncio.create_task(container.aget(Orders, Users))
            await settle()
            users_rec.gate.set()
            orders_rec.gate.set()
            rv1, rv2 = await asyncio.wait_for(asyncio.gather(t1, t2), timeout=5)
    
            (users,) = users_rec.created
            (orders,) = orders_rec.created
    
            assert [users, orders] == rv1
            assert [orders, users] == rv2
    
    
    class TestFailures:
        @pytest.mark.asyncio
        async def test_waiters_get_exception(self, registry, container):
            """
            If the creation fails, all waiting callers get the exception without
            running the factory again. The next call tries again.
            """
            rec = Recorder()
            exc = ValueError("boom")
    
            async def factory():
                conn = await rec.create()
                if len(rec.created) == 1:
                    raise exc
    
                return conn
    
            registry.register_factory(Connection, factory)
    
            tasks = [
                asyncio.create_task(container.aget(Connection)) for _ in range(3)
            ]
            await settle()
            rec.gate.set()
            rvs = await asyncio.gather(*tasks, return_exceptions=True)
    
            assert [exc, exc, exc] == rvs
            assert all(rv is exc for rv in rvs)
            assert 1 == len(rec.tasks)
    
            conn = await container.aget(Connection)
    
            assert rec.created[1] is conn
            assert conn is await container.aget(Connection)
    
    
    class TestCancellation:
        @pytest.mark.asyncio
        async def test_waiter_cancelled(self, registry, container):
            """
            Cancelling a waiting caller doesn't affect the others.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
    
            creator = asyncio.create_task(container.aget(Connection))
            await settle()
            waiter = asyncio.create_task(container.aget(Connection))
            other = asyncio.create_task(container.aget(Connection))
            await settle()
            waiter.cancel()
    
            with pytest.raises(asyncio.CancelledError):
                await waiter
    
            assert not creator.done()
            assert not other.done()
    
            rec.gate.set()
            conns = await asyncio.gather(creator, other)
    
            (conn,) = rec.created
    
            assert [conn, conn] == conns
    
        @pytest.mark.asyncio
        async def test_waiter_times_out(self, registry, container):
            """
            A timeout of a waiting caller doesn't affect the creator.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
    
            creator = asyncio.create_task(container.aget(Connection))
            await settle()
    
            with pytest.raises(asyncio.TimeoutError):
                await asyncio.wait_for(container.aget(Connection), timeout=0.01)
    
            assert not creator.done()
    
            rec.gate.set()
    
            assert rec.created == [await creator]
    
        @pytest.mark.asyncio
        async def test_creator_cancelled(self, registry):
            """
            If the caller that is creating the service is cancelled, a waiting
            caller creates it in its own task instead and all waiting callers get
            that service. It's cleaned up once.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_generator(rec))
    
            async with svcs.Container(registry) as container:
                creator = asyncio.create_task(container.aget(Connection))
                await settle()
                waiters = [
                    asyncio.create_task(container.aget(Connection))
                    for _ in range(2)
                ]
                await settle()
                creator.cancel()
                await settle()
    
                assert creator.cancelled()
    
                rec.gate.set()
                conns = await asyncio.gather(*waiters)
    
                (conn,) = rec.created
    
                assert [conn, conn] == conns
                assert 2 == len(rec.tasks)
                assert creator is rec.tasks[0]
                assert rec.tasks[1] in waiters
    
            assert [conn] == rec.cleaned_up
    
        @pytest.mark.asyncio
        async def test_all_cancelled(self, registry, container):
            """
            If all callers are cancelled, nothing keeps running and the container
            remains usable.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
    
            tasks = [
                asyncio.create_task(container.aget(Connection)) for _ in range(3)
            ]
            await settle()
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
    
            assert all(task.cancelled() for task in tasks)
            assert {asyncio.current_task()} == asyncio.all_tasks()
    
            rec.gate.set()
            conn = await asyncio.wait_for(container.aget(Connection), timeout=5)
    
            assert [conn] == rec.created
    
    
    class TestIndependence:
        @pytest.mark.asyncio
        async def test_unrelated_services_dont_wait(self, registry, container):
            """
            A service that is slow to create doesn't delay unrelated services or
            services that are already created.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
            registry.register_factory(Users, svcs.aautowire(Users))
    
            async def make_service():
                await asyncio.sleep(0)
                return Service()
    
            registry.register_factory(Service, make_service)
            registry.register_value(AnotherService, AnotherService())
            another = await container.aget(AnotherService)
    
            users_task = asyncio.create_task(container.aget(Users))
            await settle()
    
            rv = await asyncio.wait_for(
                container.aget(Service, AnotherService), timeout=5
            )
    
            assert [Service(), another] == rv
            assert another is rv[1]
            assert not users_task.done()
    
            rec.gate.set()
    
            assert rec.created == [(await users_task).conn]
    
    
    class TestCircularDependencies:
        @pytest.mark.asyncio
        async def test_needs_itself(self, registry, container):
            """
            A service whose factory needs the service itself raises a
            RecursionError without running the factory again.
            """
            calls = 0
    
            async def factory(svcs_container):
                nonlocal calls
                calls += 1
    
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
    
            with pytest.raises(RecursionError, match="Circular dependency: "):
                await asyncio.wait_for(container.aget(Service), timeout=5)
    
            assert 1 == calls
    
            with pytest.raises(RecursionError):
                await asyncio.wait_for(container.aget(Service), timeout=5)
    
            assert 2 == calls
    
        @pytest.mark.asyncio
        async def test_need_each_other(self, registry, container):
            """
            Services that need each other raise a RecursionError.
            """
            calls = []
    
            async def make_service(svcs_container):
                calls.append(Service)
                return await svcs_container.aget(AnotherService)
    
            async def make_another_service(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, make_service)
            registry.register_factory(AnotherService, make_another_service)
    
            with pytest.raises(RecursionError):
                await asyncio.wait_for(container.aget(Service), timeout=5)
    
            assert [Service, AnotherService] == calls
    
        @pytest.mark.asyncio
        async def test_closed_by_concurrent_callers(self, registry, container):
            """
            If one caller creates A, which needs B, while another caller creates
            B, which needs A, both raise instead of waiting for each other
            forever.
            """
            calls = []
    
            async def make_service(svcs_container):
                calls.append(Service)
                await asyncio.sleep(0)
                return await svcs_container.aget(AnotherService)
    
            async def make_another_service(svcs_container):
                calls.append(AnotherService)
                await asyncio.sleep(0)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, make_service)
            registry.register_factory(AnotherService, make_another_service)
    
            rvs = await asyncio.wait_for(
                asyncio.gather(
                    container.aget(Service),
                    container.aget(AnotherService),
                    return_exceptions=True,
                ),
                timeout=5,
            )
    
            assert [RecursionError, RecursionError] == [type(rv) for rv in rvs]
            assert [Service, AnotherService] == calls
            assert not container._creations
    
        @pytest.mark.asyncio
        async def test_closed_by_child_task(self, registry, container):
            """
            A circle that is closed by a task that a factory started raises
            instead of waiting for the factory forever.
            """
            calls = []
    
            async def make_service(svcs_container):
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def make_another_service(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, make_service)
            registry.register_factory(AnotherService, make_another_service)
    
            with pytest.raises(RecursionError):
                await asyncio.wait_for(container.aget(Service), timeout=5)
    
            assert [Service, AnotherService] == calls
    
        @pytest.mark.asyncio
        async def test_concurrent_diamond(self, registry, container):
            """
            A service whose factory concurrently needs two services that both
            need the same service -- which is being created by another caller --
            isn't circular. Neither is waiting for it.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
            registry.register_factory(Users, svcs.aautowire(Users))
            registry.register_factory(Orders, svcs.aautowire(Orders))
    
            async def make_dashboard(svcs_container):
                users, orders = await asyncio.gather(
                    svcs_container.aget(Users), svcs_container.aget(Orders)
                )
                return Dashboard(users, orders)
    
            registry.register_factory(Dashboard, make_dashboard)
    
            conn_task = asyncio.create_task(container.aget(Connection))
            await settle()
            creator = asyncio.create_task(container.aget(Dashboard))
            await settle()
            waiter = asyncio.create_task(container.aget(Dashboard))
            await settle()
            rec.gate.set()
            conn, dashboard, dashboard2 = await asyncio.wait_for(
                asyncio.gather(conn_task, creator, waiter), timeout=5
            )
    
            assert [conn] == rec.created
            assert dashboard is dashboard2
            assert conn is dashboard.users.conn
            assert conn is dashboard.orders.conn
    
        @pytest.mark.asyncio
        async def test_wait_for_service_that_waited_for_us(
            self, registry, container
        ):
            """
            A caller that has just created a service can wait for another
            service whose creation has been waiting for it. That's not circular.
            """
            rec = Recorder()
            registry.register_factory(Connection, async_function(rec))
            registry.register_factory(Users, svcs.aautowire(Users))
    
            async def get_both():
                conn = await container.aget(Connection)
                return conn, await container.aget(Users)
    
            both_task = asyncio.create_task(get_both())
            await settle()
            users_task = asyncio.create_task(container.aget(Users))
            await settle()
            rec.gate.set()
            (conn, users), users2 = await asyncio.wait_for(
                asyncio.gather(both_task, users_task), timeout=5
            )
    
            assert [conn] == rec.created
            assert users is users2
            assert conn is users.conn
    
    
    class TestCallerTask:
        @pytest.mark.asyncio
        async def test_factory_runs_in_caller_task(self, registry, container):
            """
            The factory runs in the task of a caller and context variables that
            it sets are visible to that caller.
            """
            rec = Recorder()
    
            async def factory():
                factory_var.set("factory was here")
                return await rec.create()
    
            registry.register_factory(Connection, factory)
    
            async def caller():
                conn = await container.aget(Connection)
                return conn, factory_var.get(None)
    
            tasks = [asyncio.create_task(caller()) for _ in range(2)]
            await settle()
            rec.gate.set()
            (conn, var), (conn2, _) = await asyncio.gather(*tasks)
    
            assert [tasks[0]] == rec.tasks
            assert "factory was here" == var
            assert conn is conn2
    
    
    class Suspend:
        """
        An awaitable that suspends once, like on an event loop that isn't
        asyncio.
        """
    
        def __await__(self):
            yield
    
    
    class TestWithoutEventLoop:
        def test_single_caller(self, registry, container):
            """
            aget() works without a running asyncio event loop.
            """
    
            async def factory():
                await Suspend()
                return 42
    
            registry.register_factory(int, factory)
    
            coro = container.aget(int)
    
            assert coro.send(None) is None
    
            with pytest.raises(StopIteration) as ei:
                coro.send(None)
    
            assert 42 == ei.value.value
    
        def test_concurrent_callers(self, registry, container):
            """
            Without a running asyncio event loop, concurrent callers can't wait
            for each other, so they create their own services like before.
            """
            created = []
    
            async def factory():
                await Suspend()
                created.append(Connection())
                return created[-1]
    
            registry.register_factory(Connection, factory)
    
            callers = [
                (contextvars.copy_context(), container.aget(Connection))
                for _ in range(2)
            ]
            for ctx, coro in callers:
                ctx.run(coro.send, None)
    
            rvs = []
            for ctx, coro in callers:
                with pytest.raises(StopIteration) as ei:
                    ctx.run(coro.send, None)
                rvs.append(ei.value.value)
    
            assert 2 == len(created)
            assert created == rvs
    
            with pytest.raises(StopIteration) as ei:
                container.aget(Connection).send(None)
    
            assert created[1] is ei.value.value

Result:

    File created successfully at: /app/svcs/tests/test_aget_concurrency.py (file state is current in your context — no need to Read it back)

**Bash**

    command: python -m pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | tail -20
    timeout: 120000

Result:

    ........................                                                 [100%]
    24 passed in 0.12s

All pass. Now let me confirm they fail without the change by stashing the source edits:

**Bash**

    command: git stash push src/svcs/_core.py -q && timeout 300 python -m pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | grep -E "passed|failed|PASS|FAIL" | tail -30; git stash pop -q && git status --short
    timeout: 320000

Result:

    Terminated
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

Something hangs on the old code (expected for the child-task circle, which is an unbounded loop there). Let me run each test individually with a timeout to see the old-code outcome:

**Bash**

    command: git stash push src/svcs/_core.py -q
    for t in $(python -m pytest -q -p no:cacheprovider --collect-only tests/test_aget_concurrency.py 2>/dev/null | grep ::); do
      r=$(timeout 20 python -m pytest -q -p no:cacheprovider "$t" 2>&1 | tail -1); echo "$(echo $t | sed 's/.*:://') => ${r:-TIMEOUT/HANG}"
    done
    git stash pop -q; git status --short
    timeout: 600000

Result:

    test_factory_runs_once[async-function] => 1 failed in 0.04s
    test_factory_runs_once[async-generator] => 1 failed in 0.04s
    test_factory_runs_once[async-context-manager] => 1 failed in 0.04s
    test_factory_runs_once[async-function-returning-async-context-manager] => 1 failed in 0.04s
    test_factory_runs_once[async-function-returning-context-manager] => 1 failed in 0.04s
    test_factory_runs_once[sync-function-returning-awaitable] => 1 failed in 0.04s
    test_local_factory => 1 failed in 0.04s
    test_shared_dependency => 1 failed in 0.04s
    test_multiple_services_in_opposite_order => 1 failed in 0.04s
    test_waiters_get_exception => 1 failed in 0.04s
    test_waiter_cancelled => 1 failed in 0.04s
    test_waiter_times_out => 1 passed in 0.04s
    test_creator_cancelled => 1 failed in 0.04s
    test_all_cancelled => 1 passed in 0.03s
    test_unrelated_services_dont_wait => 1 passed in 0.02s
    test_needs_itself => 1 failed in 0.04s
    test_need_each_other => 1 failed in 0.04s
    test_closed_by_concurrent_callers => 1 failed in 0.06s
    test_closed_by_child_task => TIMEOUT/HANG
    test_concurrent_diamond => 1 failed in 0.04s
    test_wait_for_service_that_waited_for_us => 1 failed in 0.04s
    test_factory_runs_in_caller_task => 1 failed in 0.04s
    test_single_caller => 1 passed in 0.02s
    test_concurrent_callers => 1 passed in 0.02s
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_aget_concurrency.py
    old_string:         calls = []
    
            async def make_service(svcs_container):
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def make_another_service(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)
    new_string:         calls = []
    
            async def make_service(svcs_container):
                # Fail instead of starting tasks forever.
                assert Service not in calls
    
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def make_another_service(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)

**Bash**

    command: git stash push src/svcs/_core.py -q
    timeout 30 python -m pytest -q -p no:cacheprovider "tests/test_aget_concurrency.py::TestCircularDependencies::test_closed_by_child_task" 2>&1 | grep -E "Error|passed|failed" | tail -4
    git stash pop -q; git status --short
    timeout: 60000

Result:

    The file /app/svcs/tests/test_aget_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

Result:

            with pytest.raises(RecursionError):
    E       AssertionError: assert Service not in [<class 'tests.ifaces.Service'>, <class 'tests.ifaces.AnotherService'>]
    tests/test_aget_concurrency.py:514: AssertionError
    1 failed in 0.10s
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

Now it fails cleanly. Next: full suite with coverage, lint, format, and mypy.

**Bash**

    command: rm -f .coverage .coverage.*; coverage run -m pytest -q -p no:cacheprovider 2>&1 | tail -2; coverage combine -q; coverage report | tail -8; ruff check . && ruff format --check . && mypy src | tail -1
    timeout: 300000

Result:

    Exit code 1
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    231 passed, 1 skipped in 0.95s
    src/svcs/_autowire.py               90      2     36      2    97%   24, 112
    src/svcs/_core.py                  346      1    100      1    99%   47
    tests/test_aget_concurrency.py     373      1     10      0    99%   518
    tests/test_autowire.py             272     10      0      0    96%   347-382
    ----------------------------------------------------------------------------
    TOTAL                             2483     19    186      4    99%
    
    20 files skipped due to complete coverage.
    PLW0108 Lambda may be unnecessary; consider inlining inner function
      --> tests/test_aget_concurrency.py:92:12
       |
    91 | def async_context_manager(rec):
    92 | 
    [... 183 characters omitted ...]
    xt_manager(rec):
       -     return lambda: asynccontextmanager(async_generator(rec))()
    92 +     return asynccontextmanager(async_generator(rec))
    93 |
       |
    note: This is an unsafe fix and may change runtime behavior
    
    PLW0108 Lambda may be unnecessary; consider inlining inner function
       --> tests/test_aget_concurrency.py:117:12
        |
    116 | def sync_function_returning_awaitable(rec):
    117 |     return lambda: rec.create()
        |            ^^^^^^^^^^^^^^^^^^^^
    help: Inline function call
        |
    116 | def sync_function_returning_awaitable(rec):
        -     return lambda: rec.create()
    117 +     return rec.create
    118 |
        |
    note: This is an unsafe fix and may change runtime behavior
    
    Found 2 errors.
    2 unsafe fixes available with `--fix --unsafe-fixes`.

Line 47 of `_core.py` is the pre-existing version-specific import (it was uncovered on the baseline too). I'll fix the test-side items: the unreachable `return` line and the two lint warnings.

**Bash**

    command: python - <<'EOF'
    p = "tests/test_aget_concurrency.py"
    s = open(p).read()
    s = s.replace("""def async_context_manager(rec):
        return lambda: asynccontextmanager(async_generator(rec))()
    """, """def async_context_manager(rec):
        return asynccontextmanager(async_generator(rec))
    """)
    s = s.replace("""def sync_function_returning_awaitable(rec):
        return lambda: rec.create()
    """, """def sync_function_returning_awaitable(rec):
        def factory():
            return rec.create()
    
        return factory
    """)
    s = s.replace("""            calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    """, """            calls.append(Service)
                await asyncio.gather(svcs_container.aget(AnotherService))
    """)
    open(p, "w").write(s)
    EOF
    rm -f .coverage .coverage.*; coverage run -m pytest -q -p no:cacheprovider 2>&1 | tail -1; coverage combine -q; coverage report | tail -7; ruff check . && ruff format --check . && mypy src | tail -1
    timeout: 300000

Result:

    231 passed, 1 skipped in 1.10s
    src/svcs/_autowire.py       90      2     36      2    97%   24, 112
    src/svcs/_core.py          346      1    100      1    99%   47
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2484     18    186      4    99%
    
    21 files skipped due to complete coverage.
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    [This command modified 1 file you've previously read: tests/test_aget_concurrency.py. Call Read before editing.]

**Bash**

    command: for i in $(seq 1 30); do python -m pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | tail -1; done | sort | uniq -c; /usr/bin/python3.11 -c "import attrs, pytest, pytest_asyncio" 2>&1 | tail -1
    timeout: 300000

Result:

         12 24 passed in 0.07s
         16 24 passed in 0.08s
          1 24 passed in 0.09s
          1 24 passed in 0.10s
    ModuleNotFoundError: No module named 'attrs'

Stable across 30 runs. Python 3.11 has no dependencies installed; let me see whether uv can build an offline env from its cache:

**Bash**

    command: cd /tmp && uv venv -q /tmp/v311 --python /usr/bin/python3.11 --offline 2>&1 | tail -2 && VIRTUAL_ENV=/tmp/v311 uv pip install -q --offline attrs typing_extensions pytest pytest-asyncio sybil 2>&1 | tail -3
    timeout: 120000

Result:

          conclude that your requirements are unsatisfiable.
    
    hint: Packages were unavailable because the network was disabled. When the network is disabled, registry packages may only be read from the cache.
    Shell cwd was reset to /app/svcs

**Edit**

    replace_all: False
    file_path: /app/svcs/CHANGELOG.md
    old_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    new_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    
    - Concurrent `svcs.Container.aget()` calls for the same service now share it on *asyncio*, for example when you fan out using `asyncio.gather()`.
      Its factory runs once in the task of one of the callers, and the others wait for it.
      If it raises an exception, all waiting callers get it.
      If the caller that is creating it is cancelled, a waiting caller takes over.
      Circular dependencies -- including ones that are only closed by concurrent callers -- now raise a `RecursionError` right away instead of after hitting the recursion limit.

**Bash**

    command: git diff src/

Result:

    The file /app/svcs/CHANGELOG.md has been updated successfully.

Result:

    diff --git a/src/svcs/_core.py b/src/svcs/_core.py
    index f1626df..b623928 100644
    --- a/src/svcs/_core.py
    +++ b/src/svcs/_core.py
    @@ -6,8 +6,11 @@ from __future__ import annotations
     
     
     # unittest.mock is only needed by get_pings().
    -__lazy_modules__ = ["unittest.mock"]
    +# asyncio is only needed if concurrent aget() calls have to wait for each
    +# other.
    +__lazy_modules__ = ["unittest.mock", "asyncio"]
     
    +import asyncio
     import inspect
     import logging
     import sys
    @@ -21,6 +24,7 @@ from contextlib import (
         contextmanager,
         suppress,
     )
    +from contextvars import ContextVar
     from inspect import (
         isasyncgenfunction,
         isawaitable,
    @@ -561,6 +565,58 @@ def _takes_container(factory: Callable) -> bool:
         )
     
     
    +@attrs.define(eq=
    [... 5819 characters omitted ...]
    if rs.enter and isinstance(svc, AbstractAsyncContextManager):
                     self._on_close.append((rs, svc))
    @@ -1192,10 +1340,16 @@ class Container:
                             svc = svc.__enter__()
     
                 self._instantiated[svc_type] = (svc, rs)
    -
    -            rv.append(svc)
    -
    -        if len(rv) == 1:
    -            return rv[0]
    -
    -        return rv
    +        except Exception as e:
    +            creation.exc = e
    +            raise
    +        else:
    +            creation.succeeded = True
    +            creation.svc = svc
    +        finally:
    +            # If neither succeeded nor exc are set, we've been cancelled and
    +            # the waiters try again.
    +            _creating.reset(token)
    +            creation.finish()
    +
    +        return svc

The diff looks right. Final check of the working tree, and removal of the coverage data files I generated:

**Bash**

    command: rm -f .coverage .coverage.*; git status --short; python -m pytest -q -p no:cacheprovider 2>&1 | tail -1
    timeout: 300000

Result:

     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py
    231 passed, 1 skipped in 0.55s

`Container.aget()` now shares a service between concurrent callers on asyncio, and all five requirements are covered by tests. The full suite passes (231 passed, 1 skipped as before), and `ruff check`, `ruff format --check` and `mypy src` are clean. The changes are in the working tree, not committed.

## How it works (`src/svcs/_core.py`)

- **Tracking creations in progress.** Each container keeps a private record of the services currently being created (`_creations`; not an `__init__` parameter, no new public names).
    - The first caller registers the creation and runs the factory in its own task, using the original creation code unchanged.
    - Later callers wait for the result. If it fails, they get the same exception object; nothing is remembered, so the next call tries again.
- **No event loop needed without concurrency.** The asyncio future is only created when a second caller actually has to wait, so a single caller never touches asyncio. `asyncio` is also added to `__lazy_modules__`, so on 3.15 it's only imported if needed.
- **Cancellation.** Waiters wait through `asyncio.shield()`, so cancelling one only affects that one. If the caller running the factory is cancelled, the waiters wake up and one of them runs the factory again in its own task. If all callers are cancelled, nothing is left running and the record is cleared.
- **Circular dependencies.** A context variable records which creations the current task is part of; child tasks inherit it. Each waiter also records what it's waiting for. Before waiting, a caller checks whether the creation it wants is (directly or indirectly) waiting for it. If so, it raises `RecursionError` straight away instead of hitting the recursion limit. This covers:
    - circles within one task,
    - circles closed by another task (A↔B),
    - circles closed by a task that a factory started.

  Shared dependencies, including a concurrent diamond, still work.

## Decisions you may want to check

- **`RecursionError` for circles.** I kept the exception type that circles already raise, so existing `except RecursionError` code still works.
- **Concurrent callers without asyncio** (e.g. trio): they can't wait, so each runs its own factory, which is exactly what happens today. The alternative was to crash with "no running event loop".
- **Cancelled context managers stay registered.** If the caller entering a context manager is cancelled, that manager stays in the cleanup list, as it does today. Changing that would change behavior for a single caller. For generator-based managers, cleaning up a cancelled one does nothing.
- **A rare pattern now raises.** A factory for `A` that registers a different local factory for `A` and then calls `aget(A)` used to work; it now raises `RecursionError`. I judged that acceptable.

## Tests (`tests/test_aget_concurrency.py`, 24 tests)

- **What they cover:** one creation for six kinds of async factory, local factories and services acquired by other factories; failures; cancelling a waiter, the creator, or everyone, plus timeouts; independence; the circle cases above; the factory running in the caller's task and its context variables staying visible; and use without an event loop.
- **Against the old code:** 19 fail. The other 5 pass either way because they guard behavior that must not change (timeouts, all-cancelled, independence, no event loop). The child-task circle used to hang forever; the test now fails cleanly instead.
- **Coverage:** every line and branch added to `src/svcs` is covered. The only gap in `_core.py` is line 47, the version-specific import that was already uncovered before.
- **Flakiness:** I ran the new tests 30 times with no failures.

**Not run:** I could only test on Python 3.13; there's no network to install dependencies for other versions. I checked by hand that the code and tests only use APIs available on 3.10.

I also added a changelog entry under *Unreleased → Changed* without a PR link, and a `versionchanged:: 26.3.0` note in the `aget()` docstring.
