# svcs-concurrent-aget: run-2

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

    command: cat conftest.py tests/helpers.py && head -60 CHANGELOG.md && sed -n '/\[tool.pytest/,/^\[tool.mypy/p;/coverage/,/^$/p' pyproject.toml && cat .python-version-default && python --version && ls tests/integrations && grep -rn "async\|anyio\|trio" pyproject.toml | head -20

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
    
    [... 4922 characters omitted ...]
    ackages"]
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
      'pytest\.fail\(',
      'pytest\.fail\(',
    ]
    ]
    
    
    
    [tool.interrogate]
    omit-covered-files = true
    verbose = 2
    fail-under = 100
    whitelist-regex = ["test_.*"]
    
    
    [tool.mypy]
    3.15
    Python 3.13.18
    __init__.py
    __pycache__
    test_aiohttp.py
    test_fastapi.py
    test_flask.py
    test_starlette.py
    54:  "pytest-asyncio",
    62:tests = ["pytest", "pytest-asyncio", "sybil>=6"]
    178:asyncio_default_fixture_loop_scope = "function"

**Bash**

    command: grep -n "requires-python\|python_requires" pyproject.toml; cat tox.ini | head -40; python -m pytest -q -x 2>&1 | tail -5; pip list 2>/dev/null | grep -i -E "anyio|trio|pytest|asyncio"

