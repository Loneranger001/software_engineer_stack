---
name: impl-plan
description: Terse implementation plan from the approved TDD - ordered commit-sized steps with their own verify and rollback, a test plan covering every criterion, deployment. Use after /grill.
argument-hint: "[task-id]"
---

# /impl-plan — executable implementation document

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Produce `<ws>/impl-doc.md`. /implement executes it literally, from a session
with no memory of this one.

## 0. Start

1. Gate: `ses status require <ws> tech-design=approved grill=done,waived`
   and `ses review current <ws> <ws>/tdd.md`. A user who skips the grill here
   is recorded first: `ses status set <ws> grill="waived by <who> <date>: <reason>"`.
2. `ses lessons impl-plan --ws <ws>`. Unknowns per
   `<root>/core/decision-protocol.md` — anything touching data, external
   contracts or scope is asked.
3. Read tdd.md in full and the contract summary.

**Style**: tables and fragments, no prose. Cite the TDD § that holds the
design; never restate it. Exact paths, objects, commands and test names.
"—" for none. No handoff summary; the writing standard does not apply.

## 1. Steps

Copy `<root>/templates/impl-doc.md` → `<ws>/impl-doc.md`. Decompose the TDD
into ordered, commit-sized steps:

- The system stays consistent between steps (DDL before code that needs it;
  compatible interface changes before caller updates); a step that leaves a
  temporary gap says so.
- Across repos: producer before consumer; the header states the window
  between deploys.
- Each row: one repo, the exact files (test files included — /implement
  touches only what a step names), the TDD §, its own Verify, its own
  Rollback.
- One task branch per changed repo, named per its rules (else its existing
  naming, else ask). Only repos the contract lists as changing get one.

## 2. Test plan

- Every TDD §7 row (A#, TS#, G#) maps to at least one T#.
- Use the repo's own tooling (`tooling:` lines from `ses repo-rules`); new
  tooling only with the user's agreement.
- Regression rows re-check each behaviour in TDD §6; DB changes get
  before/after queries.
- Each T# names its Test data and a concrete Expected value — never "pass".

## 3. Deployment and rollback

§4: exact commands per environment, each with its check. §5: whole-change
rollback with previous versions named — never "revert the change".

## 4. Gate

1. Self-check against `<root>/checklists/impl-plan.md`. `ses handoff check <ws>`
   and `ses impl-check <ws>` must pass (every named file is created by a step
   or exists; every step has its own Verify and Rollback; every row has a
   T#). A WORKSPACE warning means a test lives nowhere versioned — move it
   into the repo or tell the user why not.
2. Present in a few lines: steps per repo, branches, deploy order, coverage,
   and the open ASSUMPTIONS.md entries. Point to the file. Record approval
   in the header.
3. `ses status set <ws> impl-plan=approved --next "Run /implement."`
