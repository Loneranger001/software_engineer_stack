---
name: research
description: Investigate the codebase (every repo) and external sources for an approved scope and write source-referenced research notes. Use after /intake, before /tech-design.
argument-hint: "[task-id]"
---

# /research — source-referenced investigation

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Produce `<ws>/research-notes.md`: everything /tech-design needs, every
finding traceable to a source.

## 0. Start

1. Locate `<ws>` (the given task id, else the one whose next action is
   /research, else ask). Gate: `ses status require <ws> intake=approved`.
2. `ses lessons research --ws <ws>`. Paths and repos per
   `<root>/core/repo-resolution.md`; unknowns per
   `<root>/core/decision-protocol.md` — this is the stage where checkable
   facts get checked.
3. Read the contract's summary (`ses handoff show <ws>/scope-contract.md`),
   its "Interfaces & objects expected to change" table and its Business
   terms table. Research serves the in-scope items; adjacent findings go to
   PARKED.md.
4. Run `ses repo-rules <repo>` for every repo in the repo set and record what
   it lists.

## 1. Codebase

1. **Read** every named object in full: PL/SQL spec and body, SQL/DDL, KSH,
   Python. Code over names and comments.
2. **Call graph, both directions, every repo**:
   `ses search --ws <ws> --ref mainline --save <ws>/evidence/research-search-<term>.txt -- <patterns>`.
   Paste its per-repo rows into the Cross-repo search record, then open only
   the files that matter (`git -C <repo> grep -n -e <pattern> -- <path>`).
3. **Data model**: columns, constraints, indexes, and row volumes where
   `$SES_DB_CONN` is reachable — queries through
   `ses-capture <ws>/evidence research-<name> -- <command>`.
4. **Repo rules** that bind this change; two rules files that disagree are a
   question.
5. **Terms**: ground every `research target` term in every repo — tables,
   key columns, state values, the code that implements its verbs. Same
   meaning everywhere → write it to the glossary
   (`<root>/templates/domain-glossary.md`, marked `from-code`). Different
   per repo → the notes' Business terms table only. Business meaning the
   code can't prove stays a question.

Every finding carries `<repo>:<path>:<line>`, the query, or the URL. An
inference is labelled `INFERRED` with its evidence and a question to
confirm it.

## 2. External research

Where the task needs approaches or platform behaviour (Oracle, ksh, Python
libraries), use authoritative sources matching the repo's versions; record
URLs.

## 3. Options and risks

Sketch 2–3 options with pros and cons from the findings and recommend one
(/tech-design decides). Record risks: volumes, concurrent jobs, fragile
callers.

## 4. Write up and gate

1. Fill `<root>/templates/research-notes.md` → `<ws>/research-notes.md`,
   section by section (an interrupted run resumes at the first empty one).
2. Batch open questions to the user; blocking ones are answered before
   /tech-design.
3. Write the handoff summary last; `ses handoff check <ws>/research-notes.md`
   must pass.
4. `ses status set <ws> research=done --next "Run /tech-design."`
