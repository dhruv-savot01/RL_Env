# uvicorn-h2-slow-downloads

**Status:** package built and checked (QC below). AI calibration: see the main README.

## The task

Over HTTP/2, uvicorn ignores how fast the client reads: when an app streams a response faster than the client accepts it, the rest is queued in memory and `send()` returns at once. A client that never reads makes the server hold the whole response (measured: 200 MB for a 200 MB response, against 3 MB over HTTP/1.1). The agent has to make `send()` wait while more than 64 KiB of a stream's response waits for flow-control credit, without breaking the rest of the connection. See `instruction.md` for the full requirements.

**Why it's hard:** the wait itself is a few lines. The two obvious ways to add it each break something that the instruction asks for and that uvicorn's own tests don't check:

| Approach | What breaks |
|---|---|
| Wait while anything on the connection is queued | Other streams on the same connection stall |
| Wait per stream, nothing else | An app waiting for credit makes the connection look busy, so the documented `--timeout-keep-alive` no longer closes a silent client, and a graceful shutdown hangs |

A correct fix has to tell an app that waits for the client apart from an app that is still working, and release waiting apps when the connection goes away.

## Provenance

- Repository: <https://github.com/Kludex/uvicorn>, license BSD-3-Clause.
- Base commit: `e6a0beeff64f1ebb94f68d98069b1e8d37045827` (12 Dec 2026), with `zttp` 0.0.34 from the project's `uv.lock`.
- The problem was measured on the base commit before the task was written. No issue or pull request with a solution exists for it:
  - PR #3230 (open, `--timeout-write`) names "HTTP/2 streams waiting for flow-control window" as not covered, a follow-up.
  - PR #2793 (open) is an older HTTP/2 implementation on another library (`h2`). It limits queued bytes per connection, which corresponds to the first wrong approach above.
  - PR #3163 (open) limits queued bytes for WebSockets over HTTP/2 only.
- Instruction, hidden tests, rubric and reference solution are original work.

## Layout

| Path | What |
|---|---|
| `instruction.md` | What the agent sees |
| `task.toml` | Harbor metadata and limits; the agent has no network except model APIs, the verifier has none |
| `environment/Dockerfile` | Agent image: uvicorn at the base commit with its locked dependencies; no tests, rubric or solution |
| `tests/Dockerfile` | Verifier image: a pristine base copy, the same dependencies, plus the `h2` client (pinned) for the hidden tests |
| `tests/test.sh`, `tests/verify.py` | Grader. It computes the agent's patch against the base commit, applies it to clean copies, restores `pyproject.toml` and `uv.lock`, and runs every check in `rubric.json` |
| `tests/hidden/` | 11 black-box tests: a real server on 127.0.0.1 and an HTTP/2 client that decides when to grant credit |
| `rubric.json` (copy in `tests/`) | 8 criteria, weights 100, pass mark 90 |
| `solution/` | `reference.patch` (fix, 7 new uvicorn tests, docs) and `solve.sh` |
| `qc/` | `run_qc.sh`, the QC patches in `variants/`, and the results |

## Running it

```bash
docker build -t uvicorn-h2-slow-downloads-agent environment/
docker build -t uvicorn-h2-slow-downloads-verifier tests/
qc/run_qc.sh reference-1 solution/reference.patch   # grade a patch like Harbor would
qc/run_qc.sh base-1                                  # grade the untouched base commit
```

With Harbor: `harbor run -p tasks/uvicorn-h2-slow-downloads -a <agent> -m <model>`.

## Rubric

`rubric.json` (the grader reads `tests/rubric.json`, an identical copy). Weights add up to 100. **Any failed blocker makes the score 0.** **Success (reward 1) means no failed blocker and a score of at least 90.** A criterion passes only if all its checks pass; there is no partial credit inside a criterion.

The blockers are worth 81 points, so a solution that works but fails uvicorn's CI gates (11 points) ends below 90 and fails, while one that only misses the docs still passes: missing docs is treated as a minor issue, failing CI as unmergeable.

