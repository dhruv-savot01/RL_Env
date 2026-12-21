# Progress and decisions

Liitos assignment, Track 03 (FrontierCode-style task creation).
Last updated: 15 Dec 2026.

**Where we are:** All three tasks are built and checked. The AI runs stopped at the account's usage limit: every attempt that got to work solved its task (too easy for this model). README filled in.
**Waiting for:** Dhruv: run more attempts after the limit resets at 21:20 IST, or submit as it is; then commit, private repository and invite (Q3).

## Working rules

1. Claude asks before every decision that affects the result: the project, the problem, the scope, the grading rules, deleting or changing existing work, commits and pushes. Claude's ideas stay under "Open questions" until Dhruv says yes.
2. Every change is written down in "Changes made" in the same step in which it is made.
3. Claude asks before starting AI test runs or sub-agents, because they use Dhruv's account limits.
4. Things that were tested and things that are only guessed are labelled as such.

## Dhruv's decisions

| # | Decision | Reason, if given |
|---|---|---|
| D1 | Start completely new instead of continuing the old `svcs` work | The old work wasn't understandable |
| D2 | Only real open-source projects. The invented underwater-robot task was rejected | |
| D3 | Look for problems in all three tracks first, with three sub-agents | |
| D4 | Do Track 03 | |
| D5 | Nothing simple: the project has to be important, with a clear idea of how patches and tests work | |
| D6 | Keep this file. No unseen changes and no strange decisions by Claude | They can lead to strange results |
| D7 | Throw away the old `svcs` work completely | |
| D8 | Use uvicorn. Dhruv forked it and cloned it to `RL_Env/uvicorn` | |
| D9 | Before building anything, understand the file structure and how uvicorn works | |
| D10 | Besides the silent-client idea, add another, more unusual feature that would be a good contribution | |
| D11 | Look for one more feature idea, and go through uvicorn's pull requests for it | They may contain something interesting |
| D12 | The time for Liitos starts when we start coding. Choosing the project and the feature doesn't count | |
| D14 | Three features, built in this order: 1 slow downloads over HTTP/2, 2 silent clients, 3 a limit that adjusts itself (dynamic `--limit-concurrency`). Finish the list, then start coding | Dhruv: "I am including it. Let's finish the features list and then start" |
| D15 | Feature 3 is only switched on with a `--dynamic` flag. The person running uvicorn sets the lowest and highest value. All draft rules of features 2 and 3 are accepted. Build it | Dhruv: "if the user adds a --dynamic flag, then only we spawn dynamic workers", "all of this sounds good. Go ahead and make it" |
| D16 | Build features 2 and 3 too. Each feature is its own task. Run the checks of each task afterwards | Dhruv, 17:25 |
| D17 | Feature 3 changes the number of worker processes, not the concurrency limit (answers Q9) | Dhruv, 17:26 |
| D18 | Feature 3's six rules are accepted as written (answers Q11) | Dhruv: "Yes, build it" |
| D19 | One submission repository with the three tasks as separate folders under `tasks/` | Dhruv: "Nah, go ahead" |
| D20 | No AI calibration runs now. Claude prepares the script so Dhruv can start them later | Dhruv: "Not now" |
| D21 | The README gets a "What's left" part saying the three features interact and must be checked together; a simple statement, not a detailed table | Dhruv |
| D22 | Start the AI runs for all three tasks with Opus 5.5 at medium effort (replaces D20). Claude runs 5 attempts per task, 3 at a time | Dhruv, 19:10 |
| D23 | `PROGRESS.md` stays out of the submission: it's listed in `.gitignore` (answers Q2) | Dhruv |
| D24 | The rubrics of all three tasks are kept as they are (answers Q10) | Dhruv: "Yeah no changes" |
| D25 | Liitos also wants a readable PDF/Doc of the solution, for one track only | Dhruv, quoting the assignment |
| D26 | Remove the "not counted" time row, and remove claims of work Dhruv didn't do himself (such as reading about 700 pull requests); write neutrally | Dhruv |
| D27 | Push `PROGRESS.md` to a separate branch named `report` in RL_Env, so a Claude cloud session can read the decisions. It stays out of `main` and `track-03` (D23 still holds there); adit294 can see the branch | Dhruv |
| D13 | Feature 1 is slow downloads over HTTP/2, with the six rules below. It's built first | Dhruv answered "Okay, let's finalise the ideas" to Claude's suggestion |

