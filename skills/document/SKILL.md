---
name: document
description: How-to, KB article or understanding document for existing functionality - verified against the code, fact-checked, converted to Word/PDF/Confluence. Use when the user asks to document something that exists.
argument-hint: <howto|kb-article|understanding-doc> <interface/component/topic>
---

# /document — code-verified documentation

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

`analyze → draft → fact-check → deliver`. Document what the code DOES, not
what anyone believes it does.

## 0. Start

1. Doc type, if not given ask: **howto** (a procedure), **kb-article** (a
   recurring question), **understanding-doc** (how a component works) — each
   has its template in `<root>/templates/`.
2. Paths and repos per `<root>/core/repo-resolution.md`; create or resume
   the workspace: `ses new-task <task-id> auto document <work-repo> <repo-set>`.
   Record `ses status field <ws> doc-type <type>`,
   `ses status field <ws> target "<target>"`, and the scope agreed with the
   user in two sentences (`ses status field <ws> doc-scope "..."`).
3. `ses lessons document --ws <ws>`. Unknowns per
   `<root>/core/decision-protocol.md`: a claim you can't verify is labelled,
   never guessed.

## 1. Analyze

1. Read the target completely and trace one real flow end to end. Start
   from an /understand interface map if one exists
   (`<workspace-root>/work/*/interface-map.md`; check its commit).
2. Understanding doc: classify the interface type first — the template sets
   the emphasis per type. A format the repo rules prescribe wins.
3. Map dependencies both directions with
   `ses search --ws <ws> --ref mainline -- <patterns>` and keep its rows;
   draw the map in mermaid so diagram and tables agree both ways.
4. Where safe and reachable, run things (queries, `--help`, dry runs) and
   capture the output in `evidence/`. Howto steps you could not execute are
   marked `⚠ UNVERIFIED`.
5. Build the fact table (claim → source) as you go; it becomes the doc's
   verification section and the resume point.
6. `ses status set <ws> analyze=done`.

## 2. Draft

Fill the template into `<ws>/<doc-name>.md` for the stated audience, short
answer first, to `<root>/standards/writing.md`. Every behavioural statement
traces to the fact table. `ses prose-lint <ws>/<doc-name>.md` and fix every
finding. `ses status set <ws> draft=done`.

## 3. Fact-check

Per `<root>/core/reviewers.md` (doc-fact-checker, target = doc type,
`--doc <ws>/<doc-name>.md`) until a report passes;
`ses review require <ws> doc-fact-checker <doc-type>` must pass. Tell the
user how it ran. `ses status set <ws> fact-check=done`.

## 4. Deliver

Edits since the check get one scoped re-check first. Ask for formats unless
`ses status get <ws> formats` answers it; convert with
`ses md2docx | ses md2pdf | ses md2confluence` into `<ws>/deliverables/`.
Present it with any `⚠ UNVERIFIED` steps and open questions.
`ses status set <ws> deliver=done`.