Result:

    17:requires-python = ">=3.10"
    # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    [tox]
    requires =
        tox>=4.51.0
        tox-uv-bare
    env_list =
        lint-{ruff,pre-commit},
        docs-{build,doctests},
        typing-{mypy,pyright,ty,pyrefly},
        3.1{0-5}-mypy,
        3.1{0-5}-tests{,-optional},
        coverage-{combine,report}
    
    
    [pkgenv]
    pass_env = SETUPTOOLS_SCM_PRETEND_VERSION
    
    
    [testenv]
    runner = uv-venv-lock-runner
    package = wheel
    wheel_build_env = .pkg
    dependency_groups =
        mypy: mypy
        tests: cov
        optional: optional
        docs: docs
    commands =
        tests: coverage run -m pytest {posargs}
        mypy: mypy typing_tests docs/examples/starlette/simple_starlette_app.py
    
    
    # Split combine/report in 2 to avoid excessive "Combined data file ..." output.
    [testenv:coverage-combine]
    base_python_file = .python-version-default
    depends = *-tests*
    package = skip
    ........................................................................ [ 69%]
    ................................................................         [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.50s

Baseline is green. Let me check the docs for relevant sections and the benchmarks.

**Bash**

    command: ls docs benchmarks; grep -rn -i "concurren\|gather\|RecursionError\|circular\|thread" docs/*.md docs/*.rst src/svcs README.md 2>/dev/null | head -30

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

**Bash**

    command: grep -n -i "aget\|async\|^#" docs/core-concepts.md | head -60

Result:

    1:# Core Concepts
    9:## Registries
    37:### Multiple factories for the same type
    60:# Create the two connection engines
    66:# Clunky, but works universally:
    71:# Works with Mypy, ty, and Pyrefly, but NOT with Pyright:
    74:# Works with Mypy, ty, and Pyrefly, but NOT with Pyright:
    77:# Register the factories to the aliases
    91:### Cleanup
    110:You can also use a registry as an (async) context manager that (a)closes automatically on exit.
    115:## Containers
    117:A **{class}`svcs.Container`** uses a {class}`svcs.Registry` to lookup registered types and uses that information to create instances and to take care of their life cycles when you call its {meth}`~svcs.Container.get` or {meth}`~svcs.Container.aget` method:
    139:Our {doc}`integrations/index` offe
    [... 610 characters omitted ...]
    4:# The global connection factory that creates and cleans up vanilla
    265:# connections.
    268:# Create a type alias with an idiomatic name.
    290:### Health checks
    296:If you have async services (factory or ping callable), you can use {meth}`~svcs.ServicePing.aping()` instead.
    297:`aping()` works with sync services, too, so you can use it universally in async code.
    298:You can look at the {attr}`~svcs.ServicePing.is_async` property to check whether you *need* to use `aping()`, though.
    328:## Life cycle summary
    338:## Debugging registrations
    367:## API reference
    376:   :members: get, aget, get_abstract, aget_abstract, register_local_factory, register_local_value, close, aclose, get_pings, __contains__
    379:   :members: name, ping, aping, is_async

**Read**

    file_path: /app/svcs/docs/core-concepts.md
    offset: 115
    limit: 100

Result:

    115	## Containers
    116	
    117	A **{class}`svcs.Container`** uses a {class}`svcs.Registry` to lookup registered types and uses that information to create instances and to take care of their life cycles when you call its {meth}`~svcs.Container.get` or {meth}`~svcs.Container.aget` method:
    118	
    119	```python
    120	>>> container = svcs.Container(registry)
    121	
    122	>>> uuid.UUID in container
    123	False
    124	>>> u = container.get(uuid.UUID)
    125	>>> u
    126	UUID('...')
    127	>>> uuid.UUID in container
    128	True
    129	>>> # Calling get() again returns the SAME UUID instance!
    130	>>> # Good for DB connections, bad for UUIDs.
    131	>>> u is container.get(uuid.UUID)
    132	True
    133	>>> container.get(str)
    134	'Hello World'
    135	```
    136	
    137	A container lives as long as you
    [... 3327 characters omitted ...]
    iling cleanups are logged at warning level but otherwise ignored.
    197	
    198	::: {important}
    199	The key idea is that your business code doesn't have to care about cleaning up services it has acquired.
    200	:::
    201	
    202	That makes testing even easier because the business code makes fewer assumptions about the object it's getting.
    203	
    204	*svcs* will raise a {class}`ResourceWarning` if a container with pending cleanups is garbage-collected.
    205	
    206	(local-registries)=
    207	
    208	### Container-local registries
    209	
    210	::: {versionadded} 23.21.0
    211	:::
    212	
    213	Sometimes, you want to register a factory or value that's only valid within a container.
    214	For example, you might want to register a factory that depends on data from a request object.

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
    new_string: # unittest.mock is only needed by get_pings().
    # asyncio is only needed when concurrent aget() calls have to wait.
    __lazy_modules__ = ["asyncio", "unittest.mock"]
    
    import asyncio
    import inspect
    import logging
    import sys
    import warnings
    
    from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (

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

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the bookkeeping class, context variable, and cycle check. They go right before `Container`:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: T10 = TypeVar("T10")
    
    
    @attrs.define
    class Container:
    new_string: T10 = TypeVar("T10")
    
    
    @attrs.define(eq=False)
    class _Creation:
        """
        A service that is being created by :meth:`Container.aget`.
    
        Attributes:
            blocked_on:
                Creations that this one is currently waiting for: the ones that its
                factory started and the ones that its factory waits for. A creation
                can appear more than once.
    
            done:
                Resolved once the creation is over; created by the first caller
                that has to wait.
    
            exc: The exception that the creation failed with, if any.
        """
    
        blocked_on: list[_Creation] = attrs.Factory(list)
        done: asyncio.Future[None] | None = None
        exc: Exception | None = None
    
    
    # The creations that the current aget() call is nested in, outermost first.
    _creating: ContextVar[tuple[_Creation, ...]] = ContextVar(
        "svcs_creating", default=()
    )
    
    
    def _is_blocked_on_any(
        creation: _Creation, chain: tuple[_Creation, ...]
    ) -> bool:
        """
        Check whether *creation* (transitively) waits for any creation in *chain*.
        """
        seen: set[_Creation] = set()
        todo = {creation}
        while todo:
            if not todo.isdisjoint(chain):
                return True
    
            seen |= todo
            todo = {b for c in todo for b in c.blocked_on} - seen
    
        return False
    
    
    @attrs.define
    class Container:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     ] = attrs.Factory(list)
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated={len(self._instantiated)}, "
    new_string:     ] = attrs.Factory(list)
        _pending: dict[_ServiceType, _Creation] = attrs.field(
            factory=dict, init=False, eq=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated={len(self._instantiated)}, "

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Next, I'll split the registry lookup out of `_lookup` so `aget()` can find the registered service without calling the factory:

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
            Look up *svc_type* first in the local registry, then in the registry.
            """
            if self._lazy_local_registry is not None:
                with suppress(ServiceNotFoundError):
                    return self._lazy_local_registry.get_registered_service_for(
                        svc_type
                    )
    
            return self.registry.get_registered_service_for(svc_type)

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Now the `aget()` body itself:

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
               Concurrent calls for the same service now share it: the factory
               runs once in the task of one of the callers, and the others wait
               for it. If the creation fails, all waiting callers get the
               exception. If the creating caller is cancelled, one of the others
               takes over. Circular dependencies -- including those that are only
               closed by concurrent callers -- raise a :exc:`RecursionError`.
               Sharing only works on *asyncio*.
            """
            rv = [await self._aget_one(svc_type) for svc_type in svc_types]
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            """
            Get a service of *svc_type*, either from the cache, by creating it, or
            by waiting for a concurrent caller that is creating it.
            """
            while True:
                if cached_data := self._instantiated.get(svc_type):
                    return cached_data[0]
    
                rs = self._get_registered_service_for(svc_type)
                chain = _creating.get()
    
                creation = self._pending.get(svc_type)
                if creation is None:
                    return await self._acreate(svc_type, rs, chain)
    
                # Waiting for a creation that waits for us would never finish.
                if _is_blocked_on_any(creation, chain):
                    msg = f"Circular dependency while acquiring {rs.name}."
                    raise RecursionError(msg)
    
                if creation.done is None:
                    try:
                        loop = asyncio.get_running_loop()
                    except RuntimeError:
                        # Sharing only works on asyncio. Elsewhere, create our own
                        # instance like we always did.
                        return await self._ainstantiate(svc_type, rs)
    
                    creation.done = loop.create_future()
    
                if chain:
                    chain[-1].blocked_on.append(creation)
                try:
                    # Shielded, so cancelling us doesn't cancel the other waiters.
                    await asyncio.shield(creation.done)
                finally:
                    if chain:
                        chain[-1].blocked_on.remove(creation)
    
                if creation.exc is not None:
                    raise creation.exc
    
                # Either the service is cached now or its creator has been
                # interrupted (for example, cancelled) and we try again.
    
        async def _acreate(
            self,
            svc_type: _ServiceType,
            rs: RegisteredService,
            chain: tuple[_Creation, ...],
        ) -> object:
            """
            Create a service of *svc_type* in the current task and let concurrent
            callers wait for it.
            """
            creation = _Creation()
            self._pending[svc_type] = creation
            if chain:
                chain[-1].blocked_on.append(creation)
            token = _creating.set((*chain, creation))
            try:
                return await self._ainstantiate(svc_type, rs)
            except Exception as e:
                # Other exceptions like cancellation only concern the caller that
                # created the service. Waiting callers try again instead.
                creation.exc = e
                raise
            finally:
                _creating.reset(token)
                if chain:
                    chain[-1].blocked_on.remove(creation)
                del self._pending[svc_type]
                if creation.done is not None:
                    creation.done.set_result(None)
    
        async def _ainstantiate(
            self, svc_type: _ServiceType, rs: RegisteredService
        ) -> object:
            """
            Create a service of *svc_type* using *rs*, enter it if necessary, and
            cache it.
            """
            svc = rs.factory(self) if rs.takes_container else rs.factory()
    
            if rs.enter and isinstance(svc, AbstractAsyncContextManager):

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1340

Result:

    1340	                        self._on_close.append((rs, svc))
    1341	                        svc = await svc.__aenter__()
    1342	                    case AbstractContextManager() if rs.enter:
    1343	                        self._on_close.append((rs, svc))
    1344	                        svc = svc.__enter__()
    1345	
    1346	            self._instantiated[svc_type] = (svc, rs)
    1347	
    1348	            rv.append(svc)
    1349	
    1350	        if len(rv) == 1:
    1351	            return rv[0]
    1352	
    1353	        return rv
    1354	

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1310
    limit: 32

Result:

    1310	                chain[-1].blocked_on.remove(creation)
    1311	            del self._pending[svc_type]
    1312	            if creation.done is not None:
    1313	                creation.done.set_result(None)
    1314	
    1315	    async def _ainstantiate(
    1316	        self, svc_type: _ServiceType, rs: RegisteredService
    1317	    ) -> object:
    1318	        """
    1319	        Create a service of *svc_type* using *rs*, enter it if necessary, and
    1320	        cache it.
    1321	        """
    1322	        svc = rs.factory(self) if rs.takes_container else rs.factory()
    1323	
    1324	        if rs.enter and isinstance(svc, AbstractAsyncContextManager):
    1325	                self._on_close.append((rs, svc))
    1326	                svc = await svc.__aenter__()
    1327	            el
    [... 2 characters omitted ...]
     rs.enter and isinstance(svc, AbstractContextManager):
    1328	                self._on_close.append((rs, svc))
    1329	                svc = svc.__enter__()
    1330	            # _lookup() doesn't handle async factories, so we have to live with
    1331	            # some repetition.
    1332	            elif isawaitable(svc):
    1333	                # Execute the factory. Until now, we've only created the
    1334	                # awaitable.
    1335	                svc = await svc
    1336	
    1337	                # Factory returned a contextmanager.
    1338	                match svc:
    1339	                    case AbstractAsyncContextManager() if rs.enter:
    1340	                        self._on_close.append((rs, svc))
    1341	                        svc = await svc.__aenter__()

Now I'll dedent the rest of the old loop body into `_ainstantiate`:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         if rs.enter and isinstance(svc, AbstractAsyncContextManager):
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
    new_string:         if rs.enter and isinstance(svc, AbstractAsyncContextManager):
                self._on_close.append((rs, svc))
                svc = await svc.__aenter__()
            elif rs.enter and isinstance(svc, AbstractContextManager):
                self._on_close.append((rs, svc))
                svc = svc.__enter__()
            # We have to live with some repetition with get() here.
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
    
            return svc

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

Now I'll run the existing suite and the linters:

**Bash**

    command: python -m pytest -q 2>&1 | tail -3; ruff check src tests; ruff format --check src tests; mypy src 2>&1 | tail -3

Result:

    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.57s
    All checks passed!
    24 files already formatted
    Success: no issues found in 8 source files

The existing suite, ruff, and mypy all pass. Next I'll write the tests. Let me look at the test interfaces and fake factories first.

**Bash**

    command: cat tests/ifaces.py; sed -n 1,40p tests/fake_factories.py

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

`Service() == Service()` is `True` because these are dataclasses, so the tests have to compare with `is`. Now the test module:

**Write**

    file_path: /app/svcs/tests/test_concurrent_aget.py
    content: # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Tests for concurrent Container.aget() calls for the same service.
    """
    
    import asyncio
    
    from contextlib import asynccontextmanager, contextmanager
    from contextvars import ContextVar
    
    import pytest
    
    import svcs
    
    from .ifaces import AnotherService, Service, YetAnotherService
    
    
    class Gate:
        """
        Lets factories block until the test opens the gate, and counts how often
        they have been started, finished, and cleaned up.
        """
    
        def __init__(self):
            self.event = asyncio.Event()
            self.started = 0
            self.finished = 0
            self.closed = 0
    
        async def wait(self):
            self.started += 1
            await self.event.wait()
            self.finished += 1
    
        def open(self):
            self.event.set()
    
    
    async def settle():
        """
        Give all other tasks a chance to run until they block.
        """
        for _ in range(10):
            await asyncio.sleep(0)
    
    
    def async_function(gate):
        async def factory():
            await gate.wait()
            return Service()
    
        return factory
    
    
    def async_function_taking_container(gate):
        async def factory(svcs_container):
            await gate.wait()
            return Service()
    
        return factory
    
    
    def async_generator(gate):
        async def factory():
            await gate.wait()
            yield Service()
            gate.closed += 1
    
        return factory
    
    
    def async_context_manager(gate):
        @asynccontextmanager
        async def factory():
            await gate.wait()
            yield Service()
            gate.closed += 1
    
        return factory
    
    
    def async_function_returning_async_context_manager(gate):
        @asynccontextmanager
        async def cm():
            yield Service()
            gate.closed += 1
    
        async def factory():
            await gate.wait()
            return cm()
    
        return factory
    
    
    def async_function_returning_context_manager(gate):
        @contextmanager
        def cm():
            yield Service()
            gate.closed += 1
    
        async def factory():
            await gate.wait()
            return cm()
    
        return factory
    
    
    def aautowired(gate):
        async def make(dep: AnotherService):
            await gate.wait()
            return Service()
    
        return svcs.aautowire(make)
    
    
    @pytest.fixture(name="gate")
    def _gate():
        return Gate()
    
    
    @pytest.fixture(name="ctr")
    async def _ctr(registry):
        async with svcs.Container(registry) as ctr:
            yield ctr
    
    
    class TestSharing:
        @pytest.mark.parametrize(
            ("make_factory", "num_closed"),
            [
                (async_function, 0),
                (async_function_taking_container, 0),
                (async_generator, 1),
                (async_context_manager, 1),
                (async_function_returning_async_context_manager, 1),
                (async_function_returning_context_manager, 1),
                (aautowired, 0),
            ],
        )
        @pytest.mark.asyncio
        async def test_factory_runs_once(
            self, registry, gate, make_factory, num_closed
        ):
            """
            If multiple tasks ask for a service while it's being created, its
            factory runs once, everybody gets the same instance, and it's cleaned
            up once.
            """
            registry.register_value(AnotherService, AnotherService())
            registry.register_factory(Service, make_factory(gate))
    
            async with svcs.Container(registry) as container:
                tasks = [
                    asyncio.create_task(container.aget(Service)) for _ in range(3)
                ]
                await settle()
                gate.open()
                svc1, svc2, svc3 = await asyncio.gather(*tasks)
    
                assert svc1 is svc2
                assert svc1 is svc3
                assert svc1 is await container.aget(Service)
                assert 1 == gate.started
    
            assert num_closed == gate.closed
    
        @pytest.mark.asyncio
        async def test_local_factory(self, registry, ctr, gate):
            """
            Services from container-local factories are shared, too.
            """
            registry.register_factory(Service, async_function(Gate()))
            ctr.register_local_factory(Service, async_generator(gate))
    
            tasks = [asyncio.create_task(ctr.aget(Service)) for _ in range(2)]
            await settle()
            gate.open()
            svc1, svc2 = await asyncio.gather(*tasks)
    
            assert svc1 is svc2
            assert 1 == gate.started
    
            await ctr.aclose()
    
            assert 1 == gate.closed
    
        @pytest.mark.asyncio
        async def test_dependencies(self, registry, ctr, gate):
            """
            Services that are acquired by factories are shared with concurrent
            callers -- no matter whether they ask for them directly or through
            other factories.
            """
    
            async def service_factory(svcs_container):
                return Service(), await svcs_container.aget(AnotherService)
    
            async def yet_another_service_factory(svcs_container):
                return YetAnotherService(), await svcs_container.aget(
                    AnotherService
                )
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, async_generator(gate))
            registry.register_factory(
                YetAnotherService, yet_another_service_factory
            )
    
            tasks = [
                asyncio.create_task(ctr.aget(Service)),
                asyncio.create_task(ctr.aget(AnotherService)),
                asyncio.create_task(ctr.aget(YetAnotherService)),
            ]
            await settle()
            gate.open()
            (_, dep1), dep2, (_, dep3) = await asyncio.gather(*tasks)
    
            assert dep1 is dep2
            assert dep1 is dep3
            assert 1 == gate.started
    
            await ctr.aclose()
    
            assert 1 == gate.closed
    
        @pytest.mark.asyncio
        async def test_shared_dependencies_are_not_circular(
            self, registry, ctr, gate
        ):
            """
            Services that are created concurrently -- even from within the same
            factory -- and depend on the same service are not circular.
            """
    
            async def needs_both(svcs_container):
                return await asyncio.gather(
                    svcs_container.aget(AnotherService),
                    svcs_container.aget(YetAnotherService),
                )
    
            async def needs_int(svcs_container):
                return await svcs_container.aget(int)
    
            async def int_factory():
                await gate.wait()
                return 42
    
            registry.register_factory(Service, needs_both)
            registry.register_factory(AnotherService, needs_int)
            registry.register_factory(YetAnotherService, needs_int)
            registry.register_factory(int, int_factory)
    
            task = asyncio.create_task(ctr.aget(Service))
            await settle()
            gate.open()
    
            assert [42, 42] == await asyncio.wait_for(task, timeout=5)
            assert 1 == gate.started
    
        @pytest.mark.asyncio
        async def test_factory_runs_in_task_of_caller(self, registry, ctr, gate):
            """
            The factory runs in the task of a caller, so context variables that it
            sets are visible to that caller.
            """
            var = ContextVar("var", default=None)
    
            async def factory():
                await gate.wait()
                var.set("set by factory")
                return asyncio.current_task()
    
            async def caller():
                return await ctr.aget(Service), var.get()
    
            registry.register_factory(Service, factory)
    
            tasks = [asyncio.create_task(caller()) for _ in range(3)]
            await settle()
            gate.open()
            results = await asyncio.gather(*tasks)
    
            assert [
                (tasks[0], "set by factory"),
                (tasks[0], None),
                (tasks[0], None),
            ] == results
    
    
    class TestFailures:
        @pytest.mark.asyncio
        async def test_waiters_get_exception(self, registry, ctr, gate):
            """
            If the creation fails, all callers that have been waiting for it get
            the exception without the factory running again. The next call tries
            again.
            """
            exc = ValueError("boom")
    
            async def factory():
                await gate.wait()
                if gate.started == 1:
                    raise exc
                return Service()
    
            registry.register_factory(Service, factory)
    
            tasks = [asyncio.create_task(ctr.aget(Service)) for _ in range(3)]
            await settle()
            gate.open()
            results = await asyncio.gather(*tasks, return_exceptions=True)
    
            assert [exc, exc, exc] == results
            assert 1 == gate.started
    
            svc = await ctr.aget(Service)
    
            assert isinstance(svc, Service)
            assert 2 == gate.started
    
    
    class TestCancellation:
        @pytest.mark.asyncio
        async def test_creator_cancelled(self, registry, gate):
            """
            If the caller that creates the service is cancelled, the others still
            get a working -- shared -- service, and it's cleaned up once.
            """
            registry.register_factory(Service, async_generator(gate))
    
            async with svcs.Container(registry) as container:
                tasks = [
                    asyncio.create_task(container.aget(Service)) for _ in range(3)
                ]
                await settle()
                tasks[0].cancel()
                await settle()
                gate.open()
                results = await asyncio.gather(*tasks, return_exceptions=True)
    
                assert isinstance(results[0], asyncio.CancelledError)
                assert isinstance(results[1], Service)
                assert results[1] is results[2]
                assert 2 == gate.started
                assert 1 == gate.finished
    
            assert 1 == gate.closed
    
        @pytest.mark.asyncio
        async def test_waiter_cancelled(self, registry, ctr, gate):
            """
            Cancelling a caller that waits for a service doesn't affect the
            others.
            """
            registry.register_factory(Service, async_function(gate))
    
            tasks = [asyncio.create_task(ctr.aget(Service)) for _ in range(3)]
            await settle()
            tasks[1].cancel()
            await settle()
            gate.open()
            results = await asyncio.gather(*tasks, return_exceptions=True)
    
            assert isinstance(results[0], Service)
            assert isinstance(results[1], asyncio.CancelledError)
            assert results[0] is results[2]
            assert 1 == gate.started
    
        @pytest.mark.asyncio
        async def test_waiter_cancelled_after_creation(self, registry, ctr):
            """
            A caller that is cancelled after the service has been created, but
            before it could pick it up, only cancels itself.
            """
            tasks = []
    
            async def factory():
                await asyncio.sleep(0)
                tasks[1].cancel()
                return Service()
    
            registry.register_factory(Service, factory)
    
            tasks.extend(
                asyncio.create_task(ctr.aget(Service)) for _ in range(3)
            )
            results = await asyncio.gather(*tasks, return_exceptions=True)
    
            assert isinstance(results[0], Service)
            assert isinstance(results[1], asyncio.CancelledError)
            assert results[0] is results[2]
    
        @pytest.mark.asyncio
        async def test_all_cancelled(self, registry, ctr, gate):
            """
            If all callers are cancelled, nothing keeps running and the container
            remains usable.
            """
            registry.register_factory(Service, async_function(gate))
    
            tasks = [asyncio.create_task(ctr.aget(Service)) for _ in range(3)]
            await settle()
            for t in tasks:
                t.cancel()
            results = await asyncio.gather(*tasks, return_exceptions=True)
            await settle()
    
            assert all(isinstance(r, asyncio.CancelledError) for r in results)
            assert {asyncio.current_task()} == asyncio.all_tasks()
            assert 0 == gate.finished
            assert Service not in ctr
    
            gate.open()
            svc = await asyncio.wait_for(ctr.aget(Service), timeout=5)
    
            assert isinstance(svc, Service)
            assert 2 == gate.started
            assert 1 == gate.finished
    
    
    class TestIndependence:
        @pytest.mark.asyncio
        async def test_slow_service_does_not_block_others(
            self, registry, ctr, gate
        ):
            """
            A service that is slow to create doesn't delay calls for unrelated or
            already created services.
            """
    
            async def another_service_factory():
                await asyncio.sleep(0)
                return AnotherService()
    
            registry.register_factory(Service, async_function(gate))
            registry.register_factory(AnotherService, another_service_factory)
            registry.register_factory(YetAnotherService, YetAnotherService)
            yas = await ctr.aget(YetAnotherService)
    
            slow = asyncio.create_task(ctr.aget(Service))
            await settle()
    
            as_, yas2 = await asyncio.wait_for(
                ctr.aget(AnotherService, YetAnotherService), timeout=5
            )
    
            assert isinstance(as_, AnotherService)
            assert yas is yas2
            assert not slow.done()
    
            gate.open()
            await slow
    
    
    class TestCircularDependencies:
        @pytest.mark.asyncio
        async def test_in_one_task(self, registry, ctr):
            """
            Services that need each other raise a RecursionError immediately.
            """
            calls = []
    
            async def service_factory(svcs_container):
                calls.append(Service)
                return await svcs_container.aget(AnotherService)
    
            async def another_service_factory(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, another_service_factory)
    
            with pytest.raises(
                RecursionError,
                match=r"^Circular dependency while acquiring tests\.ifaces\.Service\.$",
            ):
                await ctr.aget(Service)
    
            assert [Service, AnotherService] == calls
            assert Service not in ctr
            assert AnotherService not in ctr
    
        @pytest.mark.asyncio
        async def test_through_subtasks(self, registry, ctr):
            """
            Circles that are closed by tasks that a factory spawns raise instead of
            hanging.
            """
            calls = []
    
            async def service_factory(svcs_container):
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def another_service_factory(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, another_service_factory)
    
            with pytest.raises(RecursionError):
                await asyncio.wait_for(ctr.aget(Service), timeout=5)
    
            assert [Service, AnotherService] == calls
    
        @pytest.mark.asyncio
        async def test_closed_by_concurrent_callers(self, registry, ctr, gate):
            """
            If one task creates A, which needs B, while another creates B, which
            needs A, all calls involved raise.
            """
            calls = []
    
            async def service_factory(svcs_container):
                calls.append(Service)
                await gate.wait()
                return await svcs_container.aget(AnotherService)
    
            async def another_service_factory(svcs_container):
                calls.append(AnotherService)
                await gate.wait()
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service_factory)
            registry.register_factory(AnotherService, another_service_factory)
    
            tasks = [
                asyncio.create_task(ctr.aget(Service)),
                asyncio.create_task(ctr.aget(AnotherService)),
                asyncio.create_task(ctr.aget(Service)),
            ]
            await settle()
            gate.open()
            results = await asyncio.wait_for(
                asyncio.gather(*tasks, return_exceptions=True), timeout=5
            )
    
            assert all(isinstance(r, RecursionError) for r in results)
            assert [Service, AnotherService] == calls
    
        @pytest.mark.asyncio
        async def test_closed_through_nested_creation(self, registry, ctr, gate):
            """
            Circles are detected even if the creation that closes them is nested
            in the factory of another one: one task creates A, which creates B,
            which waits for C, while another task creates C, which needs A.
            """
            calls = []
    
            async def a_factory(svcs_container):
                calls.append(Service)
                return await svcs_container.aget(AnotherService)
    
            async def b_factory(svcs_container):
                calls.append(AnotherService)
                return await svcs_container.aget(YetAnotherService)
    
            async def c_factory(svcs_container):
                calls.append(YetAnotherService)
                await gate.wait()
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, a_factory)
            registry.register_factory(AnotherService, b_factory)
            registry.register_factory(YetAnotherService, c_factory)
    
            tasks = [asyncio.create_task(ctr.aget(YetAnotherService))]
            await settle()
            tasks.append(asyncio.create_task(ctr.aget(Service)))
            await settle()
            gate.open()
            results = await asyncio.wait_for(
                asyncio.gather(*tasks, return_exceptions=True), timeout=5
            )
    
            assert all(isinstance(r, RecursionError) for r in results)
            assert [YetAnotherService, Service, AnotherService] == calls
    
    
    class Suspend:
        """
        Suspends a coroutine without needing an event loop.
        """
    
        def __await__(self):
            yield
    
    
    def step(coro):
        """
        Run *coro* until it suspends or finishes. Return whether it's finished
        and its result.
        """
        try:
            coro.send(None)
        except StopIteration as e:
            return True, e.value
    
        return False, None
    
    
    def run(coro):
        """
        Run *coro* to completion without an event loop.
        """
        while True:
            done, rv = step(coro)
            if done:
                return rv
    
    
    class TestWithoutAsyncio:
        def test_single_caller(self, registry, container):
            """
            Without concurrent callers, aget() works without a running asyncio
            event loop -- including services that are acquired by factories.
            """
    
            async def another_service_factory():
                await Suspend()
                yield AnotherService()
    
            async def service_factory(svcs_container):
                await Suspend()
                return Service(), await svcs_container.aget(AnotherService)
    
            container.registry.register_factory(Service, service_factory)
            container.registry.register_factory(
                AnotherService, another_service_factory
            )
    
            svc, dep = run(container.aget(Service))
    
            assert svc is run(container.aget(Service))[0]
            assert dep is run(container.aget(AnotherService))
    
            run(container.aclose())
    
        def test_circular(self, registry, container):
            """
            Circular dependencies raise without a running asyncio event loop.
            """
            calls = []
    
            async def factory(svcs_container):
                calls.append(Service)
                await Suspend()
                return await svcs_container.aget(Service)
    
            container.registry.register_factory(Service, factory)
    
            with pytest.raises(RecursionError):
                run(container.aget(Service))
    
            assert [Service] == calls
    
        def test_concurrent_callers_create_own(self, registry, container):
            """
            Without asyncio, concurrent callers can't wait for each other, so they
            create their own instances like they always did.
            """
            started = 0
    
            async def factory():
                nonlocal started
                started += 1
                await Suspend()
                return Service()
    
            container.registry.register_factory(Service, factory)
    
            coro1 = container.aget(Service)
            coro2 = container.aget(Service)
    
            assert (False, None) == step(coro1)
            assert (False, None) == step(coro2)
    
            _, svc1 = step(coro1)
            _, svc2 = step(coro2)
    
            assert svc1 is not svc2
            assert 2 == started

Result:

    File created successfully at: /app/svcs/tests/test_concurrent_aget.py (file state is current in your context — no need to Read it back)

The `ctr` fixture is async, which needs `pytest_asyncio.fixture` in strict mode. Let me check how the codebase handles that:

**Grep**

    pattern: pytest_asyncio|async def _
    path: /app/svcs/tests
    output_mode: content

Result:

    tests/test_autowire.py:716:            async def __aenter__(self):
    tests/test_autowire.py:720:            async def __aexit__(self, *exc_info):
    tests/test_autowire.py:744:            async def __call__(self, svc: Service) -> tuple:
    tests/test_concurrent_aget.py:125:async def _ctr(registry):

No async fixtures anywhere in the suite, so I'll drop `ctr` and use the existing `container` fixture. Every test that registers a cleanup already closes the container explicitly.

**Bash**

    command: python - <<'EOF'
    import re, pathlib
    p = pathlib.Path("tests/test_concurrent_aget.py")
    s = p.read_text()
    s = s.replace('''@pytest.fixture(name="ctr")
    async def _ctr(registry):
        async with svcs.Container(registry) as ctr:
            yield ctr
    
    
    ''', "")
    s = re.sub(r"\bctr\b", "container", s)
    p.write_text(s)
    EOF
    ruff format tests/test_concurrent_aget.py && ruff check tests/test_concurrent_aget.py; python -m pytest -q tests/test_concurrent_aget.py -p no:randomly 2>&1 | tail -30

Result:

    1 file reformatted
    All checks passed!
    
    self = <Container(instantiated=0, cleanups=0)>
    svc_type = <class 'tests.ifaces.Service'>
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            """
            Get a service of *svc_type*, either from the cache, by creating it, or
            by waiting for a concurrent caller that is creating it.
            """
            while True:
                if cached_data := self._instantiated.get(svc_type):
                    return cached_data[0]
        
                rs = self._get_registered_service_for(svc_type)
                chain = _creating.get()
        
                creation = self._pending.get(svc_type)
                if creation is None:
                    return await self._acreate(svc_type, rs, chain)
        
                # Waiting for a creation that waits for us would never finish.
                if _is_blocked_on_any(creation, chain):
                    msg = f"Circular dependency while acquiring {rs.name}."
    >               raise RecursionError(msg)
    E               RecursionError: Circular dependency while acquiring tests.ifaces.Service.
    
    src/svcs/_core.py:1258: RecursionError
    =========================== short test summary info ============================
    FAILED tests/test_concurrent_aget.py::TestWithoutAsyncio::test_concurrent_callers_create_own
    1 failed, 23 passed in 0.77s
    [This command modified 1 file you've previously read: tests/test_concurrent_aget.py. Call Read before editing.]

**Read**

    file_path: /app/svcs/tests/test_concurrent_aget.py
    offset: 530

Result:

    530	
    531	        async def another_service_factory(svcs_container):
    532	            calls.append(AnotherService)
    533	            await gate.wait()
    534	            return await svcs_container.aget(Service)
    535	
    536	        registry.register_factory(Service, service_factory)
    537	        registry.register_factory(AnotherService, another_service_factory)
    538	
    539	        tasks = [
    540	            asyncio.create_task(container.aget(Service)),
    541	            asyncio.create_task(container.aget(AnotherService)),
    542	            asyncio.create_task(container.aget(Service)),
    543	        ]
    544	        await settle()
    545	        gate.open()
    546	        results = await asyncio.wait_for(
    547	            asyncio.gather(*tasks, return_exceptions=True), ti
    [... 4184 characters omitted ...]
    thout asyncio, concurrent callers can't wait for each other, so they
    674	        create their own instances like they always did.
    675	        """
    676	        started = 0
    677	
    678	        async def factory():
    679	            nonlocal started
    680	            started += 1
    681	            await Suspend()
    682	            return Service()
    683	
    684	        container.registry.register_factory(Service, factory)
    685	
    686	        coro1 = container.aget(Service)
    687	        coro2 = container.aget(Service)
    688	
    689	        assert (False, None) == step(coro1)
    690	        assert (False, None) == step(coro2)
    691	
    692	        _, svc1 = step(coro1)
    693	        _, svc2 = step(coro2)
    694	
    695	        assert svc1 is not svc2
    696	        assert 2 == started
    697	

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrent_aget.py
    old_string: def step(coro):
        """
        Run *coro* until it suspends or finishes. Return whether it's finished
        and its result.
        """
        try:
            coro.send(None)
        except StopIteration as e:
            return True, e.value
    
        return False, None
    
    
    def run(coro):
        """
        Run *coro* to completion without an event loop.
        """
        while True:
            done, rv = step(coro)
            if done:
                return rv
    new_string: class Task:
        """
        A minimal task that runs a coroutine without an event loop.
    
        Like the tasks of real event loops, it runs its coroutine in its own copy
        of the current context.
        """
    
        def __init__(self, coro):
            self.coro = coro
            self.context = contextvars.copy_context()
    
        def step(self):
            """
            Run the coroutine until it suspends or finishes. Return whether it's
            finished and its result.
            """
            try:
                self.context.run(self.coro.send, None)
            except StopIteration as e:
                return True, e.value
    
            return False, None
    
    
    def run(coro):
        """
        Run *coro* to completion without an event loop.
        """
        task = Task(coro)
        while True:
            done, rv = task.step()
            if done:
                return rv

Result:

    The file /app/svcs/tests/test_concurrent_aget.py has been updated successfully.

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrent_aget.py
    old_string:         coro1 = container.aget(Service)
            coro2 = container.aget(Service)
    
            assert (False, None) == step(coro1)
            assert (False, None) == step(coro2)
    
            _, svc1 = step(coro1)
            _, svc2 = step(coro2)
    new_string:         task1 = Task(container.aget(Service))
            task2 = Task(container.aget(Service))
    
            assert (False, None) == task1.step()
            assert (False, None) == task2.step()
    
            _, svc1 = task1.step()
            _, svc2 = task2.step()

Result:

    The file /app/svcs/tests/test_concurrent_aget.py has been updated successfully.

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrent_aget.py
    old_string: import asyncio
    
    from contextlib import asynccontextmanager, contextmanager
    new_string: import asyncio
    import contextvars
    
    from contextlib import asynccontextmanager, contextmanager

Result:

    The file /app/svcs/tests/test_concurrent_aget.py has been updated successfully.

**Bash**

    command: sed -i 's/^from contextvars import ContextVar$//' tests/test_concurrent_aget.py && sed -i 's/var = ContextVar("var", default=None)/var = contextvars.ContextVar("var", default=None)/' tests/test_concurrent_aget.py && ruff format tests/test_concurrent_aget.py && ruff check tests/test_concurrent_aget.py && python -m pytest -q tests/test_concurrent_aget.py 2>&1 | tail -5

Result:

    Exit code 1
    1 file left unchanged
    I001 [*] Import block is un-sorted or un-formatted
      --> tests/test_concurrent_aget.py:9:1
       |
     7 |   """
     8 |
     9 | / import asyncio
    10 | | import contextvars
    11 | |
    12 | | from contextlib import asynccontextmanager, contextmanager
    13 | |
    14 | |
    15 | | import pytest
    16 | |
    17 | | import svcs
    18 | |
    19 | | from .ifaces import AnotherService, Service, YetAnotherService
       | |______________________________________________________________^
    help: Organize imports
       |
    13 |
       -
    14 | import pytest
       |
    
    Found 1 error.
    [*] 1 fixable with `--fix`.

**Bash**

    command: ruff check --fix -q tests/test_concurrent_aget.py && ruff format tests/test_concurrent_aget.py && python -m pytest -q tests/test_concurrent_aget.py 2>&1 | tail -5

Result:

    1 file left unchanged
    ........................                                                 [100%]
    24 passed in 0.10s
    [This command modified 1 file you've previously read: tests/test_concurrent_aget.py. Call Read before editing.]

All 24 pass. Now I'll check that they fail without the change, by stashing only `src/`:

**Bash**

    command: git stash push -q -- src && timeout 120 python -m pytest -q tests/test_concurrent_aget.py -p no:cacheprovider 2>&1 | grep -E "PASSED|FAILED|passed|failed" | sed 's/ - .*//' ; git stash pop -q && git status --short

Result:

    Terminated
     M src/svcs/_core.py
    ?? tests/test_concurrent_aget.py
    Command did not complete within its 120s timeout and was moved to the background (ID: b3w2dupzk). Output is being written to: /tmp/claude-0/-app-svcs/0d937d64-0d3c-4bee-86a3-69833a5e201f/tasks/b3w2dupzk.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.

**Bash**

    command: git diff --stat; git stash list; cat /tmp/claude-0/-app-svcs/0d937d64-0d3c-4bee-86a3-69833a5e201f/tasks/b3w2dupzk.output | tail -3

Result:

     src/svcs/_core.py | 226 ++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 186 insertions(+), 40 deletions(-)
    ?? tests/test_concurrent_aget.py
    
    [exited with code 0]

**Bash**

    command: mkdir -p /tmp/orig && git show HEAD:src/svcs/_core.py > /tmp/orig/_core.py && cp src/svcs/_core.py /tmp/orig/_core_new.py && cp /tmp/orig/_core.py src/svcs/_core.py
    for t in $(python -m pytest -q --collect-only tests/test_concurrent_aget.py 2>/dev/null | grep '::'); do
      r=$(timeout 10 python -m pytest -q -p no:cacheprovider "$t" 2>&1 | tail -1); echo "$? $t :: ${r:0:60}"
    done
    cp /tmp/orig/_core_new.py src/svcs/_core.py; git diff --stat
    timeout: 400000

Result:

    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_function-0] :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_function_taking_container-0] :: 1 failed in 0.05s
    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_generator-1] :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_context_manager-1] :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_function_returning_async_context_manager-1] :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestSharing::test_factory_runs_once[async_function_returning_context_manager-1] :: 1 failed in 0.05s
    0 tests/test_concur
    [... 1147 characters omitted ...]
    iled in 0.04s
    0 tests/test_concurrent_aget.py::TestCircularDependencies::test_through_subtasks :: 
    0 tests/test_concurrent_aget.py::TestCircularDependencies::test_closed_by_concurrent_callers :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestCircularDependencies::test_closed_through_nested_creation :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestWithoutAsyncio::test_single_caller :: 1 passed in 0.02s
    0 tests/test_concurrent_aget.py::TestWithoutAsyncio::test_circular :: 1 failed in 0.04s
    0 tests/test_concurrent_aget.py::TestWithoutAsyncio::test_concurrent_callers_create_own :: 1 passed in 0.02s
     src/svcs/_core.py | 226 ++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 186 insertions(+), 40 deletions(-)