## Open questions

| # | Question | Claude's suggestion |
|---|---|---|
| Q7 | Clear Docker's build cache? Free space is now 7.1 GB, and Claude estimates that the task images need about 5 GB | Only if space runs out |
| Q3 | The old work is gone from the folder, but still in git history and in the `track-03` branch on GitHub. Delete it there too? | Decide before submitting; it can't be undone |

## Dhruv's feature ideas (15 Dec), not part of the two features

| Idea | Claude's view | Why |
|---|---|---|
| Block malicious users with policy rules | Fits, if narrowed to one rule: limit how much one client can use at once | uvicorn has only a total limit (`--limit-concurrency`), none per client. No request for it found in issues and PRs; discussions not searched |
| Load balancer | Doesn't fit uvicorn | It sits in front of several servers. uvicorn's docs recommend nginx and similar tools for that |
| Download parts in parallel and rebuild an image | Doesn't fit uvicorn | Mostly the job of the client and the app, not of the server in between |

## Waiting room (Q5, suggested to drop)

**Waiting room:** when uvicorn is full, new requests wait in a line of limited length instead of being refused. If a client leaves, its place in the line is freed and the app never runs for it.

**Tested** on an untouched copy, on the three HTTP/1.1 engines (one run each, same result)
- Limit 6, 20 visitors at the same moment: 0 served, 20 refused with a 503. All open connections count towards the limit.
- Limit 6, one client holding 5 silent connections: a normal user gets a 503.
- An easy waiting room around the app serves 20 of 20. But after 50 visitors left the line, the app still ran for them, and the next visitor waited 2.1 s instead of 0.2 s.

**Not tested or not known:** HTTP/2, a complete correct solution, and how often an AI solves it.

**Similar work:** users asked about waiting in discussions #1723 and #2632. No published solution was found. The docs recommend a proxy such as nginx for this, so the maintainers may not want it inside uvicorn.

