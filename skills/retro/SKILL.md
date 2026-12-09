---
name: retro
description: After delivery, capture tagged lessons and propose framework edits for the user's approval. Use after /deliver, or when a notable lesson surfaces.
argument-hint: "[task-id]"
---

# /retro — the framework learns from the task

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

## 1. Gather

Read `ses status show <ws>`, each task branch's commits
(`git -C <repo> log --format='%h %ad %s' --date=short <base>..<branch>`),
the stage documents' History and amendment notes, PARKED.md, ASSUMPTIONS.md
(corrected entries = over-confidence), grill-log rows with an "Upstream
miss", and the evidence summaries (failed-then-fixed is a lesson). Ask the
user 2–3 pointed questions in one batch: what cost the most time, what the
framework got wrong, what almost shipped wrong.

## 2. Lessons

A lesson is actionable next time. Good: "pkg_batch callers include cron
entries under ops-repo/schedules — grep there too (missed in PROJ-123)".
Bad: "impact analysis was hard".

Append with `ses lessons --add '<line>'` (it checks the format and writes to
`${SES_HOME:-~/.ses}/lessons.md`, outside every install):

```markdown
- [YYYY-MM-DD] [stage:<stage>] [lang:<plsql|sql|ksh|python|->] [repo:<name|->] <lesson> (task <id>)
```

- Append-only; tag precisely — the tags are the filter.
- A lesson every user should get is proposed for the framework checkout's
  `knowledge/lessons.md`, like a §3 edit.
- A repo-specific coding rule belongs in that repo's rules files: propose
  the exact text for the team to commit; never edit them.
- Term resolutions that hold in every repo go to
  `<workspace-root>/work/domain-glossary.md` as `user-confirmed`.

## 3. Framework improvements (user-gated)

Where a lesson generalises, propose the actual diff — a checklist line, a
template section, a skill instruction, a standard — with the lesson behind
it. Apply only what the user approves, and only in the user's framework
checkout: a git working tree outside every plugin cache (`~/.copilot/`,
`~/.claude/plugins/`, `~/.codex/`), else ask for its path. No checkout →
write `<ws>/deliverables/framework-edits.patch` and tell the user.

In the checkout, one commit holds the edit and its entry under "Applied
changes" in `knowledge/decisions.md`, naming every edited file by its
repo-root path in backticks:
`- [YYYY-MM-DD] <change> in `skills/<x>/SKILL.md` — motivated by <lesson> (task <id>)`.
Bump `version` in `plugin.json` when the edit should reach installs. Then
`python3 scripts/check_knowledge.py` and `python3 -m unittest discover -s tests`
must pass.

## 4. Curation

Past ~100 lessons, or on contradictions, propose a pass: merge duplicates,
promote perennial lessons into checklists or templates, archive stale ones
to `lessons-archive.md`. Always show the user the diff.

## 5. Close

Full and change-request pipelines: `ses status set <ws> retro=done`. Others:
`ses status next <ws> "Retro done <date>."` Summarise lessons recorded and
edits applied or declined.
