---
name: file-olympics
description: "An Olympics for files: events, medal table and one photo-finish controversy. Trigger: /file-olympics. Local-only, receipts-first, share-card output."
---

# File Olympics

An Olympics for files: events, medal table and one photo-finish controversy.

Slash: `/file-olympics` - Viral score (heuristic, 2026-12-05): 84/100 - Catalog rank 631 of 1000

## When to use

Use when the user asks for File Olympics, types /file-olympics, or asks for a fun, shareable report on file churn from their own local data (local git history per-file stats).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

An Olympics for files: events, medal table and one photo-finish controversy. Every number, label and joke is computed from receipts in the user's own data: changes per file; bug-fix touches per file; files untouched for years. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local git history per-file stats), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: changes per file; bug-fix touches per file; files untouched for years. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the olympics format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1200x675) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1200x675): the headline result with its top receipts. Caption included.

Caption template: "Medal table for my files: gold went to the most inconsistent entry."

## Why it spreads

Loop: compare, seasonal. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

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

EXAMPLE (made-up data): changes per file: 23; bug-fix touches per file: 13; files untouched for years: 8.
