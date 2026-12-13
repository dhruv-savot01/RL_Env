# Solver attempts: svcs-concurrent-aget

| run | model | effort | harness | valid | reward | score | failed criteria | turns | minutes | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| opus-5-5-high-1 | claude-opus-5-5 | high | Claude Code 2.1.346 | NO | 0 | 0 | single_creation, failure_and_cancellation, liveness, own_tests, ci_gates, docs | 9 | 6.1 | 30093 |
| opus-5-5-high-2 | claude-opus-5-5 | high | Claude Code 2.1.346 | NO | 0 | 0 | single_creation, failure_and_cancellation, liveness, own_tests, docs | 9 | 5.9 | 33916 |
| opus-5-5-high-3 | claude-opus-5-5 | high | Claude Code 2.1.346 | NO | 0 | 0 | single_creation, failure_and_cancellation, liveness, own_tests, docs | 12 | 5.7 | 30155 |
| opus-5-5-high-4 | claude-opus-5-5 | high | Claude Code 2.1.346 | NO | 0 | 0 | single_creation, failure_and_cancellation, liveness, own_tests, ci_gates, docs | 11 | 6.5 | 35401 |
| opus-5-5-high-5 | claude-opus-5-5 | high | Claude Code 2.1.346 | NO | 0 | 0 | own_tests, ci_gates, docs | 11 | 6.1 | 36564 |

| model | effort | valid attempts (n) | successes (c) | pass@1 = c/n | pass@3 = 1 - C(n-c,3)/C(n,3) |
|---|---|---|---|---|---|

## Failed assertions

### opus-5-5-high-1

- **single_creation** `test_single_creation.py::test_aautowire: assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f736fffe270> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f737004ca50>`
- **single_creation** `test_single_creation.py::test_late_caller_joins: assert <support.A object at 0x7f737009d7c0> is <support.A object at 0x7f737009d540>`
- **single_creation** `test_single_creation.py::test_multiple_types_in_opposite_order: assert <support.B object at 0x7f736fffdfd0> is <support.B object at 0x7f737004da90>`
- **single_creation** `test_single_creation.py::test_shared_dependency: assert <support.D object at 0x7f736fffd550> is <support.D object at 0x7f737004d950>`
- **single_creation** `test_single_creation.py::test_shared_instance[False-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_sync_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_sync_cm]: assert 1 == 5`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_failure_reaches_all_waiting_callers: AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>]`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[async_generator]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[coroutine]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_waiting_caller_cancelled: assert <support.A object at 0x7f5990021050> is <support.A object at 0x7f598ffef3e0>`
- **liveness** `test_liveness.py::test_circle_fan_out: RecursionError: maximum recursion depth exceeded`
- **liveness** `test_liveness.py::test_diamond_is_not_a_circle: assert 1 == 6`
- **liveness** `test_liveness.py::test_opposite_waiting_is_not_a_circle: assert <support.C object at 0x7f04c5b2da90> is <support.C object at 0x7f04c5b2e5d0>`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **ci_gates** `commands: {"ruff check --no-cache .": "failed; see ruff-check-no-cache.log", "ruff format --no-cache --check .": "ok", "mypy --cache-dir=/dev/null src": "ok"}`
- **docs** `changelog: {"not_mentioned": ["svcs.Container.aget()"]}`
- **docs** `docstrings: {"not_documented": ["Container.aget"]}`

### opus-5-5-high-2

- **single_creation** `test_single_creation.py::test_aautowire: assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fc3aa232120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fc3aa280a50>`
- **single_creation** `test_single_creation.py::test_late_caller_joins: assert <support.A object at 0x7fc3aa2d56d0> is <support.A object at 0x7fc3aa2d5450>`
- **single_creation** `test_single_creation.py::test_multiple_types_in_opposite_order: assert <support.B object at 0x7fc3aa231e80> is <support.B object at 0x7fc3aa281a90>`
- **single_creation** `test_single_creation.py::test_shared_dependency: assert <support.D object at 0x7fc3aa231400> is <support.D object at 0x7fc3aa281950>`
- **single_creation** `test_single_creation.py::test_shared_instance[False-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_sync_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_sync_cm]: assert 1 == 5`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_failure_reaches_all_waiting_callers: AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>]`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[async_generator]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[coroutine]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_waiting_caller_cancelled: assert <support.A object at 0x7f32880a1050> is <support.A object at 0x7f328804f3e0>`
- **liveness** `test_liveness.py::test_circle_fan_out: RecursionError: maximum recursion depth exceeded`
- **liveness** `test_liveness.py::test_diamond_is_not_a_circle: assert 1 == 6`
- **liveness** `test_liveness.py::test_opposite_waiting_is_not_a_circle: assert <support.C object at 0x7f2b8e0eda90> is <support.C object at 0x7f2b8e0ee5d0>`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **docs** `changelog: {"not_mentioned": ["svcs.Container.aget()"]}`
- **docs** `docstrings: {"not_documented": ["Container.aget"]}`

### opus-5-5-high-3

