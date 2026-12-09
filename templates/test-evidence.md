# Test Evidence — {TASK_ID}: {what was verified}

- Date: {UTC timestamp}
- Environment: {dev DB / host / local} — mode: live | static-fallback
- Verified by: /verify-code (recipes: {plsql|sql|ksh|python})
- Relates to: {repo} — impl-doc.md step {N} | test T{n} — criterion {A# | TS# | G#}

## What was run

```sh
{exact commands, connect strings redacted}
```

## Output (ses-capture summary)

```
{ses-capture output per command: command (connect string redacted),
exit code, line count, error-line matches, last lines — not the full log}
```

Raw logs: `evidence/raw/{name}.log` (full output, opened only to diagnose)

## Rules check (code changes)

- New files — checked against the rules: {file — R#, … | none}
- Existing files — matched to their own conventions: {file — convention followed | none}
- Violations fixed before verifying: {file:line — rule or convention — what changed | none}
- Rule breaches carried by a file's convention, or existing names that break a rule: {file or name — R# | none} (→ PARKED.md)

## Result

<!-- One row per T# (or A#); ses coverage reads it. A test that could not run is NOT-RUN.
     A static-fallback PASS counts as PARTIAL. Expected from: hand-derived, spec or fixture —
     never the code under test (else NO-ORACLE). -->
| Test or criterion | Outcome | Mode | Expected from | Assertion checked |
|---|---|---|---|---|
| {T1 \| A1} | {PASS \| FAIL \| PARTIAL \| NOT-RUN} | {live \| static-fallback} | {hand-derived: 2 of 5 lines post \| spec: contract A3 \| fixture: 3 known rows} | {e.g. row count = 1042; USER_ERRORS empty; pytest 14 passed} |

- Outcome: PASS | FAIL | PARTIAL | NOT-RUN
- Follow-up (if not PASS): {…}

## Test cases

<!-- One row per Result row; the unit-test workbook renders it (skills/unit-test-results §1).
     Write it before the commit hashes this file. -->
| Test | Description | Test data | Expected result | Actual result | Check | Captured |
|---|---|---|---|---|---|---|
| {T1 \| A1} | {a 0.01 difference is flagged} | {fixture test/seed_bal.sql: 3 accounts} | {ACC-2 FLAGGED, diff 0.01; others OK} | {ACC-2 FLAGGED, diff .01} | {STATUS, DIFF} | {Accounts before the run: evidence/raw/tests-2026-11-16-T1-data.csv, Reconciliation rows: evidence/raw/tests-2026-11-16-T1-actual.csv, Expected rows: evidence/raw/tests-2026-11-16-T1-expected.csv} |

## Before / after (data changes only)

| Query | Before | After |
|---|---|---|
