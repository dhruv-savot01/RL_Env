"""Build the submission document (Word); LibreOffice converts it to PDF."""

import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = sys.argv[1]
ACCENT = RGBColor(0x1F, 0x3A, 0x5F)

doc = Document()
for section in doc.sections:
    section.left_margin = section.right_margin = Cm(2.2)
    section.top_margin = section.bottom_margin = Cm(2.0)

normal = doc.styles["Normal"]
normal.font.name = "DejaVu Sans"
normal.font.size = Pt(10)
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.line_spacing = 1.15
for name, size in (("Title", 22), ("Heading 1", 15), ("Heading 2", 12), ("Heading 3", 10.5)):
    style = doc.styles[name]
    style.font.name = "DejaVu Sans"
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = ACCENT
doc.styles["Heading 1"].paragraph_format.space_before = Pt(16)
doc.styles["Heading 2"].paragraph_format.space_before = Pt(10)


def shade(cell, color):
    tc = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc.append(shd)


def para(text, bold_prefix=None, style=None, size=None, italic=False):
    p = doc.add_paragraph(style=style)
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
    r = p.add_run(text)
    r.italic = italic
    if size:
        for run in p.runs:
            run.font.size = Pt(size)
    return p


def bullets(items):
    for item in items:
        if isinstance(item, tuple):
            para(item[1], bold_prefix=item[0], style="List Bullet")
        else:
            para(item, style="List Bullet")


def table(header, rows, widths=None, size=8.5):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(header):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(cell, "1F3A5F")
    for n, row in enumerate(rows):
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            run.font.size = Pt(size)
            if n % 2:
                shade(cells[i], "EEF2F7")
    if widths:
        t.autofit = False
        tbl_pr = t._tbl.tblPr
        layout = OxmlElement("w:tblLayout")
        layout.set(qn("w:type"), "fixed")
        tbl_pr.append(layout)
        grid = t._tbl.tblGrid
        for i, col in enumerate(grid.findall(qn("w:gridCol"))):
            col.set(qn("w:w"), str(int(Cm(widths[i]).twips)))
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    # Repeat the header row on a new page and don't split rows.
    tr_pr = t.rows[0]._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)
    for row in t.rows:
        cant = OxmlElement("w:cantSplit")
        row._tr.get_or_add_trPr().append(cant)
    doc.add_paragraph()
    return t


