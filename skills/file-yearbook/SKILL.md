---
name: file-yearbook
description: "Superlatives for your files: Most Likely to Break Production, Class Clown, Most Changed. Trigger: /file-yearbook. Local-only, receipts-first, share-card output."
---

# File Yearbook

Superlatives for your files: Most Likely to Break Production, Class Clown, Most Changed.

Slash: `/file-yearbook` - Viral score (heuristic, 2026-12-05): 90/100

## When to use

Use when the user wants a fun yearbook or superlatives for their codebase, or types /file-yearbook. Works on a local git repo.

## Not for

Not for ranking people. Files and modules only; contributor names never appear.

## The original mechanic

Yearbook elections run on evidence: each superlative is won by a measured file stat (churn, bug-fix touches, age without change, size growth, test absence), with the stat printed under the title like a yearbook quote.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. From git log, compute per file: change count, bug-fix touches (fix/bug/hotfix messages), age, days since last change, size now vs first version, and whether a matching test file exists.
3. Award superlatives by rule: Most Likely to Break Production (bug-fix touches), Most Changed (churn), Quiet Achiever (old, untouched, large), Class Clown (most reverts touching it), Best Glow-Up (size shrank most), Most Likely to Be Copied (most similar names), Teacher's Pet (has tests and low bug touches).
4. Each winner gets a yearbook quote: its most honest commit subject (redacted) or a generated quote from its stats.
5. Build class pages by folder: top files per folder with their stats.
6. Signature page: three files the user should sign (review) this week, chosen by risk stats.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full yearbook with class pages and signature list. Share card (1080x1350): top 5 superlatives with stats. Caption included.

Caption template: "Our file yearbook is out. Most Likely to Break Production won by a landslide, and the stats agree."

## Why it spreads

Tag loop: teams vote on whether the elections were fair. Seasonal: new yearbook each quarter.

## Safety and privacy

Files only, never people. Share card shows base names and stats, no paths beyond folder names the user approves.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

No codebase yearbook tool found in novelty search (results were school yearbooks). Evidence-run file superlatives are new as a skill.

## Example

EXAMPLE (made-up data): Most Likely to Break Production: billing/charge.ts, 17 bug-fix touches in 90 days. Quote: 'fix fix fix'.
