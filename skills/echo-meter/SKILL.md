---
name: echo-meter
description: "How much does your AI just agree with you? A personal echo score from your own chats. Trigger: /echo-meter. Local-only, receipts-first, share-card output."
---

# Echo Meter

How much does your AI just agree with you? A personal echo score from your own chats.

Slash: `/echo-meter` - Viral score (heuristic, 2026-12-05): 94/100

## When to use

Use when the user asks how much their AI agrees with them, wants an echo-chamber or sycophancy score, or types /echo-meter. Works on local AI chat exports or local agent session history the user points to.

## Not for

Not for judging other people's chats, not for political persuasion scoring of third parties, and not a clinical or scientific instrument.

## The original mechanic

Three separate dials from the user's own turns: Stance Echo (AI repeats the user's position back), Perspective Diversity (AI offers other views unprompted), and Uncertainty Honesty (AI admits limits). Combined into one Echo Level with a weekly trend and one anti-echo challenge for the next chat.

## Workflow

1. Confirm scope in one line: which local source to read, and that nothing leaves the machine. Read nothing the user did not name.
2. Ask which local source to read: an exported chat file, or a local agent history folder the user names. Read nothing else.
3. Parse turns into user/assistant pairs. Keep counts and short redacted snippets only; never copy full private conversations into outputs.
4. For each assistant reply after a user opinion or correction, classify: agrees-and-extends, agrees-only, adds-other-view, pushes-back, admits-uncertainty. Use transparent keyword + structure rules first, then agent judgement on borderline turns, and record the rule that fired.
5. Compute the three dials 0-100, the Echo Level (Independent Thinker / Healthy Sparring / Mild Echo / Echo Chamber / Mirror Mode), and the 4-week trend if dates exist.
6. Pick receipts: counts per class, the most common agreement phrase (phrase only, no private content), and the longest run of agree-only replies.
- Build the private page first (full receipts), then the share card from redacted aggregates only.
- Write the caption and show the user the card and caption. Post nothing without the user's explicit yes on the exact card.
- QA gates before delivery: every number on the card recomputes from the collected data; no author names, emails, secrets, or raw private text on the card; example numbers are labelled EXAMPLE and never mixed with real results.

## Outputs

Private page: dials, trend, receipts, challenge. Share card (1200x675): Echo Level, three dial bars, one receipt line, no chat text, no names. Caption for X included.

Caption template: "My AI agreed with me so much it earned a Mirror Mode rating. What's your Echo Level?"

## Why it spreads

Compare loop: friends compare Echo Levels and model-vs-model cards. Weekly trend gives a return reason.

## Safety and privacy

Local only, nothing uploaded. Share card carries scores and counts only, never conversation text. Roast the pattern, never the person. Label the score a fun heuristic, not a scientific measure.

## Anti-patterns

- Never invent a number, date, or receipt. If data is missing, say which part cannot be scored.
- Never present a heuristic score as a scientific measure.
- Never post, send, or upload anything without the user's yes on the exact output.
- Never rank or name people. Artefacts and patterns only.

## Novelty note (checked 2026-12-05)

Close neighbours found: academic EchoIndex research (2026) and Project Dopus (measures when Claude backs down after pushback). Difference: Echo Meter is a personal, multi-source skill scoring stance echo + diversity + uncertainty with a share card and anti-echo challenge; neither neighbour is that skill.

## Example

EXAMPLE (made-up data): Echo Level: Mild Echo (62). Stance Echo 71, Diversity 44, Uncertainty 58. Receipt: 38 agree-only replies in a row at the longest run. Challenge: ask for the strongest counter-argument first, three chats in a row.
