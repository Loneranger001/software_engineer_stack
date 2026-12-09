# Software Engineer Stack

A **GitHub Copilot** plugin for the software engineering lifecycle on **PL/SQL, SQL, KSH and Python** codebases: a requirement brief becomes a researched, designed, implemented, verified and packaged delivery — with scope held by an approved contract, every claim sourced, every test result recorded, and every gate checked by a script rather than by eye.

## The lifecycle

```mermaid
flowchart LR
    A[/intake/] -->|contract approved| B[/research/]
    B --> C[/tech-design/]
    B -.optional.-> FD[/func-design/]
    FD -->|FDD approved| C
    C -->|TDD approved| G[/grill/]
    G --> D[/impl-plan/]
    D -->|impl doc approved| E[/implement/]
    E --> F[/deliver/]
    F --> R[/retro/]
    CR[/change-request/] -.fast path.-> R
    UND[/understand/] -.feeds.-> DOC[/document/]
```

| Command | What it does | Gate |
|---|---|---|
| `/intake <brief>` | Brief → requirements → **scope contract** | You approve the contract |
| `/research` | Codebase and external investigation; every finding sourced | Checklist |
| `/func-design` | Optional functional design (what, when, which rules — no code); forward, as-built, or for a built change | You approve the FDD |
| `/tech-design` | Technical design, traceable to the contract, fact-checked | You approve the TDD |
| `/grill` | Adversarial edge-case interrogation of the TDD | Zero open questions |
| `/impl-plan` | Terse, agent-only plan: steps, tests, deploy, rollback | You approve the impl doc |
| `/implement` | Execute step by step in a worktree, verified and checkpoint-committed | Code review + recorded PASS |
| `/deliver` | Scope audit, release notes, conversions, UT workbook, push | Scope auditor passes |
| `/change-request` | Fast path for a small change in one repo | Inline approvals |
| `/understand` | Code-verified model of an existing interface, then Q&A (slash command only) | — |
| `/document` | How-to, KB article or understanding doc, fact-checked | Fact-checker passes |
| `/verify-code` | Run code against dev (static fallback otherwise) | — |
| `/unit-test-results` | Unit-test workbook (XLSX/ODS) rendered from the evidence | Every test case complete |
| `/retro` | Lessons and proposed framework edits | You approve edits |
| `/meeting-minutes` | Structured minutes from notes or a transcript | — |

Walkthrough of a whole task: [docs/walkthrough.md](docs/walkthrough.md).

## Install

1. **Prerequisites:** `python3` (3.9+), `git`, a POSIX shell, and the Copilot CLI, the Copilot app, or VS Code with Copilot. Optional: `pandoc` (+ a PDF engine such as `pip install weasyprint`, + `npm i -g @mermaid-js/mermaid-cli` for diagrams) for Word/PDF/Confluence; LibreOffice for ODS; `sqlplus` or SQLcl for live SQL verification.
2. **Install:**
   ```sh
   copilot plugin marketplace add Loneranger001/software_engineer_stack
   copilot plugin install ses@se-stack
   ```
   Or run the same two as `/plugin marketplace add …` and `/plugin install …` in a Copilot chat. VS Code: enable `chat.plugins.enabled`; it picks up CLI installs (`~/.copilot/installed-plugins/`).