**Looked at and not suggested:** sending files faster (open PR #2840 already does it); Early Hints for HTTP/1.1 (already there for HTTP/2, little benefit); a limit per client (still possible).

**Publishing:** Dhruv's fork is public, so solutions and hidden tests must not be pushed there. Liitos wants a private repository. uvicorn only accepts pull requests from collaborators; others start with a discussion.

## Feature 1 (D13): slow downloads over HTTP/2

**Problem:** if a client downloads slowly, uvicorn keeps the whole rest of the response in memory. The app should be made to wait instead, as already happens with HTTP/1.1.

**Tested** on an untouched copy, one run each
- Client that never reads, 200 MB response: HTTP/1.1 (h11, zttp) lets the app send 3 MB and then wait. HTTP/2 takes all 200 MB into memory.
- Client that reads slowly, 50 MB response: HTTP/2 memory grows by 51 MB.
- Easy fix 1, pause the whole connection: memory stays low (+2 to 3 MB), but a small page on the same connection is never answered.
- Easy fix 2, pause only the slow download: memory stays low and the small page works. But a silent client is no longer disconnected (before: after 1.3 s, with the limit set to 1 s), and shutdown was still hanging after about 7 s (before: 0.8 s). uvicorn's docs promise that such a client is disconnected.

**Rules, final**
1. If more than 64 KB of a download is waiting for the client, the app waits until the client catches up. uvicorn already uses this limit elsewhere.
2. Only that download waits. Others on the same connection carry on.
3. If the client cancels or leaves, the waiting app is released right away.
4. If the app is waiting and the client goes silent, the client is disconnected after the normal keep-alive time. A client that is itself waiting for a slow app is never disconnected.
5. A silent client can't stop the server from shutting down.
6. Every byte still arrives in the right order, and HTTP/1.1 doesn't change.

**Not tested or not known:** a complete correct solution, and how often an AI solves it. It could turn out to be too easy.

**Weak point:** HTTP/2 in uvicorn is experimental and switched off by default.

**Similar work to mention in the README**
- PR #3230 (open) adds a time limit for clients that stop reading. Its author leaves this HTTP/2 case out and calls it a follow-up.
- PR #2793 (open) is an older HTTP/2 version built on another library. It limits the memory, but per connection, like easy fix 1.
- PR #3163 (open) limits it for WebSockets over HTTP/2 only.
- No published solution was found for normal responses in the current HTTP/2 engine.

## Feature 3 (D14, D17): the number of workers adjusts itself

**Problem:** `--workers` is a fixed number. Too few and the app is slow when it's busy; too many and memory is wasted when it's quiet. Today it can only be changed by hand, with the signals SIGTTIN and SIGTTOU.

**Rules, accepted in D18**
1. `--dynamic` switches it on, with `--min-workers` and `--max-workers` set by the person running uvicorn. It's off by default.
2. uvicorn starts with the lowest number of workers.
3. Once a second, the main process looks at how many requests each worker is running. If there are more running requests than workers for 3 seconds in a row, it starts one more worker.
4. If there are fewer running requests than half the workers for 10 seconds in a row, it stops one worker. That worker first finishes its requests, like in a normal shutdown.
5. The number of workers always stays between the lowest and the highest value, also when it's changed by hand with the signals.
6. Crashed workers are still replaced, and without `--dynamic` nothing changes.

**Similar work:** none found. Changing the number by hand exists already (SIGTTIN/SIGTTOU); gunicorn has the same signals but no automatic scaling either.

**Risk:** tests start real processes and take several seconds each.

## Feature 2: what has been checked so far

- **Option name chosen by Claude:** `--timeout-read` (`timeout_read`), in line with `--timeout-keep-alive` and the open PR #3230's `--timeout-write`.
- **Found while building:** over HTTP/2 a client can't send more of an upload while the app is busy (it runs out of flow-control credit). So the body clock may only run while the app waits in `receive()`; a clock based on "the server is reading" would cut off normal uploads.
- **Claude's copy with the solution:** 1476 tests pass, 13 skipped, coverage 100%, ruff and mypy clean.
- **Hidden tests (40), run directly:** solution 40 of 40. Wrong versions: header clock restarting on every byte fails 2; clock still running after the body is complete fails 4; HTTP/1.1 only fails 1. Untouched uvicorn fails all (it has no such option).

## Feature 3: what has been checked so far

- **Choices by Claude, inside the accepted rules:** `--dynamic` without both `--min-workers` and `--max-workers`, or with `min > max`, refuses to start. `--dynamic` replaces `--workers` (a warning if both are given). Workers report their number of running requests through the pipe uvicorn already uses for health checks. A stopped worker finishes in the background, so the main process keeps checking health and load meanwhile.
- **Claude's copy with the solution:** 1461 tests pass, 13 skipped, 3 runs in a row; coverage 100%, ruff and mypy clean.
- **Hidden tests (10), run directly:** solution 10 of 10. Wrong versions: no waiting times fails 3, signals ignoring the range fails 1, never stopping workers fails 1. Untouched uvicorn fails 6 (the 4 it passes check that nothing else changes and that invalid settings are refused).
- **Not covered by the hidden tests:** whether a stopped worker really finishes its requests. Which worker gets stopped can't be controlled from outside, so a test would only catch a wrong version by chance.

## What the pull requests showed (15 Dec)

Looked at the titles of all 85 open and the 600 latest closed pull requests, and read the ones closest to our ideas.

| Topic | State |
|---|---|
| Sharing connections fairly between workers (closest to the load-balancer idea) | Code is public: #2472, #2574 |
| Restarting without dropping visitors | Requested in #2757. Attempts #3010, #3023 and #3124 were closed without merging, but their code is public |
| HTTP/3, WebSockets over HTTP/2, preloading the app | Already being built: #3026, #3163, #3031 |
| Separate bug found by Claude: if a client sends several requests at once and leaves, the httptools engine never tells the running app, and shutdown hangs | No report found. Small, so a spare idea |

## Feature 2 (D14, rules accepted in D15): silent clients

- **Project:** [uvicorn](https://github.com/Kludex/uvicorn), the web server behind most FastAPI apps. About 743 million downloads a month. Version looked at: commit `e6a0beeff64f1ebb94f68d98069b1e8d37045827` (12 Dec 2026).
- **Problem:** if a client stops halfway through a request, uvicorn keeps the connection open with no time limit.
- **The AI's job:** add a time limit for such clients, in all of uvicorn's HTTP engines.
- **Hard part:** the clock may only run while the server is waiting for the client, not while the client is waiting for the server.

**Rules, accepted in D15**
1. There's a new setting for the time limit in seconds. It's off by default, so existing apps don't change.
2. The clock only runs while uvicorn is waiting for the client. It stands still while the app is busy or the client is waiting for permission to upload.
3. During an upload, every new piece of data restarts the clock.
4. The request header has to arrive completely within the limit, so sending one byte at a time doesn't get around it.
5. When the time is up, the client is disconnected and the app is told. With HTTP/2, only that upload is cancelled.
6. It works in all HTTP engines. WebSockets and idle connections between requests don't change.

**Tested**
- The three HTTP/1.1 engines (h11, httptools, zttp) hold the connection open in this situation.
- HTTP/2, one run: a half upload followed by silence stays open and keeps the app running. Silence before or during the first header is already closed by the keep-alive limit.
- HTTP/1.1 (zttp), one run: a client that sends its header one byte at a time also stays connected.
- A simple timer, tried on the httptools engine only, closes silent clients. It also wrongly cuts off a normal upload while the app is busy, and a client that waits for permission to upload.
- uvicorn's own tests: 1447 passed, 13 skipped, 32 seconds. Its lint and type checks pass.

**Not tested or not known**
- Whether a complete, correct solution is practical. None has been written.
- How often an AI solves it. The target is below 40%.

**Similar work to mention in the README**
- PR #1685 (2022, closed, never merged): a time limit for request headers only, in two engines.
- PR #3230 (open): a time limit for clients that stop reading the response, which is the opposite direction.

## Ideas that were dropped

| Idea | Why |
|---|---|
| fsspec, undoing a transaction | The bug is real, but already public (issue #1823, PR #1824) |
| sqlite-utils, renaming a table breaks its search | Too simple (D5) |
| unstorage and dogpile.cache | Other Track 03 finds; not chosen |
| LevelDB, Yjs, Zstandard, cashews, doit, huey | Tracks 01 and 02; we chose Track 03 (D4) |

## Changes made

All on 15 Dec 2026. Nothing has been committed or pushed.

| # | Where | What | Status |
|---|---|---|---|
| C1 | `calibration/run_batch.sh` | Claude's edit to the old script | Gone, deleted with C6 |
| C2 | `calibration/runs/svcs-reliable-cleanup/` | Two old-task AI runs that Claude started without asking | Gone for good, deleted with C6 |
| C3 | `PROGRESS.md` | This file | New |
| C4 | Claude's memory for this project (outside the repository) | Two notes: ask before AI runs; keep this file and make no unannounced changes | New |
| C5 | Claude's temporary folder (outside the repository) | Downloaded projects and small test scripts | About 400 MB deleted; a uvicorn copy with tools is left (324 MB) |
| C6 | `RL_Env` folder | Deleted the old `svcs` work: `calibration`, `docs`, `qc`, `tasks`, `README.md`, `LICENSE-svcs`. `.gitignore` is back to its first version | Not committed. Can be restored from commit `0187783` |
| C7 | Docker | Deleted the two images `svcs-reliable-cleanup-agent` and `-verifier` | Can be rebuilt from commit `0187783` |
| C8 | Claude's temporary copy of uvicorn, not Dhruv's clone | Started a trial solution for Q1. Stopped halfway by Dhruv, never tested | Unfinished, not in use |
| C9 | Claude's temporary folder (outside the repository) | Downloaded uvicorn's pull request list and nine pull requests, and wrote test scripts for Q5 and Q6. Dhruv's clone wasn't changed | Can be deleted at any time |
| C10 | Claude's temporary folder | Gone after the session restarted: the uvicorn copy, the test scripts and the downloaded pull requests. Dhruv's clone is unaffected. The results are written in this file | Can be recreated |
| C11 | Claude's temporary folder | Separate copies of uvicorn (`work` with the solution, `base` untouched), the hidden tests, and three test fixes (two wrong, one different but correct) | Temporary |
| C12 | `RL_Env/tasks/uvicorn-h2-slow-downloads/` | New task package: instruction, task.toml, Dockerfiles, grader (`tests/verify.py`, adapted from the old svcs grader), hidden tests (11), rubric, solution (`reference.patch`: code, 7 new tests, docs), QC script and 5 QC patches. No existing uvicorn test was changed | New, not committed |
| C13 | Docker | Built images `uvicorn-h2-slow-downloads-agent` and `-verifier`, and pulled `python:3.12-slim-bookworm` (about 1.5 GB in total) | Can be deleted and rebuilt |
| C15 | `RL_Env/tasks/uvicorn-slow-clients/` | Feature 2's task package: same layout and grader as feature 1, 40 hidden tests, solution (`--timeout-read` in config, CLI, docs and all four HTTP engines, 9 new uvicorn tests x engines), 4 QC patches | New, not committed |
| C16 | Docker | Images `uvicorn-slow-clients-agent` (same content as feature 1's) and `-verifier` | Can be deleted and rebuilt |
| C17 | `RL_Env/tasks/uvicorn-dynamic-workers/` | Feature 3's task package: 10 hidden tests that start real uvicorn processes, solution (`--dynamic`, `--min-workers`, `--max-workers`; load reported through the existing health-check pipe; 9 new uvicorn tests), 4 QC patches | New, not committed |
| C18 | Docker | Images `uvicorn-dynamic-workers-agent` (same content as the others) and `-verifier` | Can be deleted and rebuilt |
| C19 | `RL_Env/calibration/`, `RL_Env/qc/engine.sh` | Restored the AI-run scripts from the old work (commit `0187783`) and pointed them at `/app/uvicorn`. Not run (D20) | New, not committed |
| C20 | Claude's temporary folder | Harbor 0.28.0 (through `uvx`) and its job results, to check the package format with the reference solution and with no change; no AI involved | Temporary |
| C21 | `tasks/*/tests/verify.py` (all three graders) | Failed tests are now run once more; a test that passes then counts as passed and is listed under `flaky_tests`. Reason: Harbor's run of feature 1 with the solution scored 0 because uvicorn's own flaky test `test_multiprocess_sigttin` failed once while the machine was busy. Passing cases were graded again with this version | Changed after QC |
| C22 | `tasks/*/README.md` | Added a readable "Rubric" table to each task's README, generated from its `rubric.json`: criterion, weight, blocker, requirement, and the tests or checks behind it | New |
| C23 | `RL_Env/README.md` | Added a short "What's left" statement (a longer version with a table was replaced at Dhruv's request). Fact checked: applying all three solutions to one copy, feature 2 conflicts with feature 1 in `zttp_h2_impl.py` (3 places) and `tests/protocols/test_http2.py`; the others apply cleanly. Not resolved | New |
| C24 | `RL_Env/calibration/runs/` | AI runs: 5 attempts per task, `claude-opus-5-5`, effort medium, Claude Code 2.1.347, 60 min limit each, on Dhruv's account | Started 19:12 |
| C25 | `tasks/*/README.md`, `RL_Env/README.md`, `tasks/*/qc/harbor/` | Filled in feature 3's QC table, the Harbor results (rewards copied from the Harbor runs) and the time spent | New |
| C26 | `calibration/runs/`, `RL_Env/README.md` | AI results: features 1 and 3 solved (100) in their first attempts; feature 2's first attempt was cut off by the usage limit after finishing (100); the second attempts were cut off at the start. Limit resets 21:20 IST. Summaries and sanitized logs written; README section "AI calibration" filled in | New |
| C27 | `RL_Env/LICENSE-uvicorn.md`, `RL_Env/README.md` | Added uvicorn's license notice (the brief asks to preserve license notices) and the access limitations of the AI runs | New |
| C28 | `RL_Env/docs/` | Submission document `Liitos-Track03-submission.docx` and `.pdf` (6 pages), and the script that builds it (`make_submission_doc.py`, needs python-docx; LibreOffice converts to PDF) | New |
| C29 | `docs/` submission document, `README.md`, task READMEs | Removed the "not counted" row from the time tables; rewrote first-person and "by us" claims neutrally ("was measured", "were reviewed"); removed the 700-pull-request sentence | Changed |
| C30 | GitHub `RL_Env` | Pushed commit `e4bbf7d` (submission document, README wording) to `track-03`; pushed `PROGRESS.md` on its own branch `report` | Pushed |
| C14 | `RL_Env/tasks/uvicorn-h2-slow-downloads/qc/results/` | QC results, one folder per check | Being filled |

## Time spent

Liitos asks for the actual time, suggests 2 hours and sets a maximum of 3 hours. The clock starts when we start coding (D12).

| Work | Time |
|---|---|
| Coding, 15 Dec 16:26 to about 19:15 | About 2 h 50 min (building and checking all three tasks). AI runs from 19:12 are machine time |

**Not counted, for the README to mention**
- Choosing the project and the feature, 15 Dec, 00:27 to about 04:50, including breaks and waiting. Liitos's suggested 2 hours include 15 minutes for reading and choosing.
- The old `svcs` work that was thrown away: about 1 h 55 min, according to the old README.
