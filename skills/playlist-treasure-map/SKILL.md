---
name: playlist-treasure-map
description: "A treasure map of playlists: X marks the valuable thing buried three folders deep. Trigger: /playlist-treasure-map. Local-only, receipts-first, share-card output."
---

# Playlist Treasure Map

A treasure map of playlists: X marks the valuable thing buried three folders deep.

Slash: `/playlist-treasure-map` - Viral score (heuristic, 2026-12-05): 75/100 - Catalog rank 987 of 1000

## When to use

Use when the user asks for Playlist Treasure Map, types /playlist-treasure-map, or asks for a fun, shareable report on playlists from their own local data (local playlist exports).

## Not for

Not for ranking or naming people. Not a substitute for serious analytics, audits, or monitoring. It reports patterns in the user's own local data, in a familiar entertaining format.

## The mechanic

A treasure map of playlists: X marks the valuable thing buried three folders deep. Every number, label and joke is computed from receipts in the user's own data: tracks per playlist; most-added artist; oldest playlist still updated. Nothing is invented; if a receipt cannot be computed from the available data, that part is skipped and the gap is stated.

## Workflow

1. Confirm scope in one line: which local source to read (local playlist exports), and that nothing leaves the machine. Read nothing the user did not name.
2. Collect the receipts: tracks per playlist; most-added artist; oldest playlist still updated. Compute each from the source; keep the raw aggregates for the private page.
3. Apply the treasure format to the receipts: assign the label, grade, verdict or headline strictly by the computed values, using transparent rules stated in the output.
4. Build the private page first (full receipts and rules), then the share card (1080x1350) from redacted aggregates only.
5. Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
6. QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full receipts, rules and the format result. Share card (1080x1350): the headline result with its top receipts. Caption included.

Caption template: "X marks the spot in my playlists. It was buried deeper than expected."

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

EXAMPLE (made-up data): tracks per playlist: 23; most-added artist: 4; oldest playlist still updated: 1.
