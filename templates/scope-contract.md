# Scope Contract — {TASK_ID}: {TITLE}

> The single source of scope truth. Work not covered here goes to PARKED.md.

- Source brief: {path or link to the SDD / requirement brief}
- Approved by: {user} on {date}
- Version: 1 (bump on any user-approved scope change; record the change in History)

<!-- handoff:start -->
## Handoff summary
<!-- Written last; kept current with every amendment. One line per ID, max 40 lines (ses handoff check). -->
- Contract version: 1
- Objective: {one line}
- In scope: S1 {one-line item}
- Out of scope: N1 {one-line item}
- Acceptance: A1 → S1 {how verified, one line}
- Repos: change {repo-a}; analysis-only {repo-b}; excluded {repo-c — reason}
- Expected to change: {repo-a}:{SCHEMA.PKG_NAME} ({change})
- Terms: {Order → glossary; Upload → research target} | none
- Open questions: Q1 {open|answered — one line}
- Constraints: {one line each, only the binding ones}
<!-- handoff:end -->

## Objective

{One paragraph: the business/technical outcome this task must achieve.}

## In scope

| # | Item | Source (brief section / requester) |
|---|---|---|
| S1 | {e.g. Add column X to table Y and populate via package Z} | {brief §2.1} |

## Out of scope / non-goals

| # | Item | Why excluded |
|---|---|---|
| N1 | {e.g. Refactoring package Z's error handling} | {not requested; separate CR} |

## Acceptance criteria

| # | Criterion | Verifies | How verified |
|---|---|---|---|
| A1 | {e.g. SELECT of new column returns populated values for existing rows} | S1 | {SQL run captured in evidence/} |

## Repos

| Repo | Mainline | In analysis scope | May change | Note |
|---|---|---|---|---|
| {repo-a} | {main} | yes | yes (primary) | {holds the task workspace} |
| {repo-b} | {master} | yes | no | {consumer — read-only context} |
| {repo-c} | {—} | no | no | {excluded by {user} on {date}: {reason}} |

## Interfaces & objects expected to change

| Repo | Object | Type | Change |
|---|---|---|---|
| {repo-a} | {SCHEMA.PKG_NAME} | PL/SQL package | {modify proc P} |

## Business terms

| Term | Glossary entry, or research target | Note |
|---|---|---|
| {Order} | {glossary: Order} | {—} |
| {Upload} | {research target} | {brief §3 uses it for the nightly file load} |

## Assumptions & open questions

| # | Assumption / Question | Status | Resolution |
|---|---|---|---|
| Q1 | {…} | open / answered | {…} |

## Constraints

- {e.g. no downtime; must follow each repo's rules files (ses repo-rules <repo>); delivery by …}
- {for multi-repo changes: required deploy order, and whether the window between repo deployments is acceptable}

## History

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1 | {date} | Initial contract | {user} |
