---
name: endangered-packages
description: "Conservation status for your dependencies: Least Concern to Extinct in the Wild. Trigger: /endangered-packages. Local-only, receipts-first, share-card output."
---

# Endangered Packages

Conservation status for your dependencies: Least Concern to Extinct in the Wild.

Slash: `/endangered-packages` - Viral score (heuristic, 2026-12-05): 88/100

## When to use

Use when the user asks which dependencies are risky, outdated or unmaintained in a fun format, or types /endangered-packages. Works on a local project with a lockfile or manifest.

## Not for

Not a security audit. It does not replace vulnerability scanning; it reports maintenance health only.

## The original mechanic

IUCN-style conservation status per dependency from maintenance signals: version age in the lockfile, major versions behind (from local metadata where available), single-maintainer hints, and deprecation flags. Statuses: Least Concern, Near Threatened, Vulnerable, Endangered, Critically Endangered, Extinct in the Wild (deprecated/removed). One species gets a conservation poster.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Read the manifest and lockfile locally (package.json/package-lock, requirements, Cargo, go.mod, etc.). List direct dependencies with pinned versions.
3. Gather maintenance signals available locally: version age if lockfile metadata carries dates, deprecation markers in the tree, duplicate versions of the same package. Only query a public registry if the user explicitly approves network use; default is local-only and says so.
4. Assign a conservation status per package by transparent rules, and record which signals fired.
5. Pick the poster species: the most endangered package the project actually imports in many files (count import sites locally).
6. Suggest one conservation action: upgrade, replace, or adopt (vendor/fork) with the reason. Apply nothing without approval.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full species list with statuses and signals. Share card (1080x1350): conservation poster for the poster species. Caption included.

Caption template: "One of my dependencies is Critically Endangered. It has not been fed since 2021. Adoption applications open."

## Why it spreads

Tag loop: devs compare endangered counts. Seasonal: re-check statuses each quarter.

## Safety and privacy

Local by default; registry lookups only with explicit approval and named in the report. No vulnerability claims; maintenance health only.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Neighbour found: npm-zoo, a malicious-package list (different meaning). Conservation-status framing from local maintenance signals is new as a skill.

## Example

EXAMPLE (made-up data): request-legacy-lib: Critically Endangered. Signals: pinned version 4 years old, deprecated flag present, imported in 23 files.
