---
name: regret-index
description: "How fast do you undo your own work? Your Undo Half-Life, measured. Trigger: /regret-index. Local-only, receipts-first, share-card output."
---

# Regret Index

How fast do you undo your own work? Your Undo Half-Life, measured.

Slash: `/regret-index` - Viral score (heuristic, 2026-12-05): 89/100

## When to use

Use when the user asks how often they revert or undo work, wants a regret score for a repo, or types /regret-index. Works on a local git repo, optionally with local AI session history.

## Not for

Not a performance review of people. It measures work patterns in one repo, never ranks contributors.

## The original mechanic

Undo Half-Life: for every change that was later reverted, rolled back, deleted-then-restored, or rewritten within 7 days, measure the time between doing and undoing. The median is your Undo Half-Life, paired with a Regret Index 0-100 and your fastest regret ever.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Find revert commits, rollback/hotfix-after-release patterns, and files deleted then re-added within 30 days, from git log. Read-only.
3. For each undo, compute hours between the original change and its undo. Keep the pair as a receipt (subjects redacted).
4. Compute Undo Half-Life (median hours), Regret Index (share of changes undone within 7 days, weighted by size), and Fastest Regret (smallest gap).
5. Bucket regrets by cause words in messages: rushed, wrong-file, broke-build, changed-mind, other. Report counts only.
6. Name the most-regretted file (most undos touching it) and one habit that would cut regrets, grounded in the top cause bucket.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: half-life, index, cause buckets, receipt pairs. Share card (1200x675): Undo Half-Life big, Fastest Regret, Most-Regretted File. Caption included.

Caption template: "My Undo Half-Life is 6 hours. I undo my own work before lunch. What's yours?"

## Why it spreads

Compare loop: half-lives are instantly comparable. Weekly trend shows whether regrets are slowing.

## Safety and privacy

Repo-level only, no contributor ranking, no author names on cards. Frame regrets as learning speed, not failure.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

No regret-index or undo-half-life tool found in novelty search (results were git undo documentation). The half-life metric and card are new.

## Example

EXAMPLE (made-up data): Undo Half-Life 6.2 hours. Fastest Regret: 11 minutes ('oops wrong branch'). Most-Regretted File: config.ts, 9 undos.
