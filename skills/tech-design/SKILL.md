---
name: tech-design
description: Produce a technical design document (TDD) from the approved scope contract and research notes, with full requirements traceability and fact-checked claims. Gates on user approval. Use when research is done and a technical design is needed.
argument-hint: "[task-id]"
---

# /tech-design — traceable technical design document

> Framework files: `<root>` is what `ses root` prints — run it once. Every
> framework script runs as `ses <command>` (`ses help` lists them). If `ses`
> is not on PATH, use `python3 <skill-dir>/../../bin/ses` in its place —
> `<skill-dir>` is the folder this SKILL.md was loaded from — here and for
> every `ses` below. If neither runs, stop and ask the user (README →
> Install); never guess another path.

Produce `<ws>/tdd.md` and get it user-approved. The TDD is the contract
for HOW the scope will be met. It is one document for people and agents:
the user reads and approves it, and /grill and /impl-plan work from it, so
it is complete and traceable and written in plain words (**Writing**
below).

## 0. Preamble

1. Load applicable lessons once step 2 has located `<ws>`:
   `ses lessons tech-design --ws <ws>` — it takes the repos and languages from
   STATUS.md and prints only the matching entries (a lesson tagged for
   another repo is left out); don't read the lesson files whole.
2. Locate the workspace and gate:
   `ses status require <ws> research=done`
   (`<ws>` = `<workspace-root>/work/<id>`) — non-zero exit = stop. Take
   `<work-repo>` from `ses status get <ws> work-repo`
   (`<root>/core/repo-resolution.md`) — repo-level files below
   hang off it, not off your cwd.
