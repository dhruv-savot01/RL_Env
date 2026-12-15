# uvicorn-slow-clients

**Status:** package built and checked (QC below). AI calibration: see the main README.

## The task

A client that stops in the middle of a request keeps its connection open forever: uvicorn's only timeout, `--timeout-keep-alive`, applies between requests. Half a request's headers, half of a body that the app waits for, or headers sent a byte at a time (slowloris) hold a connection, a `--limit-concurrency` slot and possibly an app task indefinitely. We measured this on the base commit for `h11`, `httptools` and `zttp`, and over HTTP/2 for a stalled upload.

The agent adds `--timeout-read`: the headers of a request must arrive within one deadline that more bytes don't extend, and while the app waits in `receive()`, each part of the body must arrive within the limit. HTTP/1.1 connections are closed; over HTTP/2 only the stalled stream is reset. See `instruction.md`.

**Why it's hard:** a timer that closes silent connections is easy; one that runs only while the client really owes data is not.

| Easy approach | What breaks |
|---|---|
| Restart the clock on every byte | Headers sent a byte at a time are never cut off |
| Run the clock while the request body is incomplete | Cuts off clients while the app is busy. Over HTTP/2 the client then has no flow-control credit and can't send (we measured: the upload stops after about 160 KB until the app reads), and HTTP/1.1 clients waiting for `100 Continue` look silent too |
| Run the clock whenever the app waits in `receive()` | Cuts off apps that read the whole body and then wait for `http.disconnect` |
| Only the HTTP/1.1 engines | HTTP/2 uploads stall forever |

It has to be done in four HTTP implementations with different parser models (h11 states, httptools callbacks, zttp events, HTTP/2 streams).

## Provenance

- Repository: <https://github.com/Kludex/uvicorn>, license BSD-3-Clause. Base commit: `e6a0beeff64f1ebb94f68d98069b1e8d37045827` (12 Dec 2026).
- Related work, none of which solves this:
  - PR #1685 (2022, closed, never merged): a time limit for request headers only, in two of today's engines.
  - PR #3230 (open): `--timeout-write`, for clients that stop *reading* the response, the opposite direction.
- Instruction, hidden tests, rubric and reference solution are original work.

## Layout and running

Same layout and grader as `uvicorn-h2-slow-downloads` (see its README). The hidden tests (`tests/hidden/test_slow_clients.py`, 40 tests: 12 behaviours x 3 HTTP/1.1 engines + 4 HTTP/2 tests) run a real server with `timeout_read=1` and `timeout_keep_alive=5` and drive it with raw sockets or the `h2` client.

```bash
docker build -t uvicorn-slow-clients-agent environment/
docker build -t uvicorn-slow-clients-verifier tests/
qc/run_qc.sh reference-1 solution/reference.patch
```

## Rubric

`rubric.json` (the grader reads `tests/rubric.json`, an identical copy). Weights add up to 100. **Any failed blocker makes the score 0.** **Success (reward 1) means no failed blocker and a score of at least 90.** A criterion passes only if all its checks pass; there is no partial credit inside a criterion.

The blockers are worth 81 points, so a solution that works but fails uvicorn's CI gates (11 points) ends below 90 and fails, while one that only misses the docs still passes: missing docs is treated as a minor issue, failing CI as unmergeable.

