---
name: dependency-hall-of-titles
description: "Yearbook superlatives for dependencies: Most Likely To..., class photos and a signature page. Trigger: /dependency-hall-of-titles. Local-only, receipts-first, share-card output."
---

# Dependency Hall of Titles

Yearbook superlatives for dependencies: Most Likely To..., class photos and a signature page.

Slash: `/dependency-hall-of-titles` - Viral score (heuristic, 2026-12-05): 87/100 - Catalog rank 465 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Dependency Yearbook").

## When to use

Use when the user asks for Dependency Hall of Titles, types /dependency-hall-of-titles, or asks for a fun, shareable report on dependencies from their own local data (local manifest and lockfile).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

Yearbook superlatives for dependencies: Most Likely To..., class photos and a signature page. Every number, label and joke is computed from receipts in the user's own data: pinned version ages; duplicate versions in tree; import sites per package. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local manifest and lockfile), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: pinned version ages; duplicate versions in tree; import sites per package. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the yearbook format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1080x1350) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1080x1350): the headline result with its top receipts. Caption included.

Caption template: "The dependencies yearbook is out. One of these won Most Likely to Break Everything."

## Why it spreads

Loop: tag, seasonal. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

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

EXAMPLE (made-up data): pinned version ages: 39; duplicate versions in tree: 9; import sites per package: 3.