3. **Check:** `copilot skill list` shows the 15 skills; `/agent` lists the three reviewers. Plugin skills and agents carry the plugin's prefix — `/ses:intake`, `ses:code-reviewer` — which this README drops for short.
4. **Put `ses` and `ses-capture` on PATH** (recommended — Copilot doesn't put plugin executables on PATH, and without this every call is a long `python3 …/bin/ses` path that no approval rule can match):
   `ln -sf ~/.copilot/installed-plugins/se-stack/ses/bin/ses* ~/.local/bin/`
5. Export the environment variables below in your shell profile, then restart Copilot / VS Code.

Nothing is installed per work repo. Update with `copilot plugin update ses` (VS Code: **Chat: Update Plugins**).

**Upgrading from 0.19 or earlier**, where the plugin was named `software-engineer-stack`: `copilot plugin uninstall software-engineer-stack`, `copilot plugin marketplace update se-stack`, install `ses@se-stack` as above, and redo the link in step 4. Task workspaces carry over unchanged.

| Variable | Used for |
|---|---|
| `SES_DB_CONN` | SQL*Plus/SQLcl connect string for the dev schema (password via wallet or prompt) |
| `SES_KSH_HOST` | Optional `user@host` for running KSH over ssh |
| `SES_PY` | The work repo's Python interpreter |
| `SES_WORKSPACE_ROOT` | Only to put task workspaces somewhere other than the folder holding your repos |
| `SES_REDACT_VARS` | Extra secret variables for `ses-capture` to redact (credential-looking ones are redacted already) |

Without the verification variables, `/verify-code` falls back to static checks and says so.

## How it works

**`ses`** (`bin/ses`) is the one command skills use; `ses help` lists its subcommands. Skills never construct paths: framework files are `<root>/…`, where `<root>` is what `ses root` prints.

**Workspaces.** Each task lives in `work/<task-id>/` — beside your repos in a multi-repo folder, inside the repo when it stands alone. It never goes into git: `ses new-task` adds it to the clone's local `.git/info/exclude`, commits stage files by name, and `ses checkpoint verify --delivery` fails if a workspace file reaches a task branch.

```
work/PROJ-123/
├── STATUS.md            repos, one line per stage gate, next action — set only through `ses status`
├── brief.md, scope-contract.md, research-notes.md, fdd.md, tdd.md, grill-log.md, impl-doc.md
├── ASSUMPTIONS.md       proceed-and-log decisions awaiting ratification
├── PARKED.md            out-of-scope findings, never acted on
├── evidence/            run summaries (raw logs in evidence/raw/)
├── reviews/             every reviewer report, with how it ran
├── wt/<repo>/           the task branch's own git worktree
└── deliverables/        converted documents, the unit-test workbook
```

**Gates are scripts.** `ses status require <ws> <stage>=<state>` exits 3 when a gate isn't met; skills stop on it. Reviews are kept (`ses review record`) and gated (`ses review require`); a fact-check gate also fails when the document changed after the check.

**Multi-repo by design.** Analysis searches every repo in the workspace at its own mainline (`ses search --ref mainline`), with no-hit repos recorded; writing is confined to the repos the contract names, each in its own worktree. Each repo's own rules (its `AGENTS.md` and the files it links to, via `ses repo-rules`) beat the framework's `standards/`. Details: [core/repo-resolution.md](core/repo-resolution.md).

**Evidence is hashed into git.** Each `/implement` step is one commit ending in `Evidence-SHA256:` lines (`ses checkpoint trailer`); `ses checkpoint verify` catches missing or edited evidence, and `ses checkpoint resume` makes a crashed session resumable without silently folding half-done work into a commit.

**Verified means a recorded PASS.** `ses coverage <ws>` walks every acceptance row (TDD §7: contract A#, FDD TS#, grill G#) → its test → the latest recorded result, counted only when its evidence is committed and its expected value has an independent source. Anything else is reported; you run it or waive that row explicitly.

**Handoff summaries.** The contract, research notes, FDD and TDD open with a ≤40-line summary that later stages read instead of the whole document; `ses handoff check` keeps each complete and on the current contract version.

**When the agent doesn't know**, it follows [core/decision-protocol.md](core/decision-protocol.md): check what can be checked; proceed and log only narrow, reversible, in-scope calls; ask about everything else. Every gate presents the open assumptions for ratification.

**Self-improving.** `/retro` appends tagged lessons to `~/.ses/lessons.md` (outside the install); each skill loads only the ones matching its stage, languages and repos (`ses lessons`). Framework edits it proposes are applied only with your approval, in your framework checkout.

## Using it in Copilot

**Harness.** Run it in the Copilot harness: the Copilot CLI, the Copilot app, or VS Code with the session target set to **Copilot**. They share one runtime and read the same plugin and files, so a task started in one continues in another, and a VS Code session keeps running after its window closes. VS Code's Local harness is deprecated (removed by February 2027), has no Fusion, and is untested here. The **Cloud** target (the cloud agent) checks out one repo and starts fresh each run, so the workspace doesn't outlive the session — run lifecycle tasks locally.

**Fusion.** Copilot Fusion picks the models for each prompt at the effort level you choose. The framework suits it: gates, coverage, evidence hashes and handoff checks are scripts, so no model can skip a gate — routing changes only the quality of what reaches it. What to do about the rest:
- *Choose the effort per stage.* Standard for /understand, /document, /meeting-minutes and small change requests; High (Pro+ and up) for /tech-design, /grill, /impl-plan and /func-design. In the CLI: `copilot --model fusion`, and `copilot config fusionTier high` (or the `/model` picker). Routing reads your prompt, not the repo, so give the stage a line of context — `/tech-design ABC-12: two repos, the batch restart is the hard part` — not a bare command.
- *Pin a model for /implement and /verify-code.* Fusion can discard a draft and escalate without undoing what the draft did, and here a draft runs SQL on the dev schema and makes checkpoint commits. Skills check the workspace and git before redoing a step, and you approve every `ses-capture`, but a fixed model (`/model <name>`) removes the case.
- *Expect earlier compaction.* Fusion reports the smallest context window among its models. Skills re-read themselves after a compaction and stages hand off through ≤40-line summaries, so nothing is lost; one session per gate keeps it rare.
- *Fusion's critique isn't a review.* It improves an answer; it doesn't check it against the contract or record a verdict, so the reviewer gates still run. Fusion doesn't start subagents — reviewers run as ordinary ones.

**Cost.** AI credits are billed by tokens at each model's rate (under Fusion, every model it uses), so the bill follows context, not prompts. The framework keeps context small on purpose — handoff summaries instead of whole documents, scripts instead of reasoning for mechanical checks, short skill descriptions — so don't paste documents into chat that a stage would read anyway. Cap a CLI session with `--max-ai-credits <n>` (or `/limits`); reviewers count against it. `chat.subagents.showCreditUsage` shows what reviewers cost in VS Code.

**Approvals.** A stage runs dozens of `ses` commands; with `ses` on PATH, auto-approve them. Evidence capture is deliberately a separate command, `ses-capture` — it runs whatever follows `--` (SQL*Plus, ssh, the code under test) — so it keeps asking, as does `git push`. Don't use Allow all or Autopilot for lifecycle tasks.

```sh
copilot --allow-tool 'shell(ses)'    # matches the command name: ses-capture and git push still ask
```

```jsonc
// VS Code User settings.json (not Workspace)
"chat.tools.terminal.autoApprove": {
  "/^ses\\s/": true
}
```

With the agent sandbox on, `ses-capture` (network to the dev DB or ssh host) and `/retro` (writes `~/.ses/lessons.md`) need Allow Outside Sandbox, and the folder holding your repos must be the open workspace so `work/` is inside it.

**Sessions.** The harness owns the conversation (`copilot --resume`, the session list in VS Code or the app); the workspace owns the task. Any stage resumes in a new session from STATUS.md, the handoff summaries and, for `/implement`, the checkpoint commits. Start a new session before `/grill` and `/impl-plan`, so the session that wrote a document isn't the one judging it.

**Reviewers** are Copilot custom agents with read-only tools (`read`, `search`, `execute`). A stage delegates to them as subagents; where it can't, it says so before falling back to a self-pass, and you can run the reviewer yourself in a separate session (`/agent`, or the agent picker in VS Code). To run reviewers on a model of your choosing — say, a different family from the one writing the code — set it per agent with `/subagents` in the CLI.

**Troubleshooting.**
- *A skill appears twice, or the wrong one runs* — the plugin is installed twice (`copilot plugin list`; uninstall one), or a personal or repo skill has the same name (the first one Copilot finds wins); remove or rename it.
- *No skills, reviewers or Fusion in VS Code* — the session is on the Local harness; set the session target to Copilot.
- *Old `.github/` adapter files in a work repo* (marked `generated by software-engineer-stack scripts/build_copilot.py`, from versions up to 0.6) — delete them; `ses repo-rules` and `ses review-diff` skip them meanwhile.
- *A stage stops on exit 3* — a gate isn't met; `ses status show <ws>` says which and what's next.

## Deliverables

```sh
ses md2docx work/PROJ-123/tdd.md      # → deliverables/tdd.docx   (also md2pdf, md2confluence)
ses ut-workbook work/PROJ-123         # → deliverables/PROJ-123-unit-test-results.xlsx (--ods too)
```

Mermaid diagrams render as images when `mmdc` is installed; otherwise each conversion warns. The unit-test workbook is rendered from the hashed evidence — one Summary row per test linked to a sheet of its captured data, checked fields coloured — never typed in; see [skills/unit-test-results/SKILL.md](skills/unit-test-results/SKILL.md).

## Repository layout

```
bin/ses                      dispatcher for every framework script
skills/<name>/SKILL.md       one per command — harness-neutral
core/                        decision-protocol.md, repo-resolution.md, reviewers.md
com.github.copilot/agents/   the three read-only reviewers
templates/  checklists/      document templates; per-stage judgment checks
standards/                   per-language defaults; writing.md for documents people read
scripts/                     what `ses` runs
knowledge/                   shipped lessons; decisions.md (framework decision log)
tests/                       unittest suite (CI and pre-commit)
examples/                    sample repo, brief and task workspace
plugin.json, .github/plugin/marketplace.json   Copilot plugin manifest and marketplace
```

## Working on the framework

Install from your clone (`copilot plugin marketplace add ~/src/software_engineer_stack`, then the same install) and the CLI loads it live; in VS Code use **Chat: Install Plugin from Source** with the clone's folder. Enable the checks once per clone with `git config core.hooksPath .githooks`. Bump `version` in `plugin.json` to release. CI and the hook run:

```sh
python3 -m unittest discover -s tests   # scripts, ses, skill wiring, examples
python3 scripts/check_knowledge.py      # decisions log entries match real commits; lesson format
```

End-to-end dry run (static fallback, no DB needed): `cd examples/sample-repo`, start Copilot, `/intake ../sample-brief.md DEMO-1`, and walk the pipeline.

Claude Code and Codex packaging was removed in 0.20.0; the skills stay harness-neutral, and the old manifests are in git history.
