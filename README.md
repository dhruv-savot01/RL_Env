# Liitos assessment, Track 03: FrontierCode-style tasks

Two original tasks in the open-source project [svcs](https://github.com/hynek/svcs). A solution has to work *and* be mergeable.

| Task | Request | Grader and reference | Model calibration |
|---|---|---|---|
| [svcs-concurrent-aget](tasks/svcs-concurrent-aget) | Share services between concurrent `aget()` calls | validated | **pending** |
| [svcs-reliable-cleanup](tasks/svcs-reliable-cleanup) | Run every cleanup, in the right order, even if interrupted | validated | not started |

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

| model | effort | harness | started | valid (n) | successes (c) | pass@1 | pass@3 |
|---|---|---|---|---|---|---|---|
| claude-opus-5-5 | high | Claude Code 2.1.346 | 5 | 0 | - | unknown | unknown |

All five attempts on Task 1 were cut off by the account's usage limit (API error 429) after 9 to 12 turns. They are infrastructure failures, not failed solutions, so there is no pass rate and no failure analysis yet. To repeat them:

```bash
for i in 1 2 3 4 5; do
    calibration/run_attempt.sh svcs-concurrent-aget claude-opus-5-5 high run-$i
done
python3 calibration/summarize.py calibration/runs/svcs-concurrent-aget
```

## Limitations

- The difficulty target (pass@1 below 40%) is unproven.
- Harbor's enforcement of the network policies wasn't exercised, because the development machine can't start its network helper. See [qc/harbor](qc/harbor/README.md).
- Style and design quality aren't graded; see D22 in the design decisions.

## Time spent

About 1 h 15 min of active work, without waiting times. Built with Claude Code (Claude Opus 5.5).
