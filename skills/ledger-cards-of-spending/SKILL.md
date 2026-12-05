---
name: ledger-cards-of-spending
description: "A three-card tarot pull from spending: past, present and the card you keep avoiding. Trigger: /ledger-cards-of-spending. Local-only, receipts-first, share-card output."
---

# Ledger Cards of Spending

A three-card tarot pull from spending: past, present and the card you keep avoiding.

Slash: `/ledger-cards-of-spending` - Viral score (heuristic, 2026-12-05): 81/100 - Catalog rank 656 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Spending Tarot").

## When to use

Use when the user asks for Ledger Cards of Spending, types /ledger-cards-of-spending, or asks for a fun, shareable report on spending csv from their own local data (local bank/card CSV export (aggregates only)).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

A three-card tarot pull from spending: past, present and the card you keep avoiding. Every number, label and joke is computed from receipts in the user's own data: spend per category; largest single purchase; subscription total per month. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local bank/card CSV export (aggregates only)), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: spend per category; largest single purchase; subscription total per month. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the tarot format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1080x1350) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1080x1350): the headline result with its top receipts. Caption included.

Caption template: "Pulled three cards from my spending. The third one hurt."

## Why it spreads

Loop: daily, compare. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

## Safety and privacy

Sensitive domain: aggregates only on cards; no names, addresses, amounts per person, or raw text. Local-only.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score or label as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (screened 2026-12-05)

Screened against the 2026-12-05 novelty findings and benchmark list (Claude Wrapped, Code Eulogy, Repo Dating Profile, court skills); no existing skill with this name, mechanic and card output was in that screened set. Run a fresh novelty search before any public launch.

## Example

EXAMPLE (made-up data): spend per category: 10; largest single purchase: 16; subscription total per month: 7.