def code(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "DejaVu Sans Mono"
    run.font.size = Pt(8.5)
    p.paragraph_format.left_indent = Cm(0.5)


# Title page block
t = doc.add_paragraph(style="Title")
t.add_run("Three merge-ready engineering tasks in uvicorn")
para("Liitos engineering assessment, Track 03: FrontierCode 2.0-style task creation", size=12)
para("Dhruv Savot  ·  15 December 2026", size=10, italic=True)
para(
    "Repository: private GitHub repository shared with adit294 (link sent with this document). "
    "This document summarises it; the READMEs in the repository have every detail and the raw evidence.",
    size=9,
    italic=True,
)

doc.add_heading("1. Summary", level=1)
para(
    "This submission is for Track 03. It contains three original tasks in uvicorn, the web server behind most FastAPI apps. "
    "In each task an AI coding agent starts from a fixed uvicorn commit and has to add a real feature. "
    "Passing the tests is not enough: the patch also has to be mergeable, so it needs its own regression tests, "
    "uvicorn's CI checks (ruff, mypy, full coverage of new lines) and documentation."
)
table(
    ["Task", "What the agent has to build", "QC", "Harbor", "AI runs"],
    [
        ["1  uvicorn-h2-slow-downloads", "Over HTTP/2, hold the app back while a slow client hasn't taken its response, without breaking other streams, keep-alive or shutdown", "passed", "oracle 1, nop 0", "1 of 1 solved"],
        ["2  uvicorn-slow-clients", "--timeout-read: close clients that stop or trickle in the middle of a request, in all four HTTP engines, only while the client really owes data", "passed", "oracle 1, nop 0", "0 valid (1 cut off)"],
        ["3  uvicorn-dynamic-workers", "--dynamic --min-workers --max-workers: adjust the number of worker processes to the load", "passed", "oracle 1, nop 0", "1 of 1 solved"],
    ],
    widths=[3.8, 6.8, 1.6, 2.1, 2.3],
)
para("Main results:", bold_prefix=None).runs[0].bold = True
bullets(
    [
        ("All three tasks are fully built and checked. ", "For every task the untouched code scores 0, the reference solution 100 (three runs each), a structurally different correct solution 100, and wrong or unmergeable patches 0, each failing the criterion it was written to fail."),
        ("All three run in Harbor 0.28. ", "The reference solution gets reward 1 and an unchanged repository reward 0."),
        ("The AI calibration is provisional. ", "The Claude subscription's usage limit stopped the runs after three attempts. Every attempt that got to work produced a complete, mergeable solution. So the tasks look too easy for the target (an AI should solve them less than 40% of the time). This is discussed honestly in section 7."),
    ]
)

doc.add_heading("2. Why uvicorn", level=1)
bullets(
    [
        "It's important: about 743 million downloads a month, and it sits underneath most FastAPI apps.",
        "It's maintained and well tested: 1447 tests, 100% coverage required in CI, strict ruff and mypy, documented conventions (options are defined in config.py and main.py and documented in docs/settings.md).",
        "It's small enough to build and test in under a minute, yet the code has real depth: four HTTP implementations (h11, httptools, zttp, HTTP/2), flow control, keep-alive, graceful shutdown and a multi-process supervisor.",
        "License: BSD-3-Clause. All tasks start at commit e6a0beeff64f1ebb94f68d98069b1e8d37045827 (12 December 2026).",
    ]
)
para(
    "All three problems are original. Each one was measured on the base commit before the task was written, "
    "and uvicorn's issues and pull requests were searched for an existing fix. Related work is listed for each task."
)

doc.add_heading("3. The three tasks", level=1)

doc.add_heading("Task 1: slow downloads over HTTP/2", level=2)
para("Measured on the base commit: ", bold_prefix=None)
bullets(
    [
        "A client that never reads a 200 MB response: over HTTP/1.1 the app is held back after 3 MB; over HTTP/2, uvicorn takes all 200 MB into memory, for a single request.",
        "A client that reads slowly: memory grows by the size of the whole response.",
    ]
)
para("The agent has to make the app's send() wait while more than 64 KiB of a stream's response waits for the client. The rules: only that stream waits, apps are released when the client leaves, a silent client is still closed by keep-alive, and shutdown can't hang.")
para("Why it's hard: both obvious fixes fail, as tested on the base commit.", bold_prefix=None)
table(
    ["Easy fix", "What breaks"],
    [
        ["Wait while anything on the connection is queued", "Other requests on the same connection never get an answer"],
        ["Wait per stream, nothing else", "An app that waits for the client makes the connection look busy, so the documented keep-alive no longer closes a silent client, and a graceful shutdown hangs"],
    ],
    widths=[6, 11],
)
para("Related work: open PR #3230 names this case as not covered; PR #2793 (an older HTTP/2 implementation on another library) limits memory per connection, like the first, wrong fix.", size=9)

doc.add_heading("Task 2: clients that go silent (--timeout-read)", level=2)
para(
    "A client that stops in the middle of a request keeps its connection open forever. That holds a --limit-concurrency slot and sometimes an app task too. "
    "The same happens with headers sent a byte at a time, the classic slowloris attack. This was measured on all three HTTP/1.1 engines, and over HTTP/2 for a stalled upload."
)
para("The agent adds --timeout-read. A request's headers must arrive within one deadline that extra bytes don't extend. While the app waits for more of the body, every part must arrive within the limit. HTTP/1.1 connections are closed; over HTTP/2 only the stalled stream is reset.")
table(
    ["Easy approach", "What breaks"],
    [
        ["Restart the clock on every byte", "Headers sent a byte at a time are never cut off"],
        ["Run the clock while the body is incomplete", "Cuts off normal uploads while the app is busy. Over HTTP/2 the client then has no credit to send (measured: the upload stops at about 160 KB until the app reads)"],
        ["Run the clock whenever the app waits in receive()", "Cuts off apps that read the whole body and then wait for the client to leave"],
        ["Only the HTTP/1.1 engines", "HTTP/2 uploads stall forever"],
    ],
    widths=[6, 11],
)
para("Related work: PR #1685 (2022, never merged) covered headers only, in two engines; open PR #3230 covers the opposite direction (clients that stop reading).", size=9)

doc.add_heading("Task 3: workers that adjust themselves (--dynamic)", level=2)
para(
    "--workers is a fixed number, and today it can only be changed by hand with signals. "
    "The agent adds --dynamic with --min-workers and --max-workers. Once a second the main process counts the requests running in all workers. "
    "It starts a worker after 3 busy seconds in a row and stops one after 10 quiet seconds in a row, always within the range, also for the manual signals."
)
para(
    "Why it's hard: the main process can't see inside its workers, so the agent has to get the load out of separate processes. "
    "It has to stop workers gracefully without blocking the main process, and keep crash recovery, signals, uvicorn.run() and the command line consistent. "
    "No issue or pull request for this exists in uvicorn."
)

doc.add_heading("4. How a submission is graded", level=1)
para("Each task is a Harbor package (tasks/<task-id>/):")
table(
    ["File", "Purpose"],
    [
        ["instruction.md", "The maintainer-style request the agent sees: behaviour, compatibility, scope, conventions. Every rule a blocker needs is stated."],
        ["task.toml", "Metadata, limits, network policy (agent: model APIs only; verifier: no network), separate verifier"],
        ["environment/Dockerfile", "uvicorn at the pinned commit with its locked dependencies; upstream history removed; no tests, rubric or solution"],
        ["tests/", "Verifier image, test.sh, the grader (verify.py), hidden tests, rubric"],
        ["solution/", "reference.patch (code, uvicorn tests, docs) and solve.sh"],
        ["rubric.json, README.md, qc/", "Rubric; task notes; QC patches and results"],
    ],
    widths=[4.5, 12.5],
)
para(
    "The grader never runs the agent's workspace. It computes the agent's patch against the base commit, applies it to clean copies, "
    "restores uvicorn's pyproject.toml and uv.lock (so CI settings can't be weakened), and runs these checks:"
)
bullets(
    [
        ("Hidden behaviour tests: ", "a real uvicorn server or process, driven over sockets, an HTTP/2 client, or /proc. 11, 40 and 10 tests. They only observe behaviour, so any correct implementation passes."),
        ("uvicorn's own test suite ", "from the base commit, run against the agent's code (nothing else may break)."),
        ("The agent's own tests ", "must pass with the change and fail without it."),
        ("CI gates: ", "ruff check, ruff format, mypy, and every added line covered by tests."),
        ("Docs: ", "the documentation file named in the instruction is updated."),
    ]
)
para("Scoring rules, the same for all three tasks:", bold_prefix=None).runs[0].bold = True
bullets(
    [
        "7 or 8 criteria, each with a requirement, its checks, evidence, a weight and blocker status. Weights add up to 100.",
        "Any failed blocker makes the score 0. Success (reward 1) means no failed blocker and a score of at least 90.",
        "Blockers (behaviour, existing tests, own tests) are worth 81 points, CI gates 11 and docs 8. So a working patch that fails CI ends at 89 and fails, while one that only misses docs passes with 92: missing docs is treated as a minor issue, failing CI as unmergeable.",
        "Output: reward.txt (0/1), reward.json (normalised score and every criterion), report.json (evidence) and all logs.",
    ]
)
para("Example: the rubric of task 2.", bold_prefix=None).runs[0].bold = True
table(
    ["Criterion", "Weight", "Blocker", "Checked by"],
    [
        ["headers", "20", "yes", "12 hidden tests: silent, half-headers, byte-at-a-time, second request; each on h11, httptools, zttp"],
        ["body", "20", "yes", "8 hidden tests: stalled and steady uploads, HTTP/1.1 and HTTP/2"],
        ["clock only while waiting", "20", "yes", "11 hidden tests: busy app, 100 Continue, app waiting for the client to leave"],
        ["unchanged", "10", "yes", "9 hidden tests (keep-alive, WebSockets, off by default) + uvicorn's own suite"],
        ["own tests", "11", "yes", "the agent's tests pass with the change and fail without it"],
        ["CI gates", "11", "no", "ruff, ruff format, mypy, coverage of added lines"],
        ["docs", "8", "no", "docs/settings.md updated"],
    ],
    widths=[3.6, 1.9, 1.9, 9.2],
)

doc.add_heading("5. Quality checks", level=1)
para("Every row was graded the way Harbor does it: the patch is applied in the agent image, the working tree is copied out, and the verifier runs without network.")
table(
    ["Submission", "Task 1", "Task 2", "Task 3"],
    [
        ["Untouched base, 3 runs", "0, 0, 0", "0, 0, 0", "0, 0, 0"],
        ["Reference solution, 3 runs", "100, 100, 100", "100, 100, 100", "100, 100, 100"],
        ["Different correct solution, with its own tests", "100", "100", "100"],
        ["Correct code without tests and docs (unmergeable)", "0", "0", "0"],
        ["Correct code and tests, no docs (minor issue)", "92 (passes)", "", ""],
        ["Wrong solutions (each fails its intended blocker)", "0, 0", "0, 0, 0", "0, 0, 0"],
        ["Harbor 0.28: reference / unchanged", "1 / 0", "1 / 0", "1 / 0"],
    ],
    widths=[6.6, 3.3, 3.3, 3.3],
)
para("The wrong solutions are the easy approaches from section 3, for example pausing the whole connection, a header clock that restarts on every byte, or scaling on every check without waiting. Each one fails exactly the criterion meant to catch it.")
para("QC found three problems in the tasks themselves, all fixed:", bold_prefix=None).runs[0].bold = True
bullets(
    [
        "A hidden test in task 1 assumed where exactly the app waits, which rejected a correct alternative. The test was loosened, not the alternative.",
        "Harbor's first run of the task 1 reference scored 0: uvicorn's own flaky test test_multiprocess_sigttin (known upstream) failed once on a busy machine. The grader now runs failed tests once more and lists tests that pass the second time under flaky_tests, so nothing is silently ignored.",
        "A patch that hangs its own tests took 10 minutes per grader step, which could exceed the verifier's limit. Each step is now capped at 300 seconds (normal steps take under 40).",
    ]
)

doc.add_heading("6. Isolation and reproducibility", level=1)
bullets(
    [
        "Pinned everything: repository URL, full commit, Python 3.12 base image by digest, uv version, dependencies from uvicorn's own uv.lock.",
        "The agent image contains only uvicorn at the base commit, with the upstream history removed. Hidden tests, rubric and solution are only in the verifier image.",
        "The agent may only reach model APIs; the verifier has no network.",
        "The grader uses a clean copy of the base commit and the agent's patch, never the agent's environment or its versions of the project configuration.",
        "Each task is independent and can be built, run and graded on its own with Docker or Harbor.",
    ]
)

doc.add_heading("7. AI calibration and analysis", level=1)
para(
    "Setup, identical for every attempt: Claude Code 2.1.347, model claude-opus-5-5, effort medium, 60 minutes, tools Bash/Read/Edit/Write/Glob/Grep, "
    "a fresh container from the agent image with only the instruction, no network except the model API, and grading with the verifier image. "
    "Access limitation: only Claude was available, through a subscription with a 5-hour usage limit. Nothing was purchased."
)
table(
    ["Run", "Reward", "Score", "Minutes", "Valid?"],
    [
        ["Task 1, run-1", "1", "100", "9.0", "yes"],
        ["Task 3, run-1", "1", "100", "7.4", "yes"],
        ["Task 2, run-1", "1", "100", "11.6", "no: stopped by the usage limit, after it had finished the change"],
        ["Task 1, run-2", "", "", "0.0", "no: stopped by the usage limit at its start"],
        ["Task 3, run-2", "", "", "1.0", "no: stopped by the usage limit"],
    ],
    widths=[3, 2.0, 1.7, 2.0, 7.9],
)
para("Valid attempts: n = 2, successes: c = 2, so pass@1 = c/n = 100% (task 1: 1 of 1, task 3: 1 of 1). pass@3 = 1 - C(n-c,3)/C(n,3) needs n >= 3 per task and can't be computed yet. These numbers are preliminary.")
para("Analysis.", bold_prefix=None).runs[0].bold = True
para(
    "All three patches were reviewed. Each changes the right files, passes every hidden test, and adds 8, 18 and 54 regression tests that fail without the change. "
    "They also pass the CI gates and update the docs. None games the grader, so the scores are deserved. There were no failed solves, so there is no failed assertion to attribute. "
    "The tasks are too easy for this model: the target is a success rate below 40%."
)
para(
    "The likely reason: the brief doesn't allow hidden requirements, so every trap is written in the instruction as a rule "
    "(keep-alive versus waiting apps, HTTP/2 flow control, the 3 s and 10 s waits). Once a rule is written down, a strong model follows it. "
    "As the brief says, the tests were not made stricter to reject these solutions. Making the tasks harder in a fair way means more realistic scope, "
    "for example combining tasks 1 and 2, which both decide when uvicorn is waiting for a client. Then the tasks should be measured again with fresh attempts."
)
para("Next step: run more attempts once the usage limit resets, aiming at 5 or more valid attempts on task 2. The run script skips attempts that are already finished.")

doc.add_heading("8. Time spent", level=1)
table(
    ["Work", "Time"],
    [
        ["Building the three tasks: solutions, hidden tests, rubrics, packages, QC, Harbor, docs", "16:26 to about 19:15, about 2 h 50 min"],
        ["AI calibration runs", "19:12 to 19:25 (machine time), stopped by the usage limit"],
    ],
    widths=[11, 6],
)
para("Building and checking stayed within the 3-hour limit. Three tasks instead of the targeted two made it longer than the suggested 2 hours.")

doc.add_heading("9. Limitations and what's left", level=1)
bullets(
    [
        ("Difficulty: ", "probably too easy for strong models (section 7)."),
        ("Calibration: ", "provisional, 2 valid attempts; at least 5 on the strongest task are still to come."),
        ("Timing-based tests: ", "the hidden tests use real sockets, processes and time. Margins are wide and every QC run passed, but a heavily overloaded machine could make one flaky; the grader's retry reduces this."),
        ("Not covered by tests: ", "in task 3, whether a stopped worker really finishes its running requests (which worker stops can't be controlled from outside); in task 2, slow pipelined headers while the previous request is still running."),
        ("The features depend on each other: ", "tasks 1 and 2 both decide when uvicorn is waiting for a client, and task 3 counts running requests, which includes requests stuck on slow clients. Each task is graded on its own; how the three behave together hasn't been checked yet."),
    ]
)

doc.add_heading("10. How to run it", level=1)
code(
    "cd tasks/uvicorn-slow-clients\n"
    "docker build -t uvicorn-slow-clients-agent environment/\n"
    "docker build -t uvicorn-slow-clients-verifier tests/\n"
    "qc/run_qc.sh reference-1 solution/reference.patch   # grade a patch like Harbor\n"
    "qc/run_qc.sh base-1                                  # grade the untouched base\n"
    "\n"
    "harbor run -p tasks/uvicorn-slow-clients -a oracle   # with Harbor\n"
    "\n"
    "calibration/run_batch.sh uvicorn-slow-clients claude-opus-5-5 medium run-2 run-3\n"
    "python3 calibration/summarize.py calibration/runs/uvicorn-slow-clients"
)

doc.save(OUT)
