# Q&A — design decisions and how-tos

Questions asked (and answered) while this framework was designed and built.
Each answer is condensed; the linked file is authoritative.

## 1. What happens when the agent hits something it doesn't know — ~90% confident vs genuinely unknown?

Governed by the shared [decision protocol](../core/decision-protocol.md), which every skill loads. Three outcomes:

- **Check it** — anything answerable by reading code / running a query MUST be checked; confidence estimates are reserved for genuine judgment calls.
- **Proceed + log** — only when ALL hold: ~90%+ confidence with citable basis, cheaply reversible, inside the scope contract, no dangerous surface (data changes, external contracts, prod). Recorded in the workspace `ASSUMPTIONS.md` with basis, impact-if-wrong, and reversal step.
- **Stop and ask** — everything else, *regardless of confidence* (a 95%-confident guess about a DELETE predicate still stops). Blocking questions ask immediately; the rest batch at stage boundaries.

Every approval gate ratifies open assumptions; the scope auditor blocks delivery on unratified ones; `/retro` uses corrected assumptions as calibration feedback.

## 2. Which harnesses does the framework support?

It ships as a **GitHub Copilot plugin** — the Copilot CLI and VS Code's Copilot harness, from one install (README → Installation). The skills themselves are harness-neutral: instructions never name a harness-specific path (every script runs as `ses <command>`, every framework file is `<root>/…`, #6, #12), and reviewers run apart from the authoring session per `core/reviewers.md` (custom agent, else subagent, else a fresh pass). Claude Code and Codex packaging was built and tested, then parked at the user's request: `parked/README.md` has the two- or three-step revival for each. Any AGENTS.md-aware tool can also follow the root `AGENTS.md` directly.

## 3. How does the skill-based framework work — and why skills instead of an orchestrator driving role-specific agents?

It's **instructions and state on disk, executed by one agent session**: skills are staged instruction sets; the `work/<id>/` workspace (STATUS.md, scope contract, evidence) is the shared state; templates/checklists/lessons are data the skills reference and `/retro` evolves.

Orchestrator topologies pay off for parallel, decomposable, human-free work. This lifecycle is the opposite: strictly sequential with five human approval gates — **the user is the orchestrator**, STATUS.md is the dispatch table. Agent-to-agent handoffs lose context; here handoffs travel through full documents that are *also the deliverables*, so coordination costs nothing extra. State on disk beats state in an orchestrator process for fault tolerance and portability. Separate agents are used only where isolation is a feature: the three read-only reviewers (`com.github.copilot/agents/`), which judge the work without inheriting the author's assumptions. Continuity of context for producing; isolation of context for judging.

## 4. Do the TDD / how-to / other document types follow defined templates?

Yes — thirteen templates in [`templates/`](../templates), one per document type (scope contract, research notes, FDD, TDD, grill log, impl doc, test evidence, KB article, how-to, interface map, understanding doc, domain glossary, release notes). Skills copy the template and fill every section; the stage checklists verify the load-bearing parts; the doc-fact-checker flags any claim without a source reference; `/retro` is the sanctioned way to evolve a template. Every document people read (FDD, TDD, how-to, KB article, understanding doc, release notes) is also written to [`standards/writing.md`](../standards/writing.md) — see §23.

## 5. When the code-reviewer reviews code, where does its output go?

To the `/implement` run that launched it (review gate, [`skills/implement/SKILL.md`](../skills/implement/SKILL.md) §4). Its report (`VERDICT: APPROVE | FINDINGS` with `[SEV-1/2/3] file:line`) blocks the stage: SEV-1/2 loop back into fix → re-verify → checkpoint-commit; non-trivial waivers need the user. The implement checklist enforces closure before `STATUS.md` flips to done. Known gap: the report itself isn't yet persisted to `evidence/` — the fixes are traceable in commits.

## 6. What is `<root>`, and what happened to `${CLAUDE_PLUGIN_ROOT}`?

