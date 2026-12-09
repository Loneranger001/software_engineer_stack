---
name: understand
description: Code-verified working model of an existing interface, batch job, API, pipeline, report or component - trigger, data, dependencies both ways, failure and recovery - traced into a task workspace, explained in layers, then Q&A. Slash command only; a passing question about code is answered directly.
argument-hint: "<interface/integration name, entry point, or question about it>"
disable-model-invocation: true
---

# /understand — a working model of an existing interface

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

The deliverable is understanding, not a document. What is learned lands in
`<ws>/interface-map.md`, which /document, /change-request, /research and
/func-design reuse. Explain what the code DOES, not what anyone believes.

## 0. Start

Run only when the user invoked /understand or asked for it by name. Loaded
for a passing question instead, answer it directly and offer /understand for
the full, recorded trace — don't create a workspace.

1. Paths and repos per `<root>/core/repo-resolution.md` (from a parent
   folder, ask which repo the interface lives in); create or resume:
   `ses new-task <task-id> auto understand <work-repo> <repo-set>`. If a map
   of this interface already exists (`<workspace-root>/work/*/interface-map.md`),
   offer to refresh it — check its commit first.
2. Record the target and what the user wants to learn:
   `ses status field <ws> intent "<target — goal>"`. A specific question
   focuses the depth; it does not skip the trace.
3. `ses lessons understand --ws <ws>`. Read the glossary and the rules
   `ses repo-rules <work-repo>` lists — never re-ask what they settle.
   Unknowns per `<root>/core/decision-protocol.md`.

## 1. Locate and classify

1. Find the real entry points (scheduler entries, wrappers, package specs,
   config). Several candidates → confirm which one with the user.
2. Classify: batch job | online/API | data pipeline | report/extract |
   library — with the emphasis map in `<root>/templates/understanding-doc.md`.
3. Start interface-map.md from `<root>/templates/interface-map.md`; fill the
   identity section. `ses status set <ws> classify=done`.

## 2. Trace one real flow

Follow the main path from trigger to final effect, each hop as
`<repo>:<path>:<line>`, error paths included (how failure surfaces, what is
left behind, how it restarts). Where reachable, run read-only checks and
capture them in `evidence/` — never anything with side effects on shared
data. Build the fact table as you go. Inferences are labelled `INFERRED`;
the code wins over names and comments. `ses status set <ws> trace=done`.

## 3. Map dependencies

Upstream (feeds, schedules, callers, config), downstream (consumers of its
outputs, names, tables), associated objects — searched in every repo with
`ses search --ws <ws> --ref mainline -- <patterns>`, rows kept. Group
diagram nodes by repo; diagram and tables agree both ways.
`ses status set <ws> map=done`.

## 4–6. Explain, Q&A, close

At `map=done`, read `<root>/skills/understand/explain.md` and follow it.
