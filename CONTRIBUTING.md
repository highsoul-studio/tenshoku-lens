# Contributing

Thanks for taking a look. Bug reports, translations and support for more agencies are all welcome.

## Before you open an issue or pull request

- **Never include real personal data.** No real names, salaries, resumes, emails or job postings, yours or anyone else's. Use the fictional samples in `skills/report/references/` (`sample.json` in English, plus `sample.ko.json`, `sample.ja.json` and `sample.zh.json`), or make up your own.
- Job postings from agencies are usually not allowed to be shared with third parties. Describe the format instead of pasting a posting.
- Don't add code that collects reviews from OpenWork or other review sites, or that signs in, applies or sends messages on a user's behalf.

## Where things live

| Change | Files |
|---|---|
| Interview questions or scoring weights | `skills/interview/` |
| How postings are read from email and agency sites | `skills/collect/` |
| Scoring rules, exclusions, commute and pay | `skills/analyze/` |
| Data format | `skills/report/references/schema.json` |
| Report layout and translations | `skills/report/assets/report-template.html` |

The report template is a single HTML file with its CSS, script and translations inside. UI strings are looked up by their English text; the `I18N` object holds the Korean, Japanese and Chinese versions. If you add a string, add all three translations.

Write skills, docs and code comments in English. The plugin still talks to each user in their own language and writes the report in the language they pick.

## Checking a change to the report

```bash
python3 skills/report/scripts/build_report.py skills/report/references/sample.json /tmp/report.html
```

Open `/tmp/report.html` and check it at a phone width (about 390px) and a desktop width, in light and dark themes, and in each language you touched.

## Pull requests

Keep each pull request to one change, and say in the description what a user will see differently.
