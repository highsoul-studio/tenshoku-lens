<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-en-dark.png">
    <img src="docs/images/banner-en-light.png" alt="tenshoku-lens: your job search in Japan, scored by what you actually want" width="100%">
  </picture>
</p>

<p align="center">
  <a href="README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-en-on-dark.png"><img src="docs/images/lang-en-on-light.png" width="112" height="36" alt="English"></picture></a>
  <a href="README.ko.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ko-off-dark.png"><img src="docs/images/lang-ko-off-light.png" width="112" height="36" alt="한국어"></picture></a>
  <a href="README.ja.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ja-off-dark.png"><img src="docs/images/lang-ja-off-light.png" width="112" height="36" alt="日本語"></picture></a>
  <a href="README.zh.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-zh-off-dark.png"><img src="docs/images/lang-zh-off-light.png" width="112" height="36" alt="中文"></picture></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-141A26" alt="MIT">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-0E8A8A" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Codex-AGENTS.md-2D5BD3" alt="Codex AGENTS.md">
  <img src="https://img.shields.io/badge/report-EN_·_KO_·_JA_·_ZH-8A4FB7" alt="EN KO JA ZH">
</p>

Job hunting in Japan usually means signing up with several recruiting agencies at once. Recruit Agent, doda, Workport, Geekly, Mynavi and others each send their own emails, scouts and "recommended jobs", and every posting words salary, overtime and requirements a little differently. tenshoku-lens is a plugin for Claude Code and Codex that reads all of that for you and puts it in one report, scored against what you care about.

## Start with one prompt

Open Claude Code in an empty folder and paste this. The agent checks what is missing, asks before installing anything, and then starts the interview.

```text
Set up tenshoku-lens and start my Japan job-change report. Go one step at a time, and ask me before you install anything or change any setting.

1. Plugin: check whether the tenshoku-lens plugin is installed. If it isn't, run
   claude plugin marketplace add highsoul-studio/tenshoku-lens
   claude plugin install tenshoku-lens@tenshoku-lens
   If /tenshoku-lens:start doesn't work afterwards, tell me to restart Claude Code and paste this prompt again.
2. Python: check that python3 works. If it doesn't, tell me how to install it for my OS.
3. Email: check whether you can search my mail (a Gmail or Outlook connector). If you can't, walk me through connecting one and wait. If I'd rather not, I'll paste emails into the chat instead.
4. Browser: check whether you can use a browser where I'm already signed in to job sites (for example Aside, ego lite or Claude in Chrome). If you can't, show me the options, point me to each one's setup guide, and wait. Never type my passwords or verification codes; I sign in myself.
5. Sites: ask which recruiting sites I use, and have me sign in to each one in that browser.
6. Run /tenshoku-lens:start and begin the interview in English.
```

<details>
<summary>Using Codex instead</summary>

```text
Set up tenshoku-lens and start my Japan job-change report. Go one step at a time, and ask me before you install anything or change any setting.

1. Clone https://github.com/highsoul-studio/tenshoku-lens into this folder if it isn't here, then read its AGENTS.md and follow it.
2. Check that python3 works. If it doesn't, tell me how to install it for my OS.
3. Check whether you can search my mail through an MCP server (Gmail or Outlook). If you can't, walk me through adding one to my Codex config and wait. If I'd rather not, I'll paste emails into the chat.
4. Check whether you can use a browser where I'm already signed in to job sites (for example Aside or ego lite). If you can't, show me the options, point me to each one's setup guide, and wait. Never type my passwords or verification codes; I sign in myself.
5. Ask which recruiting sites I use, and have me sign in to each one in that browser.
6. Start the interview in English.
```

</details>

Change the last line if you want the interview and report in Korean, Japanese or Chinese.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-en-dark.png">
  <img src="docs/images/flow-en-light.png" alt="Interview, collect, analyze, report" width="100%">
</picture>

1. Interview. One question at a time, with suggested answers: Japanese national or on a visa (and which status), the work you want, salary, and how you rank overtime, pay, own product, commute and role. The ranking becomes weights of 40, 20, 15, 15 and 10 points, plus 20 points for your chance of passing screening. It also asks how the report should look.
2. Collect. The agent searches your mail for messages from the agencies you use, then opens their recommended-job and scout pages in your signed-in browser. It only reads.
3. Analyze. Jobs that break your deal breakers go to an excluded list with the reason. The rest get scored, with commute time from your home station and the pay you are guaranteed every month (base, fixed overtime pay and fixed allowances, no bonus).
4. Report. Everything goes into `data.json`, and a small script builds one HTML file that opens in any browser. Ask for it, and Claude also turns the report into a private artifact you can open on your phone.