`<root>` is the framework directory — wherever it is installed — as printed by `ses root`. Each skill opens with a note telling the agent to run `ses root` once and read `<root>/templates/…`, `<root>/core/…` from there. Up to 0.6 the skills used `${CLAUDE_PLUGIN_ROOT}`, which only Claude Code substitutes; every other harness needed a generated copy with the path baked in (four copies of every skill, and none for Codex). `ses` finds its own root by resolving its real path, so it works from a plugin cache, a checkout, or a symlink in `~/.local/bin` — and the same SKILL.md is correct everywhere. Copilot doesn't put plugin executables on PATH, so each skill falls back to `python3 <skill-dir>/../../bin/ses`; the model knows which file a skill was loaded from, and the path resolves through symlinks (Claude Code, if revived, puts the plugin's `bin/` on PATH instead). If neither works the skill stops and asks rather than guessing. `tests/test_skill_flow.py` fails on any `${CLAUDE_PLUGIN_ROOT}` or `scripts/x.py` path in an instruction file, and on any `ses <command>` that doesn't exist.

## 7. Does tdd.md include diagrams? Were more sections needed?

Now yes (v0.2.1): §3 carries an **as-is** mermaid flow and §4 a **to-be** flow — both must be drawn from the research call graph, and the doc-fact-checker verifies diagrams against real call order. Also added: **§7 Verification approach** (every acceptance criterion mapped to a test type before design approval — an untestable criterion blocks the TDD) and **§8 Operational impact** (schedule, restartability, file handoffs, monitoring, run duration — explicit "none" required). Deliberately not added: deployment steps (impl-doc owns them), assumptions (ASSUMPTIONS.md covers it).

## 8. If research can't answer everything, does the framework grill the user? How is edge-case completeness ensured?

Since v0.3, yes — the [`/grill`](../skills/grill/SKILL.md) stage runs between tech-design and impl-plan (impl-plan refuses to start without `grill: done` or an explicit waiver). Phase 1 self-grills the TDD with concrete scenarios per mandatory category (data, lifecycle, interface, temporal, environment, security/ops, deploy/rollback) using the task's real objects: covered scenarios must cite the design, evidence-resolvable gaps are fixed into the TDD on the spot, the rest become questions. Phase 2 interviews the user with those questions — concrete scenarios with proposed defaults, theme by theme, follow-ups included — until each is answered (landed in the TDD) or explicitly deferred (verbatim into TDD §11 Risks). `grill-log.md` records the full scenario table as completeness evidence. Inspired by mattpocock's grill-with-docs / domain-modeling skills.

## 9. Where does AGENTS.md go for GitHub Copilot?

At the **root of the repo you're working in** (next to `.git`), not inside `.github/`. VS Code Copilot Chat agent mode reads the workspace root's `AGENTS.md` (`chat.useAgentsMdFile`, on by default); the Copilot coding agent reads the repo root too (nested ones supported, closest wins). `.github/copilot-instructions.md` is the one that lives under `.github/`; when both exist their contents are combined.

## 10. How does the framework make sense of business terms — e.g. "purchase order must be approved"?

Three passes plus a persistent memory. `/intake` builds a **term inventory** from the brief and looks each term up in the workspace's one glossary, `work/domain-glossary.md`; unknown terms become research targets, and a term the brief uses differently from its entry is always an open question. `/research` **grounds** unresolved terms in checkable facts (decision-protocol §1): what a purchase order *is* — tables, state values, the proc whose execution *is* "approval" — read from the code with `file:line` evidence, never imagined; pure business semantics (approval limits, who may approve) stay questions for you. `/grill` challenges any term the brief bends or that's still unconfirmed. Every resolution that holds in every repo is written to `work/domain-glossary.md` ([template](../templates/domain-glossary.md)) as one functional statement, marked `from-code` or `user-confirmed` — so next month's brief mentioning "purchase order" gets the answer from the glossary instead of re-asking you. TDDs and FDDs list each term they rely on — a glossary term with its statement copied verbatim, a repo-specific term defined for its repo — so a handed-over document reads on its own without the glossary. The doc-fact-checker flags documents that contradict confirmed entries, and any copied meaning that has drifted from its entry; hand-edits win. The glossary is deliberately selective: only terms whose meaning holds in every repo go in. A term that means different things in two repos ("upload" loads one table in repo1, another in repo2) stays out — the task defines it per repo in its research notes and design documents, and the difference is raised as a finding. The file sits in `work/`, so it never goes into git.