3. Read scope-contract.md fully — traceability must cover every S# and A#.
   For research, read its handoff summary
   (`ses handoff show <ws>/research-notes.md`) and open a
   research section only when designing the component it concerns.
   `ses handoff check <ws>/research-notes.md` reporting an older contract
   version means research is stale: send the user back to /research, which
   adds only what the changed items need (/intake "Scope changes after
   approval").
   If the task has an approved functional design (`<ws>/fdd.md`; approval in
   `ses status get <ws> fdd`), `ses review current <ws> <ws>/fdd.md` must
   pass — an FDD amendment whose fact-check is not done stops here — then
   read its handoff summary
   (`ses handoff show <ws>/fdd.md`): the TDD realises it — every FR# joins the
   S# items in §2 traceability, every functional test scenario (TS#) is
   named in §7 — in its own row, or in the first cell of the row whose test
   proves it ("A1, TS1"); `ses handoff check` fails a TS# that no row
   names — its business rules
   (BR#) and exceptions (EX#) are honoured, and a design that has to depart
   from it goes back to the user as an FDD amendment, re-approved before the
   TDD diverges. Deferred FDD questions (§13) become §11 risks.
4. Unknowns follow `<root>/core/decision-protocol.md`: design
   judgment calls that pass §2 (high confidence, reversible, in-scope, no
   dangerous surface) go to ASSUMPTIONS.md; anything else stops and asks.

## 1. Design

1. Copy `<root>/templates/tdd.md` → `<ws>/tdd.md`.
2. Choose the implementation option (from research §Options) and justify it in
   §10 Alternatives; if you deviate from the research recommendation, say why.
   §10 always weighs the simplest option that meets the scope — the least
   new code, objects and configuration. When it is not the chosen design,
   its row names what it misses: an A#, FR#, TS#, an approved FDD's BR# or
   EX#, a §9 target, a repo rule or convention, or a framework rule.
3. Fill §2 traceability FIRST: every in-scope item → the design section that
   will satisfy it. If an item has no natural home, the design is incomplete.
4. Design each component against the rules of the repo it lands in
   (its rules files per `ses repo-rules` — a component designed for a sibling
   repo follows that repo's rules, not the primary repo's; else
   `<root>/standards/<language>.md`): naming, error
   handling, logging, transaction boundaries. §1 Overview lists every
   business term the TDD relies on, so the handed-over TDD reads on its own:
   a global term with its `Meaning` line copied verbatim from
   `<workspace-root>/work/domain-glossary.md` (never re-defined); a
   repo-specific term — left out of the glossary — defined for its repo from
   the research notes.
5. Draw the as-is and to-be mermaid flow diagrams from the research call
   graph — never from memory; the fact-checker verifies them against the code.
6. Data model changes always carry migration/backfill AND rollback.
7. Interface impact (§6) must cite the research call graph, **naming the repo
   of each affected caller**. "No callers affected" requires the evidence from
   every repo in `<repo-set>`, not the assertion — and where callers live in
   repos this task will not change, say how they keep working (backward
   compatibility, or a follow-up recorded with the user).

### Scope discipline

- Design NOTHING that maps to an exclusion or to no scope item. If the design
  genuinely needs something the contract excludes, stop and ask the user for a
  scope-contract version bump — do not design around the contract.
- Within an in-scope item, design only what something needs: an S#, A#,
  FR#, TS#, an approved FDD's BR# or EX#, a repo rule or convention, or a
  framework rule (a data change's migration and rollback). So no parameter
  or config entry for a value that never varies, no abstraction with one
  user, no extension point for a later task. /grill's subtraction pass cuts
  what this lets through.

### Writing

Every sentence follows `<root>/standards/writing.md`: plain words, one idea
per sentence, 25 words at most (20 in a numbered step), active voice, the
main point first. §1 carries the point: a reader who stops there knows the
approach, the main risk, and what to decide. Exact and plain are not in
conflict — name the package, table, and column, then say what happens to
them in a short sentence. Signatures, pseudocode, and DDL go in code blocks;
IDs go in brackets after the words they label or in a column. The handoff
summary is for agents and is not held to the standard.

- Write about the system, never about how the design was made.
  - ✗ "Research found that the job retries a failed transfer twice."
  - ✓ "The job retries a failed transfer twice (`repo-a:bin/run_orders.ksh:48`)."
- Describe the thing; do not coin noun stacks or join words with a slash.
  - ✗ "the task-owned message / publication identity"
  - ✓ "the ID that the system gives each message that it publishes"

### Accuracy

- Claims about existing behaviour keep their source references: copy the
  code references (`<repo>:<path>:<line>`, per `<root>/core/repo-resolution.md`)
  over from research-notes.md and add new ones for anything newly read. A
  fact the user or a stakeholder decided cites the decision instead:
  `(decision: <role>, <date>)` (`<root>/standards/writing.md`). Never cite research-notes.md itself — it stays
  in the workspace, so the reader of the handed-over TDD cannot open it.
- Pseudocode/signatures must compile against reality: correct object names,
  parameter types from the actual specs.

## 2. Quality gates

1. Self-check with `<root>/checklists/tech-design.md`.
2. Run `ses prose-lint <ws>/tdd.md` and fix every finding by rewriting the
   sentence, never by working around the pattern. Lint before the
   fact-check: a rewrite can change a meaning, and the fact-check catches it.
3. Run the fact-check procedure in
   `<root>/com.github.copilot/agents/doc-fact-checker.agent.md` on tdd.md (it verifies
   every claim against the code) — delegated per `<root>/core/reviewers.md`.
   The first check reads the whole TDD. Keep each report the moment it
   returns, before any edit:
   `ses review record <ws> doc-fact-checker tdd --mode <mode> --doc <ws>/tdd.md <report>`.
   Resolve all findings, then re-check only what changed — the sections and
   findings `ses review changed <ws> <ws>/tdd.md` lists
   (`<root>/core/reviewers.md` "Re-checks"), recorded with `--scope "§…"` —
   until a report says PASS.
4. Write the TDD's **handoff summary** block now — after the fact-check
   fixes — and run `ses handoff check <ws>/tdd.md`; it must pass. The
   summary is outside the fact-check's fingerprint, so writing it needs no
   re-check.
5. `ses review require <ws> doc-fact-checker tdd` must pass. Present the
   TDD to the user for approval, starting from §1 and the summary: key
   decisions, traceability table, risks, how the fact-check ran (name a
   self-pass) — plus open
   ASSUMPTIONS.md entries for ratification (decision-protocol §4); promote
   design-shaping ones into the TDD. Iterate until approved — each revision
   (a scope-contract change included, per **Changes after approval**)
   updates the summary in the same edit and re-runs the prose lint and the
   handoff check. Revisions are not fact-checked one at a time: when you
   present them, name the sections not yet re-checked; step 6 re-checks
   them all at once (`<root>/core/reviewers.md` "Re-checks").
6. Once the user approves, re-check every section revised since the last
   report, as in step 3 — `ses review changed <ws> <ws>/tdd.md` lists them;
   no revision, no re-check. A finding goes back to the user as a fix to
   approve, on its own. Then `ses review require <ws> doc-fact-checker tdd`
   must pass — it fails when the TDD changed after its last fact-check, so
   no revision is approved unchecked. Record approval + date in the TDD
   header. Seal the evidence the TDD cites
   (`ses checkpoint seal <ws>` — the research
   and design probes under `evidence/`): from now on `ses checkpoint verify`
   reports any of it MISSING or ALTERED. Then record:
   `ses status set <ws> tech-design=approved --next "Run /grill."`
   (the
   adversarial completeness interrogation runs before any implementation
   planning).

## Changes after approval

Never edit an approved TDD silently: a change needs re-approval and a note
in the header. An amendment re-runs the §2 gates on what it changed: the
prose lint and the handoff summary, updated in the same edit, with
`ses handoff check` on each edit; then one fact-check re-check of every
section the amendment changed (`ses review changed`,
`<root>/core/reviewers.md` "Re-checks"), after its last edit — the user's
follow-up changes included — not one per edit. Then
`ses review require <ws> doc-fact-checker tdd` must pass, and the
re-approval is recorded:
`ses status set <ws> tech-design=approved --note "amended <date>: <what>"`.
Amendments follow **Writing** like the first draft.

A scope-contract change — a new contract version, before or after approval
— reaches the TDD through its own §2 traceability table. Amend only the
sections that table maps to the added, changed or removed S# and A# items,
plus the TDD §7 rows of those criteria, and re-check only those. A section the change does not
touch keeps its fact-check. Once each section still holds, bump the
summary's `Contract version` line and the header's Inputs line; both sit
outside the fingerprint.

## Fault tolerance

Write the TDD incrementally. On resume, diff the traceability table against
the scope contract to find unfinished sections. A change to an approved TDD
follows **Changes after approval**.
