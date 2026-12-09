---
name: deliver
description: Final gate of a full-pipeline task - scope audit, release notes, document conversion, unit-test workbook, branch push. Use when /implement is done.
argument-hint: "[task-id]"
---

# /deliver — audited, packaged handover

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

## 0. Start

1. Gate: `ses status require <ws> implement=done`.
2. `ses lessons deliver --ws <ws>`. Paths per `<root>/core/repo-resolution.md`.
   Delivery questions (formats, targets) are cheap — ask them.
3. A multi-repo change is one delivery: per-repo branches, one release note
   with the deploy order.

## 1. Scope audit (blocking)

1. Present every `open` ASSUMPTIONS.md entry for ratification.
2. Audit per `<root>/core/reviewers.md` (scope-auditor, target `delivery`),
   passing the workspace and each changed repo's path, `base.<repo>` and
   `branch.<repo>`.
3. `ses review require <ws> scope-auditor delivery` must pass. On a
   violation, remove the change (preferred), or get a written waiver or a
   contract version bump (which also bumps every document's summary
   version), then re-audit.

## 2. Consistency sweep

- tdd.md, impl-doc.md and fdd.md against the final diff. impl-doc.md takes
  inline `(updated at delivery: <reason>)` notes. tdd.md and fdd.md note the
  update in their header Status line and keep their summaries current;
  `ses handoff check <ws>` and `ses prose-lint` on both pass. Substantive
  divergence needs the user's ack.
- `ses coverage <ws>` must exit 0. For each row it reports, run the check
  now, or the user waives that row:
  `ses status field <ws> waiver.<ID> "by <who> <date>: <reason>"`. Never edit
  evidence to make a row pass.

## 3. Package

1. `<root>/templates/release-notes.md` → `<ws>/release-notes.md`;
   `ses prose-lint <ws>/release-notes.md` passes. Waived rows go under Known
   limitations.
2. Ask for formats unless `ses status get <ws> formats` answers it, record
   them, and convert tdd.md, fdd.md and the release notes with
   `ses md2docx | ses md2pdf | ses md2confluence` into `<ws>/deliverables/`.
   Check each file is non-empty.
3. `ses ut-workbook <ws>` (`--ods` when formats names it). Exit 3 is handled
   per `<root>/skills/unit-test-results/SKILL.md` §2.
4. Push each `branch.<repo>` from its worktree
   (`git -C <wt> push -u origin <branch>`, retrying on network errors), then
   `ses worktree remove <ws> <repo-name>`. Nothing from `work/` is ever
   pushed. No PR or merge unless the user asks.

## 4. Close

1. Self-check against `<root>/checklists/deliver.md`.
2. Report what was delivered, where, the evidence summary, and the PARKED.md
   follow-ups.
3. `ses status set <ws> deliver=done --next "Run /retro."` and suggest /retro.

Every step is idempotent; on resume, check which artifacts exist (audit
report, release notes, deliverables, remote branches).