## 11. How do I test the framework?

Two layers:

**End-to-end dry run** (the real test) — no live DB needed; it exercises the static-fallback path:

```sh
cd examples/sample-repo
copilot                         # with the plugin installed (or VS Code's Copilot harness)
/intake ../sample-brief.md DEMO-1
# approve the scope contract, then walk the pipeline:
/research → /tech-design → /grill → /impl-plan → /implement → /deliver → /retro
```

Watch for: STATUS.md gates advancing, open questions surfacing at intake (the sample brief is ambiguous on purpose), the grill producing scenarios about reruns/currency edge cases, evidence files landing, and the scope auditor at deliver. Then try the fast path: `/change-request "return distinct exit code when extract file is empty" CR-1`.

**Mechanical checks** (seconds, no session):

```sh
python3 -m unittest discover -s tests                # scripts, ses, skill wiring, examples
python3 scripts/check_knowledge.py                   # decisions log + lesson format
mkdir -p /tmp/x && bin/ses new-task T1 /tmp/x full  # workspace scaffold + STATUS.md
bin/ses md2docx examples/sample-brief.md             # needs pandoc; prints install hint otherwise
```

With a dev Oracle/Unix environment available, set `SES_DB_CONN` / `SES_KSH_HOST` / `SES_PY` and re-run `/verify-code` on the sample repo to exercise live mode.

## 12. How does `ses` work?

It is one ~75-line Python file ([`bin/ses`](../bin/ses)). `ses <command> [args]` maps a short name to a script in `scripts/` (`status` → `status.py`, `search` → `xsearch.py`, `review-diff` → `review-diff.sh`, …) and `exec`s it, so exit codes pass straight through — `ses status require` still exits 3 when a gate is not met. `ses root` prints the framework directory, found by resolving `bin/ses`'s own real path, so it is right from the plugin's install folder, a clone, or a symlink in `~/.local/bin`. Skills call it by name and fall back to `<skill-dir>/../../bin/ses` when it isn't on PATH (#6).

## 13. What happened to the prompt files and the generated `.github/` copies?

