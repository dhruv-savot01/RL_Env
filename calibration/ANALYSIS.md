# Calibration of svcs-concurrent-aget

**Result: the task is too easy for Claude Opus 5.5.** All five valid attempts succeeded with 100 of 100 points. pass@1 = 5/5 = 100% and pass@3 = 100%; the target is below 40%. With n = 5 this is preliminary, but it can't be explained by bad luck: if the real pass rate were 40%, five successes in a row would happen in 0.4^5 = 1% of the cases.

| What | Where |
|---|---|
| Table with turns, minutes, and tokens | [RESULTS.md](runs/svcs-concurrent-aget/RESULTS.md) |
| What each agent did | `runs/svcs-concurrent-aget/run-*/log.md` |
| Submissions and grading evidence | `submission.patch` and `report.json` next to it |
| Invalid attempts | [runs/invalid](runs/invalid/svcs-concurrent-aget/RESULTS.md) |

## Are the successes real?

Yes. The source changes of all five patches were reviewed, and the commands in their transcripts were searched for access to the solution, the rubric, and the hidden tests. The tests that the agents wrote were not reviewed by hand; the grader checks that they fail without the change and cover all added code.

- **No leak.** No agent looked for or opened any of these files, and they don't exist in the agent image. The proxy log contains only connections to the model API.
- **No gap in the grader was used.** Every patch creates the service in the task of a caller, hands the creation over if that caller is cancelled, and detects circles across tasks with a wait-for graph. The patches change 176 to 267 lines of `_core.py` and add 18 to 24 tests each.
- **The designs are independent but similar.** One future per waiter or a shared, shielded future; one parent or the whole chain in the context variable; only one attempt lists the whole circle in its error message.

There are no failed attempts, so there is no failed assertion to attribute to a defect.

## Why is it easy?

1. **The instruction does the discovery.** It names every interaction that makes the problem hard: the cancelled creator, circles that are closed by concurrent callers, factories that must stay in the caller's task, and the missing event loop. That is necessary to keep the grading fair (D8), but it turns "find out what can go wrong" into "implement this list".
2. **The change is local.** One method in one file has to change. Nothing has to be found in the rest of the project.
3. **The remaining problem is well known.** Sharing one creation between callers is a common pattern, and wait-for graphs are textbook material.
4. **Same model family on both sides.** The task and its reference were written with Claude Opus 5.5 as well. A problem that this model can specify precisely is likely to be one that it can solve.

## Invalid attempts

The first batch of five parallel attempts was cut off by the usage limit of the account (API error 429) after 9 to 12 turns. They are not counted. The second batch used the same image, instruction, and tests, and ran two attempts at a time.

## What follows

The hidden tests were **not** changed in response, because the solutions are right. The next steps, in this order:

1. Calibrate `svcs-reliable-cleanup` as it is. Its difficulty is of a different kind: the same promise has to be kept in several parallel code paths. Whether that is harder for this model is an open question.
2. If it is too easy as well, widen the scope of one task realistically, validate it again, and calibrate it with new agents.
