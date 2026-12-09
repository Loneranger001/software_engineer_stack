# Interface Map — {INTERFACE / INTEGRATION NAME}

- Repo: {repo}@{commit}
- Interface type: {batch job | online/API | data pipeline | report/extract | library}
- Intent of this investigation: {orientation | specific question: "…" | pre-change reconnaissance}
- Investigated: {date} — statements verified against the code at the commit above.

<!-- Built by /understand; reused by later stages. Emphasis by type as in understanding-doc.md. -->

## 1. Identity

| Aspect | Value | Source |
|---|---|---|
| Entry points | {proc / script / endpoint} | {repo:path:line} |
| Trigger / schedule | {cron, event, manual, caller} | {…} |
| Inputs | {files, tables, parameters} | {…} |
| Outputs / side effects | {files, tables, return codes, messages} | {…} |
| Key configuration | {…} | {…} |

## 2. End-to-end flow

```mermaid
flowchart TD
    {main path, trigger → final effect}
```

{Narrative of the main path. Every hop: repo:path:line. Error paths included —
how failure surfaces, what state is left, how it recovers.}

## 3. Dependency map

<!-- Diagram and tables agree both ways. -->

```mermaid
flowchart LR
    subgraph upstream [Upstream]
        U1[{feed / source / scheduler}]
    end
    subgraph iface [{THIS INTERFACE}]
        M[{main package / script}]
    end
    subgraph downstream [Downstream]
        D1[{consumer}]
    end
    U1 -->|{how}| M
    M -->|{produces}| D1
```

### Upstream (what this interface depends on)

| Dependency | Type | How used | Source |
|---|---|---|---|

### Downstream (what depends on this interface)

| Consumer | Type | What it consumes | Source |
|---|---|---|---|

### Associated objects, schedule, configuration

| Object / trigger / parameter | Type | Relationship / effect | Source |
|---|---|---|---|

### Searches used

| Repo | Ref@sha | Search command | Result |
|---|---|---|---|

## 4. Fact table


| # | Claim | Source (repo:path:line / query / run output) | Status |
|---|---|---|---|
| 1 | {…} | {…} | verified \| INFERRED |

## 5. Q&A log

| Question | Answer (short) | Source |
|---|---|---|

## 6. Open questions / unverified areas

{What the code and environment alone could not answer, and who could.}