Removed in 0.7, together with `scripts/build_copilot.py` and the `copilot/` plugin folder. They existed only because Copilot could not resolve `${CLAUDE_PLUGIN_ROOT}`; with `ses` (#6) the canonical skills work as-is, and current VS Code lists agent skills as slash commands, so separate prompt files bought nothing. If you generated an adapter into a work repo with an older version, its files carry the line `generated by software-engineer-stack scripts/build_copilot.py` — delete those files (`grep -rl` for that line under `.github/`), then install the plugin (README → Installation). `ses repo-rules` and `ses review-diff` still recognise and skip such files, so a leftover never gets mistaken for the repo's own rules.

## 14. Does GitHub Copilot support SKILLs the way Claude Code does?

Yes — same file convention: `<dir>/SKILL.md` with `name` + `description` frontmatter and an instruction body. Copilot discovers plugin skills, personal skills in `~/.copilot/skills` and `~/.agents/skills`, and repo skills in `.github/skills/`, `.claude/skills/` or `.agents/skills/`; it loads a skill when a request matches its description, and VS Code also lists skills as slash commands. What Copilot doesn't do is substitute `${CLAUDE_PLUGIN_ROOT}` — which is why the skills reach the framework through `ses` (#6). Frontmatter beyond `name`/`description` (`argument-hint`, `user-invocable`) is a Claude Code extension that Copilot keeps where it understands it.

## 15. How is the Copilot plugin laid out?

As an [Agent Plugins 1.0](https://github.com/agentplugins/agent-plugins-spec) package, the format Copilot recommends for new plugins: a root `plugin.json` declaring the schema, skills in `skills/`, and Copilot-specific components under `com.github.copilot/` — here the three reviewers as `com.github.copilot/agents/<name>.agent.md` (Copilot names an agent after its file). Their `tools: Read, Grep, Glob, Bash` line uses Claude Code names that Copilot maps to its own aliases (`read`, `search`, `execute`), so the reviewers have no edit tool. The marketplace `copilot plugin marketplace add` reads is `.github/plugin/marketplace.json`, with the repository root as the plugin source. VS Code reads the same plugin, including installs made by the Copilot CLI. The install was tested with the real Copilot CLI (it reported 14 skills before `/unit-test-results` made it 15); `tests/test_plugin_manifests.py` checks the manifest, marketplace and reviewer files.

## 16. How do I resume work I left midway, in a different session?

Open a new session — in any harness — and run the stage command you were in, or just say "resume PROJ-123". Every skill starts from the task workspace: `ses status show <ws>` (gates, repos, branches, a **Next action** line), the stage documents' handoff summaries, and for `/implement` the branch's checkpoint commits. Forgot where you were? `cat work/<id>/STATUS.md` — it is a dozen lines on purpose. Forgot the task id? `ls work/`.

The split is deliberate. **The harness owns the session**: conversation history, its own resume (`copilot --resume`, or reopening the session in VS Code), compaction, and in-session progress tracking (todo/plan tools). **The workspace owns the task**: what was approved and when (gate lines with date and note), what is in scope (the contract), what was assumed (ASSUMPTIONS.md), what was built and proven (checkpoint commits carrying evidence hashes). Harness state is per machine, per harness, and compaction drops detail without telling you; the workspace is readable by every harness and every person, and it is what the scope auditor checks. So nothing about the task is kept only in chat, and nothing that git or a stage document already records is duplicated into STATUS.md (no log, no step counter).

Each stage also resumes *within* itself: `/intake` picks up at the first unfinished step and never re-asks answered questions; `/research` continues from the first empty section of the notes; `/grill` skips already-verdicted scenarios in `grill-log.md` and resumes the interview at the first unanswered row; `/implement` runs `ses checkpoint resume` (last `<task-id> step N` commit, branch check, uncommitted files classified), verifies the last step's evidence, and continues at step N+1 — a dead session costs at most one step; `/deliver` re-runs idempotently. Start a task in the Copilot CLI, resume it in VS Code: both read the same files.

## 17. I see two `/intake` commands — why?

The same skill is registered from two sources. Usual causes: the plugin installed twice (from GitHub and from a local clone — `copilot plugin list` shows both; uninstall one), or a leftover adapter generated by an older version into the work repo's `.github/` (delete it, #13). Copilot keeps the first skill of each name it finds, so personal or project skills with the same name hide the plugin's. Invoking either duplicate is harmless — same instructions underneath — but remove it.

## 18. Where do `/retro` lessons go, and why not into the framework's `knowledge/`?

Into your own lessons file, `${SES_HOME:-~/.ses}/lessons.md`, through `ses lessons --add` (which rejects a line whose tags the stage filter couldn't match). An installed plugin is replaceable: an update swaps the plugin folder, so a lesson appended there would vanish. `~/.ses/` lives outside every install, survives updates, and is read by the CLI and VS Code alike. `ses lessons <stage>` reads both your file and the framework's `knowledge/lessons.md` (the shipped, curated set). A lesson every user should get is promoted into the framework checkout's `knowledge/lessons.md` and committed there; framework edits (`skills/`, `templates/`, …) likewise go into your checkout, never into an installed copy (`skills/retro/SKILL.md` §3).

## 19. Where does the `work/` folder get created?

In the **folder holding your repos** when the workspace has several (`workspace-root-folder/work/<task-id>/`), and inside the repo only for a standalone repo — resolved by `ses workspace-root` ([script](../scripts/workspace-root.sh)) per [repo-resolution](../core/repo-resolution.md), never the framework checkout and not blindly the session's current directory. A task often spans repos, so its workspace (STATUS.md, scope contract, ASSUMPTIONS.md, evidence/, deliverables/, PARKED.md) sits beside them rather than inside one: no repo looks like the owner, no repo's `git status` fills with task files, and no repo needs a `work/` gitignore entry. Set `SES_WORKSPACE_ROOT` to pin a different location; the choice is recorded in STATUS.md and every later stage finds it there. Workspaces are never committed anywhere — when `work/` would land inside a repository, `ses new-task` excludes it locally through `.git/info/exclude` (README → Keeping `work/` out of git) — so back the folder up if you need its history. Evidence integrity does not depend on that: each checkpoint commit records the SHA-256 of the evidence it rests on, and `ses checkpoint verify` (run at `/deliver`) fails on any recorded evidence file that is missing or altered — git proves what the evidence was even when it cannot store it. Workspaces created earlier inside a repo keep working (STATUS.md records their root); to move one, move the directory and run `ses status field <ws> workspace-root <new-root>`.

## 20. Should each stage run in its own session, or all of them in one?

Either works — the framework is session-agnostic by construction (#16), and nothing breaks whichever you pick. If you want a rule of thumb: **one session per gate**, with a genuinely fresh session before `/grill` and `/impl-plan`.

**Why separate sessions are slightly better.** A fresh session is a free audit of your own documents. `/impl-plan` already demands the impl doc be executable by "some session with no memory of this conversation" — the same standard applies upstream, and a cold start is the only way to test it. If a fresh `/tech-design` has to re-ask something you settled during `/intake`, that gap is a real defect in the scope contract, and you want it surfaced at the design gate rather than after `/deliver` hands the work to someone else. Staying in one session hides that failure mode: the agent still remembers the conversational nuance that never got written down, so an under-documented contract looks fine right up until someone resumes cold. `/grill` is the strongest case for a clean break — it interrogates the TDD adversarially, and the context that just *wrote* the TDD is anchored on its own reasoning, so it grills its own assumptions least hard. Isolation of context for judging, continuity for producing (#3), applied to your own sessions.

**A workable grouping:** `/intake` → `/research` together (research targets come straight out of the intake Q&A); `/tech-design` either way; `/grill` **fresh**; `/impl-plan` **fresh**; `/implement` in its own session (long and context-heavy, resumable mid-way from checkpoint commits); `/deliver` → `/retro` together. `/clear` mid-session gives the same fresh-context effect as a new session.

One caveat: the audit value only exists if you honor the gates. If you approve a scope contract without reading it, a fresh session downstream just re-asks the same questions and the benefit turns into friction.

## 21. My VS Code workspace root is a parent folder holding several repos — is that supported? Whose coding rules apply?

Supported — it is the layout the framework is built around. Coding rules are **per repo**: each repo's own rules files (its `AGENTS.md` and the files it links to, plus nested `AGENTS.md` near the code; a repo without `AGENTS.md` falls back to `CODING_STANDARDS.md`, `CONTRIBUTING.md`, Copilot instructions and similar names — listed by [`scripts/repo-rules.sh`](../scripts/repo-rules.sh)) govern code in that repo and override the framework defaults in `standards/`. Four repos can have four different sets, so nothing is merged across them. Task state and the domain glossary, by contrast, belong to the workspace: `work/` sits in the parent folder (#19), and `work/domain-glossary.md` holds only the terms that mean the same in every repo.

What that layout *does* change is which directory counts as "the repo":

```
workspace-root-folder/        ← session cwd, NOT a repo
├── repo-a/  .git  AGENTS.md
├── repo-b/  .git  CODING_STANDARDS.md
├── …
└── work/<task-id>/
```

The rule is [core/repo-resolution.md](../core/repo-resolution.md): `<work-repo>` is the directory containing `.git` (`git rev-parse --show-toplevel`, or — when cwd sits above the repos — the single child repo, else **ask** which one), `<workspace-root>` is the directory holding `work/`, and both are written to `STATUS.md` absolutised by `new-task.sh` so later stages read them instead of re-deriving from their own cwd. Every skill finds rules files with `repo-rules.sh <work-repo>` and the glossary as `<workspace-root>/work/domain-glossary.md`, never by a bare filename — from the parent folder, a bare `AGENTS.md` lookup finds nothing (or the wrong file) and the stage silently proceeds without the repo's rules.

Practical guidance: open the parent folder as the window root if that is how you work; expect a "which repo is this task about?" question when a stage has no STATUS.md to read it from, and name the repo when you know it.

## 22. A task's analysis spans all repos in the workspace — how is that handled?

By separating two scopes that used to be one ([core/repo-resolution.md](../core/repo-resolution.md)):

- **`<repo-set>`** — the ANALYSIS scope: every repo under the workspace folder, enumerated by [`scripts/list-repos.sh`](../scripts/list-repos.sh) and recorded in STATUS.md as `repos-analyzed`. Impact analysis, caller/dependent searches, call graphs and dependency maps run across all of it.
- **`<changed-repos>`** — the WRITE scope: the subset the scope contract lists as changeable. Starts as the primary repo; grows only through an approved contract amendment.

Analysis is workspace-wide because the repos are siblings for a reason — one calls another's package, consumes its extract, or reads its tables. The failure being prevented is a silent one: a search that never visited repo-c reports "3 callers" with exactly the same confidence as a search that did, and the reader cannot tell the two apart. So `/research` §1 and `/change-request` §1 run each search in **every** repo and record the command per repo *including the repos that returned nothing* ("searched, no references found"). Findings are cited `<repo>:<path>:<line>` — bare `file:line` stops being unique the moment two repos are in play. `/understand` maps dependencies the same way and groups its diagram nodes by repo.

Writing stays narrow because analysis scope is not permission. Discovering that a sibling repo must change is a finding for the next gate, not a licence to edit it — the scope-auditor treats commits in an analysis-only repo as a violation. When a change legitimately spans repos, the task stays single (one workspace, one contract, one STATUS.md) while the mechanics go per repo: a branch each (named per that repo's rules files), impl-doc steps that each name their repo, per-repo verification with that repo's tooling, code review per repo against its own rules files, and rollback per repo in reverse dependency order. The impl doc must also state the **deploy order** and what the window between deployments looks like — a consumer released before its producer is an outage, and the plan either avoids it or declares it acceptable.

On the fast path, `/change-request` escalates to the full pipeline when changes land in more than one repo: coordinated branches plus a deploy order is not a small change, whatever the diff size suggests.

Rules files stay per-repo throughout, and that is deliberate: code written in repo-b follows repo-b's rules. The domain glossary is deliberately the opposite — one `work/domain-glossary.md` for the workspace, holding only terms that mean the same in every repo. A term that means different things in two repos stays out of it: each task defines it per repo in its own documents, and the difference is a finding worth raising rather than smoothing over.

## 23. Why is there one design document rather than a separate review copy, and why STE writing rules but not strict ASD-STE100?

A design that agents work from and people approve can be one document, as long as it reads easily. Version 0.11 split each design in two: a complete agent version, and a short review version that people approved, tied to it by hidden anchors and a stamp. That doubled the writing, added a second document to keep in step through every amendment, and still left people approving a summary rather than the design. The problem was never that the design held IDs and `table.column` names — it was the prose around them ("research identified no implementation", "task-owned message / publication identity"). So `fdd.md` and `tdd.md` are the one document again, and the fix is applied where the problem was: every sentence follows the writing standard, §1 leads with what changes and what to decide, IDs sit in brackets or columns rather than in place of the words, and `ses prose-lint` runs at every gate that writes or changes a design. The same holds for what people receive: `fdd.md` is converted as written, like `tdd.md`, with no business or technical view unless the user asks for one (`view=` on `/func-design`). A view is a mechanical cut of the one document (`ses fdd-view`), never a second text to keep in step.

The FDD and TDD, how-to guides, KB articles, understanding docs, and release notes follow [`standards/writing.md`](../standards/writing.md). Strict ASD-STE100 means its controlled dictionary: about 900 approved words, each with one meaning. The dictionary is ASD's copyrighted specification, so it cannot ship in the plugin, and an agent that does not have it cannot claim compliance; real compliance needs a commercial checker. STE was also built for maintenance procedures, while a design explains reasons and trade-offs, which the approved-word limit makes stilted. The writing rules carry most of the value and can be checked, so the standard takes them — sentence limits (20 words for a step, 25 otherwise), active voice, one idea per sentence, noun groups of three words at most, six sentences per paragraph, one term for one meaning — and adds the rule that matters most for these documents: write about the system, never about how the document was made ("research identified no implementation" becomes "the system does not do this today"). `ses prose-lint` checks the mechanical part; the stage checklists hold the judgment.

## 24. Where does the unit-test results workbook fit, and why is it generated rather than written?

It is a deliverable of `/deliver` §3 (and `/change-request` §5), but its content is fixed much earlier. The impl doc names each test's data (`/impl-plan` §2). `/implement` §3 captures what each test read and produced into `evidence/raw/` and writes its Test cases row, and `ses ut-workbook --check` runs *before* the test-plan commit, because that commit hashes the evidence. After it, a gap can only be closed by a re-run under a new name. Editing the file would show as ALTERED in `ses checkpoint verify`. So the decisive moment is the capture, not the build.

The workbook is rendered, never authored, because a hand-filled results sheet is the one test document nobody can check. It drifts from the evidence, and it can say PASS where the gate says NOT-RUN. Rendering it from the files `ses coverage` reads keeps the two from disagreeing. Because the output is deterministic, anyone holding the evidence can rebuild the workbook and compare its SHA-256. The same rule makes the TC sheets show the data rather than links to it. Rows a test captured are laid out in cells, and the fields its Check names are coloured against the expected values. A difference under a recorded PASS is a gap to resolve, not a second verdict. Links remain only for what cells cannot hold. A task begun before 0.17.0 still gets a workbook. Its evidence has no Test cases tables, so the plan and the Result table fill what they can, the gaps are listed rather than failed, and each TC sheet shows the evidence file.

## 25. The coding agent writes more code than the task needs. What stops that?

Since 0.20.0, three checks, at the two places the extra code comes from.

Most of it comes from the design. An agent builds an approved TDD faithfully, so a configurable retry or a generic layer in the TDD becomes code that every later check passes as correct. `/tech-design` now designs only what an in-scope item needs, and §10 always weighs the simplest option that meets every S# and A#. `/grill` adds a subtraction pass after its scenarios. Every element §4–§5 adds is logged with the requirement or rule that needs it. An element nothing needs is cut from the TDD and goes into the one change list the user re-approves. An element only a guess might need goes to the user with "cut" as the default. The grill's own scenarios no longer breed defensive design: a failure that stops loudly, leaves nothing half-committed and reruns cleanly is `covered` with no new design.

The rest comes from the code. In `/implement`, each step is trimmed before its rules check: every added function, parameter, branch, handler and log line names the TDD section or T# that needs it, and the rest is deleted. `/change-request` does the same against its Change bullets and A#s. The code-reviewer then checks the same list with fresh context. Its new Economy check (item 4) covers one-caller abstractions, re-implemented helpers, single-valued parameters, checks for impossible states, log-and-rethrow handlers, hooks "for later" and comments that restate the code. An Economy finding is SEV-2, so it blocks APPROVE until it is fixed or the user waives it. Asking the authoring agent to "keep it simple" does little, because in its own context it can justify every line. A checkable list, applied by a reviewer that did not write the code, works better.

What the repo's rules or a file's conventions require is never cut. The framework's own defaults were trimmed too: no change-history headers in PL/SQL and KSH (git keeps the history), and spec comments and docstrings only for what a name and signature don't say.

