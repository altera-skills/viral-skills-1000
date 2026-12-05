---
name: todo-museum
description: "A museum for the TODOs your codebase forgot. Now with carbon dating. Trigger: /todo-museum. Local-only, receipts-first, share-card output."
---

# TODO Museum

A museum for the TODOs your codebase forgot. Now with carbon dating.

Slash: `/todo-museum` - Viral score (heuristic, 2026-12-05): 90/100

## When to use

Use when the user asks for their oldest TODOs, wants a fun technical-debt exhibit, or types /todo-museum. Works on a local git repo.

## Not for

Not a CI gate and not a debt tracker. It exhibits; it does not enforce.

## The original mechanic

Museum curation: every TODO/FIXME/HACK is carbon-dated by blame, grouped into wings (Ancient, Classical, Modern), and labelled like an exhibit with provenance. The gift shop sells one souvenir: the single TODO to fix this week.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Scan for TODO, FIXME, HACK, XXX markers in comment context only. Record file, line, text (redacted for secrets).
3. Blame each marker for its true age in days. Sort oldest first.
4. Assign wings by age: Ancient (2+ years), Classical (6 months-2 years), Modern (under 6 months).
5. Write exhibit labels: title from the marker text, provenance (file and age, no author), and one dry curator note grounded in the surrounding code.
6. Pick the gift-shop souvenir: the oldest marker whose fix looks smallest (fewest lines around it).
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full exhibit catalogue with labels and a fix-first suggestion. Share card (1200x675): oldest exhibit with age and curator note. Caption included.

Caption template: "Welcome to my TODO Museum. Exhibit one has been 'temporary' since 2022."

## Why it spreads

Tag loop: every dev has a museum; compare oldest exhibits. Seasonal: re-open the museum each quarter.

## Safety and privacy

Local only. No author names on cards. Marker text is screened for secret patterns before display.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Neighbour found: todoage, a serious CLI that tables TODO ages for CI. Difference: TODO Museum is a curated exhibit skill with wings, labels, a souvenir pick and a share card; todoage is a CI gate with a table.

## Example

EXAMPLE (made-up data): Exhibit 001, 'validate amount before charging', age 418 days, Wing: Classical. Curator note: the charge function still does not validate. Souvenir pick: this one.
