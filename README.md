# 1000 Viral Agent Skills

1000 original, share-ready skills for AI coding agents (Claude Code style `SKILL.md` folders).

Every skill turns your own local data — git history, test reports, AI chat sessions, calendars, notes and more — into a result worth screenshotting: a score, a verdict, a medal table, a birthday card. Every number is computed from real local receipts. Nothing is invented, nothing leaves your machine, and people are never ranked or named on share cards.

## Highlights

| # | Skill | What it does |
|---|-------|--------------|
| 1 | **Echo Meter** `/echo-meter` | How much does your AI just agree with you? A personal echo score from your own chats. |
| 2 | **Code Birthdays** `/code-birthdays` | Every day, some of your code has a birthday. Wish it well before it wishes you a bug. |
| 3 | **Comment Lies** `/comment-lies` | Your comments are lying to you. This skill catches them with receipts. |
| 4 | **TODO Museum** `/todo-museum` | A museum for the TODOs your codebase forgot. Now with carbon dating. |
| 5 | **File Yearbook** `/file-yearbook` | Superlatives for your files: Most Likely to Break Production, Class Clown, Most Changed. |
| 6 | **Regret Index** `/regret-index` | How fast do you undo your own work? Your Undo Half-Life, measured. |
| 7 | **Branch Wedding** `/branch-wedding` | Your branches have relationship statuses. Some have been engaged for two years. |
| 8 | **Endangered Packages** `/endangered-packages` | Conservation status for your dependencies: Least Concern to Extinct in the Wild. |
| 9 | **Test Olympics** `/test-olympics` | Your test suite competes: flakiest test takes gold, slowest takes the marathon. |
| 10 | **Error Hall of Fame** `/error-hall-of-fame` | Your most-seen errors, inducted with trophies. One gets retired when it finally stops. |

Plus 990 more — see [CATALOG.md](CATALOG.md) for the full ranked list.

## How to use a skill

Each skill is a folder under [`skills/`](skills/) with:

- `SKILL.md` — the skill itself: trigger, workflow, safety rules and an example
- `skill.yaml` — metadata (name, title, description, category)

Copy any skill folder into your agent's skills directory (for example `~/.claude/skills/<skill-name>/`), then invoke it by its slash command or by describing what you want. `code-birthdays` also ships a tested local script (`skills/code-birthdays/scripts/code_birthdays.py`).

## Design rules (every skill)

- **Local-only.** Data is read from your own machine; nothing is uploaded by default.
- **Receipts first.** Every joke, score and label is computed from your real data. Missing data is stated, never invented.
- **Private page, public card.** Full detail stays private; the share card carries redacted aggregates only — no names, emails, secrets or raw private text.
- **Artefacts, not people.** Skills roast code, files and patterns. They never rank or name people.
- **Your yes before posting.** Every skill shows you the card and caption first. Nothing posts without your approval.

## About the ranking

Skills are ranked 1–1000 by a transparent heuristic (format familiarity, personal-data specificity, identity-label strength, share-card visual, social loop, safety ease, novelty). The score predicts shareability mechanics; it does not guarantee virality. The top 10 were individually novelty-checked against existing tools; the full set was screened against known benchmarks (Claude Wrapped, Code Eulogy, Repo Dating Profile, court-style skills) so no concept duplicates them. 536 skills carry coined unique names (see [REVIVED.md](REVIVED.md)) after a uniqueness pass removed template-sounding names.

## Sample cards

See [`sample-cards/`](sample-cards/) for sample share cards (labelled sample data).

## License

No license file is included yet, so default copyright applies. If you would like to reuse these skills beyond personal use, open an issue.
