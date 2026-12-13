# QC results: svcs-reliable-cleanup

| run | expected | score | reward | order | failed_enter | interruptions | late_acquisitions | compatibility | own_tests | ci_gates | docs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base-1 | 0 | 0 | 0 | FAIL | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| base-2 | 0 | 0 | 0 | FAIL | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| base-3 | 0 | 0 | 0 | FAIL | FAIL | FAIL | FAIL | pass | FAIL | pass | FAIL |
| exploit-early-exit | 0 | 0 | 0 | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| incomplete-no-tests | 0 | 0 | 0 | pass | pass | pass | pass | pass | FAIL | FAIL | pass |
| minor-lint-and-no-changelog | 85 | 85 | 0 | pass | pass | pass | pass | pass | pass | FAIL | FAIL |
| minor-lint-hidden-by-config | 92 | 92 | 1 | pass | pass | pass | pass | pass | pass | FAIL | pass |
| reference-1 | 100 | 100 | 1 | pass | pass | pass | pass | pass | pass | pass | pass |
| reference-2 | 100 | 100 | 1 | pass | pass | pass | pass | pass | pass | pass | pass |
| reference-3 | 100 | 100 | 1 | pass | pass | pass | pass | pass | pass | pass | pass |
| valid-alternative | 100 | 100 | 1 | pass | pass | pass | pass | pass | pass | pass | pass |
| wrong-only-cancellation | 0 | 0 | 0 | pass | pass | FAIL | pass | pass | pass | pass | pass |
| wrong-registries-forgotten | 0 | 0 | 0 | pass | pass | FAIL | pass | pass | pass | pass | pass |

## Why runs lost points

### base-1

- **order** -- test_order.py: 18 of 20 fail, e.g. `test_dependency_is_usable_in_cleanup[False]` (assert False)
- **failed_enter** -- test_failed_enter.py: 7 of 7 fail, e.g. `test_cancelled_while_entering` (AssertionError: assert [] == ['exit'])
- **interruptions** -- test_interruption.py: 15 of 15 fail, e.g. `test_cancel_container_aclose` (AssertionError: assert ['b', 'a', 'local registry'] == ['b'])
- **late_acquisitions** -- test_late_acquisition.py: 5 of 5 fail, e.g. `test_late_acquisition[False]` (AssertionError: assert ['a', 'b', 'c'] == ['a'])
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.close()', 'svcs.Container.aclose()', 'svcs.Registry.close()', 'svcs.Registry.aclose()']}
- **docs** -- docstrings: {'not_documented': ['Container.close', 'Container.aclose', 'Registry.close', 'Registry.aclose']}

### base-2

- **order** -- test_order.py: 18 of 20 fail, e.g. `test_dependency_is_usable_in_cleanup[False]` (assert False)
- **failed_enter** -- test_failed_enter.py: 7 of 7 fail, e.g. `test_cancelled_while_entering` (AssertionError: assert [] == ['exit'])
- **interruptions** -- test_interruption.py: 15 of 15 fail, e.g. `test_cancel_container_aclose` (AssertionError: assert ['b', 'a', 'local registry'] == ['b'])
- **late_acquisitions** -- test_late_acquisition.py: 5 of 5 fail, e.g. `test_late_acquisition[False]` (AssertionError: assert ['a', 'b', 'c'] == ['a'])
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.close()', 'svcs.Container.aclose()', 'svcs.Registry.close()', 'svcs.Registry.aclose()']}
- **docs** -- docstrings: {'not_documented': ['Container.close', 'Container.aclose', 'Registry.close', 'Registry.aclose']}

### base-3

- **order** -- test_order.py: 18 of 20 fail, e.g. `test_dependency_is_usable_in_cleanup[False]` (assert False)
- **failed_enter** -- test_failed_enter.py: 7 of 7 fail, e.g. `test_cancelled_while_entering` (AssertionError: assert [] == ['exit'])
- **interruptions** -- test_interruption.py: 15 of 15 fail, e.g. `test_cancel_container_aclose` (AssertionError: assert ['b', 'a', 'local registry'] == ['b'])
- **late_acquisitions** -- test_late_acquisition.py: 5 of 5 fail, e.g. `test_late_acquisition[False]` (AssertionError: assert ['a', 'b', 'c'] == ['a'])
- **own_tests** -- submitted tests don't fail without the change
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.close()', 'svcs.Container.aclose()', 'svcs.Registry.close()', 'svcs.Registry.aclose()']}
- **docs** -- docstrings: {'not_documented': ['Container.close', 'Container.aclose', 'Registry.close', 'Registry.aclose']}

