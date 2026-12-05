---
name: the-changelog-temperament
description: "A 16-type personality test scored from release notes: your type, strengths and blind spot. Trigger: /the-changelog-temperament. Local-only, receipts-first, share-card output."
---

# The Changelog Temperament

A 16-type personality test scored from release notes: your type, strengths and blind spot.

Slash: `/the-changelog-temperament` - Viral score (heuristic, 2026-12-05): 86/100 - Catalog rank 374 of 1000
Revived 2026-12-05 with a unique coined name (formerly "Release Notes Personality Test").

## When to use

Use when the user asks for The Changelog Temperament, types /the-changelog-temperament, or asks for a fun, shareable report on release notes from their own local data (local tags and changelog files).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

A 16-type personality test scored from release notes: your type, strengths and blind spot. Every number, label and joke is computed from receipts in the user's own data: days between releases; largest release by commits; most-used changelog verb. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local tags and changelog files), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: days between releases; largest release by commits; most-used changelog verb. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the personality format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1200x675) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1200x675): the headline result with its top receipts. Caption included.

Caption template: "My release notes personality type is in. The blind spot section is accurate."

## Why it spreads

Loop: compare. The format is familiar, the data is personal, and the result is screenshot-ready, so people compare, tag and return on the loop's rhythm.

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

EXAMPLE (made-up data): days between releases: 38; largest release by commits: 3; most-used changelog verb: 4.
