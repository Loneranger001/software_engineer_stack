---
name: tech-design
description: Technical design document (TDD) from the approved scope and research - traceable to every requirement, fact-checked against the code, user-approved. Use after /research.
argument-hint: "[task-id]"
---

# /tech-design — traceable technical design document

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Produce `<ws>/tdd.md` and get it approved. It is one document for people and
agents: the user approves it; /grill and /impl-plan work from it.

## 0. Start

1. Gate: `ses status require <ws> research=done`.
2. `ses lessons tech-design --ws <ws>`. Paths per
   `<root>/core/repo-resolution.md`; unknowns per
   `<root>/core/decision-protocol.md`.
3. Read scope-contract.md in full (traceability covers every S# and A#) and
   the research summary (`ses handoff show <ws>/research-notes.md`), opening
   a section when designing what it concerns. If `ses handoff check` reports
   research on an older contract version, send the user back to /research.
4. **Approved FDD** (`ses status get <ws> fdd`): `ses review current <ws> <ws>/fdd.md`
   must pass; read its summary. The TDD realises it: every FR# joins §2,
   every TS# is named in a §7 row, its BR# and EX# are honoured, its deferred
   questions become §11 risks. A design that must depart from it goes back
   to the user as an FDD amendment first.

## 1. Design

1. Copy `<root>/templates/tdd.md` → `<ws>/tdd.md`. Fill §2 traceability
   first: an item with no home means the design is incomplete.
2. Pick the option from research and justify it in §10.
3. Design each component to the rules of the repo it lands in (`ses repo-rules`).
4. Draw the as-is and to-be flows from the research call graph, never from
   memory.
5. Data changes carry migration, backfill and rollback.
6. §6 names the repo of every affected caller. "No callers affected" needs
   the search across every repo; callers in repos this task won't change
   say how they keep working.
7. §1 lists the business terms relied on: a global term with its glossary
   `Meaning` line verbatim; a repo-specific one defined for its repo.

Design nothing that maps to an exclusion or to no scope item; if the design
needs it, ask for a contract version bump.

**Writing** — `<root>/standards/writing.md`. Write about the system, never
about how the design was made. §1 alone tells a reader the approach, the
main risk and what to decide. Signatures, pseudocode and DDL go in code
blocks; IDs go in brackets after the words.

**Accuracy** — claims about existing behaviour carry `<repo>:<path>:<line>`
(copied from research, never citing research-notes.md itself) or
`(decision: <role>, <date>)`. Signatures match the real specs.

## 2. Gates

1. Self-check against `<root>/checklists/tech-design.md`.
2. `ses prose-lint <ws>/tdd.md` — fix by rewriting the sentence. Lint
   before the fact-check: a rewrite can change a meaning.
3. Fact-check per `<root>/core/reviewers.md` (doc-fact-checker, target
   `tdd`, `--doc <ws>/tdd.md`) until a report passes.
4. Write the handoff summary; `ses handoff check <ws>/tdd.md` must pass.
5. Present §1, the summary, the traceability table, the risks, how the
   fact-check ran, and the open ASSUMPTIONS.md entries. Revise until
   approved, keeping summary and lint current; revisions are re-checked
   once, after the user approves.
6. `ses review require <ws> doc-fact-checker tdd` must pass. Record the
   approval in the header, seal the evidence the TDD cites
   (`ses checkpoint seal <ws>`), then
   `ses status set <ws> tech-design=approved --next "Run /grill."`

## Changes after approval

Never edit an approved TDD silently. An amendment keeps the summary, lint
and handoff check current on each edit, gets one scoped re-check after its
last edit, passes `ses review require <ws> doc-fact-checker tdd`, and is
re-approved:
`ses status set <ws> tech-design=approved --note "amended <date>: <what>"`.
A contract change amends only the sections §2 maps to the changed S#/A#
items, plus their §7 rows.
