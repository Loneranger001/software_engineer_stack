# /understand — §4–6: explain, Q&A, close

> Same rules as the skill: every statement from the code with its source;
> `INFERRED` labelled; the code wins over names and comments.

## 4. Explain in layers

Top-down, so the user can stop at the depth they need:

1. **One paragraph** — what it exists to do, in business terms.
2. **At a glance** — trigger, inputs, outputs, key configuration.
3. **Flow** — the mermaid flow and the main path.
4. **Dependencies** — what feeds it, what breaks without it.
5. **Failure and recovery** — how it fails, how you know, how it restarts.

Cite `<repo>:<path>:<line>` inline. If the user opened with a specific
question, answer it first, with its evidence. `ses status set <ws> explain=done`.

## 5. Q&A until the model holds

- Answer follow-ups from the code or a fresh run, not from your summary; add
  each new fact to the fact table and the map.
- Answer "what if" questions by tracing the real handling path; say where
  the evidence ends.
- Meanings that hold in every repo go to
  `<workspace-root>/work/domain-glossary.md` (`from-code`); repo-specific
  ones stay in the map.
- Bugs, dead code and risky patterns go to PARKED.md and are mentioned —
  never acted on here.

## 6. Close and hand off

Make sure interface-map.md holds everything learned and the open questions.
Offer `/document understanding-doc`, `/change-request` or `/intake` where
they fit — understanding alone is a complete outcome.
