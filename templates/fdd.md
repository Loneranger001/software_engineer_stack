# Functional Design Document — {TASK_ID}: {TITLE}

- Status: draft | user-approved ({date})
- Mode: forward (proposed change) | as-built (existing behaviour) | change (a change already built)
- Inputs: {scope-contract.md v{n} + research-notes.md | brief: {path} | code: {repo}@{sha} | change: {repo} {base-sha}..{head-sha}}
- Audience: {who reads it: business owner, functional analysts, UAT testers, developers}
- Author: Claude, reviewed by {user}

<!-- Functional level only (skills/func-design/SKILL.md "Abstraction rules"; ses fdd-lint).
     Written to <root>/standards/writing.md (ses prose-lint). -->

<!-- handoff:start -->
## Handoff summary
<!-- Written last; kept current with every amendment. One line per ID, max 40 lines (ses handoff check). -->
- Contract version: {n | none (standalone or change request)}
- Purpose: {one line}
- Requirements: FR1 {…}; FR2 {…}
- Traceability: S1 → FR1, FR2 (attached mode; standalone: brief §… → FR…)
- Components: §5.1 {component} — {new | changed | context} — FR1
- Business rules: BR1 {…}; BR2 {…}
- Data: {entity — read | create | update, one line each} (§7)
- Interfaces: {direction — counterpart — content} (§8)
- Exceptions: EX1 {…}
- Scenarios: TS1 → FR1 (A1)
- Open questions: Q1 {…} | none
<!-- handoff:end -->

## 1. Purpose and business context

{The business problem, who benefits, and what changes for them. Use two
short paragraphs at most, which a person who has not seen the brief can
follow. For
example: "Today, a purchase order waits for the weekly run before it goes to
the vendor. After this change, the nightly run sends each approved order on
the day that the buyer approves it."}

Business terms used in this document:

<!-- Global terms: the glossary's Meaning line verbatim. Repo-specific terms: defined for their repo. -->

| Term | Meaning |
|---|---|
| {Order} | {Order means purchase order; it exists in ORDHEAD (header) and ORDSKU (detail).} |
| {Upload (repo1)} | {repo1 only: loads the day's file into TABLE1} |

## 2. Scope

### 2.1 Functional requirements

<!-- One testable statement per row. Source: S# (attached), brief § (standalone), Appendix A (as-built). -->
| # | Requirement (what the system must do) | Source |
|---|---|---|
| FR1 | {Send every approved purchase order to its vendor once, on the day it is approved} | {S1} |

### 2.2 Out of scope

{Exclusions a reader might otherwise expect here — the contract's N# items in
attached mode. "None" stated explicitly.}

## 3. Actors, triggers and schedule

| Actor / trigger | Type | When / frequency | Initiates |
|---|---|---|---|
| {Nightly batch schedule} | {scheduler} | {daily 02:00, after the receipts load} | {§5.1} |
| {Buyer} | {user} | {on demand} | {§5.2} |

## 4. Functional overview

### Process flow

<!-- Business actions and decisions, not code units. -->
```mermaid
flowchart TD
    T([trigger]) --> S1[business step]
    S1 --> D{decision?}
    D -- yes --> S2[business step]
    D -- no --> X[exception path — EX1]
```

{One paragraph walking the diagram.}

### Before and after this change

<!-- Forward and change modes (change: before = base commit, after = head). As-built: delete. -->
| Aspect | Before | After this change |
|---|---|---|
| {how orders reach vendors} | {…} | {…} |

## 5. Component functional design

<!-- One subsection per component; plain-language steps citing table.column, code values and BR#.
     Context-only components marked "context — unchanged"; change mode marks steps (new) or (changed). -->

### 5.1 {Component name} — {new | changed | context — unchanged}

- Purpose: {one sentence}
- Invoked by / when: {actor or caller from §3}
- Inputs:

  | Input | Business meaning | Mandatory | Valid values / default |
  |---|---|---|---|
  | {run date} | {the business day being processed} | {no} | {defaults to today} |

- Processing logic:
  1. {Identify the purchase orders to send: approved (`ORDHEAD.STATUS` = 'A')
     and not yet sent to the vendor (`ORDHEAD.EDI_SENT_IND` = 'N').}
  2. {Check each order against BR1; an order that fails is reported (EX1) and
     skipped, the rest continue.}
  3. {(new) Write the accepted orders to the vendor file (§8) and mark each
     as sent (`ORDHEAD.EDI_SENT_IND` = 'Y').}
- Outputs and effects: {records created or updated (table.column → new value
  and what it means), files produced, notifications sent}
- Exceptions: {EX1, …}
- Requirements met: {FR1, …}

### 5.2 {Component name}

## 6. Business rules and validations

<!-- Each rule stated once, here; referenced by ID elsewhere. -->
| # | Rule | Applies to | When violated |
|---|---|---|---|
| BR1 | {An order is sent only if its vendor is EDI-enabled} | {§5.1 step 2} | {order skipped, reported as EX1} |

Decision table — {rule ID}:

| {Condition A} | {Condition B} | Outcome |
|---|---|---|
| {yes} | {yes} | {…} |

## 7. Data

<!-- What the data means. No DDL or data types; limits in words. -->

### 7.1 Data elements

| Entity (table / file / message) | Attribute | Business meaning | Usage | New / existing |
|---|---|---|---|---|
| {ORDHEAD} | {EDI_SENT_IND} | {whether the order has been sent to the vendor} | {read, update} | {existing} |

### 7.2 Status and code values

| Attribute | Value | Meaning | Set by |
|---|---|---|---|
| {ORDHEAD.STATUS} | {A} | {approved} | {buyer approval, outside this function} |

## 8. Interfaces

| Direction | Counterpart | What is exchanged (business content) | File / message | Frequency |
|---|---|---|---|---|
| {outbound} | {vendor EDI gateway} | {approved order lines} | {PO_{yyyymmdd}.dat} | {daily} |

{Field-level content, when the audience needs it: field → business meaning →
source attribute. A layout with positions and types is the counterpart's
contract — cite it rather than restate it.}

## 9. Exceptions and error handling

| # | Situation | System behaviour | Who is informed, how | Business recovery |
|---|---|---|---|---|
| EX1 | {vendor not EDI-enabled} | {order skipped, run continues} | {buyer, exception report} | {enable the vendor or send manually; the next run picks the order up} |

## 10. Reports, screens and notifications

{What users see or receive — or "None", stated explicitly.}

## 11. Security and access

{Who may run, see, or approve what; segregation of duties; sensitive data
handled — in business roles, not grants.}

## 12. Operational expectations

- Volumes: {…}
- Timing window and service level: {…}
- Rerun behaviour: {what a rerun does to records already processed}
- Audit and retention: {…}

## 13. Dependencies and open questions

Dependencies: {other changes, data, or teams this design relies on — or "None".}

| # | Question | Owner | Status |
|---|---|---|---|
| Q1 | {…} | {…} | {open | answered: … | deferred by {user}, {date}: …} |

## 14. Functional test scenarios

<!-- Every FR# at least once; attached mode: every A# too. -->
| # | Scenario | Given | When | Then | Covers |
|---|---|---|---|---|---|
| TS1 | {approved order, EDI vendor} | {…} | {nightly run} | {order in the file, marked sent} | {FR1, A1} |

## 15. Sign-off

| Role | Name | Date | Decision |
|---|---|---|---|

## Appendix A. Source references

<!-- Every statement about existing behaviour → its source (change mode: head commit for after, base for before). -->
| Section | Claim | Source |
|---|---|---|
| {§5.1 step 1} | {orders are selected by status and sent indicator} | {repo:path:line} |
