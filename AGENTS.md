# software-engineer-stack

An end-to-end software engineering lifecycle framework for PL/SQL, SQL, KSH,
and Python codebases: brief → research → technical design → implementation
plan → verified code → audited delivery, plus fast paths for change requests
and documentation, packaged as a GitHub Copilot plugin. Full docs: README.md.

## How any agent uses it

1. Every framework script runs as `ses <command>` (`ses help` lists them);
   every framework file is `<root>/…`, where `<root>` is what `ses root`
   prints. Without `ses` on PATH, run `bin/ses` from the plugin folder.
   Never guess a path.
2. Shared rules, each stated once: `<root>/core/decision-protocol.md`
   (unknowns), `<root>/core/repo-resolution.md` (where files are read and
   written; repo rules), `<root>/core/reviewers.md` (running and gating
   reviewers).
3. Each stage is a self-contained skill. Execute the one matching the task:

| Command | Purpose | Instructions |
|---|---|---|
| `/change-request` | Fast path for a small change to an existing interface. | `skills/change-request/SKILL.md` |
| `/deliver` | Scope audit, evidence bundle, release notes, document conversion, branch push. | `skills/deliver/SKILL.md` |
| `/document` | How-to, KB article, or understanding document, verified against the code. | `skills/document/SKILL.md` |
| `/func-design` | Functional design document — what, when, which business rules; no code. | `skills/func-design/SKILL.md` |
| `/grill` | Adversarial interrogation of the TDD before the implementation document. | `skills/grill/SKILL.md` |
| `/impl-plan` | Implementation document from the approved TDD. | `skills/impl-plan/SKILL.md` |
| `/implement` | Execute the impl doc step by step, verified and checkpoint-committed. | `skills/implement/SKILL.md` |
| `/intake` | Start a task from a solution design document or requirement brief. | `skills/intake/SKILL.md` |
| `/meeting-minutes` | Structured minutes from notes or a transcript. | `skills/meeting-minutes/SKILL.md` |
| `/research` | Source-referenced investigation of the codebase and external sources. | `skills/research/SKILL.md` |
| `/retro` | Capture lessons and propose framework improvements. | `skills/retro/SKILL.md` |
| `/tech-design` | Technical design document with full traceability. | `skills/tech-design/SKILL.md` |
| `/understand` | Code-verified working understanding of an existing interface. | `skills/understand/SKILL.md` |
| `/unit-test-results` | Unit-test results workbook (XLSX/ODS) rendered from the task's evidence. | `skills/unit-test-results/SKILL.md` |
| `/verify-code` | Run PL/SQL, SQL, KSH, or Python against live dev environments. | `skills/verify-code/SKILL.md` |

4. Task state lives in `work/<task-id>/` and never goes into git. Gates are
   set and checked only with `ses status`; the scripts enforce what the
   skills describe.
5. Framework changes: edit the canonical files (nothing is generated); a
   release bumps `version` in `plugin.json`. CI and `.githooks/pre-commit`
   run `scripts/check_knowledge.py` and the tests in `tests/`. State each
   rule once, where it belongs — in `core/` if shared, in the skill if not —
   and reference it elsewhere; checklists hold only judgment a script can't
   check.
