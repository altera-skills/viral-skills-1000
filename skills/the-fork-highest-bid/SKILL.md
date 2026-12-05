---
name: the-fork-highest-bid
description: "An auction catalogue for branches: lots, provenance, estimates and one bidding war. Trigger: /the-fork-highest-bid. Local-only, receipts-first, share-card output."
---

# The Fork Highest Bid

An auction catalogue for branches: lots, provenance, estimates and one bidding war.

Slash: `/the-fork-highest-bid` - Viral score (heuristic, 2026-12-05): 77/100 - Catalog rank 283 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Branch Auction").

## When to use

Use when the user asks for The Fork Highest Bid, types /the-fork-highest-bid, or asks for a fun, shareable report on branches from their own local data (local git branch refs and merge history).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

An auction catalogue for branches: lots, provenance, estimates and one bidding war. Every number, label and joke is computed from receipts in the user's own data: branch ages and ahead/behind counts; merge dates and conflict counts; branches untouched 90+ days. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local git branch refs and merge history), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: branch ages and ahead/behind counts; merge dates and conflict counts; branches untouched 90+ days. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the auction format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1200x675) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1200x675): the headline result with its top receipts. Caption included.

Caption template: "Lot 7 from my branches just sold. The provenance is questionable."

## Why it spreads

Loop: tag. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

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

EXAMPLE (made-up data): branch ages and ahead/behind counts: 3; merge dates and conflict counts: 6; branches untouched 90+ days: 3.
