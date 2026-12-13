# Liitos assessment, Track 03: FrontierCode-style tasks

Two original tasks in the open-source project [svcs](https://github.com/hynek/svcs). A solution has to work *and* be mergeable.

| Task | Request | Grader and reference | Model calibration |
|---|---|---|---|
| [svcs-concurrent-aget](tasks/svcs-concurrent-aget) | Share services between concurrent `aget()` calls | validated | 5 of 5 solved: **misses the difficulty target** |
| [svcs-reliable-cleanup](tasks/svcs-reliable-cleanup) | Run every cleanup, in the right order, even if interrupted | validated | none, therefore a **prototype** |

All design decisions: [PDF](docs/design-decisions.pdf), [Markdown](docs/design-decisions.md).

## Provenance

svcs is MIT-licensed ([LICENSE-svcs](LICENSE-svcs)). Both tasks start at commit `39bafc76243668cbcc1e484ab06ab067268cdefb`.

## Run it

Requires Docker or podman; see `qc/engine.sh` for podman on network file systems.

```bash
qc/build.sh svcs-concurrent-aget
qc/grade.sh svcs-concurrent-aget reference out/reference
qc/run_qc.sh svcs-concurrent-aget
```

The packages use the Harbor format with a separate verifier: `harbor run -p tasks/svcs-concurrent-aget -a oracle`. Both were run end to end with Harbor 0.28: the reference earns 1, an unchanged repository 0. See [qc/harbor](qc/harbor/README.md).

## QC evidence

For both tasks, the untouched base scores 0 and the reference 100 in three of three runs. A structurally different valid solution scores 100. All wrong or incomplete patches score 0 and fail the criterion they were written for, and so does a patch that fakes passing tests. All 27 scores match `qc/expected_scores.json` of their task; `qc/run_qc.sh` fails otherwise. See [Task 1](tasks/svcs-concurrent-aget/qc/RESULTS.md) and [Task 2](tasks/svcs-reliable-cleanup/qc/RESULTS.md).

## Model runs

Task 1, same conditions for every attempt: 60 minutes, no network except for the model API, web tools disabled.

| model | effort | harness | valid (n) | successes (c) | pass@1 = c/n | pass@3 | invalid |
|---|---|---|---|---|---|---|---|
| claude-opus-5-5 | high | Claude Code 2.1.346 | 5 | 5 | 100% | 100% | 5 |

| run | reward | score | minutes | failed criteria |
|---|---|---|---|---|
| run-1 | 1 | 100 | 18.3 | none |
| run-2 | 1 | 100 | 13.3 | none |
| run-3 | 1 | 100 | 14.3 | none |
| run-4 | 1 | 100 | 17.2 | none |
| run-5 | 1 | 100 | 18.4 | none |

**The task is too easy for this model; the target is a pass@1 below 40%.** The source changes of all five patches were reviewed and deserve their score. The [analysis](calibration/ANALYSIS.md) explains why the task is easy and why the tests were not made stricter in response. The invalid attempts are the first batch, which was cut off by the account's usage limit (API error 429).

Evidence: [results](calibration/runs/svcs-concurrent-aget/RESULTS.md), and for every run a sanitized log (`log.md`), the submission, and the grading report.

To run more attempts with a logged-in Claude Code and Python 3.11+:

```bash
calibration/run_batch.sh svcs-concurrent-aget claude-opus-5-5 high run-6 run-7
python3 calibration/summarize.py calibration/runs/svcs-concurrent-aget
```

## Limitations

- Task 1 misses the difficulty target, and the difficulty of Task 2 is unknown.
- Only one model was tested, and it is the same one that the tasks were written with.
- Harbor's enforcement of the network policies wasn't exercised, because the development machine can't start its network helper. See [qc/harbor](qc/harbor/README.md).
- Style and design quality aren't graded; see D22 in the design decisions.

## Time spent

About 1 h 55 min of active work, estimated from the timestamps of the session. Waiting for model runs is not included. Built with Claude Code (Claude Opus 5.5).