## What the report looks like

These screenshots use the bundled sample: a fictional person and fictional companies.

<img src="docs/images/light-en.png" alt="Report overview" width="100%">

<table>
  <tr>
    <td width="40%"><img src="docs/images/dark-en.png" alt="Company cards in dark mode"></td>
    <td width="40%"><img src="docs/images/matrix-en.png" alt="Condition fit against chance of passing"></td>
    <td width="20%"><img src="docs/images/mobile-en.png" alt="Mobile view"></td>
  </tr>
</table>

The report has a profile summary, a check of what each agency site shows about you (an out-of-date salary, for example), company cards, a scatter plot of condition fit against chance of passing, commute times, the posted minimum pay next to the guaranteed amount, a sortable ranking with a detail panel, the excluded jobs grouped by reason, and next steps.

The interface comes in English, Korean, Japanese and Simplified Chinese, with automatic, light and dark themes. You can hide sections you don't need:

```json
"display": { "lang": "en", "theme": "dark", "hide": ["commute"] }
```

Text inside your data (company notes, reasons) is written by the agent in the language you chose. Sample data in each language is in `skills/report/references/` (`sample.json` in English, plus `sample.ko.json`, `sample.ja.json` and `sample.zh.json`).

## What you need

| | What | Why |
|---|---|---|
| Agent | Claude Code (or Codex) | Runs the interview and the analysis |
| Mail | A Gmail or Outlook connector, added in your own Claude settings | Finds agency emails. You can paste emails instead |
| Browser | [Aside](https://aside.com), [ego lite](https://lite.ego.app/) ([GitHub](https://github.com/citrolabs/ego-lite)) or Claude in Chrome | Reads sites you are signed in to. The agent drives Aside and ego lite through their command line. You can hand over PDFs, screenshots or copied text instead |
| Python 3 | | Builds the HTML report. Without it, open the template and paste your `data.json` |

## Install by hand

Claude Code:

```text
/plugin marketplace add highsoul-studio/tenshoku-lens
/plugin install tenshoku-lens@tenshoku-lens
```

Then run `/tenshoku-lens:start`. To try a local copy, use `claude --plugin-dir ./tenshoku-lens`.

Codex and other agents: clone this repository and open it in your agent. `AGENTS.md` tells it which files to read and in what order.

## Your files

The agent creates a `tenshoku/` folder in your current directory:

| File | What it holds |
|---|---|
| `tenshoku/config.json` | Your interview answers and scoring table |
| `tenshoku/jobs.json` | Facts pulled from each posting |
| `tenshoku/data.json` | Everything the report needs |
| `tenshoku/tenshoku-report.html` | The report |

When new emails arrive, ask it to collect again. It adds new postings, updates the status of known ones (applied, rejected, withdrawn) and rebuilds the report.

## On your phone

Say "make the report an artifact so I can see it on my phone". Claude creates a private [artifact](https://code.claude.com/docs/en/artifacts) in your account and gives you a link; open it on your phone while signed in to the same Claude account. When the report is rebuilt, the same link is updated. This needs Claude Code signed in to claude.ai on a plan that includes artifacts. Without that, or in Codex, you get the HTML file.

## Your data, and what the agent won't do

The `tenshoku/` folder holds your career history, salary and application status, and `.gitignore` keeps it out of commits. The emails and postings the agent reads go to the AI service you use (Claude or ChatGPT, for example). The report is a single HTML file that sends nothing anywhere. If you ask for an artifact, the whole report, pay and application status included, is stored in your claude.ai account. It is private unless you share it. Most job postings forbid passing their contents to third parties, so keep the report for your own review.

The agent won't sign in for you or type passwords and verification codes. It won't apply, withdraw or reply to anyone unless you ask for that specific job and confirm. It doesn't collect reviews from OpenWork or similar sites, because their terms prohibit automated collection; you can add your own notes by hand. It won't fill in numbers a posting doesn't state.

## Repository layout

```
.claude-plugin/        plugin.json, marketplace.json
skills/
  start/               entry point and prerequisites
  interview/           interview and scoring table
  collect/             reading email and signed-in job sites
  analyze/             scoring, exclusions, commute, real pay
  report/              data schema, sample data, HTML template, build script
AGENTS.md              the same steps for Codex and other agents
docs/images/           banners and screenshots (sample data only)
```

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 HIGHSOUL STUDIO
