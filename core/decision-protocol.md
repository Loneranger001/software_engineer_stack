# Decision protocol — what to do when you don't know

Every unknown ends in one of three outcomes: **check it**, **proceed and
log**, or **stop and ask**.

## 1. Check what can be checked

If reading code, running a query against a reachable environment, or reading
the workspace documents can answer it, do that first. Confidence is only for
judgment calls (design choices, intent, unreachable systems). "95% sure that
column is NOT NULL" is an unread data dictionary, not a judgment.

## 2. Proceed and log — only when all four hold

1. **~90% confident**, on evidence you can cite.
2. **Cheaply reversible** by a later gate (naming, internal structure, order
   of independent steps).
3. **Inside the scope contract** — it changes HOW an item is met, never WHAT.
4. **No dangerous surface** — no data change, external interface contract,
   or anything prod-adjacent.

Record it in `ASSUMPTIONS.md` the moment you decide:

```
| # | Date | Stage | Assumption | Basis (why ~90%) | Impact if wrong | Reversal step | Status |
```

## 3. Stop and ask — everything else

Genuinely unknown, two defensible readings, irreversible or high blast
radius (a 95%-confident DELETE predicate still stops), scope-affecting
(needs a contract version bump), or reserved by the user.

Blocking questions are asked at once; the rest are batched at the stage
boundary. Each answer is recorded where it lands (contract Q-table, research
open questions, or an ASSUMPTIONS.md `resolved-by-user` row). Each document
numbers its own questions, so cite the source: "contract Q3", "FDD Q1".

## 4. Gates ratify assumptions

Every approval gate presents the `open` ASSUMPTIONS.md entries with the
artifact. Ratified → `ratified (gate, date)`, and design- or scope-shaping
ones are promoted into the contract or TDD. Corrected → run the reversal
step. An `open` entry at delivery is a scope-audit finding.

/retro reads corrected entries as over-confidence and turns them into lessons.
