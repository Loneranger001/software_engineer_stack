---
name: grill
description: Adversarial edge-case interrogation of an approved TDD - fix the gaps the evidence settles, grill the user for the rest. Use between /tech-design and /impl-plan.
argument-hint: "[task-id]"
---

# /grill — the design survives the interview, or it changes

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

The fact-check proves the TDD's claims TRUE; this stage attacks its
COMPLETENESS — the cases nobody wrote down.

## 0. Start

1. Gate: `ses status require <ws> tech-design=approved`, then
   `ses review current <ws> <ws>/tdd.md`. Grilling an unapproved draft at
   the user's request is fine — note it in the grill log header.
2. If this session wrote the TDD, say so and recommend a fresh session; note
   a refusal in the log header.
3. `ses lessons grill --ws <ws>` — past misses are the scenarios to re-run.
   Unknowns per `<root>/core/decision-protocol.md`, with the bias flipped:
   ask; proceed-and-log only trivia.
4. Read tdd.md and ASSUMPTIONS.md in full, the contract and research
   summaries, an approved FDD's summary (its BR# and EX# are prime
   material), the repo rules, and the affected code.

## 1. Self-grill

Create `<ws>/grill-log.md` from `<root>/templates/grill-log.md`. Write at
least one CONCRETE scenario per category, with the task's real objects
("BALANCE_SNAPSHOT already has rows for the rerun date", not "idempotency");
a category that cannot apply is `n/a` with a reason.

- **Data** — nulls, empty sets, duplicates, zero rows, boundaries, volumes, bad formats
- **Lifecycle** — rerun, restart after mid-run failure, concurrency, partial failure
- **Interface** — old-format callers, missing or extra fields, consumers the
  research missed (a broader `ses search` pattern is a new search), version skew
- **Temporal** — date boundaries, month/year end, DST, late or backdated data
- **Environment** — DB down mid-run, missing config, disk full, expired credentials
- **Security/ops** — injection, grants, log noise or silence, alerting
- **Deploy/rollback** — deploy during a run, ORA-04068, INVALID dependents,
  lost grants, multi-repo order, rollback after a backfill ran

Answer each from the TDD and the code, with a source. What the code or dev
DB can answer is checked (`ses-capture <ws>/evidence grill-<n> -- …`), not
reasoned about. Verdicts:

- `covered` — cite where.
- `gap-fixed` — only when exactly one behaviour is defensible (a convention
  or an outright defect, cited), the fix traces to an S#/A#, and it passes
  decision-protocol §2. Edit the TDD now, plus a §7 `G<n>` entry when
  testable. Any choice between behaviours is `ask-user`.
- `ask-user` — needs knowledge or a choice the evidence can't settle.
- `out-of-scope` — cite the exclusion; no exclusion → `ask-user`.

Mark the "Upstream miss" column when an earlier stage should have caught
it. Collect **terminology challenges**: a term with two readings, one the
brief bends from its glossary entry, or one the design relies on that is
only `from-code` or `unconfirmed`. They are always `ask-user`.

## 2. Grill the user

Interview until the `ask-user` list is empty. Ask concrete scenarios with a
proposed default ("Rerun for a date with GBP rows — replace, reject or
merge? The design replaces (tdd §4.2)."). One theme at a time, highest blast
radius first, up to 4 questions a round through the harness's ask-user tool
where it has one; follow up until answered.

- Each answer lands at once: TDD section, §7 `G<n>` when testable, the grill
  log. A term that holds in every repo goes to the glossary as
  `user-confirmed`.
- An answer that changes an approved FDD's rule or exception amends the FDD
  first (/func-design "Changes after approval"); it is approved with the TDD
  edits in §3.
- The user may defer: record their words verbatim in the log and as a
  PARKED.md P#, and add a TDD §11 risk ("Accepted by <who> on <date>: …").
  Unanswered is not a terminal state.

## 3. Close

1. Self-check against `<root>/checklists/grill.md`. Every TDD edit keeps the
   summary current (its Verification line names every G#);
   `ses handoff check <ws>/tdd.md` and `ses prose-lint <ws>/tdd.md` pass.
2. An approved TDD the grill edited is re-approved: present ONE change list
   (`#n · FDD|TDD § · before → after`, FDD rows first). A rejected edit is
   reverted and goes back to `ask-user`.
3. Fact-check the edits that stand, once, per `<root>/core/reviewers.md`
   (target `tdd-grill`, scoped by `ses review changed <ws> <ws>/tdd.md`)
   until `ses review require <ws> doc-fact-checker tdd-grill` passes. Then
   note the re-approval in the TDD header and
   `ses status set <ws> tech-design=approved --note "re-approved after grill, <n> edits"`
   (an amended FDD: `ses status field <ws> fdd "approved <date> by <who> (amended after grill)"`).
4. Seal the grill's evidence: `ses checkpoint seal <ws>`.
5. `ses status set <ws> grill=done --next "Run /impl-plan."` (TDD grilled
   unapproved: `--next "Get the TDD approved, then run /impl-plan."`). A
   user who skips the grill: `grill="waived by <who> <date>: <reason>"`.

grill-log.md is the resume point: verdicted scenarios are skipped; phase 2
resumes at the first unanswered `ask-user` row.
