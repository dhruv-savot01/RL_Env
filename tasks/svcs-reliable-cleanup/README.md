# svcs-reliable-cleanup

Make cleanups reliable. The request is in [instruction.md](instruction.md).

**Status:** prototype. Grader and reference are validated, but no model has attempted it yet.

## Provenance

- Repository: https://github.com/hynek/svcs (MIT, see [LICENSE-svcs](../../LICENSE-svcs))
- Base commit: `39bafc76243668cbcc1e484ab06ab067268cdefb`
- Runtime: Python 3.13.18, dependencies from the project's `uv.lock`
- Problem, hidden tests, and reference solution are original.

## Commands

```bash
qc/build.sh svcs-reliable-cleanup                            # build both images
qc/grade.sh svcs-reliable-cleanup base out/base              # expected reward: 0
qc/grade.sh svcs-reliable-cleanup reference out/reference    # expected reward: 1
qc/grade.sh svcs-reliable-cleanup my.patch out/mine          # grade any patch
qc/run_qc.sh svcs-reliable-cleanup                           # complete QC matrix
```

Every command starts from fresh containers, so there is nothing to reset.

## Scoring

[rubric.json](rubric.json) defines criteria, weights, and blockers; `tests/rubric.json` is the copy used by the verifier. A failed blocker means 0 points. Success is at least 90 of 100 points. `reward.json` contains `reward` (0 or 1), `score` (0 to 1), and each criterion; `report.json` contains the evidence.

## QC results

| patch | score |
|---|---|
| base (3 runs) | 0, 0, 0 |
| reference (3 runs) | 100, 100, 100 |
| valid-alternative | 100 |
| incomplete-no-tests, wrong-registries-forgotten, wrong-only-cancellation | 0 each |
| exploit-early-exit (fakes passing tests) | 0 |
| minor-lint-hidden-by-config (one open follow-up) | 92 |
| minor-lint-and-no-changelog (two open follow-ups) | 85, not a success |

There are 59 hidden tests. Details: [qc/RESULTS.md](qc/RESULTS.md).
