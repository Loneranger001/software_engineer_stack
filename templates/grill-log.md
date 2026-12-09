# Grill Log — {TASK_ID}: {TITLE}

> Verdicts: covered | gap-fixed | out-of-scope | ask-user → answered | deferred.
> A testable gap-fixed or answered row #n becomes TDD §7 entry `G<n>`.

- Target: tdd.md as of {date}
- Grilled: {date} — phase 2 rounds: {n}
- Notes: {grilled an unapproved TDD at user request | authored in this session, fresh session declined | —}
- Target edits: {n} — fact-check {PASS | findings resolved}; re-approved {date, by whom | not needed}

## Scenarios

<!-- Upstream miss: the stage that should have caught it, or `-`. -->
| # | Category | Scenario (concrete, real objects) | Verdict | Answer / TDD ref | Upstream miss |
|---|---|---|---|---|---|
| 1 | data | {e.g. customers row with NULL currency_code on extract night} | {covered} | {tdd §4.2: fails the account loudly, per contract Q3} | {-} |
| 2 | lifecycle | {e.g. rerun for a date with snapshot rows: §4.1's delete and insert commit separately, so a failure between leaves the date empty} | {gap-fixed} | {tdd §4.1: one transaction — a defect, the replace behaviour is unchanged; §7 row G2 added} | {tech-design} |

## Category coverage

| Category | Scenarios | n/a reason (if none) |
|---|---|---|
| data | {#s} | |
| lifecycle | {#s} | |
| interface | {#s} | |
| temporal | {#s} | |
| environment | {#s} | |
| security/ops | {#s} | |
| deploy/rollback | {#s} | |

## Terminology resolutions

| Term | Ambiguity | Resolution (user, date) | Recorded in |
|---|---|---|---|
| {balance} | {ledger vs available} | {ledger — user, {date}} | {tdd §1} |

## Deferred by user

| Scenario # | User's deferral (verbatim) | Landed in |
|---|---|---|
| {…} | {"accept the risk for v1, revisit with CR"} | {tdd §11 row "<risk>"}; PARKED.md |

## Close

{grill done: {n} scenarios, {m} answered by user, {k} deferred}
