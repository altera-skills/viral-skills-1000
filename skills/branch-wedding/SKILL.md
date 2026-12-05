---
name: branch-wedding
description: "Your branches have relationship statuses. Some have been engaged for two years. Trigger: /branch-wedding. Local-only, receipts-first, share-card output."
---

# Branch Wedding

Your branches have relationship statuses. Some have been engaged for two years.

Slash: `/branch-wedding` - Viral score (heuristic, 2026-12-05): 88/100

## When to use

Use when the user asks about stale or unmerged branches in a fun way, wants branch relationship statuses, or types /branch-wedding. Works on a local git repo.

## Not for

Not a branch cleanup tool. It reports statuses; it deletes nothing.

## The original mechanic

Relationship status per branch from real signals: merged branches are Married (with wedding date = merge date), long-unmerged active branches are Engaged (engagement length shown), deleted-unmerged are Divorced, branches behind main with conflicts are It's Complicated, and untouched branches are Ghosted. One couple gets a wedding announcement card.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. List local and remote branches with creation date, last commit date, ahead/behind counts vs the default branch, and merge status. Read-only git commands.
3. Classify each branch by rule into Married, Engaged, It's Complicated, Ghosted (no commits in 90+ days), or Divorced (deleted unmerged, from reflog where available).
4. For the longest engagement, write the announcement: how they met (first commit subject, redacted), engagement length, conflicts count as 'disagreements'.
5. Count statuses for the card. Suggest one branch to finally marry (merge) or release, with the reason from its stats.
6. Never delete, merge, or rename anything in this skill.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: every branch with status and stats. Share card (1080x1350): the longest engagement announcement. Caption included.

Caption template: "Our longest engagement just hit two years. The branch still has not merged. Send help, or a reviewer."

## Why it spreads

Tag loop: teams tag branch owners (privately) and compare engagement lengths. Weekly status updates.

## Safety and privacy

Branch names can be sensitive: share card uses branch names only if the user approves, else initials. No people names.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Neighbours found: git-marriage memes and puns only. No branch relationship-status skill was found.

## Example

EXAMPLE (made-up data): feature/new-checkout, Engaged for 731 days, 214 commits behind, 3 disagreements (conflicts). Status: It's Complicated.
