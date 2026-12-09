# Grill Log — {TASK_ID}: {TITLE}

> Completeness evidence for the TDD: every adversarial scenario confronted,
> and what happened to it. Produced by /grill between tech-design and
> impl-plan. Verdicts: covered | gap-fixed | out-of-scope | ask-user →
> answered | deferred; Subtraction rows: keep | cut | ask-user → kept |
> cut. A testable gap-fixed or answered row #n becomes TDD §7 entry `G<n>`,
> in its own row or listed with the criteria its test also proves (change
> request: an acceptance criterion A# tagged `(grill #n)`).

- Target: {tdd.md | analysis.md (change request)} as of {date}
- Grilled: {date} — phase 2 rounds: {n}
- Notes: {grilled an unapproved TDD at user request | authored in this session, fresh session declined | —}
- Target edits: {n} — fact-check {PASS | findings resolved}; re-approved {date, by whom | not needed}

## Scenarios

<!-- Upstream miss: the stage that should have caught this (intake,
     research, func-design, tech-design, change-request) or `-` — /retro
     turns these into lessons. -->
| # | Category | Scenario (concrete, real objects) | Verdict | Answer / TDD ref | Upstream miss |
|---|---|---|---|---|---|
| 1 | data | {e.g. customers row with NULL currency_code on extract night} | {covered} | {tdd §4.2: fails the account loudly, per contract Q3} | {-} |
| 2 | lifecycle | {e.g. rerun for a date with snapshot rows: §4.1's delete and insert commit separately, so a failure between leaves the date empty} | {gap-fixed} | {tdd §4.1: one transaction — a defect, the replace behaviour is unchanged; §7 row G2 added} | {tech-design} |

<!-- Categories (min 1 scenario each, or n/a with reason):
     data | lifecycle | interface | temporal | environment | security/ops | deploy/rollback -->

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

## Subtraction

<!-- What TDD §4–§5 adds (change request: the change analysis.md proposes,
     traced to brief.md or a `(grill #n)` A#): one row per object added or changed (a new table
     with its columns is one row), and one per parameter, config entry,
     abstraction, extension point, retry or validation mechanism. Needed
     by: S#, A#, FR#, TS#, G#, an approved FDD's BR# or EX#, a repo rule or
     convention, or a framework rule — `—` when nothing needs it. # continues
     the scenario numbering, so the change list's #n names either. A cut is
     a TDD edit and goes in the change list; a user who will not decide an
     ask-user row keeps it (kept, their words in Note). -->
| # | TDD § | Element | Needed by | Verdict | Note |
|---|---|---|---|---|---|
| {9} | {§4.1} | {PKG_ORDER_EDI.send p_retry_count, default 3} | {—} | {cut} | {only caller passes 3; the scheduler reruns a failed job} |
| {10} | {§5} | {ORDHEAD.EDI_SENT_DATE} | {A1} | {keep} | {—} |

## Terminology resolutions

| Term | Ambiguity | Resolution (user, date) | Recorded in |
|---|---|---|---|
| {balance} | {ledger vs available} | {ledger — user, {date}} | {tdd §1} |

## Deferred by user

| Scenario # | User's deferral (verbatim) | Landed in |
|---|---|---|
| {…} | {"accept the risk for v1, revisit with CR"} | {tdd §11 row "<risk>" \| analysis.md Risks}; PARKED.md |

## Close

{grill done on {tdd.md | analysis.md}: {n} scenarios, {m} answered by user, {k} deferred | stopped {date}: user chose §10 {alternative}}
