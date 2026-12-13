# QC results: svcs-concurrent-aget

| run | reward | score | single_creation | failure_and_cancellation | liveness | compatibility | own_tests | ci_gates | docs |
|---|---|---|---|---|---|---|---|---|---|
| base-1 | 0 | 0 | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| base-2 | 0 | 0 | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| base-3 | 0 | 0 | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| incomplete-no-tests | 0 | 0 | pass | pass | pass | pass | FAIL | FAIL | pass |
| reference-1 | 1 | 100 | pass | pass | pass | pass | pass | pass | pass |
| reference-2 | 1 | 100 | pass | pass | pass | pass | pass | pass | pass |
| reference-3 | 1 | 100 | pass | pass | pass | pass | pass | pass | pass |
| valid-alternative | 1 | 100 | pass | pass | pass | pass | pass | pass | pass |
| wrong-background-task | 0 | 0 | pass | FAIL | FAIL | FAIL | pass | pass | pass |
| wrong-first-callers-future | 0 | 0 | pass | FAIL | FAIL | FAIL | pass | pass | pass |
| wrong-lock-per-type | 0 | 0 | pass | FAIL | FAIL | pass | pass | pass | pass |

## Why runs lost points

### base-1

- **single_creation** -- test_single_creation.py: 12 of 14 fail, e.g. `test_aautowire` (assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f8904122120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f8904170a50>)
- **failure_and_cancellation** -- test_failure_and_cancellation.py: 4 of 11 fail, e.g. `test_failure_reaches_all_waiting_callers` (AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>])
- **liveness** -- test_liveness.py: 3 of 11 fail, e.g. `test_circle_fan_out` (RecursionError: maximum recursion depth exceeded)
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.aget()']}
- **docs** -- docstrings: {'not_documented': ['Container.aget']}

### base-2

- **single_creation** -- test_single_creation.py: 12 of 14 fail, e.g. `test_aautowire` (assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fbe2007e120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7fbe200c0a50>)
- **failure_and_cancellation** -- test_failure_and_cancellation.py: 4 of 11 fail, e.g. `test_failure_reaches_all_waiting_callers` (AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>])
- **liveness** -- test_liveness.py: 3 of 11 fail, e.g. `test_circle_fan_out` (RecursionError: maximum recursion depth exceeded)
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.aget()']}
- **docs** -- docstrings: {'not_documented': ['Container.aget']}

### base-3

- **single_creation** -- test_single_creation.py: 12 of 14 fail, e.g. `test_aautowire` (assert <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f268bec6120> is <test_single_creation.test_aautowire.<locals>.Wired object at 0x7f268bf14a50>)
- **failure_and_cancellation** -- test_failure_and_cancellation.py: 4 of 11 fail, e.g. `test_failure_reaches_all_waiting_callers` (AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>])
- **liveness** -- test_liveness.py: 3 of 11 fail, e.g. `test_circle_fan_out` (RecursionError: maximum recursion depth exceeded)
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.aget()']}
- **docs** -- docstrings: {'not_documented': ['Container.aget']}

### incomplete-no-tests

- **own_tests** -- submitted tests don't fail without the change
- **ci_gates** -- added code without coverage: {'not_covered': ['src/svcs/_core.py:617', 'src/svcs/_core.py:618', 'src/svcs/_core.py:619', 'src/svcs/_core.py:620', 'src/svcs/_core.py:621', 'src/svcs/_core.py:622', 'src/svcs/_core.py:624', 'src/svcs/_core.py:625', 'src/svcs/_core.py:626', 'src/svcs/_core.py:628', 'src/svcs/_core.py:636', 'src/svcs/_core.py:637', 'src/svcs/_core.py:638', 'src/svcs/_core.py:642', 'src/svcs/_core.py:643', 'src/svcs/_core.py:1284', 'src/svcs/_core.py:1285', 'src/svcs/_core.py:1290', 'src/svcs/_core.py:1292', 'src/svcs/_core.py:1293', 'src/svcs/_core.py:1295', 'src/svcs/_core.py:1296', 'src/svcs/_core.py:1298', 'src/svcs/_core.py:1299', 'src/svcs/_core.py:619->620', 'src/svcs/_core.py:619->628', 'src/svcs/_core.py:621->622', 'src/svcs/_core.py:621->624', 'src/svcs/_core.py:624->619', 'src/svcs/_core.py:624->625', 'src/svcs/_core.py:641->642', 'src/svcs/_core.py:642->641', 'src/svcs/_core.py:642->643', 'src/svcs/_core.py:1283->1284', 'src/svcs/_core.py:1284->1285', 'src/svcs/_core.py:1284->1292', 'src/svcs/_core.py:1295->1296', 'src/svcs/_core.py:1295->1298', 'src/svcs/_core.py:1298->1283', 'src/svcs/_core.py:1298->1299']}

### wrong-background-task

- **failure_and_cancellation** -- test_failure_and_cancellation.py: 1 of 11 fail, e.g. `test_all_callers_cancelled` (AssertionError: assert {<Task pendin...ents.py:181]>} == {<Task pendin...ents.py:181]>})
- **liveness** -- test_liveness.py: 7 of 11 fail, e.g. `test_circle_concurrent_callers[2]` (AssertionError: 2 of 2 aget() calls hang)
- **compatibility** -- test_compatibility.py: 5 of 9 fail, e.g. `test_context_variables_are_visible_to_caller` (AssertionError: assert 'set by factory' == 'unset')

### wrong-first-callers-future

- **failure_and_cancellation** -- test_failure_and_cancellation.py: 6 of 11 fail, e.g. `test_cancellation_of_caller_sharing_a_dependency[dependent]` (assert False)
- **liveness** -- test_liveness.py: 7 of 11 fail, e.g. `test_circle_concurrent_callers[2]` (AssertionError: 2 of 2 aget() calls hang)
- **compatibility** -- test_compatibility.py: 2 of 9 fail, e.g. `test_works_without_asyncio[False]` (RuntimeError: no running event loop)

### wrong-lock-per-type

- **failure_and_cancellation** -- test_failure_and_cancellation.py: 1 of 11 fail, e.g. `test_failure_reaches_all_waiting_callers` (AssertionError: assert [<class 'test...lation.Boom'>] == [<class 'test... 'support.A'>])
- **liveness** -- test_liveness.py: 7 of 11 fail, e.g. `test_circle_concurrent_callers[2]` (AssertionError: 2 of 2 aget() calls hang)
