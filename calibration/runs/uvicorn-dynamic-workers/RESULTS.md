# Solver attempts: uvicorn-dynamic-workers

| run | model | effort | harness | valid | reward | score | failed criteria | turns | minutes | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| run-1 | claude-opus-5-5 | medium | Claude Code 2.1.347 | yes | 1 | 100 | none | 31 | 7.4 | 26648 |
| run-2 | claude-opus-5-5 | medium | Claude Code 2.1.347 | NO | 0 | 0 | scaling_up, scaling_down, range_and_signals, unchanged, own_tests, docs | 7 | 1.0 | 6048 |

| model | effort | valid attempts (n) | successes (c) | pass@1 = c/n | pass@3 = 1 - C(n-c,3)/C(n,3) |
|---|---|---|---|---|---|
| claude-opus-5-5 | medium | 1 | 1 | 100% | n < 3 |

## Failed assertions

### run-1

None.

### run-2

- **scaling_up** `test_adds_workers_under_load_up_to_max: AssertionError: uvicorn exited`
- **scaling_up** `test_short_burst_adds_no_worker: AssertionError: uvicorn exited`
- **scaling_up** `test_starts_with_min_workers: AssertionError: uvicorn exited`
- **scaling_down** `test_removes_workers_when_quiet: AssertionError: uvicorn exited`
- **range_and_signals** `test_signals_stay_within_min_and_max: AssertionError: uvicorn exited`
- **unchanged** `test_crashed_worker_is_replaced: AssertionError: uvicorn exited`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **docs** `docs: {"not_changed": ["docs/settings.md"]}`
