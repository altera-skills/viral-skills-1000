# Viral Skills 1000

**Original agent skills — each one in its own repository.**

Every skill is an original concept built to be shared: local-only data,
receipts-first outputs, and a share card designed to travel. Skills are ranked
by a transparent viral heuristic (familiarity + specificity + identity + visual
+ loop + safety + novelty). Scores are predictions, never guarantees.

## Published skills

| # | Skill | Trigger | Score | Hook |
|---|-------|---------|-------|------|
| 1 | [Echo Meter](https://github.com/altera-skills/echo-meter) | `/echo-meter` | 94 | How much does your AI just agree with you? A personal echo score from your own chats. |
| 2 | [Code Birthdays](https://github.com/altera-skills/code-birthdays) | `/code-birthdays` | 92 | Every day, some of your code has a birthday. Wish it well before it wishes you a bug. |
| 3 | [Comment Lies](https://github.com/altera-skills/comment-lies) | `/comment-lies` | 91 | Your comments are lying to you. This skill catches them with receipts. |
| 4 | [TODO Museum](https://github.com/altera-skills/todo-museum) | `/todo-museum` | 90 | A museum for the TODOs your codebase forgot. Now with carbon dating. |
| 5 | [File Yearbook](https://github.com/altera-skills/file-yearbook) | `/file-yearbook` | 90 | Superlatives for your files: Most Likely to Break Production, Class Clown, Most Changed. |
| 6 | [Regret Index](https://github.com/altera-skills/regret-index) | `/regret-index` | 89 | How fast do you undo your own work? Your Undo Half-Life, measured. |
| 7 | [Branch Wedding](https://github.com/altera-skills/branch-wedding) | `/branch-wedding` | 88 | Your branches have relationship statuses. Some have been engaged for two years. |
| 8 | [Endangered Packages](https://github.com/altera-skills/endangered-packages) | `/endangered-packages` | 88 | Conservation status for your dependencies: Least Concern to Extinct in the Wild. |

## The full catalog

The complete ranked catalog of all 1000 skills is in [CATALOG.md](CATALOG.md)
and [catalog.json](catalog.json). [REVIVED.md](REVIVED.md) lists the 536 skills
renamed with coined unique names. Sample share cards for the top 10 are in
[sample-cards/](sample-cards/).

## How to use a skill

Open any skill's repo, copy its `SKILL.md` (and `skill.yaml`) into your agent's
skills folder, then invoke its trigger (for example `/echo-meter`).

## Safety rules baked into every skill

- Local-only processing; nothing is uploaded by default.
- Secrets, keys, passwords, tokens, emails and account IDs are redacted.
- Roast code, patterns and artefacts — never people. No author names on public cards.
- Example output is always labelled as example/sample data.
- Viral scores are a heuristic, not a promise of reach.
