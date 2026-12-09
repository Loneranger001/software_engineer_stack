# Technical Design Document — {TASK_ID}: {TITLE}

- Status: draft | user-approved ({date})
- Inputs: scope-contract.md v{n}, research-notes.md
- Author: Claude, reviewed by {user}

<!-- Written to <root>/standards/writing.md (ses prose-lint). Cite <repo>:<path>:<line>. -->

<!-- handoff:start -->
## Handoff summary
<!-- Written last; kept current with every amendment. One line per ID, max 40 lines (ses handoff check). -->
- Contract version: {n}
- Approach: {two lines at most}
- Components: §4.1 {repo}:{object} — {change}; §4.2 …
- Traceability: S1 → §4.1, §5
- Data changes: {object — DDL one-liner, backfill yes/no} (§5)
- Interface impact: {repo}:{caller} — {impact, one line} (§6)
- Verification: A1 → {unit|integration|regression}; TS1 → {…}; G2 → {…} (§7)
- Operational: {deploy/runtime one-liner} (§8)
- Top risks: {one line each} (§11)
<!-- handoff:end -->

## 1. Overview

{What changes and why, in one or two short paragraphs that a person who has
not read the brief can follow. For example: "The nightly order job will send
approved orders to EDI vendors each night instead of each week. The change
adds one procedure to PKG_ORDER_EDI and one column to ORDHEAD. The main risk
is a longer nightly run."}

Business terms used in this document:

<!-- Global terms: the glossary's Meaning line verbatim. Repo-specific terms: defined for their repo. -->

| Term | Meaning |
|---|---|
| {Order} | {Order means purchase order; it exists in ORDHEAD (header) and ORDSKU (detail).} |
| {Upload (repo1)} | {repo1 only: loads the day's file into TABLE1} |

## 2. Requirements traceability

<!-- Every S# (and FR# of an approved FDD) → at least one section. -->
| Scope item | Design section(s) |
|---|---|
| S1 | §4.1, §5 |

## 3. Current state

{How the function works today, with a code reference (repo:path:line) for
each claim.}

### As-is flow

```mermaid
flowchart TD
    {trigger/schedule} --> {entry point}
    {entry point} --> {component} --> {data object / file}
```

{One paragraph that walks through the diagram, with a code reference for
each step.}

## 4. Proposed design

### To-be flow

<!-- Mark new and changed nodes. -->
```mermaid
flowchart TD
    {as-is flow with the changed/new hops marked}
```

{One paragraph: what differs from as-is, and why.}

### 4.1 {Component / object 1}

- Object: {SCHEMA.PKG_NAME or path}
- Change type: new | modify | drop
- Design: {signatures, pseudocode where useful, data flow}
- Error handling: {…}
- Source references for claims about existing behaviour: {repo:path:line}

### 4.2 {Component / object 2}

## 5. Data model changes

| Object | DDL summary | Migration / backfill | Rollback |
|---|---|---|---|

## 6. Interface impact

<!-- "None" rests on the search across every repo, stated as a fact about the system. -->
{Which callers are affected, which interfaces change, and how existing
callers keep working.}

| Repo | Caller | Impact | Changes here? | How it keeps working |
|---|---|---|---|---|
| {repo-b} | {src/py/loader.py:88} | {new column in extract} | no | {ignores unknown columns — verified} |

## 7. Verification approach

<!-- One row per test; the first cell names every A#, TS# and G# it proves ("A1, TS1").
     A criterion with no viable test blocks approval. -->
| Criteria (A#, TS# from the FDD, G# from /grill) | Test type (unit / integration / regression) | Sketch |
|---|---|---|
| {A1, TS1} | {…} | {…} |

## 8. Operational impact

- Schedule and trigger changes: {…}
- Restartability: {how the changed job behaves on rerun after failure}
- File handoffs: {new or changed files, and whether their consumers know}
- Logging & monitoring: {new log lines, alerts, what ops should watch}
- Run duration and volumes: {expected change, basis}

## 9. Non-functional considerations

- Performance: {expected volumes, plans, indexes}
- Security: {grants, injection surfaces, secrets}
- Operability: {anything not already covered in §8}

## 10. Alternatives considered

| Alternative | Why rejected |
|---|---|

## 11. Risks & mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|

## 12. Out of scope

{What a reader might expect in this design but it does not cover.}