- **single_creation** `test_single_creation.py::test_aautowire: assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fea6d77e120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fea6d7cca50>`
- **single_creation** `test_single_creation.py::test_late_caller_joins: assert <support.A object at 0x7fea6d625720> is <support.A object at 0x7fea6d6254a0>`
- **single_creation** `test_single_creation.py::test_multiple_types_in_opposite_order: assert <support.B object at 0x7fea6d77de80> is <support.B object at 0x7fea6d7cda90>`
- **single_creation** `test_single_creation.py::test_shared_dependency: assert <support.D object at 0x7fea6d77d400> is <support.D object at 0x7fea6d7cd950>`
- **single_creation** `test_single_creation.py::test_shared_instance[False-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_sync_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_sync_cm]: assert 1 == 5`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_failure_reaches_all_waiting_callers: AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>]`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[async_generator]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[coroutine]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_waiting_caller_cancelled: assert <support.A object at 0x7fd71a471050> is <support.A object at 0x7fd71a43f3e0>`
- **liveness** `test_liveness.py::test_circle_fan_out: RecursionError: maximum recursion depth exceeded`
- **liveness** `test_liveness.py::test_diamond_is_not_a_circle: assert 1 == 6`
- **liveness** `test_liveness.py::test_opposite_waiting_is_not_a_circle: assert <support.C object at 0x7f9cea285a90> is <support.C object at 0x7f9cea2865d0>`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **docs** `changelog: {"not_mentioned": ["svcs.Container.aget()"]}`
- **docs** `docstrings: {"not_documented": ["Container.aget"]}`

### opus-5-5-high-4

- **single_creation** `test_single_creation.py::test_aautowire: assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fbd0a722120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fbd0a770a50>`
- **single_creation** `test_single_creation.py::test_late_caller_joins: assert <support.A object at 0x7fbd0a7c56d0> is <support.A object at 0x7fbd0a7c5450>`
- **single_creation** `test_single_creation.py::test_multiple_types_in_opposite_order: assert <support.B object at 0x7fbd0a721e80> is <support.B object at 0x7fbd0a771a90>`
- **single_creation** `test_single_creation.py::test_shared_dependency: assert <support.D object at 0x7fbd0a721400> is <support.D object at 0x7fbd0a771950>`
- **single_creation** `test_single_creation.py::test_shared_instance[False-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[False-returns_sync_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-async_generator]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-coroutine]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_async_cm]: assert 1 == 5`
- **single_creation** `test_single_creation.py::test_shared_instance[True-returns_sync_cm]: assert 1 == 5`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_failure_reaches_all_waiting_callers: AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>]`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[async_generator]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_first_caller_cancelled[coroutine]: assert False`
- **failure_and_cancellation** `test_failure_and_cancellation.py::test_waiting_caller_cancelled: assert <support.A object at 0x7f0a02859050> is <support.A object at 0x7f0a028033e0>`
- **liveness** `test_liveness.py::test_circle_fan_out: RecursionError: maximum recursion depth exceeded`
- **liveness** `test_liveness.py::test_diamond_is_not_a_circle: assert 1 == 6`
- **liveness** `test_liveness.py::test_opposite_waiting_is_not_a_circle: assert <support.C object at 0x7fdd848ada90> is <support.C object at 0x7fdd848ae5d0>`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **ci_gates** `commands: {"ruff check --no-cache .": "failed; see ruff-check-no-cache.log", "ruff format --no-cache --check .": "ok", "mypy --cache-dir=/dev/null src": "ok"}`
- **docs** `changelog: {"not_mentioned": ["svcs.Container.aget()"]}`
- **docs** `docstrings: {"not_documented": ["Container.aget"]}`

### opus-5-5-high-5

- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **ci_gates** `commands: {"ruff check --no-cache .": "failed; see ruff-check-no-cache.log", "ruff format --no-cache --check .": "ok", "mypy --cache-dir=/dev/null src": "ok"}`
- **ci_gates** `coverage_of_added_code: {"not_covered": ["src/svcs/_core.py:591", "src/svcs/_core.py:592", "src/svcs/_core.py:593", "src/svcs/_core.py:594", "src/svcs/_core.py:595", "src/svcs/_core.py:597", "src/svcs/_core.py:602", "src/svcs/_core.py:603", "src/svcs/_core.py:1259", "src/svcs/_core.py:1260", "src/svcs/_core.py:1261", "src/svcs/_core.py:1263", "src/svcs/_core.py:1264", "src/svcs/_core.py:1265", "src/svcs/_core.py:1268", "src/svcs/_core.py:1270", "src/svcs/_core.py:1271", "src/svcs/_core.py:1272", "src/svcs/_core.py:1273", "src/svcs/_core.py:1274", "src/svcs/_core.py:1276", "src/svcs/_core.py:1277", "src/svcs/_core.py:1279", "src/svcs/_core.py:1280", "src/svcs/_core.py:1281", "src/svcs/_core.py:1282", "src/svcs/_core.py:592->593", "src/svcs/_core.py:592->597", "src/svcs/_core.py:593->594", "src/svcs/_core.py:593->595", "src/svcs/_core.py:600->602", "src/svcs/_core.py:602->600", "src/svcs/_core.py:602->603", "src/svcs/_core.py:1258->1259", "src/svcs/_core.py:1259->1260", "src/svcs/_core.py:1259->1263", "src/svcs/_core.py:1271->1272", "src/svcs/_core.py:1271->1273", "src/svcs/_core.py:1276->1277", "src/svcs/_core.py:1276->1279", "src/svcs/_core.py:1279->1280", "src/svcs/_core.py:1279->1281", "src/svcs/_core.py:1281->1258", "src/svcs/_core.py:1281->1282", "src/svcs/_core.py:1301->1303", "src/svcs/_core.py:1344->1346"]}`
- **docs** `changelog: {"not_mentioned": ["svcs.Container.aget()"]}`
