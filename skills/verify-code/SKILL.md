---
name: verify-code
description: Verify PL/SQL, SQL, KSH or Python by running it against dev (SQL*Plus/SQLcl, an ssh host, the project's Python), with a recorded static fallback and evidence files. Used by /implement and /change-request, or standalone.
argument-hint: <file(s) or directory to verify> [--task <task-id>]
---

# /verify-code — run it, don't trust it

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Live mode proves the code works; static fallback proves it parses and
conforms. Every run writes evidence (`<root>/templates/test-evidence.md`)
into the task's `evidence/`, or `./verify-evidence/` standalone.

## Every recipe

- `ses lessons verify --lang <languages>` (inside a task add `--ws <ws>`).
- Run in the repo the file lives in — inside a task, its worktree
  (`ses status get <ws> worktree.<repo-name>`). Run the repo's own tooling
  first (`tooling:` lines from `ses repo-rules <repo> <files>`).
- Every command through
  `ses-capture <evidence-dir> <run>-<file>-<check> --grep '<errors>' -- <command>`,
  `<run>` being the caller's prefix (`step<N>`, `tests-<date>`, `cr`). Never
  reuse a name whose log a commit has hashed. The summary goes into the
  evidence file; open a raw log only to diagnose, with `grep -n`/`sed -n`.
  Error patterns: PL/SQL and SQL `'ORA-|PLS-|SP2-|Warning'`; KSH
  `'syntax error|not found|SC[0-9]+'`; Python `'FAILED|ERROR|Traceback|error:'`.
- Environment: `SES_DB_CONN` (dev connect string), `SES_KSH_HOST`
  (`user@host`, optional), `SES_PY` (the repo's interpreter). `ses-capture`
  redacts credential-looking variables; add others to `SES_REDACT_VARS`.
- Unset or unreachable → static fallback, recorded as
  `mode: static-fallback` with the reason; tell the user which live checks
  remain.
- DEV/test only. A production-looking `SES_DB_CONN` (prod, prd) → confirm
  with the user first. A statement whose effect you are unsure of is asked
  about, never proceed-and-logged (`<root>/core/decision-protocol.md`).

## PL/SQL (.pks .pkb .sql packages, procs, triggers)

**Live**: compile (`sqlplus -s "$SES_DB_CONN" @file`, or `sql -s`); then
`SELECT * FROM user_errors WHERE name = '<OBJECT>' ORDER BY sequence, line;`
must return no rows (include `SHOW ERRORS`). Compile with
`plsql_warnings='ENABLE:ALL'` where the repo allows, and triage warnings.
Tests: utPLSQL (`ut.run('<schema>.<test_pkg>')`) if the repo has it, else
the impl-doc's test blocks.

**Static**: read against the repo rules and `<root>/standards/plsql.md` —
balanced blocks, exception handling, no stray commits, naming. Say that
nothing was compiled.

## SQL (queries, DML, DDL)

**Live**: queries — `EXPLAIN PLAN` + `dbms_xplan.display`, then run with a
row limit. DML — inside a transaction: count before, run, count after,
ROLLBACK unless the step deploys data. DDL — run in dev, check
`user_objects`/`user_tab_columns`.

**Static**: syntax, join and predicate sanity, standards; flag full scans of
large tables.

## KSH

**Live**: `ksh -n` (locally or `ssh "$SES_KSH_HOST" ksh -n < script`);
`shellcheck -s ksh` if available (advisory — ksh support is partial); run
the dry-run or help mode, else run in a scratch directory with the test
plan's inputs.

**Static**: `ksh -n` if ksh exists, else review quoting, exit-code
propagation through pipes, cleanup traps.

## Python

**Live**: `$SES_PY`, else the repo's venv, else `python3`. Repo tooling
(pytest, ruff, mypy) on the narrowest selection, then the wider suite if
fast. No tooling: `py_compile`, `ruff check` if present, the impl-doc's
tests.

**Static**: `python -m py_compile`, import sanity, standards review.

## Output

Per file: recipe, mode, the capture summary per command, PASS, FAIL or
PARTIAL, and the assertion behind it. A run for a T# or A# also gets its
Result row (outcome, mode, `Expected from` — never the code under test) and
its Test cases row with captured data
(`<root>/skills/unit-test-results/SKILL.md` §1). Anything but PASS blocks
/implement and /change-request until resolved or escalated.
