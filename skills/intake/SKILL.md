---
name: intake
description: Start a task from a requirement brief or solution design document - create the task workspace and draft a scope contract for the user's approval. Use when a new brief, SDD or work request arrives.
argument-hint: <path-to-brief-or-pasted-requirements> [task-id]
---

# /intake — brief to approved scope contract

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Output: a workspace holding a scope contract the user has explicitly
approved. Nothing downstream starts before that.

## 0. Start

1. Paths and repos per `<root>/core/repo-resolution.md`; unknowns per
   `<root>/core/decision-protocol.md`.
2. Ask for a task id if none was given. Create the workspace:
   `ses new-task <task-id> auto full <work-repo> <repo-set>` — confirm the
   repo set and the mainlines it prints with the user. If the workspace
   exists, resume from `ses status show <ws>`.
3. `ses lessons intake --ws <ws>` — apply what it prints.

## 1. Ingest the brief

Store it as `<ws>/brief.md` (docx/pdf via `pandoc -t markdown`; if that
fails, ask the user to paste it). Read all of it.

## 2. Extract requirements

- Classify every statement that implies work: in-scope item, exclusion,
  constraint, or open question. Nothing silently dropped; nothing invented —
  improvements you spot become questions.
- Ambiguity becomes a question, asked in one batch (through the harness's
  ask-user tool where it has one).
- **Terms**: list the business terms the brief leans on and look each up in
  `<workspace-root>/work/domain-glossary.md`. Known → link its entry;
  unknown → `research target`. A term the brief uses differently from its
  entry is always a question.
- First scan for the objects the brief names, across every repo
  (`ses search --ws <ws> --ref mainline -- <names>`), to fill "Interfaces &
  objects expected to change", one row per repo.
- Fill the Repos table (analyzed, may change, excluded with reason) and run
  `ses repo-rules <repo>` for each repo expected to change.

## 3. Draft the contract

1. Copy `<root>/templates/scope-contract.md` → `<ws>/scope-contract.md` and
   fill every section. Each in-scope item is checkable and has at least one
   acceptance criterion saying how it is verified.
2. Self-check against `<root>/checklists/intake.md`.
3. Write the handoff summary last; `ses handoff check <ws>/scope-contract.md`
   must pass.

## 4. Approval gate

Present the summary, the exclusions, the acceptance criteria, the open
questions and the open ASSUMPTIONS.md entries. Ask: "Approve this scope
contract? Work will be limited to exactly this." Revise until approved, with
the summary and `ses handoff check` kept current. Record approver, date and
version 1 in the contract, then:
`ses status set <ws> intake=approved --note "by <who>, contract v1" --next "Run /research."`

## Scope changes after approval

Never overwrite an approved contract. A change bumps the version with the
user's approval, adds a History row, and updates the summary. It reaches
later documents only through their traceability: /research adds findings
for the changed S#/A# items, and the FDD and TDD amend, re-check and
re-approve only the sections that trace to them. Each document then bumps
its summary's `Contract version` line; `ses handoff check <ws>` flags any
still on the old one.
