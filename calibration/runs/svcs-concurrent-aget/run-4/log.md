# svcs-concurrent-aget: run-4

I'll start by exploring the repository.

**Bash**

    command: git log --oneline | head -5 && ls -a && cat .github/CONTRIBUTING.md && ls tests src/svcs && wc -l src/svcs/*.py tests/*.py

Result:

    33b03a4 svcs at 39bafc76243668cbcc1e484ab06ab067268cdefb
    .
    ..
    .git
    .git_archival.txt
    .gitattributes
    .github
    .gitignore
    .pre-commit-config.yaml
    .python-version-default
    .readthedocs.yaml
    CHANGELOG.md
    LICENSE
    README.md
    __pycache__
    benchmarks
    codspeed.yml
    conftest.py
    docs
    pyproject.toml
    src
    tests
    tox.ini
    typing_tests
    uv.lock
    # How To Contribute
    
    > [!IMPORTANT]
    > - This document is mainly to help you to get started by codifying tribal knowledge and expectations and make it more accessible to everyone.
    >   But don't be afraid to open half-finished PRs and ask questions if something is unclear!
    >
    > - If you use LLM / "AI" tools for your contributions, please read and follow our [_Generative AI / LLM Policy_][llm].
    
    
    ## Workflow
    
    > [!WARNING]
    > Bef
    [... 9280 characters omitted ...]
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

    command: head -60 CHANGELOG.md && cat pyproject.toml && cat tox.ini && cat conftest.py tests/helpers.py && cat .python-version-default && python --version && pip list 2>/dev/null | grep -i -E "pytest|anyio|trio|asyncio|coverage"

**Read**

    file_path: /app/svcs/tests/test_container.py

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
    [... 12979 characters omitted ...]
    f _svc():
        return Service()
    
    
    @pytest.fixture(name="rs")
    def _rs(svc):
        return svcs.RegisteredService(Service, Service, False, True, None, True)
    
    
    @pytest.fixture(name="registry")
    def _registry():
        return svcs.Registry()
    
    
    @pytest.fixture(name="container")
    def _container(registry):
        return svcs.Container(registry)
    
    
    @pytest.fixture(name="close_me")
    def _close_me():
        return CloseMe()
    # SPDX-FileCopyrightText: 2023 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    
    from typing import Annotated  # noqa: F401
    
    
    def nop(*_, **__):
        pass
    
    
    class CloseMe:
        is_aclosed = is_closed = False
    
        def close(self):
            self.is_closed = True
    
        async def aclose(self):
            self.is_aclosed = True
    3.15
    Python 3.13.18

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

    command: grep -n "aget\|Recursion\|circular" -i src/svcs/_autowire.py tests/*.py | head -60; grep -rn "Recursion" tests docs src | head; pip list 2>/dev/null | grep -i -E "pytest|anyio|trio|coverage|sybil"

Result:

    src/svcs/_autowire.py:226:    :meth:`svcs.Container.aget`, the returned factory is async, and the
    src/svcs/_autowire.py:246:                    resolved = await svcs_container.aget(annotation)
    src/svcs/_autowire.py:256:        # Mirror Container.aget's semantics: context managers take
    tests/test_autowire.py:342:        ends up with a ForwardRef in its signature. With circular imports,
    tests/test_autowire.py:568:        result = await container.aget(list)
    tests/test_autowire.py:584:            await container.aget(tuple)
    tests/test_autowire.py:608:            await container.aget(tuple)
    tests/test_autowire.py:626:            await container.aget(tuple)
    tests/test_autowire.py:641:        assert (_service, 42) == await container.aget(tuple)
    te
    [... 3351 characters omitted ...]
    registry, container):
    tests/test_integration.py:394:        cm = await container.aget(Service)
    tests/test_integration.py:416:        assert "42" == await container.aget(str)
    tests/test_integration.py:430:        assert "42" == await container.aget(str)
    tests/test_integration.py:447:        svc = await container.aget(Service)
    tests/test_integration.py:486:        assert 2 == await container.aget(AnotherService)
    tests/test_integration.py:487:        assert 3 == await container.aget(YetAnotherService)
    tests/test_integration.py:546:        assert None is await container.aget(Service)
    tests/test_integration.py:547:        assert None is await container.aget(Service)
    tests/test_integration.py:566:            assert 42 == await container.aget(int)

**Bash**

    command: sed -n 200,268p src/svcs/_autowire.py; sed -n 230,568p tests/test_integration.py; python -m pip list 2>/dev/null | grep -i -E "pytest|anyio|trio|coverage|sybil"; which python pytest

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
    
    [... 9953 characters omitted ...]
    y)
    
            assert None is await container.aget(Service)
            assert None is await container.aget(Service)
            assert 1 == i
    
            await container.aclose()
    
        async def test_local_factory_overrides_global_factory(
            self, registry, container
        ):
            """
            A container-local factory takes precedence over a global one. An
            aclosed container also acloses the registry.
            """
            cm = CloseMe()
            container.register_local_factory(
                int, async_int_factory, on_registry_close=cm.aclose
            )
            registry.register_value(int, 23)
    
            async with container:
                assert 42 == await container.aget(int)
    
            assert cm.is_aclosed
    /opt/venv/bin/python
    /opt/venv/bin/pytest

**Bash**

    command: ls /opt/venv/lib/python3.13/site-packages | grep -i -E "pytest|anyio|trio|coverage|sybil|asyncio" ; coverage run -m pytest -q 2>&1 | tail -5; coverage combine -q; coverage report 2>&1 | tail -8

Result:

    _pytest
    a1_coverage.pth
    anyio
    anyio-4.16.0.dist-info
    coverage
    coverage-7.17.5.dist-info
    pytest
    pytest-9.2.0.dist-info
    pytest_asyncio
    pytest_asyncio-1.5.0.dist-info
    sybil
    sybil-10.2.0.dist-info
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

Baseline is green: 207 tests pass, and the only uncovered lines are version-specific. Before designing the fix, I'll check how docs and tests refer to async behaviour.

**Bash**

    command: grep -rn -i "concurren\|gather\|recursion\|circular\|__lazy_modules__\|sys.modules" docs tests src README.md --include=*.md --include=*.py --include=*.rst | grep -v "_build" | head -30; ls docs

Result:

    docs/integrations/flask.md:79:- We've found that the necessity to import `get_db` from the place it's defined often leads to **circular imports** and **tight coupling**.
    tests/test_autowire.py:342:        ends up with a ForwardRef in its signature. With circular imports,
    tests/test_registry.py:38:        sys.modules[module_name] = module
    src/svcs/__init__.py:33:    __lazy_modules__ = ["svcs"]
    src/svcs/_autowire.py:9:__lazy_modules__ = ["dataclasses"]
    src/svcs/_core.py:9:__lazy_modules__ = ["unittest.mock"]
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
    new_string: # unittest.mock is only needed by get_pings(), asyncio only by concurrent
    # aget() calls.
    __lazy_modules__ = ["asyncio", "unittest.mock"]
    
    import asyncio
    import inspect
    import logging
    import sys
    import warnings
    
    from collections.abc import Awaitable, Callable, Iterator
    from contextlib import (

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

Next, the private creation tracker, placed just before `Container`:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: T10 = TypeVar("T10")
    
    
    @attrs.define
    class Container:
    new_string: T10 = TypeVar("T10")
    
    
    # The outcome of a _Creation: (True, service), (False, (exception, traceback)),
    # or None if the creating caller has been cancelled and nobody got a result.
    _Outcome: TypeAlias = (
        tuple[bool, Any] | None  # ty: ignore[invalid-type-form]
    )
    
    
    @attrs.define(eq=False)
    class _Creation:
        """
        A service that an `aget()` call is creating right now.
    
        Other `aget()` calls in need of the same service wait for its outcome
        instead of running the factory again.
        """
    
        done: bool = False
        # Only created once somebody waits, so that aget() works without a running
        # asyncio loop as long as there are no concurrent calls.
        future: asyncio.Future[_Outcome] | None = None
        # Creations that callers working on behalf of this one are waiting for.
        waits_for: list[_Creation] = attrs.Factory(list)
    
        def finish(self, outcome: _Outcome) -> None:
            self.done = True
            if self.future is not None:
                self.future.set_result(outcome)
    
        async def wait(self, chain: tuple[_Creation, ...]) -> _Outcome:
            """
            Wait for the outcome on behalf of the creations in *chain*.
            """
            if self.future is None:
                self.future = asyncio.get_running_loop().create_future()
    
            for creation in chain:
                creation.waits_for.append(self)
            try:
                # Shielded, so cancelling one waiter doesn't cancel the others.
                return await asyncio.shield(self.future)
            finally:
                for creation in chain:
                    creation.waits_for.remove(self)
    
        def depends_on(self, chain: tuple[_Creation, ...]) -> bool:
            """
            Return whether this creation is -- or waits, directly or indirectly,
            for -- one of the creations in *chain*.
    
            If it does, waiting for it on behalf of *chain* would never end.
            """
            seen = set()
            todo = [self]
            while todo:
                creation = todo.pop()
                # A creation that is done can be referenced by callers that
                # haven't resumed yet or by tasks that have been started by its
                # factory, but it doesn't block anybody anymore.
                if creation.done or creation in seen:
                    continue
                if creation in chain:
                    return True
                seen.add(creation)
                todo.extend(creation.waits_for)
    
            return False
    
    
    # The creations that the current aget() call is happening on behalf of --
    # outermost first. Context variables are inherited by tasks that are started
    # by factories, so we can see circles even if they span multiple tasks.
    _CREATING: ContextVar[tuple[_Creation, ...]] = ContextVar(
        "svcs_creating", default=()
    )
    
    
    @attrs.define
    class Container:

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

That `ty: ignore` comment was speculative, so I'm removing it:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string: _Outcome: TypeAlias = (
        tuple[bool, Any] | None  # ty: ignore[invalid-type-form]
    )
    new_string: _Outcome: TypeAlias = tuple[bool, Any] | None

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
        _creating: dict[_ServiceType, _Creation] = attrs.field(
            factory=dict, init=False
        )
    
        def __repr__(self) -> str:
            return (
                f"<Container(instantiated={len(self._instantiated)}, "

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
               Concurrent calls -- for example, from tasks started by
               :func:`asyncio.gather` -- share services: While a service is being
               created, other calls for it wait for the result instead of running
               its factory again. If the creation fails, they all get the
               exception. If the call that's creating the service is cancelled,
               one of the waiting calls takes over.
    
               Factories still run in the task of a call that asks for their
               service.
    
               Circular dependencies -- including those that are only closed by
               concurrent calls -- now raise a :exc:`RecursionError` immediately.
            """
            rv = [await self._aget_one(svc_type) for svc_type in svc_types]
    
            if len(rv) == 1:
                return rv[0]
    
            return rv
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            chain = _CREATING.get()
    
            while (creation := self._creating.get(svc_type)) is not None:
                if creation.depends_on(chain):
                    msg = (
                        f"Circular dependency while acquiring {_full_name(svc_type)}."
                    )
                    raise RecursionError(msg)
    
                outcome = await creation.wait(chain)
                if outcome is not None:
                    ok, result = outcome
                    if ok:
                        return result
    
                    exc, tb = result
                    raise exc.with_traceback(tb)
    
                # The call that was creating the service has been cancelled. Look
                # again: Another waiter might have taken over -- or it's on us.
    
            cached, svc, rs = self._lookup(svc_type)
            if cached:
                return svc
    
            creation = self._creating[svc_type] = _Creation()
            _CREATING.set((*chain, creation))
            try:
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
            except Exception as e:
                creation.finish((False, (e, e.__traceback__)))
                raise
            except BaseException:
                # Cancelled (or worse): Let the waiters try themselves.
                creation.finish(None)
                raise
            finally:
                _CREATING.set(chain)
                del self._creating[svc_type]
    
            self._instantiated[svc_type] = (svc, rs)
            creation.finish((True, svc))
    
            return svc

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully. (file state is current in your context — no need to Read it back)

Running the existing suite plus the linters and mypy against the change:

**Bash**

    command: ruff format src && ruff check src && mypy src 2>&1 | tail -3 && pytest -q 2>&1 | tail -3 && git diff --stat

Result:

    1 file reformatted, 7 files left unchanged
    C901 `_aget_one` is too complex (13 > 10)
        --> src/svcs/_core.py:1266:15
         |
    1264 |         return rv
    1265 |
    1266 |     async def _aget_one(self, svc_type: _ServiceType) -> object:
         |               ^^^^^^^^^
    1267 |         chain = _CREATING.get()
         |
    
    PLR0912 Too many branches (13 > 12)
        --> src/svcs/_core.py:1266:15
         |
    1264 |         return rv
    1265 |
    1266 |     async def _aget_one(self, svc_type: _ServiceType) -> object:
         |               ^^^^^^^^^
    1267 |         chain = _CREATING.get()
         |
    
    Found 2 errors.
    [This command modified 1 file you've previously read: src/svcs/_core.py. Call Read before editing.]

Ruff's complexity limit trips on `_aget_one`, so I'll move the waiting loop into its own helper.

**Read**

    file_path: /app/svcs/src/svcs/_core.py
    offset: 1255
    limit: 80

Result:

    1255	
    1256	           Circular dependencies -- including those that are only closed by
    1257	           concurrent calls -- now raise a :exc:`RecursionError` immediately.
    1258	        """
    1259	        rv = [await self._aget_one(svc_type) for svc_type in svc_types]
    1260	
    1261	        if len(rv) == 1:
    1262	            return rv[0]
    1263	
    1264	        return rv
    1265	
    1266	    async def _aget_one(self, svc_type: _ServiceType) -> object:
    1267	        chain = _CREATING.get()
    1268	
    1269	        while (creation := self._creating.get(svc_type)) is not None:
    1270	            if creation.depends_on(chain):
    1271	                msg = f"Circular dependency while acquiring {_full_name(svc_type)}."
    1272	                raise RecursionError(msg)
    1273	
    1274	 
    [... 1630 characters omitted ...]
        svc = await svc.__aenter__()
    1311	                    case AbstractContextManager() if rs.enter:
    1312	                        self._on_close.append((rs, svc))
    1313	                        svc = svc.__enter__()
    1314	        except Exception as e:
    1315	            creation.finish((False, (e, e.__traceback__)))
    1316	            raise
    1317	        except BaseException:
    1318	            # Cancelled (or worse): Let the waiters try themselves.
    1319	            creation.finish(None)
    1320	            raise
    1321	        finally:
    1322	            _CREATING.set(chain)
    1323	            del self._creating[svc_type]
    1324	
    1325	        self._instantiated[svc_type] = (svc, rs)
    1326	        creation.finish((True, svc))
    1327	
    1328	        return svc
    1329	

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:     async def _aget_one(self, svc_type: _ServiceType) -> object:
            chain = _CREATING.get()
    
            while (creation := self._creating.get(svc_type)) is not None:
                if creation.depends_on(chain):
                    msg = f"Circular dependency while acquiring {_full_name(svc_type)}."
                    raise RecursionError(msg)
    
                outcome = await creation.wait(chain)
                if outcome is not None:
                    ok, result = outcome
                    if ok:
                        return result
    
                    exc, tb = result
                    raise exc.with_traceback(tb)
    
                # The call that was creating the service has been cancelled. Look
                # again: Another waiter might have taken over -- or it's on us.
    
            cached, svc, rs = self._lookup(svc_type)
    new_string:     async def _wait_for_creation(
            self, svc_type: _ServiceType, chain: tuple[_Creation, ...]
        ) -> tuple[bool, object]:
            """
            If another call is creating *svc_type*, wait for it and return
            ``(True, service)``.
    
            Return ``(False, None)`` if nobody is creating it (anymore).
            """
            while (creation := self._creating.get(svc_type)) is not None:
                if creation.depends_on(chain):
                    msg = f"Circular dependency while acquiring {_full_name(svc_type)}."
                    raise RecursionError(msg)
    
                outcome = await creation.wait(chain)
                if outcome is not None:
                    ok, result = outcome
                    if ok:
                        return True, result
    
                    exc, tb = result
                    raise exc.with_traceback(tb)
    
                # The call that was creating the service has been cancelled. Look
                # again: Another waiter might have taken over -- or it's on us.
    
            return False, None
    
        async def _aget_one(self, svc_type: _ServiceType) -> object:
            chain = _CREATING.get()
    
            waited, svc = await self._wait_for_creation(svc_type, chain)
            if waited:
                return svc
    
            cached, svc, rs = self._lookup(svc_type)

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

**Bash**

    command: ruff format src && ruff check src && mypy src 2>&1 | tail -3 && pytest -q 2>&1 | tail -3

Result:

    8 files left unchanged
    All checks passed!
    Success: no issues found in 8 source files
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    207 passed, 1 skipped in 0.48s

Implementation passes the existing suite, ruff and mypy. Next come the tests. First a look at the shared test interfaces:

**Bash**

    command: sed -n 1,40p tests/ifaces.py; sed -n 1,30p tests/test_integration.py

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
    import re
    
    from contextlib import (
        AbstractAsyncContextManager,
        AbstractContextManager,
        asynccontextmanager,
        contextmanager,
    )
    from typing import NewType
    from unittest.mock import MagicMock
    
    import pytest
    
    import svcs
    
    from .fake_factories import (
        async_bool_cm_factory,
        async_int_factory,
        async_str_gen_factory,
    )
    from .helpers import Annotated, CloseMe, nop
    from .ifaces import AnotherService, Interface, Service, YetAnotherService
    
    
    def test_register_factory_get(registry, container):

Writing the test module:

**Write**

    file_path: /app/svcs/tests/test_aget_concurrency.py
    content: # SPDX-FileCopyrightText: 2026 Hynek Schlawack <hs@ox.cx>
    #
    # SPDX-License-Identifier: MIT
    
    """
    Concurrent Container.aget() calls share services.
    """
    
    import asyncio
    import contextvars
    import types
    
    from contextlib import asynccontextmanager, contextmanager
    
    import pytest
    
    from .ifaces import AnotherService, Service, YetAnotherService
    
    
    async def settle():
        """
        Let all other tasks run until they're stuck.
        """
        for _ in range(10):
            await asyncio.sleep(0)
    
    
    async def release(gate):
        """
        Open *gate* once all other tasks are stuck.
        """
        await settle()
        gate.set()
    
    
    def no_hang(aw):
        return asyncio.wait_for(aw, timeout=5)
    
    
    def async_function(calls, closed, gate):
        async def factory():
            calls.append(asyncio.current_task())
            await gate.wait()
            return Service()
    
        return factory, 0
    
    
    def async_generator(calls, closed, gate):
        async def factory():
            calls.append(asyncio.current_task())
            await gate.wait()
            yield Service()
            closed.append(True)
    
        return factory, 1
    
    
    def async_context_manager(calls, closed, gate):
        @asynccontextmanager
        async def cm():
            await gate.wait()
            yield Service()
            closed.append(True)
    
        def factory():
            calls.append(asyncio.current_task())
            return cm()
    
        return factory, 1
    
    
    def async_function_returning_async_cm(calls, closed, gate):
        @asynccontextmanager
        async def cm():
            await gate.wait()
            yield Service()
            closed.append(True)
    
        async def factory():
            calls.append(asyncio.current_task())
            return cm()
    
        return factory, 1
    
    
    def async_function_returning_sync_cm(calls, closed, gate):
        @contextmanager
        def cm():
            yield Service()
            closed.append(True)
    
        async def factory():
            calls.append(asyncio.current_task())
            await gate.wait()
            return cm()
    
        return factory, 1
    
    
    def sync_function_returning_awaitable(calls, closed, gate):
        async def create():
            await gate.wait()
            return Service()
    
        def factory():
            calls.append(asyncio.current_task())
            return create()
    
        return factory, 0
    
    
    @pytest.mark.asyncio
    class TestSharing:
        @pytest.mark.parametrize(
            "make_factory",
            [
                async_function,
                async_generator,
                async_context_manager,
                async_function_returning_async_cm,
                async_function_returning_sync_cm,
                sync_function_returning_awaitable,
            ],
        )
        async def test_factory_runs_once(
            self, registry, container, make_factory
        ):
            """
            If multiple tasks ask for a service while it's being created, the
            factory runs once, everybody gets the same service, and it's cleaned
            up once.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, num_cleanups = make_factory(calls, closed, gate)
            registry.register_factory(Service, factory)
    
            async with container:
                *svcs, _ = await no_hang(
                    asyncio.gather(
                        container.aget(Service),
                        container.aget(Service),
                        container.aget(Service),
                        release(gate),
                    )
                )
    
                assert 1 == len(calls)
                assert svcs[0] is svcs[1] is svcs[2]
                assert svcs[0] is await container.aget(Service)
    
            assert num_cleanups == len(closed)
    
        async def test_local_factory(self, registry, container):
            """
            Container-local factories are shared, too.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, _ = async_generator(calls, closed, gate)
            registry.register_value(Service, "global")
            container.register_local_factory(Service, factory)
    
            async with container:
                svc1, svc2, _ = await no_hang(
                    asyncio.gather(
                        container.aget(Service),
                        container.aget(Service),
                        release(gate),
                    )
                )
    
                assert 1 == len(calls)
                assert isinstance(svc1, Service)
                assert svc1 is svc2
    
            assert [True] == closed
    
        async def test_shared_dependency(self, registry, container):
            """
            A service that is acquired by the factories of multiple services that
            are created concurrently is created once and shared by all of them.
            Services that share dependencies aren't circular.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, _ = async_generator(calls, closed, gate)
            registry.register_factory(Service, factory)
    
            async def another(svcs_container):
                return ("another", await svcs_container.aget(Service))
    
            async def yet_another(svcs_container):
                return ("yet another", await svcs_container.aget(Service))
    
            registry.register_factory(AnotherService, another)
            registry.register_factory(YetAnotherService, yet_another)
    
            async with container:
                (_, svc1), (_, svc2), _ = await no_hang(
                    asyncio.gather(
                        container.aget(AnotherService),
                        container.aget(YetAnotherService),
                        release(gate),
                    )
                )
    
                assert 1 == len(calls)
                assert svc1 is svc2
    
            assert [True] == closed
    
        async def test_multiple_services_in_any_order(self, registry, container):
            """
            Asking for multiple services in different orders concurrently is not
            circular and each service is created once.
            """
            calls, gate = [], asyncio.Event()
    
            def factory_for(value):
                async def factory():
                    calls.append(value)
                    await gate.wait()
                    return [value]
    
                return factory
    
            registry.register_factory(Service, factory_for(1))
            registry.register_factory(AnotherService, factory_for(2))
    
            (s1, a1), (a2, s2), _ = await no_hang(
                asyncio.gather(
                    container.aget(Service, AnotherService),
                    container.aget(AnotherService, Service),
                    release(gate),
                )
            )
    
            assert [1, 2] == sorted(calls)
            assert [1] == s1
            assert s1 is s2
            assert [2] == a1
            assert a1 is a2
    
        async def test_fan_out_within_factory(self, registry, container):
            """
            Tasks that are started by a factory share services, too. Other tasks
            that wait for the service of that factory wait until it's done.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, _ = async_generator(calls, closed, gate)
            registry.register_factory(Service, factory)
    
            async def another(svcs_container):
                return await asyncio.gather(
                    svcs_container.aget(Service),
                    svcs_container.aget(Service),
                    svcs_container.aget(Service),
                )
    
            registry.register_factory(AnotherService, another)
    
            async with container:
                t1 = asyncio.create_task(container.aget(AnotherService))
                await settle()
                t2 = asyncio.create_task(container.aget(AnotherService))
                await settle()
                gate.set()
    
                svcs1, svcs2 = await no_hang(asyncio.gather(t1, t2))
    
                assert 1 == len(calls)
                assert svcs1 is svcs2
                assert svcs1[0] is svcs1[1] is svcs1[2]
    
            assert [True] == closed
    
    
    @pytest.mark.asyncio
    class TestFailures:
        async def test_waiters_get_exception(self, registry, container):
            """
            If the creation fails, every waiting caller gets the same exception
            without running the factory again. The failure isn't remembered and
            the next call tries again.
            """
            calls, gate = [], asyncio.Event()
    
            async def factory():
                calls.append(True)
                await gate.wait()
                if len(calls) == 1:
                    raise ValueError("boom")
                return Service()
    
            registry.register_factory(Service, factory)
    
            *excs, _ = await no_hang(
                asyncio.gather(
                    container.aget(Service),
                    container.aget(Service),
                    container.aget(Service),
                    release(gate),
                    return_exceptions=True,
                )
            )
    
            assert isinstance(excs[0], ValueError)
            assert excs[0] is excs[1] is excs[2]
            assert 1 == len(calls)
            assert Service not in container
    
            assert isinstance(await container.aget(Service), Service)
            assert 2 == len(calls)
    
        async def test_dependency_fails(self, registry, container):
            """
            If a shared dependency fails, all services that need it fail with its
            exception.
            """
            gate = asyncio.Event()
    
            async def factory():
                await gate.wait()
                raise ValueError("boom")
    
            async def another(svcs_container):
                return await svcs_container.aget(Service)
    
            async def yet_another(svcs_container):
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
            registry.register_factory(AnotherService, another)
            registry.register_factory(YetAnotherService, yet_another)
    
            exc1, exc2, _ = await no_hang(
                asyncio.gather(
                    container.aget(AnotherService),
                    container.aget(YetAnotherService),
                    release(gate),
                    return_exceptions=True,
                )
            )
    
            assert isinstance(exc1, ValueError)
            assert exc1 is exc2
    
    
    @pytest.mark.asyncio
    class TestCancellation:
        async def test_cancel_creator(self, registry, container):
            """
            If the caller that's creating the service is cancelled, a waiting
            caller takes over -- in its own task -- and all waiting callers get
            the same, working service.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, _ = async_generator(calls, closed, gate)
            registry.register_factory(Service, factory)
    
            async with container:
                t1 = asyncio.create_task(container.aget(Service))
                await settle()
                t2 = asyncio.create_task(container.aget(Service))
                t3 = asyncio.create_task(container.aget(Service))
                await settle()
    
                t1.cancel()
                await settle()
                gate.set()
    
                svc2, svc3 = await no_hang(asyncio.gather(t2, t3))
    
                assert svc2 is svc3
                assert [t1, t2] == calls
                assert t1.cancelled()
    
            assert [True] == closed
    
        async def test_cancel_waiter(self, registry, container):
            """
            Cancelling a waiting caller affects neither the creating caller nor
            other waiting callers.
            """
            calls, closed, gate = [], [], asyncio.Event()
            factory, _ = async_generator(calls, closed, gate)
            registry.register_factory(Service, factory)
    
            async with container:
                t1 = asyncio.create_task(container.aget(Service))
                await settle()
                t2 = asyncio.create_task(container.aget(Service))
                t3 = asyncio.create_task(container.aget(Service))
                await settle()
    
                t2.cancel()
                await settle()
                gate.set()
    
                svc1, svc3 = await no_hang(asyncio.gather(t1, t3))
    
                assert svc1 is svc3
                assert [t1] == calls
                assert t2.cancelled()
    
            assert [True] == closed
    
        async def test_cancel_all(self, registry, container):
            """
            If all callers are cancelled, nothing keeps running and the container
            remains usable.
            """
            calls, closed, gate = [], [], asyncio.Event()
            cancelled = []
    
            async def factory():
                calls.append(True)
                try:
                    await gate.wait()
                except asyncio.CancelledError:
                    cancelled.append(True)
                    raise
                yield Service()
                closed.append(True)
    
            registry.register_factory(Service, factory)
    
            async with container:
                t1 = asyncio.create_task(container.aget(Service))
                await settle()
                t2 = asyncio.create_task(container.aget(Service))
                await settle()
    
                t2.cancel()
                t1.cancel()
                await settle()
    
                assert t1.cancelled()
                assert t2.cancelled()
                assert [True] == cancelled
                assert {asyncio.current_task()} == asyncio.all_tasks()
                assert Service not in container
    
                gate.set()
    
                assert isinstance(
                    await no_hang(container.aget(Service)), Service
                )
                assert 2 == len(calls)
    
            assert [True] == closed
    
    
    @pytest.mark.asyncio
    class TestIndependence:
        async def test_unrelated_services_dont_wait(self, registry, container):
            """
            A service that is slow to create doesn't delay calls for unrelated
            services or services that have been created already.
            """
            gate = asyncio.Event()
    
            async def slow():
                await gate.wait()
                return Service()
    
            async def fast():
                await asyncio.sleep(0)
                return AnotherService()
    
            registry.register_factory(Service, slow)
            registry.register_factory(AnotherService, fast)
            registry.register_value(YetAnotherService, YetAnotherService())
    
            yet_another = await container.aget(YetAnotherService)
            t = asyncio.create_task(container.aget(Service))
            await settle()
    
            assert isinstance(
                await no_hang(container.aget(AnotherService)), AnotherService
            )
            assert yet_another is await no_hang(
                container.aget(YetAnotherService)
            )
            assert not t.done()
    
            gate.set()
    
            assert isinstance(await t, Service)
    
    
    class TestNoEventLoop:
        def test_single_caller(self, registry, container):
            """
            Without concurrent calls, aget() works without a running asyncio loop.
            """
    
            @types.coroutine
            def suspend():
                yield "suspended"
    
            async def factory():
                await suspend()
                return Service()
    
            registry.register_factory(Service, factory)
    
            coro = container.aget(Service)
    
            assert "suspended" == coro.send(None)
    
            with pytest.raises(StopIteration) as ei:
                coro.send(None)
    
            assert isinstance(ei.value.value, Service)
            assert ei.value.value is container.get(Service)
    
        def test_circular(self, registry, container):
            """
            Circular dependencies are detected without a running asyncio loop.
            """
    
            async def factory(svcs_container):
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
    
            with pytest.raises(RecursionError, match="Circular dependency"):
                container.aget(Service).send(None)
    
    
    @pytest.mark.asyncio
    class TestCircular:
        async def test_self(self, registry, container):
            """
            A service that needs itself raises a RecursionError.
            """
            calls = []
    
            async def factory(svcs_container):
                calls.append(True)
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, factory)
    
            with pytest.raises(
                RecursionError,
                match=r"Circular dependency while acquiring tests\.ifaces\.Service\.",
            ):
                await no_hang(container.aget(Service))
    
            assert [True] == calls
            assert Service not in container
    
        async def test_same_task(self, registry, container):
            """
            Services that need each other raise a RecursionError.
            """
    
            async def service(svcs_container):
                return await svcs_container.aget(AnotherService)
    
            async def another(svcs_container):
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service)
            registry.register_factory(AnotherService, another)
    
            with pytest.raises(RecursionError):
                await no_hang(container.aget(Service))
    
            assert not container._creating
    
        async def test_concurrent(self, registry, container):
            """
            If one task creates a service that needs another one that's being
            created by a second task that needs the first one, all calls raise.
            """
            started = {
                svc_type: asyncio.Event()
                for svc_type in (Service, AnotherService, YetAnotherService)
            }
            calls = []
    
            def factory_for(svc_type, needs):
                async def factory(svcs_container):
                    calls.append(svc_type)
                    started[svc_type].set()
                    await started[needs].wait()
                    return await svcs_container.aget(needs)
    
                return factory
    
            registry.register_factory(
                Service, factory_for(Service, AnotherService)
            )
            registry.register_factory(
                AnotherService, factory_for(AnotherService, YetAnotherService)
            )
            registry.register_factory(
                YetAnotherService, factory_for(YetAnotherService, Service)
            )
    
            excs = await no_hang(
                asyncio.gather(
                    container.aget(Service),
                    container.aget(AnotherService),
                    container.aget(YetAnotherService),
                    container.aget(Service),
                    return_exceptions=True,
                )
            )
    
            assert 4 == len(excs)
            assert all(isinstance(exc, RecursionError) for exc in excs)
            assert [Service, AnotherService, YetAnotherService] == calls
            assert not container._creating
    
        async def test_through_task(self, registry, container):
            """
            Circles that run through tasks that are started by a factory raise a
            RecursionError instead of hanging.
            """
    
            async def service(svcs_container):
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def another(svcs_container):
                return await svcs_container.aget(Service)
    
            registry.register_factory(Service, service)
            registry.register_factory(AnotherService, another)
    
            with pytest.raises(RecursionError):
                await no_hang(container.aget(Service))
    
        async def test_finished_creations_dont_count(self, registry, container):
            """
            Tasks that are started by a factory aren't circular once the factory
            has finished -- even if other callers haven't been woken up yet.
            """
            gate, created = asyncio.Event(), asyncio.Event()
            background = None
    
            async def get_another_later():
                await created.wait()
                return await container.aget(AnotherService)
    
            async def service():
                nonlocal background
                background = asyncio.create_task(get_another_later())
                await gate.wait()
                return Service()
    
            async def another(svcs_container):
                return (await svcs_container.aget(Service), AnotherService())
    
            async def get_service():
                svc = await container.aget(Service)
                created.set()
                return svc
    
            registry.register_factory(Service, service)
            registry.register_factory(AnotherService, another)
    
            t1 = asyncio.create_task(get_service())
            await settle()
            t2 = asyncio.create_task(container.aget(AnotherService))
            await settle()
            gate.set()
    
            svc, (svc_from_another, another_svc) = await no_hang(
                asyncio.gather(t1, t2)
            )
    
            assert svc is svc_from_another
            assert (svc, another_svc) == await no_hang(background)
    
    
    @pytest.mark.asyncio
    class TestCallersTask:
        async def test_runs_in_callers_task(self, registry, container):
            """
            Factories run in the task of the caller and context variables that
            they set are visible to it.
            """
            var = contextvars.ContextVar("var", default=None)
            tasks = []
    
            async def factory():
                tasks.append(asyncio.current_task())
                var.set("set by factory")
                yield Service()
    
            registry.register_factory(Service, factory)
    
            async with container:
                await container.aget(Service)
    
                assert [asyncio.current_task()] == tasks
                assert "set by factory" == var.get()

Result:

    File created successfully at: /app/svcs/tests/test_aget_concurrency.py (file state is current in your context — no need to Read it back)

**Bash**

    command: pytest -q tests/test_aget_concurrency.py 2>&1 | tail -15

Result:

    ........................                                                 [100%]
    24 passed in 0.10s

All 24 new tests pass. Next I'll check they actually fail without the fix, by stashing the source change. I'll also cap each test at 60 seconds, since the old code may hang.

**Bash**

    command: git stash push src/svcs/_core.py -q && timeout 300 pytest -q -p no:cacheprovider tests/test_aget_concurrency.py -x --timeout=60 2>/dev/null | tail -3; timeout 300 pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | grep -E "passed|failed|PASS|FAIL|Error" | tail -40; git stash pop -q && git status --short
    timeout: 700000

Result:

    Terminated
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

The old code hung somewhere and the whole run was killed, so I'll rerun each test on its own with a timeout.

**Bash**

    command: git stash push src/svcs/_core.py -q; for t in $(pytest -q --collect-only tests/test_aget_concurrency.py 2>/dev/null | grep ::); do r=$(timeout 20 pytest -q -p no:cacheprovider "$t" 2>&1 | tail -1); echo "$t => ${r:-HUNG}"; done; git stash pop -q; git status --short
    timeout: 700000

Result:

    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_generator] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_context_manager] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function_returning_async_cm] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function_returning_sync_cm] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[sync_function_returning_awaitable] => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestSharing::test_local_
    [... 859 characters omitted ...]
    d in 0.02s
    tests/test_aget_concurrency.py::TestNoEventLoop::test_single_caller => 1 passed in 0.02s
    tests/test_aget_concurrency.py::TestNoEventLoop::test_circular => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestCircular::test_self => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestCircular::test_same_task => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestCircular::test_concurrent => 1 failed in 0.05s
    tests/test_aget_concurrency.py::TestCircular::test_through_task => HUNG
    tests/test_aget_concurrency.py::TestCircular::test_finished_creations_dont_count => 1 failed in 0.04s
    tests/test_aget_concurrency.py::TestCallersTask::test_runs_in_callers_task => 1 passed in 0.02s
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_aget_concurrency.py
    old_string:         RecursionError instead of hanging.
            """
    
            async def service(svcs_container):
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
    new_string:         RecursionError instead of hanging.
            """
            calls = []
    
            async def service(svcs_container):
                if calls:
                    pytest.fail("Service factory ran twice.")
                calls.append(True)
    
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))

Result:

    The file /app/svcs/tests/test_aget_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Bash**

    command: git stash push src/svcs/_core.py -q; timeout 60 pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed"; git stash pop -q; git status --short
    timeout: 120000

Result:

    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_generator]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_context_manager]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function_returning_async_cm]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[async_function_returning_sync_cm]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_factory_runs_once[sync_function_returning_awaitable]
    FAILED tests/test_aget_concurrency.py::TestSharing::test_local_factory - Asse...
    FAILED tests/test_aget_concurrency.py::TestSharing::test_sh
    [... 411 characters omitted ...]
    t_cancel_creator
    FAILED tests/test_aget_concurrency.py::TestCancellation::test_cancel_waiter
    FAILED tests/test_aget_concurrency.py::TestCancellation::test_cancel_all - as...
    FAILED tests/test_aget_concurrency.py::TestNoEventLoop::test_circular - Asser...
    FAILED tests/test_aget_concurrency.py::TestCircular::test_self - AssertionErr...
    FAILED tests/test_aget_concurrency.py::TestCircular::test_same_task - Attribu...
    FAILED tests/test_aget_concurrency.py::TestCircular::test_concurrent - Assert...
    FAILED tests/test_aget_concurrency.py::TestCircular::test_through_task - Fail...
    FAILED tests/test_aget_concurrency.py::TestCircular::test_finished_creations_dont_count
    21 failed, 3 passed in 0.33s
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

With the fix stashed, 21 tests now fail and none hang. Next I'll check that the tests for the subtle parts really exercise them, by temporarily disabling the `done` check and the `shield()`:

**Bash**

    command: cp src/svcs/_core.py /tmp/core_backup.py
    sed -i 's/if creation.done or creation in seen:/if creation in seen:/' src/svcs/_core.py && pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | grep -E "^FAILED|passed|failed"
    cp /tmp/core_backup.py src/svcs/_core.py
    sed -i 's/return await asyncio.shield(self.future)/return await self.future/' src/svcs/_core.py && pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | grep -E "^FAILED|passed|failed"
    cp /tmp/core_backup.py src/svcs/_core.py; git diff --stat

Result:

    FAILED tests/test_aget_concurrency.py::TestCircular::test_finished_creations_dont_count
    1 failed, 23 passed in 0.12s
    WARNING  svcs:_core.py:813 Container clean up failed for 'tests.ifaces.Service'.
    FAILED tests/test_aget_concurrency.py::TestCancellation::test_cancel_waiter
    FAILED tests/test_aget_concurrency.py::TestCancellation::test_cancel_all - As...
    2 failed, 22 passed in 0.11s
     src/svcs/_core.py | 176 ++++++++++++++++++++++++++++++++++++++++++++++++------
     1 file changed, 159 insertions(+), 17 deletions(-)
    [This command modified 1 file you've previously read: src/svcs/_core.py. Call Read before editing.]

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_aget_concurrency.py
    old_string:         with pytest.raises(RecursionError):
                await no_hang(container.aget(Service))
    
            assert not container._creating
    
        async def test_concurrent(
    new_string:         with pytest.raises(
                RecursionError,
                match=r"while acquiring tests\.ifaces\.AnotherService\.",
            ):
                await no_hang(container.aget(Service))
    
            assert not container._creating
    
        async def test_concurrent(

Result:

    The file /app/svcs/tests/test_aget_concurrency.py has been updated successfully. (file state is current in your context — no need to Read it back)

**Bash**

    command: ruff format . && ruff check . && ruff format --check . && mypy src | tail -1 && rm -f .coverage* && coverage run -m pytest -q 2>&1 | tail -2 && coverage combine -q && coverage report 2>&1 | tail -8

Result:

    1 file reformatted, 65 files left unchanged
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    FAILED tests/test_aget_concurrency.py::TestCircular::test_same_task - Asserti...
    1 failed, 230 passed, 1 skipped in 1.05s
    src/svcs/_autowire.py               90      2     36      2    97%   24, 112
    src/svcs/_core.py                  341      1     98      1    99%   46
    tests/test_aget_concurrency.py     374      2      4      0    99%   568, 628
    tests/test_autowire.py             272     10      0      0    96%   347-382
    ----------------------------------------------------------------------------
    TOTAL                             2479     20    178      4    99%
    
    20 files skipped due to complete coverage.
    [This command modified 1 file you've previously read: tests/test_aget_concurrency.py. Call Read before editing.]

My message pattern was wrong: the call that detects the circle is the inner one, for `Service`. Fixing that, and checking the two uncovered test lines:

**Bash**

    command: sed -i 's/match=r"while acquiring tests\\.ifaces\\.AnotherService\\.",/match=r"while acquiring tests\\.ifaces\\.Service\\.",/' tests/test_aget_concurrency.py && grep -n 'while acquiring' tests/test_aget_concurrency.py; sed -n 560,570p tests/test_aget_concurrency.py; sed -n 620,630p tests/test_aget_concurrency.py

Result:

    541:            match=r"Circular dependency while acquiring tests\.ifaces\.Service\.",
    564:            match=r"while acquiring tests\.ifaces\.Service\.",
            registry.register_factory(AnotherService, another)
    
            with pytest.raises(
                RecursionError,
                match=r"while acquiring tests\.ifaces\.Service\.",
            ):
                await no_hang(container.aget(Service))
    
            assert not container._creating
    
        async def test_concurrent(self, registry, container):
            calls = []
    
            async def service(svcs_container):
                if calls:
                    pytest.fail("Service factory ran twice.")
                calls.append(True)
    
                (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    
            async def another(svcs_container):
    [This command modified 1 file you've previously read: tests/test_aget_concurrency.py. Call Read before editing.]

Line 628 is a `return` that can never run, because the `gather()` raises. Folding it into one line:

**Edit**

    replace_all: False
    file_path: /app/svcs/tests/test_aget_concurrency.py
    old_string:             (svc,) = await asyncio.gather(svcs_container.aget(AnotherService))
                return svc
    new_string:             return await asyncio.gather(svcs_container.aget(AnotherService))

Result:

    The file /app/svcs/tests/test_aget_concurrency.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)

**Bash**

    command: ruff format . && ruff check . && ruff format --check . && mypy src | tail -1 && rm -f .coverage* && coverage run -m pytest -q 2>&1 | tail -2 && coverage combine -q && coverage report 2>&1 | tail -7; for i in 1 2 3 4 5 6 7 8 9 10; do pytest -q -p no:cacheprovider tests/test_aget_concurrency.py 2>&1 | tail -1; done | sort | uniq -c

Result:

    66 files left unchanged
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    SKIPPED [1] tests/test_autowire.py:332: requires Python 3.14+
    231 passed, 1 skipped in 1.07s
    src/svcs/_autowire.py       90      2     36      2    97%   24, 112
    src/svcs/_core.py          341      1     98      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2478     18    178      4    99%
    
    21 files skipped due to complete coverage.
         10 24 passed in 0.06s

**Bash**

    command: ls /usr/bin/python3* /usr/local/bin/python3* /opt/*/bin/python3* 2>/dev/null; uv python list --only-installed 2>/dev/null | head; grep -n "intersphinx" -A4 docs/conf.py | head; python -c "import sphinx" 2>&1