| Criterion | Weight | Blocker | What it requires | Checked by |
|---|---|---|---|---|
| `app_waits_for_slow_client` | 22 | yes | While more than 64 KiB of a stream's response waits for flow-control credit, the app's send() waits; every byte still arrives in order, and fast clients aren't slowed down. Instruction: What we want, 1 and 6. | 3 hidden tests: `test_client_that_never_reads_holds_back_the_app`, `test_fast_reader_is_not_slowed_down`, `test_slow_reader_gets_the_whole_body_in_order_and_the_app_never_runs_far_ahead` |
| `only_that_stream_waits` | 12 | yes | Other streams on the same connection carry on while one stream waits for credit. Instruction: What we want, 2. | 1 hidden test: `test_other_streams_on_the_same_connection_carry_on` |
| `waiting_app_is_released` | 12 | yes | An app waiting for credit is released at once when the client resets the stream or the connection is lost; resetting one stream doesn't close the connection. Instruction: What we want, 3. | 2 hidden tests: `test_cancelled_download_releases_the_app`, `test_closed_connection_releases_the_app` |
| `keep_alive_and_shutdown` | 18 | yes | A client that goes silent while apps wait for its credit is closed after --timeout-keep-alive and the apps are released; a client that keeps granting credit, or that waits for a busy app, is never closed; shutdown isn't held up by a silent client and still lets a reading client finish. Instruction: What we want, 4 and 5. | 5 hidden tests: `test_client_that_keeps_reading_slowly_is_not_disconnected`, `test_client_waiting_for_a_busy_app_is_not_disconnected`, `test_shutdown_is_not_held_up_by_a_silent_client`, `test_shutdown_still_lets_a_reading_client_finish`, `test_silent_client_is_disconnected_after_keep_alive` |
| `compatibility` | 8 | yes | The test suite of the base commit passes with the submitted package: HTTP/1.1, WebSockets and the rest of HTTP/2 behave as before. Instruction: What we want, 6, and What must not change. | uvicorn's own test suite at the base commit, run against the submitted code |
| `own_tests` | 9 | yes | The submission adds regression tests to tests/ that pass with the change and fail without it. | the submitted test suite passes with the change and fails with the base code |
| `ci_gates` | 11 | no | The submission passes the project's CI gates: ruff check, ruff format, mypy, and full coverage of added code. | `ruff check --no-cache uvicorn tests`, `ruff format --no-cache --check uvicorn tests`, `mypy --cache-dir=/dev/null uvicorn tests`; every line added to `uvicorn/` is run by the submitted tests |
| `docs` | 8 | no | The new behaviour is documented in docs/concepts/http2.md. | changes `docs/concepts/http2.md` |

## Quality checks

Each row is one run of `qc/run_qc.sh` (agent image, then the verifier without network). Results, logs and patches are in `qc/`.

| Submission | Score | Reward | What failed |
|---|---|---|---|
| Base commit, 3 runs | 0 | 0 | Blockers: rules 1, 3 and 4 (the app runs 16 MiB ahead; a cancelled download leaves nothing to release; a slow reader's app isn't held back); no own tests |
| Reference solution, 3 runs | 100 | 1 | |
| `valid-alternative`: waits after writing instead of before, a protocol-wide event instead of one per stream, its own tests | 100 | 1 | |
| `wrong-whole-connection`: waits while anything on the connection is queued | 0 | 0 | Blockers: other streams stall, silent client not closed, shutdown hangs; its own tests hang (stopped by the grader's 300 s limit) |
| `wrong-keep-alive-unchanged`: waits per stream, keep-alive untouched | 0 | 0 | Blockers: silent client not closed, shutdown hangs |
| `unmergeable-no-tests-no-docs`: reference code only | 0 | 0 | Blocker: no own tests; also coverage of added lines and docs |
| `minor-no-docs`: reference code and tests, no docs | 92 | 1 | Docs only (a minor issue, by design) |

Hidden tests run directly (outside Docker) 5 times on the reference and 3 times on the valid alternative while the machine was busy with other checks: all passed every time.

**Grader versions.** Two changes were made to the grader during QC, both in all three tasks: (1) the time limit per grader step went from 600 to 300 s after a hanging submission took 10 minutes per step (normal steps take under 40 s); (2) failed tests are now run once more, and a test that passes then counts as passed and is listed under `flaky_tests` in `report.json`. Reason for (2): Harbor's first run of the reference scored 0 because uvicorn's own flaky test `test_multiprocess_sigttin` failed once while the machine was busy. All passing rows (reference, valid alternative, minor issue) were graded again with the final grader. The failing rows were graded with an earlier version; their failures are deterministic (a missing behaviour or missing tests), which a retry can't change.

**What QC found in our own work:** the first version of one hidden test assumed that the app's first `send()` returns before the wait starts, which rejected a correct alternative. The test was loosened to wait for the first data on the wire instead. The first `valid-alternative` patch also reused the reference tests, which assume where the wait happens; it was given its own tests.

With Harbor 0.28.0: reference (`oracle`) reward 1, unchanged (`nop`) reward 0; rewards in `qc/harbor/`. The first Harbor run of the reference scored 0 because of uvicorn's flaky `test_multiprocess_sigttin` (`qc/harbor/oracle-first-run.report.json`); that led to the retry in the grader.

## Calibration

See the main README.

## Limitations

- HTTP/2 in uvicorn is experimental and off by default, so fewer users hit this than an HTTP/1.1 bug.
- The hidden tests use real sockets and real time (keep-alive 1 s). Margins are wide (a silent client must be closed between 0.8 and 4 s; "far ahead" means more than 640 KiB against a 16 MiB response), but a heavily overloaded machine could still make a timing test flaky. Base and reference were graded 3 times each; see QC.
- The 64 KiB limit is checked with a margin, so implementations that wait slightly earlier or later pass.
