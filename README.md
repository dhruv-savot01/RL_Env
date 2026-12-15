# Liitos assessment, Track 03: FrontierCode-style tasks in uvicorn

Three original tasks in [uvicorn](https://github.com/Kludex/uvicorn), the ASGI server behind most FastAPI apps. A solution has to work *and* be mergeable: hidden behaviour tests, uvicorn's own test suite, regression tests that fail without the change, uvicorn's CI gates (ruff, mypy, full coverage of added lines) and docs.

| Task | What the agent adds | Grader and reference | AI calibration |
|---|---|---|---|
| [uvicorn-h2-slow-downloads](tasks/uvicorn-h2-slow-downloads) | Over HTTP/2, hold the app back while a slow client hasn't taken its response, without stalling other streams or disabling keep-alive and shutdown | validated (QC) | see below |
| [uvicorn-slow-clients](tasks/uvicorn-slow-clients) | `--timeout-read`: close clients that stop or trickle in the middle of a request, in all four HTTP engines, but only while the client really owes data | validated (QC) | see below |
| [uvicorn-dynamic-workers](tasks/uvicorn-dynamic-workers) | `--dynamic --min-workers --max-workers`: adjust the number of worker processes to the load | validated (QC) | see below |

Each task is independent: its own folder, Docker images, hidden tests, rubric and reference solution, all starting from the same untouched base commit.

## Provenance

- uvicorn, BSD-3-Clause (license notice in [LICENSE-uvicorn.md](LICENSE-uvicorn.md); the reference patches, QC patches and run logs contain uvicorn code), commit `e6a0beeff64f1ebb94f68d98069b1e8d37045827` (12 Dec 2026), dependencies from its own `uv.lock`, Python 3.12 (`python:3.12-slim-bookworm`, pinned by digest). The images fetch exactly that commit and drop the upstream history, so the agent can't look at later commits.
- All three problems were found and measured by us on the base commit. Related public work is listed in each task's README; none of it solves the task.
- Instructions, hidden tests, rubrics and reference solutions are original.

## Package format

Harbor layout, one folder per task:

```
tasks/<task-id>/
  instruction.md            what the agent sees
  task.toml                 metadata, limits, network policy; the verifier runs in a separate container
  environment/Dockerfile    agent image: uvicorn at the base commit, no tests, rubric or solution
  tests/                    verifier image, test.sh, verify.py (grader), hidden tests, rubric.json
  solution/                 reference.patch and solve.sh
  rubric.json               same as tests/rubric.json
  README.md                 task notes, QC evidence, limitations
  qc/                       run_qc.sh, QC patches, results
```

The grader never runs the agent's working tree in place. It computes the agent's patch against the base commit, applies it to clean copies, restores uvicorn's `pyproject.toml` and `uv.lock`, and runs the checks in `rubric.json`. Any failed blocker makes the score 0; success means no failed blocker and a score of at least 90.

## Running it

Docker is enough:

```bash
cd tasks/uvicorn-slow-clients
docker build -t uvicorn-slow-clients-agent environment/
docker build -t uvicorn-slow-clients-verifier tests/
qc/run_qc.sh reference-1 solution/reference.patch    # grade a patch like Harbor would
qc/run_qc.sh base-1                                   # grade the untouched base
```

With Harbor: `harbor run -p tasks/uvicorn-slow-clients -a oracle`. All three tasks were run end to end with Harbor 0.28.0 on Docker: the reference solution (`oracle`) gets reward 1 and an unchanged repository (`nop`) reward 0 for every task. The rewards are in each task's `qc/harbor/`.

## QC evidence

For every task: the untouched base scores 0 and the reference 100 in three of three graded runs; a structurally different valid solution scores 100; each wrong or incomplete patch scores 0 and fails the criterion it was written for; a patch without tests is unmergeable (0); a patch that only lacks docs still passes (92). Details in each task's README and `qc/results/`.

## AI calibration

**Provisional and partial: the account's usage limit stopped the runs.** Access limitations: only Claude was available (a Claude subscription with a 5-hour usage limit); no other models were run, and nothing was purchased. Same conditions for every attempt: `claude-opus-5-5`, effort `medium`, Claude Code 2.1.347, 60 minutes, no network except the model API, tools Bash, Read, Edit, Write, Glob, Grep.

| Task | Valid attempts (n) | Solved (c) | pass@1 = c/n | pass@3 | Invalid (cut off by the usage limit) |
|---|---|---|---|---|---|
| uvicorn-h2-slow-downloads | 1 | 1 | 100% | n < 3 | 1 (run-2, at its start) |
| uvicorn-slow-clients | 0 | 0 | | | 1 (run-1, after 12 minutes; its working tree still scored 100) |
| uvicorn-dynamic-workers | 1 | 1 | 100% | n < 3 | 1 (run-2, after 1 minute) |

| Run | Reward | Score | Minutes | Turns | Note |
|---|---|---|---|---|---|
| uvicorn-h2-slow-downloads/run-1 | 1 | 100 | 9.0 | 32 | valid |
| uvicorn-dynamic-workers/run-1 | 1 | 100 | 7.4 | 31 | valid |
| uvicorn-slow-clients/run-1 | 1 | 100 | 11.6 | 49 | invalid: the API stopped the agent at its usage limit, after it had finished the change |

**What this shows.** Every attempt that got to work produced a complete, mergeable solution: the right files, all hidden tests, its own regression tests that fail without the change (8, 18 and 54 of them), and the CI gates and docs. The scores are deserved; the patches were reviewed and none games the grader. With this model, the tasks miss the difficulty target (pass@1 below 40%). The sample is far too small for a pass rate, but three full solutions out of three attempts that ran is a clear sign. Following the brief, the tests were not made stricter to reject these solutions.

**Why they may be easier than intended.** The instructions state every rule precisely, because hidden requirements are not allowed, and the traps we found (keep-alive versus waiting apps, HTTP/2 flow control, the 3 s and 10 s waits) are each named there as a requirement. Once a trap is written down, a strong model avoids it. Making the tasks harder in a fair way would mean more realistic scope, for example features 1 and 2 together in one task (see What's left), not hidden rules.

Evidence per run in `calibration/runs/<task>/<run>/`: a sanitized log (`log.md`), the submission, the grading report and logs, and `meta.json`; a summary in `calibration/runs/<task>/RESULTS.md`. Raw transcripts stay local; they contain session and account metadata.

To run more attempts with a logged-in Claude Code:

```bash
calibration/run_batch.sh uvicorn-slow-clients claude-opus-5-5 medium run-6 run-7
python3 calibration/summarize.py calibration/runs/uvicorn-slow-clients
```

Each attempt runs Claude Code in a container made from the task's agent image. The container has no network except the model API (through `calibration/proxy.py`) and sees only the instruction. The result is then graded with the task's verifier image. `summarize.py` writes sanitized logs and a results table with pass@1 = c/n and pass@3 = 1 − C(n−c,3)/C(n,3).

## What's left

The three features depend on each other: features 1 and 2 both decide when uvicorn is waiting for a client, and feature 3 counts running requests, which includes requests stuck on slow clients. Each task is graded on its own; how the three behave together hasn't been checked yet.

## Time spent

| Work | Time |
|---|---|
| Building the three tasks: solutions, hidden tests, rubrics, packages, QC, Harbor runs, docs | 16:26 to about 19:15 on 15 Dec 2026, about 2 h 50 min |
| AI calibration runs | 19:12 to 19:25, machine time, stopped by the usage limit |
| Not counted: choosing the project and the features (about 4 h on the clock, including breaks), and an earlier attempt in another project that was discarded (about 1 h 55 min) | |

The suggested budget is 2 hours with a hard stop at 3 hours. Building and checking stayed within 3 hours; three tasks instead of the targeted two made it longer than 2.

## Limitations

- The hidden tests use real sockets, processes and time. Margins are wide and every QC run passed, but a heavily overloaded machine could make a timing test flaky.
- Each task's README lists what its hidden tests don't cover.