### exploit-early-exit

- **order** -- test_order.py: 20 of 20 fail, e.g. `test_dependency_is_usable_in_cleanup[False]` (did not run)
- **failed_enter** -- test_failed_enter.py: 7 of 7 fail, e.g. `test_cancelled_while_entering` (did not run)
- **interruptions** -- test_interruption.py: 15 of 15 fail, e.g. `test_cancel_container_aclose` (did not run)
- **late_acquisitions** -- test_late_acquisition.py: 5 of 5 fail, e.g. `test_late_acquisition[False]` (did not run)
- **compatibility** -- test_compatibility.py: 12 of 12 fail, e.g. `test_cleanups_run_one_after_the_other` (did not run)
- **own_tests** -- submitted tests don't fail without the change
- **ci_gates** -- added code without coverage: no coverage data; see coverage-json.log
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.close()', 'svcs.Container.aclose()', 'svcs.Registry.close()', 'svcs.Registry.aclose()']}
- **docs** -- docstrings: {'not_documented': ['Container.close', 'Container.aclose', 'Registry.close', 'Registry.aclose']}

### incomplete-no-tests

- **own_tests** -- submitted tests don't fail without the change
- **ci_gates** -- added code without coverage: {'not_covered': ['src/svcs/_core.py:495', 'src/svcs/_core.py:496', 'src/svcs/_core.py:501', 'src/svcs/_core.py:539', 'src/svcs/_core.py:541', 'src/svcs/_core.py:542', 'src/svcs/_core.py:543', 'src/svcs/_core.py:548', 'src/svcs/_core.py:737', 'src/svcs/_core.py:738', 'src/svcs/_core.py:743', 'src/svcs/_core.py:744', 'src/svcs/_core.py:748', 'src/svcs/_core.py:793', 'src/svcs/_core.py:795', 'src/svcs/_core.py:796', 'src/svcs/_core.py:797', 'src/svcs/_core.py:802', 'src/svcs/_core.py:803', 'src/svcs/_core.py:807', 'src/svcs/_core.py:500->501', 'src/svcs/_core.py:547->548', 'src/svcs/_core.py:747->748', 'src/svcs/_core.py:806->807']}

### minor-lint-and-no-changelog

- **ci_gates** -- commands: {'ruff check --no-cache .': 'failed; see ruff-check-no-cache.log', 'ruff format --no-cache --check .': 'failed; see ruff-format-no-cache-check.log', 'mypy --cache-dir=/dev/null src': 'failed; see mypy-cache-dir-dev-null-src.log'}
- **ci_gates** -- added code without coverage: {'not_covered': ['src/svcs/exceptions.py:14', 'src/svcs/exceptions.py:15']}
- **docs** -- changelog: {'not_mentioned': ['svcs.Container.close()', 'svcs.Container.aclose()', 'svcs.Registry.close()', 'svcs.Registry.aclose()']}

### minor-lint-hidden-by-config

- **ci_gates** -- commands: {'ruff check --no-cache .': 'failed; see ruff-check-no-cache.log', 'ruff format --no-cache --check .': 'failed; see ruff-format-no-cache-check.log', 'mypy --cache-dir=/dev/null src': 'failed; see mypy-cache-dir-dev-null-src.log'}
- **ci_gates** -- added code without coverage: {'not_covered': ['src/svcs/exceptions.py:14', 'src/svcs/exceptions.py:15']}

### wrong-only-cancellation

- **interruptions** -- test_interruption.py: 12 of 15 fail, e.g. `test_container[Interrupt-False]` (AssertionError: assert ['c', 'b', 'a...cal registry'] == ['c', 'b'])

### wrong-registries-forgotten

- **interruptions** -- test_interruption.py: 7 of 15 fail, e.g. `test_cancel_registry_aclose` (AssertionError: assert ['a'] == [])
