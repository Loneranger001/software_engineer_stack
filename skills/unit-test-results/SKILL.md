---
name: unit-test-results
description: Produce the consolidated unit-test results workbook (XLSX, or ODS) for a task - a Summary sheet with one row per test case (test data, expected result, actual result, data check, outcome), each linked to its own TC<n> sheet holding the test's actual data in cells, the fields to check highlighted and each checked value coloured as expected or differing - rendered from the task's hashed evidence, never typed in. Check mode runs in /implement §3 and /change-request §4 before the test evidence is committed; build mode runs in /deliver §3 and /change-request §5, or standalone for a preview.
argument-hint: "[task-id] [--check] [--ods]"
---

# /unit-test-results — the UT workbook, from the evidence

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH use `python3 <skill-dir>/../../bin/ses` (`<skill-dir>`
> = this file's folder). If neither runs, stop and ask — never guess a path.

`<ws>/deliverables/<task-id>-unit-test-results.xlsx`: a **Summary** row per
test case (T# in a full task, A# in a change request) linked to a **TC<n>**
sheet holding its captured data in cells, checked fields coloured green (as
expected), red (differs) or amber (check by eye); an **Evidence** sheet of
hashes. It is a view of the evidence, never a second record: outcomes are
`ses coverage`'s, cells come from the workspace, the same evidence always
rebuilds the same bytes. Never edit it, never type a result into it.

| When | Where | What |
|---|---|---|
| Plan | /impl-plan §2 | Each T# names its Test data and a concrete Expected value. |
| Capture | /implement §3, /change-request §4 | §1 below, then `--check` — the last moment a gap can be filled. |
| Build | /deliver §3, /change-request §5 | §2 below, after `ses coverage` passes. |

Locate `<ws>` per `<root>/core/repo-resolution.md`; the pipeline must be
`full` or `change-request`. `ses lessons verify --ws <ws>`. Which rows prove
a test, and its expected values, are cheap to ask about — ask at capture
time; nothing can be added later.

## 1. Capture (while each test runs)

1. **Capture the rows it read and produced** through `ses capture`, named
   `<run>-T<n>-<what>` (`<run>` = `tests-<date>`, or `cr` with `A<n>`):
   - **CSV** (preferred) — `--ext csv` with a script printing CSV
     (`SET MARKUP CSV ON QUOTE ON` in SQL*Plus 12.2+, `SET SQLFORMAT CSV` in
     SQLcl, plus `SET FEEDBACK OFF`, `SET PAGESIZE 50000`):
     `ses capture <ev> tests-<date>-T1-actual --ext csv -- sqlplus -s "$SES_DB_CONN" @t1_actual.sql`.
   - **SQL*Plus/SQLcl default output** — headings on; each column at least
     as wide as its heading (`COLUMN status FORMAT A10`).
   - **Input rows** the same way (`-T1-data`), and an **expected table**
     when rows expect different values — a repo fixture captured through
     `cat` (`… -T1-expected --ext csv -- cat test/expected/t1.csv`). It is
     the complete expected result: rows match on the columns the Check does
     not name; a missing or extra row differs.
   - Python: the runner's log plus a `csv.writer` CSV. KSH: the log plus each
     output file through `cat`. Never write a data file into `evidence/`
     any other way (capture redacts).
2. **Write its Test cases row** in the evidence file next to its Result
   row: description; test data, expected and actual result as concrete
   values ("ACC-2 FLAGGED, diff 0.01", never "pass"); **Check** — the fields
   that prove it (`STATUS=P`: every row holds P; `UNIT_COST`: compared with
   the expected table, or highlighted to check by eye), separated by `,` or
   `;`; **Captured** — each file with an optional label. A label saying
   "expected" marks the expected table; one saying before, input, seed,
   setup or fixture marks input, shown but not checked.
3. `ses ut-workbook <ws> --check` must exit 0 before the evidence is
   committed. It lists every gap, including **captured data that
   contradicts a recorded PASS** — then the code, the outcome or the
   expected value is wrong: find which; never relax the Check.

## 2. Build

1. `ses ut-workbook <ws>` (`--ods` when `ses status get <ws> formats` names
   ods). It writes the workbook, reads it back, and prints its SHA-256.
2. Exit 3 → the workbook is written with the gaps marked. Committed evidence
   cannot be edited: re-run the affected tests under a new run name with
   their own `tests:` commit (the latest result wins), or the user accepts
   the gaps.
3. Exit 127 → LibreOffice is missing for `--ods`; the `.xlsx` is written.
4. Report the path, SHA-256, outcome and data-check counts, and every case
   not PASS.

A captured file past 2000 rows shows the first 2000 (`--max-rows N`) and
links the rest; the Check still runs on every row.
