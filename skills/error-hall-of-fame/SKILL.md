---
name: error-hall-of-fame
description: "Your most-seen errors, inducted with trophies. One gets retired when it finally stops. Trigger: /error-hall-of-fame. Local-only, receipts-first, share-card output."
---

# Error Hall of Fame

Your most-seen errors, inducted with trophies. One gets retired when it finally stops.

Slash: `/error-hall-of-fame` - Viral score (heuristic, 2026-12-05): 86/100

## When to use

Use when the user asks what errors they hit most, wants a fun error report, or types /error-hall-of-fame. Works on local log files, test reports, or CI artifacts the user points to.

## Not for

Not error monitoring and not for production incident response. Local files only, retrospective and fun.

## The original mechanic

Hall-of-fame induction: error messages are normalised into signatures (numbers, paths and ids stripped), counted, and ranked. Top signatures are inducted with trophies (Most Valuable Error, Lifetime Achievement, Rookie of the Year), and signatures absent for 30+ days get a retirement ceremony.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Read only the log/report files the user names. Extract error lines; strip secrets, tokens, emails, absolute paths and ids before counting.
3. Normalise each error into a signature (message template with variable parts replaced). Count per signature and per week where dates exist.
4. Award trophies by rule: Most Valuable Error (highest count), Lifetime Achievement (longest span), Rookie of the Year (newest frequent signature), Comeback (returned after 30+ quiet days).
5. Retirement list: signatures with 30+ days of silence after being frequent. Write each a one-line retirement speech from its stats.
6. Suggest one fix-first error: frequent + recent + concentrated in one file, with the receipt.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full induction list, counts, retirement speeches. Share card (1200x675): the MVP error trophy with its count. Caption included.

Caption template: "Inducted into my Error Hall of Fame: one message I have seen 312 times. It gets a trophy and a fix."

## Why it spreads

Weekly inductions as logs grow. Tag loop: devs compare MVP errors; retirement ceremonies get posted when a fix lands.

## Safety and privacy

Local files only. Signatures are scrubbed of secrets and personal data before display; raw log lines never go on share cards.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

No error hall-of-fame tool found in novelty search (results were unrelated accessibility audits). Signature induction with retirement ceremonies is new as a skill.

## Example

EXAMPLE (made-up data): MVP: 'Cannot read properties of undefined (reading id)', 312 sightings, first seen 8 months ago. Retired: 'ECONNRESET' after 41 quiet days.
