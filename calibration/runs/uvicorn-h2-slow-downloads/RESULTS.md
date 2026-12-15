# Solver attempts: uvicorn-h2-slow-downloads

| run | model | effort | harness | valid | reward | score | failed criteria | turns | minutes | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| run-1 | claude-opus-5-5 | medium | Claude Code 2.1.347 | yes | 1 | 100 | none | 32 | 9.0 | 23408 |
| run-2 | claude-opus-5-5 | medium | Claude Code 2.1.347 | NO | 0 | 0 | app_waits_for_slow_client, waiting_app_is_released, keep_alive_and_shutdown, own_tests, docs | 1 | 0.0 | 0 |

| model | effort | valid attempts (n) | successes (c) | pass@1 = c/n | pass@3 = 1 - C(n-c,3)/C(n,3) |
|---|---|---|---|---|---|
| claude-opus-5-5 | medium | 1 | 1 | 100% | n < 3 |

## Failed assertions

### run-1

None.

### run-2

- **app_waits_for_slow_client** `test_client_that_never_reads_holds_back_the_app: AssertionError: the app was allowed to send 16777216 bytes, the client only took 65535`
- **app_waits_for_slow_client** `test_slow_reader_gets_the_whole_body_in_order_and_the_app_never_runs_far_ahead: AssertionError: the app ran 16711681 bytes ahead of the client`
- **waiting_app_is_released** `test_cancelled_download_releases_the_app: AssertionError: assert '/big' not in {'/big': 11576.47689445}`
- **keep_alive_and_shutdown** `test_client_that_keeps_reading_slowly_is_not_disconnected: AssertionError: assert (16777216 - 524280) <= 655360`
- **own_tests** `own_tests: {"problems_with_change": {}, "fail_without_change": []}`
- **docs** `docs: {"not_changed": ["docs/concepts/http2.md"]}`
