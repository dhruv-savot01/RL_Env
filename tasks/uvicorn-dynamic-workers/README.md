# uvicorn-dynamic-workers

**Status:** package built and checked (QC below). AI calibration: see the main README.

## The task

`--workers` is a fixed number. Uvicorn can only change it by hand (`SIGTTIN`/`SIGTTOU` to the main process); gunicorn has the same signals and no automatic scaling either. The agent adds `--dynamic --min-workers N --max-workers M`: the main process checks once a second how many requests run in all workers, starts one more worker after 3 busy checks in a row (more requests than workers), and stops one after 10 quiet checks in a row (fewer than half as many), within the range, also for the signals. See `instruction.md`.

**Why it's hard:** the supervisor can't see inside its workers, so the agent has to get the number of running requests out of separate processes (the reference adds a query to the existing health-check pipe; the alternative uses shared memory). It then has to scale with the right waiting times, stop workers without blocking the supervisor while they finish their requests, and keep crash recovery, the signals, `uvicorn.run()` and the CLI consistent.

| Easy approach | What breaks |
|---|---|
| React to every check, without the 3 s / 10 s waits | Workers flap; the hidden tests see workers added too early and removed too soon |
| Leave `SIGTTIN`/`SIGTTOU` as they are | They leave the range |
| Only scale up | The number never goes down when it's quiet |

## Provenance

- Repository: <https://github.com/Kludex/uvicorn>, license BSD-3-Clause. Base commit: `e6a0beeff64f1ebb94f68d98069b1e8d37045827` (12 Dec 2026).
- No issue or pull request for automatic worker scaling was found in uvicorn. Related open work: sharing connections between workers (#2472, #2574), a stable worker ID (#3239).
- The feature was chosen by the submitter; instruction, hidden tests, rubric and reference solution are original work.

## Layout and running

Same layout and grader as `uvicorn-h2-slow-downloads` (see its README). The hidden tests (`tests/hidden/test_dynamic_workers.py`, 10 tests) run `python -m uvicorn` as a real process, count its workers in `/proc`, and load it with concurrent slow requests. They run 2 at a time (`-n 2`), because each starts several processes.

```bash
docker build -t uvicorn-dynamic-workers-agent environment/
docker build -t uvicorn-dynamic-workers-verifier tests/
qc/run_qc.sh reference-1 solution/reference.patch
```

## Rubric

`rubric.json` (the grader reads `tests/rubric.json`, an identical copy). Weights add up to 100. **Any failed blocker makes the score 0.** **Success (reward 1) means no failed blocker and a score of at least 90.** A criterion passes only if all its checks pass; there is no partial credit inside a criterion.

The blockers are worth 81 points, so a solution that works but fails uvicorn's CI gates (11 points) ends below 90 and fails, while one that only misses the docs still passes: missing docs is treated as a minor issue, failing CI as unmergeable.

| Criterion | Weight | Blocker | What it requires | Checked by |
|---|---|---|---|---|
| `scaling_up` | 25 | yes | With --dynamic, uvicorn starts with --min-workers workers and adds one after 3 busy seconds in a row (more running requests than workers), never beyond --max-workers; a shorter burst adds none. Instruction: What we want, 1 to 3. | 3 hidden tests: `test_adds_workers_under_load_up_to_max`, `test_short_burst_adds_no_worker`, `test_starts_with_min_workers` |
| `scaling_down` | 20 | yes | After 10 quiet seconds in a row (fewer running requests than half the workers) one worker is stopped, not earlier, never below --min-workers, and the server keeps answering. Instruction: What we want, 4. | 1 hidden test: `test_removes_workers_when_quiet` |
| `range_and_signals` | 15 | yes | SIGTTIN and SIGTTOU stay within --min-workers and --max-workers, and --dynamic without a valid range is refused. Instruction: What we want, 5, and Settings. | 4 hidden tests: `test_signals_stay_within_min_and_max`, and `test_dynamic_needs_a_valid_range` for 3 invalid settings |
| `unchanged` | 10 | yes | Crashed workers are still replaced, a fixed --workers count doesn't change under load, and the test suite of the base commit passes. Instruction: What we want, 6, and What must not change. | 2 hidden tests: `test_crashed_worker_is_replaced`, `test_without_dynamic_the_number_stays_fixed`; uvicorn's own test suite at the base commit, run against the submitted code |
| `own_tests` | 11 | yes | The submission adds regression tests to tests/ that pass with the change and fail without it. | the submitted test suite passes with the change and fails with the base code |
| `ci_gates` | 11 | no | The submission passes the project's CI gates: ruff check, ruff format, mypy, and full coverage of added code. | `ruff check --no-cache uvicorn tests`, `ruff format --no-cache --check uvicorn tests`, `mypy --cache-dir=/dev/null uvicorn tests`; every line added to `uvicorn/` is run by the submitted tests |
| `docs` | 8 | no | The new settings are documented in docs/settings.md. | changes `docs/settings.md` |

## Quality checks

Each row is one run of `qc/run_qc.sh` (agent image, then the verifier without network). Results, logs and patches are in `qc/`.

| Submission | Score | Reward | What failed |
|---|---|---|---|
| Base commit, 3 runs | 0 | 0 | Behaviour blockers (the options don't exist); no own tests |
| Reference solution, 3 runs | 100 | 1 | |
| `valid-alternative`: workers publish their running requests in shared memory every 0.2 s instead of answering over the health-check pipe; its own tests | 100 | 1 | |
| `wrong-no-waiting`: scales on every check, without the 3 s / 10 s waits | 0 | 0 | Blockers: workers added too early, removed too soon |
| `wrong-signals-ignore-range`: `SIGTTIN`/`SIGTTOU` unchanged | 0 | 0 | Blocker `range_and_signals` |
| `wrong-never-scales-down`: only adds workers | 0 | 0 | Blocker `scaling_down` |
| `unmergeable-no-tests-no-docs`: reference code only | 0 | 0 | Blocker `own_tests`; coverage; docs |

With Harbor 0.28.0: reference (`oracle`) reward 1, unchanged (`nop`) reward 0; rewards in `qc/harbor/`.

**Grader versions.** The base rows were graded before the grader started retrying failed tests once (see the README of `uvicorn-h2-slow-downloads`); all other rows with the final grader. The base rows fail because the options don't exist, which a retry can't change.

## Calibration

See the main README.

## Limitations

- The hidden tests take real time (up to about 30 s each) and depend on timing: a worker must not be added before 4 s of load or removed before 7 s of quiet, and must be removed within 18 s. A heavily overloaded machine could make them flaky.
- Whether a stopped worker really finishes its running requests isn't tested: which worker gets stopped can't be controlled from outside, so a test would catch a wrong version only by chance. The rubric relies on the instruction and the reference uses the existing graceful shutdown (`SIGTERM`).
- Linux only (the tests read `/proc`).
