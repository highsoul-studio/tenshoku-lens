---
name: start
description: Entry point for creating or rebuilding a Japan job-change (転職) matching report. Use for requests like "start my tenshoku report", "転職レポートを作って" or "이직 공고 정리해 줘". Checks prerequisites, then runs the other skills in order: interview, collect, analyze, report.
---

# Japan job-change matching report: start

This plugin does not start with the report. It gets to know the user first, turns the answers into a scoring table, and only then collects postings.

## Language

These instructions are in English, but always talk to the user in the language they write in, and write the report in the language they choose in the interview (`display.lang`: `en`, `ko`, `ja` or `zh`). If the user hasn't chosen yet, use the language of their messages.

## Order

1. **Check prerequisites** (below). If something is missing, say in one line what it prevents, and carry on with what is possible.
2. **Working folder**: create `tenshoku/` in the current folder. It holds `config.json` (interview results), `jobs.json` (collected postings), `data.json` (report data) and `tenshoku-report.html`. Inside a git repository, suggest adding `tenshoku/` to `.gitignore`, because it holds personal data.
3. **Interview**: the `interview` skill. Produces `config.json`.
4. **Collect**: the `collect` skill. Reads postings from email and signed-in job sites into `jobs.json`.
5. **Analyze**: the `analyze` skill. Scores and filters each posting with the scoring table in `config.json`.
6. **Report**: the `report` skill. Builds `data.json` and one HTML file, plus a private Claude artifact for the phone if the user wants one.

If `tenshoku/config.json` already exists, skip the interview and only ask whether any conditions changed. To add new emails or postings, run steps 4 to 6 again.

## Prerequisites

| Prerequisite | Used for | Without it |
|---|---|---|
| An agent (Claude Code by default; Codex via `AGENTS.md`) | Everything | Cannot proceed |
| Mail access (a connector that reads Gmail, Outlook, etc.) | Reading job emails from recruiting agencies | The user pastes email text or gives files |
| A browser the agent can drive with the user's own sign-ins (Aside or ego lite through their command line, or Claude in Chrome) | Reading recommended jobs and scouts on each site's my-page | The user gives postings as PDF, screenshots or copied text |
| A tool that creates Claude artifacts (optional) | Opening the report on a phone | The report stays an HTML file on the computer |
| Python 3 | Building the HTML in the `report` skill | Paste `data.json` into "Use my data" on the template page |

Check prerequisites against the tools actually available in this session. Don't guess tool names and claim something is connected.

## Tell the user up front (briefly)

- The user signs in to sites themselves. The agent never asks for or types passwords.
- The agent only reads. It presses buttons such as apply, withdraw or "not interested" only when the user asks for that specific job, and after confirming.
- Most job postings may not be passed to third parties, so the report is for the user's own review.
- Reviews (kuchikomi) on company review sites such as OpenWork are not collected, because their terms prohibit automated collection.
