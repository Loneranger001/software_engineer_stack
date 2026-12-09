# Reviewers — scope-auditor, code-reviewer, doc-fact-checker

Reviewers judge work without the author's context. Their procedures live in
`<root>/com.github.copilot/agents/<name>.agent.md`. Run one with the first
option the harness offers:

1. `custom-agent` — the installed agent of that name; Copilot lists a plugin's
   agents as `software-engineer-stack:<name>`. Delegate to it as a subagent.
2. `subagent` — a fresh subagent told to read that file in full, follow it,
   and stay read-only.
3. `self-pass` — no subagents: a separate pass by you that re-reads every
   input from disk and keeps to the report format.

Before falling back to a self-pass, tell the user: they can run the reviewer
themselves in a separate session (`/agent` in Copilot, then pick it) with the
inputs you list, and hand you its report to record as `custom-agent`.

Pass the inputs the procedure lists, plus the `ses` command you resolved and
`<root>` (a subagent may not have `ses` on PATH).

## Keep every report; gate on the latest

```sh
ses review record  <ws> <reviewer> <target> --mode <mode> [--doc <file>] [--scope "§…"] <report|->
ses review require <ws> <reviewer> <target>      # exit 3 unless the latest report passes
```

Record the report the moment it returns. Targets: `fdd`, `tdd`, `tdd-grill`,
one per repo for code-reviewer, `delivery` (/deliver), `cr`
(/change-request), the doc type for /document. A doc-fact-checker report
needs `--doc`: it fingerprints the document, and `require` then also fails
if the document changed since the check — so nothing edited after a PASS
reaches an approval unchecked.

A **self-pass** is weaker than an independent review. Every gate that rests
on one says so to the user when it asks for approval.

## Fact-check re-checks (doc-fact-checker)

The first check reads the whole document. Later checks cover only what
changed:

```sh
ses review changed <ws> <doc>    # sections changed since the last check, plus its open findings
```

Give the reviewer that list and those findings as its scope; it also
follows claims elsewhere that rely on what changed. Record with `--scope`.
Re-check once per gate, not once per edit: let the fixes and the user's
revisions pile up, then re-check before the approval is recorded or the
document is handed over. When you present unchecked revisions, name their
sections. Check the whole document again when the code under it moved, when
`changed` reports more than half the sections, or when the user asks.

The title, header lines and handoff summary sit outside the fingerprint, so
editing them needs no re-check (`ses handoff check` holds the summary to the
body).

A later stage never builds on a document whose check is stale:

```sh
ses review current <ws> <doc>    # exit 3 unless its latest check passed and it is unchanged since
```
