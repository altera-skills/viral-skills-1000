---
name: test-olympics
description: "Your test suite competes: flakiest test takes gold, slowest takes the marathon. Trigger: /test-olympics. Local-only, receipts-first, share-card output."
---

# Test Olympics

Your test suite competes: flakiest test takes gold, slowest takes the marathon.

Slash: `/test-olympics` - Viral score (heuristic, 2026-12-05): 87/100

## When to use

Use when the user wants a fun report on flaky or slow tests, or types /test-olympics. Works from local test reports or by running the suite repeatedly with approval.

## Not for

Not a CI replacement. It reports on existing results; it does not change test code.

## The original mechanic

Olympic events scored from real test data: Flakiness (pass/fail flips across runs), Marathon (slowest tests), Photo Finish (tests near the timeout), Comeback (failed then passed on retry), and Ironman (most assertions). Medal table per test file, with one gold-medal ceremony card.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Prefer existing local reports (JUnit XML, JSON reporters, CI artifacts the user points to). If none exist, ask before running the suite; never run tests unasked.
3. Per test, compute: runs, flips (result changes between runs), median duration, retries-to-pass, assertion count where available.
4. Award events by rule and build the medal table by test file (gold/silver/bronze per event).
5. Write the ceremony: gold medallist story from its numbers (flips, durations), and one training tip (the likely flake cause class: timing, order, shared state, network) labelled as a hypothesis.
6. If only one run of data exists, say flakiness cannot be scored and award only duration/assertion events.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: full medal table and per-test stats. Share card (1200x675): gold medallist with its numbers. Caption included.

Caption template: "Gold medal for flakiness goes to a test that flipped 14 times this week. The crowd goes mild."

## Why it spreads

Compare loop: medal tables compare across repos and weeks. Weekly games during flake-fix sprints.

## Safety and privacy

Read existing reports first; running tests needs explicit approval. Test names on cards only with user approval if they reveal product details.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Neighbours found: serious flaky-test dashboards. No Olympic-events skill with medal tables and ceremony cards was found.

## Example

EXAMPLE (made-up data): Gold, Flakiness: checkout.spec 'applies coupon', 14 flips in 30 runs. Marathon: report.spec, median 48s.