**Bash**

    command: grep -n "test_through_subtasks" -A 22 tests/test_concurrent_aget.py

Result:

    492:    async def test_through_subtasks(self, registry, container):
    493-        """
    494-        Circles that are closed by tasks that a factory spawns raise instead of
    495-        hanging.
    496-        """
    497-        calls = []
    498-
    499-        async def service_factory(svcs_container):
    500-            calls.append(Service)
    501-            (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
    502-            return svc
    503-
    504-        async def another_service_factory(svcs_container):
    505-            calls.append(AnotherService)
    506-            return await svcs_container.aget(Service)
    507-
    508-        registry.register_factory(Service, service_factory)
    509-        registry.register_factory(AnotherService, another_service_factory)
    510-
    511-        with pytest.raises(RecursionError):
    512-            await asyncio.wait_for(container.aget(Service), timeout=5)
    513-
    514-        assert [Service, AnotherService] == calls

**Read**

    file_path: /app/svcs/tests/test_concurrent_aget.py
    offset: 496
    limit: 12

Result:

    496	        """
    497	        calls = []
    498	
    499	        async def service_factory(svcs_container):
    500	            calls.append(Service)
    501	            (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
    502	            return svc
    503	
    504	        async def another_service_factory(svcs_container):
    505	            calls.append(AnotherService)
    506	            return await svcs_container.aget(Service)
    507	

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrent_aget.py
    old_string:         async def service_factory(svcs_container):
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    new_string:         async def service_factory(svcs_container):
                if calls:
                    pytest.fail("Circle wasn't detected.")
                calls.append(Service)
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc

Result:

    The file /app/svcs/tests/test_concurrent_aget.py has been updated successfully.

Now verifying that test fails cleanly on the old code, then measuring coverage of the full suite with my change:

**Bash**

    command: cp /tmp/orig/_core.py src/svcs/_core.py; timeout 30 python -m pytest -q -p no:cacheprovider "tests/test_concurrent_aget.py::TestCircularDependencies::test_through_subtasks" 2>&1 | grep -E "Failed:|passed|failed"; cp /tmp/orig/_core_new.py src/svcs/_core.py; git diff --stat
    rm -f .coverage*; coverage run -m pytest -q 2>&1 | tail -2; coverage combine -q; coverage report
    timeout: 200000

Result:

    E           Failed: Circle wasn't detected.
    1 failed in 0.09s
     src/svcs/_core.py | 226 ++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 186 insertions(+), 40 deletions(-)
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    231 passed, 1 skipped in 0.91s
    Name                            Stmts   Miss Branch BrPart  Cover   Missing
    ---------------------------------------------------------------------------
    src/svcs/__init__.py               21      5      2      1    74%   33-38
    src/svcs/_autowire.py              90      2     36      2    97%   24, 112
    src/svcs/_core.py                 336      1     94      1    99%   46
    tests/test_autowire.py            272     10      0      0    96%   347-382
    tests/test_concurrent_aget.py     381      1      8      0    99%   504
    ---------------------------------------------------------------------------
    TOTAL                            2481     19    178      4    99%
    
    20 files skipped due to complete coverage.

**Read**

    file_path: /app/svcs/tests/test_concurrent_aget.py
    offset: 498
    limit: 10

Result:

    498	
    499	        async def service_factory(svcs_container):
    500	            if calls:
    501	                pytest.fail("Circle wasn't detected.")
    502	            calls.append(Service)
    503	            (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
    504	            return svc
    505	
    506	        async def another_service_factory(svcs_container):
    507	            calls.append(AnotherService)

`return svc` never runs because the call always raises. I'll fold it into one expression:

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_concurrent_aget.py
    old_string:             (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    new_string:             # Acquire the dependency in a separate task.
                return await asyncio.gather(svcs_container.aget(AnotherService))

Result:

    The file /app/svcs/tests/test_concurrent_aget.py has been updated successfully.

Now I'll check which other Python versions are available, since the package supports 3.10+:

**Bash**

    command: ls /usr/bin/python3* /usr/local/bin/python3* 2>/dev/null; uv python list --only-installed 2>/dev/null | head

Result:

    /usr/bin/python3
    /usr/bin/python3.11
    /usr/local/bin/python3
    /usr/local/bin/python3-config
    /usr/local/bin/python3.13
    /usr/local/bin/python3.13-config
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python3.13
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python3 -> python3.13
    cpython-3.13.18-linux-x86_64-gnu    /usr/local/bin/python -> python3
    cpython-3.11.2-linux-x86_64-gnu     /usr/bin/python3.11
    cpython-3.11.2-linux-x86_64-gnu     /usr/bin/python3 -> python3.11

**Bash**

    command: /usr/bin/python3.11 -c "import pytest, pytest_asyncio, attrs, typing_extensions, sybil" 2>&1 | tail -1

Result:

    ModuleNotFoundError: No module named 'pytest'

**Bash**

    command: for i in 1 2 3 4 5; do python -m pytest -q -p no:cacheprovider tests/test_concurrent_aget.py 2>&1 | tail -1; done
    rm -f .coverage*; coverage run -m pytest -q 2>&1 | tail -1; coverage combine -q; coverage report | grep -E "concurrent|_core|TOTAL"; rm -f .coverage*
    ruff check . && ruff format --check . && mypy src | tail -1
    timeout: 300000

Result:

    24 passed in 0.10s
    24 passed in 0.06s
    24 passed in 0.06s
    24 passed in 0.06s
    24 passed in 0.06s
    231 passed, 1 skipped in 0.90s
    src/svcs/_core.py          336      1     94      1    99%   46
    TOTAL                     2480     18    178      4    99%
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files

**Bash**

    command: mypy typing_tests 2>&1 | tail -1
    cat > /tmp/orig/bench.py <<'EOF'
    import asyncio, timeit, svcs
    reg = svcs.Registry()
    async def f(): return 1
    reg.register_factory(int, f)
    async def main():
        t = 0
        for _ in range(20000):
            c = svcs.Container(reg)
            s = timeit.default_timer(); await c.aget(int); await c.aget(int); t += timeit.default_timer() - s
        return t
    print(f"{asyncio.run(main())*1e6/20000:.2f} us per create+cached aget")
    EOF
    python -I /tmp/orig/bench.py; cp /tmp/orig/_core.py src/svcs/_core.py; python -I /tmp/orig/bench.py; cp /tmp/orig/_core_new.py src/svcs/_core.py; git diff --stat

Result:

    Success: no issues found in 7 source files
    3.71 us per create+cached aget
    2.51 us per create+cached aget
     src/svcs/_core.py | 226 ++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 186 insertions(+), 40 deletions(-)

**Edit**

    replace_all: False
    file_path: /app/svcs/CHANGELOG.md
    old_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    new_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    
    - `svcs.Container.aget()` is now safe to call concurrently on *asyncio*.
      If multiple tasks ask a container for the same service while it's being created, its factory runs only once -- in the task of one of the callers -- and everybody gets the same instance.
      If the creation fails, all waiting callers get the exception.
      If the creating caller is cancelled, one of the others takes over.
      Circular dependencies -- including those that are only closed by concurrent callers -- now raise a `RecursionError` immediately instead of after exhausting the stack.

Result:

    The file /app/svcs/CHANGELOG.md has been updated successfully.

Last, a review of the full source diff:

**Bash**

    command: git diff src/

Result:

    diff --git a/src/svcs/_core.py b/src/svcs/_core.py
    index f1626df..9e9776c 100644
    --- a/src/svcs/_core.py
    +++ b/src/svcs/_core.py
    @@ -6,8 +6,10 @@ from __future__ import annotations
     
     
     # unittest.mock is only needed by get_pings().
    -__lazy_modules__ = ["unittest.mock"]
    +# asyncio is only needed when concurrent aget() calls have to wait.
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
    @@ -573,6 +576,53 @@ T9 = TypeVar("T9")
     T10 = TypeVar("T10")
     
     
    +@attrs.define(eq=False)
    +class _Creation:
    +    "
    [... 8595 characters omitted ...]
    append((rs, svc))
    +            svc = svc.__enter__()
    +        # We have to live with some repetition with get() here.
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

The diff is focused. Last check: the working tree for stray files.

**Bash**

    command: git status --short; rm -rf /tmp/orig

Result:

     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_concurrent_aget.py

Concurrent `aget()` calls on the same container now share the service. The full suite passes (231 passed, 1 skipped), `ruff check`, `ruff format --check` and `mypy src` are clean, and every line and branch I added to `src/svcs` is covered. I only ran the tests on Python 3.13. The only other interpreter here is 3.11, which has none of the test dependencies, and there's no network to install them. The code avoids anything newer than 3.10.

## How it works (`src/svcs/_core.py`)

- **One creation:** the container records each service that's being created (`_pending`, a private field that isn't an `__init__` argument). The first caller runs the factory in its own task, exactly as before. Later callers wait on a shared future. That future is only created when a second caller arrives, so a single caller never touches asyncio.
- **Failures:** if the factory raises an `Exception`, every waiting caller gets that same exception and the factory isn't run again for them. Nothing is remembered afterwards, so the next `aget()` tries again.
- **Cancellation:** waiters wait through `asyncio.shield`, so cancelling one only affects that caller. If the creating caller is cancelled (or interrupted in any other non-`Exception` way), the waiters wake up and the first one to run starts the creation again in its own task. No background tasks are ever started, so cancelling everyone leaves nothing running.
- **Circular dependencies:** a `ContextVar` holds the chain of services the current call is nested in, and each creation tracks what it's currently waiting for. A caller won't wait for a creation that's waiting for its own chain; it raises `RecursionError` instead. That's the same type as today, so existing handlers keep working, but it's now raised immediately with a clear message. This also catches circles closed by another task, by a task the factory spawned, or several levels deep.
- **No asyncio loop:** if a second caller arrives and there's no running asyncio loop (on trio, for example), it falls back to today's behaviour and creates its own instance rather than crashing.
- **Refactor:** I split `_lookup()` so `aget()` can find the registered factory without calling it. `get()` behaves the same. `asyncio` is added to `__lazy_modules__`, so it stays a lazy import on 3.15.

## Tests (`tests/test_concurrent_aget.py`, 24 tests)

They cover sharing for each async factory kind, container-local factories, nested dependencies, shared dependencies (including fan-out with `gather` inside a factory), the factory running in a caller's task with its context variables visible, failure propagation and retry, each cancellation case, independence, four circular-dependency shapes, and running without an event loop.

Against the original code, 21 fail. One of those, `test_through_subtasks`, used to hang the old code forever because each nesting level runs in a fresh task, so the stack never overflows; I added a guard so it fails cleanly instead. The other three pass on the old code on purpose: they check behaviour that must not change (independence, a single caller without a loop, and the non-asyncio fallback).

## Docs
- I added a `versionchanged:: 26.3.0` note to `Container.aget()`'s docstring and an entry under *Changed* in *Unreleased* in `CHANGELOG.md`, without a PR link.

## Worth knowing
- **Speed:** creating a new service costs about 1.2 µs more (roughly 2.5 → 3.7 µs in a quick benchmark). Cached lookups are unaffected.
- **False alarm case:** if a factory starts a background task that it never waits for, and that task asks for the service still being created, it now gets `RecursionError` instead of a second instance. I chose to raise because the code can't tell whether the factory will end up waiting for that task, and raising can never hang.

I didn't commit anything; the changes are in the working tree.