| Criterion | Weight | Blocker | What it requires | Checked by |
|---|---|---|---|---|
| `headers` | 20 | yes | With --timeout-read, a client that doesn't finish a request's headers within the limit is closed, counted from the connection or the first byte of the request; sending the headers slowly doesn't extend it. All HTTP/1.1 engines. Instruction: What we want, 1 and 2. | 12 hidden tests (tests without `http2` in the name run once for each of h11, httptools and zttp): `test_client_that_sends_nothing_is_closed`, `test_client_that_stops_in_the_headers_is_closed`, `test_headers_sent_a_byte_at_a_time_are_cut_off`, `test_second_request_with_unfinished_headers_is_closed` |
| `body` | 20 | yes | While the app waits for more of the body, the next part has to arrive within the limit, and every part restarts the clock. When the time is up, the HTTP/1.1 connection is closed or only the HTTP/2 stream is reset, and the app gets http.disconnect. Instruction: What we want, 3 and 4. | 8 hidden tests (tests without `http2` in the name run once for each of h11, httptools and zttp): `test_client_that_stops_in_the_body_is_closed_and_the_app_is_told`, `test_http2_slow_but_steady_upload_is_not_reset`, `test_http2_stream_that_stops_in_the_body_is_reset_and_the_connection_survives`, `test_slow_but_steady_upload_is_not_cut_off` |
| `clock_only_while_waiting` | 20 | yes | The clock doesn't run while the app is busy, while a client waits for 100 Continue, or once the client owes nothing (an app waiting for http.disconnect). Instruction: What we want, 3. | 11 hidden tests (tests without `http2` in the name run once for each of h11, httptools and zttp): `test_app_waiting_for_the_client_to_leave_is_not_cut_off`, `test_client_waiting_for_100_continue_is_not_closed`, `test_clock_stands_still_while_the_app_is_busy`, `test_http2_app_waiting_for_the_client_to_leave_is_not_cut_off`, `test_http2_upload_held_back_by_a_busy_app_is_not_reset` |
| `unchanged` | 10 | yes | Idle connections between requests are left to --timeout-keep-alive, WebSockets aren't affected, the setting is off by default, and the test suite of the base commit passes. Instruction: What must not change. | 9 hidden tests (tests without `http2` in the name run once for each of h11, httptools and zttp): `test_disabled_by_default`, `test_idle_keep_alive_connection_is_left_to_keep_alive`, `test_websocket_is_not_affected`; uvicorn's own test suite at the base commit, run against the submitted code |
| `own_tests` | 11 | yes | The submission adds regression tests to tests/ that pass with the change and fail without it. | the submitted test suite passes with the change and fails with the base code |
| `ci_gates` | 11 | no | The submission passes the project's CI gates: ruff check, ruff format, mypy, and full coverage of added code. | `ruff check --no-cache uvicorn tests`, `ruff format --no-cache --check uvicorn tests`, `mypy --cache-dir=/dev/null uvicorn tests`; every line added to `uvicorn/` is run by the submitted tests |
| `docs` | 8 | no | The new setting is documented in docs/settings.md. | changes `docs/settings.md` |

## Quality checks

| Submission | Score | Reward | What failed |
|---|---|---|---|
| Base commit, 3 runs | 0 | 0 | All behaviour blockers (the option doesn't exist); no own tests |
| Reference solution, 3 runs | 100 | 1 | |
| `valid-alternative`: one shared `ReadTimeout` helper for all engines; header clock started from `data_received` in every HTTP/1.1 engine instead of parser callbacks | 100 | 1 | |
| `wrong-headers-clock-restarts`: header clock restarts on every byte | 0 | 0 | Blocker `headers`: slowloris not cut off (h11, zttp) |
| `wrong-clock-after-body-complete`: clock also runs when the app waits for `http.disconnect` | 0 | 0 | Blocker `clock_only_while_waiting` (all engines); its own tests |
| `wrong-http1-only`: no HTTP/2 change | 0 | 0 | Blocker `body`: HTTP/2 stream never reset; its own tests |
| `unmergeable-no-tests-no-docs`: reference code only | 0 | 0 | Blocker `own_tests`; coverage; docs |

Hidden tests run directly (outside Docker), once each: reference 40/40, alternative 40/40, on top of the graded runs above.

**Grader versions.** Two changes were made to the grader during QC, both in all three tasks: (1) the time limit per grader step went from 600 to 300 s after a hanging submission took 10 minutes per step (normal steps take under 40 s); (2) failed tests are now run once more, and a test that passes then counts as passed and is listed under `flaky_tests` in `report.json`. Reason for (2): Harbor's first run of the reference scored 0 because uvicorn's own flaky test `test_multiprocess_sigttin` failed once while the machine was busy. All passing rows (reference, valid alternative, minor issue) were graded again with the final grader. The failing rows were graded with an earlier version; their failures are deterministic (a missing behaviour or missing tests), which a retry can't change.

With Harbor 0.28.0: reference (`oracle`) reward 1, unchanged (`nop`) reward 0; rewards in `qc/harbor/`.

## Calibration

See the main README.

## Limitations

- Timing-based: the limit is 1 s and a timed-out client must be closed between 0.8 and 3.5 s. The hidden tests run 4 at a time (`-n 4`); they are mostly sleeping, but a heavily overloaded machine could make one flaky.
- What happens when a pipelined request's headers arrive slowly while the app still works on the previous request isn't specified or tested; engines buffer pipelined data differently.
- When the header deadline expires, the connection is closed without a `408` response. The instruction says no response is required.
