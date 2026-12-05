---
name: comment-lies
description: "Your comments are lying to you. This skill catches them with receipts. Trigger: /comment-lies. Local-only, receipts-first, share-card output."
---

# Comment Lies

Your comments are lying to you. This skill catches them with receipts.

Slash: `/comment-lies` - Viral score (heuristic, 2026-12-05): 91/100

## When to use

Use when the user asks which comments in their code are stale or wrong, wants a comment honesty check, or types /comment-lies. Works on a local codebase.

## Not for

Not a linter replacement and not for style comments. Only comments that make a checkable claim about the code near them.

## The original mechanic

Lie detector for prose: extracts claim-comments (units, guarantees, 'temporary', 'do not touch', 'always/never', param docs), checks each claim against the adjacent code and blame age, and verdicts it True, Stale, or Lying with a polygraph-style card. The oldest lie gets a headline.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Scan source files for comments containing claim words: always, never, temporary, hack, do not, must, returns, in seconds/ms, thread-safe, sorted, cached, TODO with a date promise. Skip generated and vendored folders.
3. For each claim, read the next 30 lines of code and test the claim mechanically where possible (units, sort calls, cache presence, param names vs doc).
4. Blame the comment line for its age. A claim older than the code under it is Stale until proven True.
5. Verdict each: True (code backs it), Stale (was true, code moved), Lying (code contradicts it now). Record the exact code line as receipt.
6. Rank lies by danger: wrong-unit and wrong-guarantee first, harmless stale last.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: every verdict with comment, code receipt, age, and a one-line fix suggestion. Share card (1200x675): polygraph verdict on the biggest lie, counts of True/Stale/Lying. Caption included.

Caption template: "My codebase has a comment that has been lying since 2021. The polygraph has spoken."

## Why it spreads

Tag loop: teams challenge each other to find a bigger lie. Weekly re-scan shows lies fixed.

## Safety and privacy

Local only. Share card shows the comment text and verdict, never author names. Fix suggestions are proposals; edit nothing without the user's yes.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Neighbours found: educational 'comment lies' articles and quizzes. No detector skill that verdicts a user's own comments with code receipts and a share card was found.

## Example

EXAMPLE (made-up data): '// returns seconds' above a function returning milliseconds. Verdict: Lying, age 3 years. Receipt: return value multiplied by 1000 two lines below.
