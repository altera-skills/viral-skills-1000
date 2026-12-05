---
name: code-birthdays
description: "Every day, some of your code has a birthday. Wish it well before it wishes you a bug. Trigger: /code-birthdays. Local-only, receipts-first, share-card output."
---

# Code Birthdays

Every day, some of your code has a birthday. Wish it well before it wishes you a bug.

Slash: `/code-birthdays` - Viral score (heuristic, 2026-12-05): 92/100

## When to use

Use when the user asks whose birthday it is in their repo today, wants code anniversaries, or types /code-birthdays. Works on any local git repo.

## Not for

Not for people birthdays or HR reminders. Files, TODOs, branches and releases only.

## The original mechanic

Anniversary engine: finds files, TODO/FIXME markers, branches and releases whose birth date matches today (same month-day, age 1+ years), plus the next 7 days. Each gets a birthday card with age, one life fact, and a wish (a tiny fix, a test, or a thank-you note in the changelog). Daily loop built in.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Run git log to get each file's first-seen date (additions only), each TODO/FIXME marker's blame date, branch creation dates, and tag dates. Read-only git commands only.
3. Match month-day against today (user timezone) and the next 7 days. Compute ages in years and days.
4. For each birthday, gather one life fact: lines today vs at birth, times changed, or the original commit subject (redacted if it matches secret patterns).
5. Write a wish per birthday: the smallest kind act (add one test, resolve the TODO, write the missing doc line). Wishes are suggestions; apply none without the user's yes.
6. Sort: oldest first. Cap the card at 5 birthdays; the private page lists all.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full birthday list with life facts and wishes. Share card (1080x1350): today's top birthday, age, life fact, wish. Caption included. Optional daily mode: one card per day.

Caption template: "Today my oldest file turns 4. It has survived 3 rewrites and one framework. Happy birthday, old friend."

## Why it spreads

Daily loop: a new birthday almost every day in any mature repo. Tag loop: teams tag the file's owner.

## Safety and privacy

Local git only. Share card shows file base names and ages, never author names or emails. No code changes without explicit approval.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

No matching tool found in novelty search (results were people-birthday apps). Anniversary framing for code artefacts with wishes is new as a skill.

## Example

EXAMPLE (made-up data): auth/session.ts turns 3 today. Born in commit 'add login'. Changed 41 times, still no test file. Wish: one test for the expiry path.
