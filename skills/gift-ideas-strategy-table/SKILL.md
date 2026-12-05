---
name: gift-ideas-strategy-table
description: "A board game built from wishlist: board, cards, house rules and one broken strategy. Trigger: /gift-ideas-strategy-table. Local-only, receipts-first, share-card output."
---

# Gift Ideas Strategy Table

A board game built from wishlist: board, cards, house rules and one broken strategy.

Slash: `/gift-ideas-strategy-table` - Viral score (heuristic, 2026-12-05): 74/100 - Catalog rank 949 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Wishlist Board Game").

## When to use

Use when the user asks for Gift Ideas Strategy Table, types /gift-ideas-strategy-table, or asks for a fun, shareable report on wishlists from their own local data (local wishlist export).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

A board game built from wishlist: board, cards, house rules and one broken strategy. Every number, label and joke is computed from receipts in the user's own data: items added vs bought; oldest wishlist item; price-band distribution. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local wishlist export), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: items added vs bought; oldest wishlist item; price-band distribution. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the boardgame format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1080x1350) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1080x1350): the headline result with its top receipts. Caption included.

Caption template: "We turned my wishlist into a board game. One strategy breaks it."

## Why it spreads

Loop: compare, tag. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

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

EXAMPLE (made-up data): items added vs bought: 10; oldest wishlist item: 6; price-band distribution: 4.
