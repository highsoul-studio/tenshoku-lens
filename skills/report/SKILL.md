---
name: report
description: Builds the Japan job-change matching report. Bundles config.json and the analyzed postings into tenshoku/data.json in the references/schema.json format, then embeds it into assets/report-template.html with scripts/build_report.py to make one self-contained HTML file (tenshoku-report.html). Use after analyze, or to rebuild after changing display settings.
---

# Building the report

## 1. Bundle data.json

Follow `references/schema.json`. A complete example is `references/sample.json` (fictional person and companies, English). The same sample in other languages: `sample.ko.json`, `sample.ja.json`, `sample.zh.json`.

- From `config.json`: `meta`, `display`, `profile`, `japan`, `baseline`, `criteria`, `directionLabel`, `sources`
- From the `analyze` results: `jobs` (with scores), `excluded`, `siteChecks`, `notes`, `nextSteps`
- Leave out `rules`.
- Write every sentence in the same language as `display.lang`. The template translates its own interface text, but not the text inside the data.
- The only emphasis is `**bold**`. Don't put HTML in (it would show as text).
- Leave out contact details, home address, ID numbers and original email text.

## 2. Checks

- Every `jobs[].source` exists in `sources[].id`, and no `jobs[].id` repeats
- All six `scores` are numbers
- `status` and `type`, when present, use only the values in the schema. Leave a value out when the posting doesn't state it; the report then shows "Not stated"
- Units: `salaryMin`/`salaryMax` are in 10,000 yen (man-yen); `salary.*` and `baseline.*` are in yen

## 3. Build the HTML

```bash
python3 <this skill folder>/scripts/build_report.py tenshoku/data.json tenshoku/tenshoku-report.html
```

The script runs the checks again and embeds the data in the HTML. Tell the user to open the file in a browser. The file itself sends its data nowhere.

If Python isn't available, tell the user to open `assets/report-template.html` as is and paste `data.json` into "Use my data" at the top. The data then stays only in that browser's storage.

## 4. Phone view: a Claude artifact, only on request

Do this when the user asks to see the report on a phone or as an artifact, or when `artifact.want` in `config.json` is `true`. Otherwise stop at the HTML file.

1. Check that this session has a tool that creates Claude artifacts. In Claude Code it needs a claude.ai sign-in (`/login`) and a plan that includes artifacts (https://code.claude.com/docs/en/artifacts). Without it, say so and leave the HTML file as the result. Don't upload the report to another host as a substitute.
2. Before the first upload, tell the user what it means and wait for a yes: the whole report, including career, pay and application status, is stored in their claude.ai account. It starts private to them.
3. Create the artifact from `tenshoku/tenshoku-report.html` as is. Don't rewrite or summarize the page.
4. Save the link as `artifact.url` in `tenshoku/config.json` and give it to the user. They open it on the phone signed in to the same Claude account.
5. After a rebuild, update that same artifact instead of creating a new one.

Never share the artifact or make it public. Most postings may not be passed to third parties, so if the user wants to share it, remind them of that and leave the sharing to them.

## 5. Display settings

Change them through `display`. To rebuild, edit only `display` in `data.json` and repeat step 3.

- `lang`: `en`, `ko`, `ja`, `zh` (Simplified Chinese)
- `theme`: `auto` (follows the device or app), `light`, `dark`
- `hide`: sections to hide. `profile`, `sites`, `weights`, `cards`, `matrix`, `commute`, `salary`, `ranking`, `excluded`, `notes`

If the user wants a chart or layout the template doesn't have, copy `assets/report-template.html` into `tenshoku/` and edit the copy. Don't change the data format (`schema.json`). In the edited copy, still insert data values only as text (through `esc()`).

## 6. What to tell the user

Say it in the user's language.

- Conclusion first: N jobs in progress, N priority candidates (condition fit 65+ and chance 50+), N excluded
- One line if the per-site check found something to fix
- That the report is for their own review and the scores are estimates
- The artifact link, if one was made. If not, one line saying it can also be made into a private Claude artifact for the phone (only when this session has the tool)
- That when new postings arrive they can run `collect`, `analyze` and this skill again, keeping a copy of the previous `data.json` before overwriting