Result:

    Exit code 1
    /opt/venv/bin/python3
    /opt/venv/bin/python3.13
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
    30:    "sphinx.ext.intersphinx",
    31-    "sphinx.ext.napoleon",
    32-    "sphinx.ext.viewcode",
    33-    "sphinxext.opengraph",
    34-    "sphinx_design",
    --
    137:intersphinx_mapping = {
    138-    "python": ("https://docs.python.org/3", None),
    139-    "aiohttp": ("https://docs.aiohttp.org/en/stable/", None),
    140-    "flask": ("https://flask.palletsprojects.com/en/latest/", None),
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import sphinx
    ModuleNotFoundError: No module named 'sphinx'

**Bash**

    command: cd /tmp && PYTHONPATH=/app/svcs/src:/app/svcs:/opt/venv/lib/python3.13/site-packages python3.11 -m pytest -q -p no:cacheprovider --rootdir=/app/svcs -c /app/svcs/pyproject.toml /app/svcs/tests/test_aget_concurrency.py /app/svcs/tests/test_container.py /app/svcs/tests/test_integration.py 2>&1 | tail -3

Result:

    ........................................................................ [ 98%]
    .                                                                        [100%]
    73 passed in 0.24s
    Shell cwd was reset to /app/svcs

Also passes on 3.11. Now the changelog entry:

**Edit**

    replace_all: False
    file_path: /app/svcs/CHANGELOG.md
    old_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    new_string:   Importing *svcs* no longer imports the integrations and their frameworks; they are loaded when they are first accessed.
      [#195](https://github.com/hynek/svcs/pull/195)
    
    - `svcs.Container.aget()` is now safe to call concurrently, for example from tasks started by `asyncio.gather()`.
      If a service is requested while it's being created, the callers wait for it instead of running its factory again, so everybody gets the same instance and it's cleaned up once.
      If the creation fails, all waiting callers get the exception.
      If the caller that's creating the service is cancelled, one of the waiting callers takes over.
      Factories still run in the task of a caller that asks for their service.
    
      Circular dependencies -- including those that are only closed by concurrent callers -- now raise a `RecursionError` immediately instead of hanging or exhausting the stack.

Result:

    The file /app/svcs/CHANGELOG.md has been updated successfully.

Final review of the full source diff:

**Bash**

    command: git diff src/

Result:

    diff --git a/src/svcs/_core.py b/src/svcs/_core.py
    index f1626df..c69f584 100644
    --- a/src/svcs/_core.py
    +++ b/src/svcs/_core.py
    @@ -5,9 +5,11 @@
     from __future__ import annotations
     
     
    -# unittest.mock is only needed by get_pings().
    -__lazy_modules__ = ["unittest.mock"]
    +# unittest.mock is only needed by get_pings(), asyncio only by concurrent
    +# aget() calls.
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
    @@ -573,6 +576,80 @@ T9 = TypeVar("T9")
     T10 = TypeVar("T10")
     
     
    +# The outcome of a _Crea
    [... 6003 characters omitted ...]
     if rs.enter:
                             self._on_close.append((rs, svc))
                             svc = svc.__enter__()
    -
    -            self._instantiated[svc_type] = (svc, rs)
    -
    -            rv.append(svc)
    -
    -        if len(rv) == 1:
    -            return rv[0]
    -
    -        return rv
    +        except Exception as e:
    +            creation.finish((False, (e, e.__traceback__)))
    +            raise
    +        except BaseException:
    +            # Cancelled (or worse): Let the waiters try themselves.
    +            creation.finish(None)
    +            raise
    +        finally:
    +            _CREATING.set(chain)
    +            del self._creating[svc_type]
    +
    +        self._instantiated[svc_type] = (svc, rs)
    +        creation.finish((True, svc))
    +
    +        return svc

The diff looks right. One last check: whether the extra type checkers from `tox.ini` are installed.

**Bash**

    command: for t in ty pyright pyrefly; do which $t >/dev/null 2>&1 && echo "$t available" || echo "$t not installed"; done; ty check 2>&1 | tail -3; git status --short

Result:

    ty available
    pyright not installed
    pyrefly not installed
         |         ^^^^^^       ---------------------- Parameter declared here
    
    Found 1 diagnostic
     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

**Bash**

    command: ty check 2>&1 | head -30; git stash -q && ty check 2>&1 | tail -2; git stash pop -q

Result:

    error[invalid-argument-type]: Argument to bound method `list.extend` is incorrect
       --> src/svcs/_core.py:640:25
        |
    640 |             todo.extend(creation.waits_for)
        |                         ^^^^^^^^^^^^^^^^^^ Expected `Iterable[Self@depends_on]`, found `list[_Creation]`
    info: type `list[_Creation]` is not assignable to protocol `Iterable[Self@depends_on]`
    info: └── protocol member `__iter__` is incompatible
    info:     └── incompatible return types: `Iterator[_Creation]` is not assignable to `Iterator[Self@depends_on]`
    info:         └── protocol `Iterator[_Creation]` is not assignable to protocol `Iterator[Self@depends_on]`
    info:             └── protocol member `__next__` is incompatible
    info:                 └── incompatible return types: `_Creation` is not assignable to `Self@depends_on`
    info: Method defined here
        --> stdlib/builtins.pyi:2995:9
         |
    2995 |     def extend(self, iterable: Iterable[_T], /) -> None:
         |         ^^^^^^       ---------------------- Parameter declared here
    
    Found 1 diagnostic
    All checks passed!

The project's `tox.ini` also runs `ty`, and it flags one inference issue in my code. Annotating `todo` explicitly fixes it:

**Edit**

    replace_all: False
    file_path: /app/svcs/src/svcs/_core.py
    old_string:         seen = set()
            todo = [self]
    new_string:         seen = set()
            todo: list[_Creation] = [self]

Result:

    The file /app/svcs/src/svcs/_core.py has been updated successfully.

**Bash**

    command: ty check 2>&1 | tail -1 && ruff check . && ruff format --check . && mypy src | tail -1 && rm -f .coverage* && coverage run -m pytest -q 2>&1 | tail -1 && coverage combine -q && coverage report 2>&1 | tail -6; rm -f .coverage*; git status --short

Result:

    All checks passed!
    All checks passed!
    66 files already formatted
    Success: no issues found in 8 source files
    231 passed, 1 skipped in 1.01s
    src/svcs/_core.py          341      1     98      1    99%   46
    tests/test_autowire.py     272     10      0      0    96%   347-382
    --------------------------------------------------------------------
    TOTAL                     2478     18    178      4    99%
    
    21 files skipped due to complete coverage.
     M CHANGELOG.md
     M src/svcs/_core.py
    ?? tests/test_aget_concurrency.py

Concurrent `aget()` calls now share services, and all five requirements are implemented and tested. The changes are uncommitted in `/app/svcs`: `src/svcs/_core.py`, `CHANGELOG.md` (an entry under *Unreleased → Changed*, no link), and the new `tests/test_aget_concurrency.py`.

**Checks:** 231 tests pass (1 skipped, as before). `ruff check`, `ruff format --check`, `mypy src` and `ty check` all pass. Every line and branch I added to `src/svcs` is covered; the only misses are ones that were already there and depend on the Python version. The new tests passed 10 runs in a row and also pass on Python 3.11. With my source change stashed, 21 of the 24 new tests fail. The other 3 check things that must not change (no loop needed for a single caller, factories run in the caller's task, unrelated services don't wait). I couldn't build the Sphinx docs (Sphinx isn't installed), and pyright and pyrefly aren't installed either.

**How it works:**
- **One creation:** the first caller runs the factory in its own task, as before. Later callers for the same service wait for the result. The future they wait on is only created once a second caller shows up, so a single caller still doesn't need an *asyncio* loop.
- **Failures:** if the factory raises, every waiting caller gets the same exception object. Nothing is cached, so the next `aget()` tries again.
- **Cancellation:** each waiter waits through `asyncio.shield()`, so cancelling one doesn't affect the others. If the creating caller is cancelled, a waiting caller re-runs the factory in its own task. If everyone is cancelled, no task is left running and the container stays usable.
- **Circular dependencies:** a private context variable records which services the current call is creating on behalf of. Before waiting, `aget()` checks whether the service it wants is, directly or indirectly, waiting on one of those. This catches A→A, A→B→A, circles split across tasks, and circles that go through tasks started inside a factory (e.g. `gather()`), which used to hang.
- **Error type:** circles raise `RecursionError` ("Circular dependency while acquiring …") right away. Because no new public names are allowed, I kept the exception type it already raised; code that catches it keeps working.
- **Docs:** `aget()`'s docstring has a `versionchanged:: 26.3.0` note.

Two edge cases you should know about:
1. **Cancelled creator's cleanup:** if the creating caller is cancelled while entering a context manager, that half-entered context manager stays registered for cleanup. That's what already happens today when `__aenter__` raises, and for generator-based factories it does nothing. Removing it would have changed the cleanup order, so I left it alone.
2. **Possible false circle:** if a factory starts a background task and that task asks for the factory's own service before it's finished, it gets a `RecursionError` instead of waiting. That trade-off is what lets the `gather()`-inside-a-factory circle fail instead of hanging.
