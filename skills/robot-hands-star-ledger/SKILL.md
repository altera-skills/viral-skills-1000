---
name: robot-hands-star-ledger
description: "A daily horoscope read from real local patterns: luck, risk, lucky hour and one thing to avoid today. Trigger: /robot-hands-star-ledger. Local-only, receipts-first, share-card output."
---

# Robot Hands Star Ledger

A daily horoscope read from real local patterns: luck, risk, lucky hour and one thing to avoid today.

Slash: `/robot-hands-star-ledger` - Viral score (heuristic, 2026-12-05): 89/100 - Catalog rank 41 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Tool Call Horoscope").

## When to use

Use when the user asks for Robot Hands Star Ledger, types /robot-hands-star-ledger, or asks for a fun, shareable report on agent tool calls from their own local data (local agent session logs).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

A daily horoscope read from real local patterns: luck, risk, lucky hour and one thing to avoid today. Every number, label and joke is computed from receipts in the user's own data: calls per tool; failed call rate; longest tool chain. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local agent session logs), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: calls per tool; failed call rate; longest tool chain. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the horoscope format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1200x675 + 1080x1350) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1200x675 + 1080x1350): the headline result with its top receipts. Caption included.

Caption template: "My agent tool calls read my stars today: high risk, lucky hour tonight. What's your sign?"

## Why it spreads

Loop: daily, compare. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

## Safety and privacy

Local-only; redact secrets and identifiers; cards carry aggregates and artefact names only.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score or label as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (screened 2026-12-05)

Screened against the 2026-12-05 novelty findings and benchmark list (Claude Wrapped, Code Eulogy, Repo Dating Profile, court skills); no existing skill with this name, mechanic and card output was in that screened set. Run a fresh novelty search before any public launch.

## Example

EXAMPLE (made-up data): calls per tool: 3; failed call rate: 15; longest tool chain: 2.
