---
name: interview
description: Interview for the Japan job-change report. Asks one at a time about nationality and residence status, the work the user wants, priorities (overtime and work-life balance, salary, industry and so on), deal breakers, current pay, and how the report should look (language, dark mode, sections to hide), then writes tenshoku/config.json including the scoring table. Called by the start skill, or when the user asks to change their conditions.
---

# Interview: ask about the user first

## How to ask

- **Conduct the interview in the user's language.** Translate the questions in `references/questions.md` naturally; don't paste English to a user who writes in Korean, Japanese or Chinese.
- **One question at a time.** When there are choices, offer 2 to 5 options with the recommended one first. After each answer, restate it in one line and move on.
- Ask first for a resume, career history or site profile. Don't ask about anything you can read there; just confirm it ("I read it this way. Is that right?").
- If an answer is unclear, ask once more. If it is still open, use the default and say so.
- Never ask for My Number, residence card or passport numbers, bank account numbers or site passwords. If the user offers one, don't use it and tell them to delete it.

## Question order

Exact wording and options are in `references/questions.md`. The outline:

1. **About you**: nationality (Japanese or not), and if not, residence status and its expiry month; Japanese level (JLPT etc.); English; whether relocation is possible
2. **Current job**: company size, work, years of experience, skills. The user decides whether to count a pre-hire or contract period
3. **Work you want**: target roles in order of preference, 2 to 4 levels (for example 1st data engineer, 2nd SaaS backend, 3rd infrastructure); industries to seek and to avoid
4. **Priorities**: rank five things from most to least important
   - Overtime and work-life balance / salary (guaranteed part) / own product or not / commute and remote / role direction and industry
5. **Deal breakers** (jobs that break these go to "Excluded" in the report): minimum guaranteed salary, maximum fixed overtime hours, commuting area, whether client-site work (SES, dispatch) is acceptable, anything else
6. **Current pay breakdown**: base pay, fixed overtime pay and its hours, allowances (housing etc.), commuting allowance, annual bonus, daily contracted hours. Say that one payslip is enough
7. **Home station** for commute: only the station name, not the home address
8. **Services in use**: Recruit Agent, doda, Workport, Geekly, Mynavi, BizReach, Green, LinkedIn and others. The current salary and target roles registered on each site (used for the site check)
9. **Report appearance**:
   - Language: English / Korean / Japanese / Simplified Chinese (`en`, `ko`, `ja`, `zh`). Recommend the language of the conversation first; recommend Japanese to Japanese nationals
   - Theme: auto (follows the device) / light / dark
   - Sections they don't need: profile, site check, scoring criteria, company cards, scatter plot, commute, real pay, ranking, excluded jobs, notes
   - Whether they also want it on their phone as a private Claude artifact (only when this session can create artifacts). Say that the report would then be stored in their claude.ai account. Default: no
   - Anything they especially want to see (for example real pay over commute). If they want a chart the template doesn't have, say the `report` skill can edit a copy of the template

## Turning answers into a scoring table

The six `criteria` keys (overtime, salary, ownProduct, commute, direction, chance) are fixed. The ranking from step 4 sets the maximum points for the first five; chance stays at 20.

| Rank | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Max points | 40 | 20 | 15 | 15 | 10 |

- Overtime and work-life balance → overtime, salary → salary, own product → ownProduct, commute and remote → commute, role direction and industry → direction
- Write each criterion's `label` and `desc` in the user's report language, using their own words. Example for direction, from the role levels in step 3: "Data engineering 32–40, SaaS backend 24–30, infrastructure 16–20, other 0–15". Example for salary: "Higher at or above the current guaranteed ¥4.44M, lower below it"
- If the user wants different points, follow them. Only mention that the first five are easier to read if they add up to 100
- `directionLabel` is the target direction in a few words (for example "Data / backend direction")

## Saving

Save the following to `tenshoku/config.json`. Key names match `references/schema.json` in the `report` skill. All text values are in the report language.

```json
{
  "schemaVersion": 1,
  "meta": {"title": "...", "homeStation": "...", "updated": "YYYY-MM-DD"},
  "display": {"lang": "en", "theme": "auto", "hide": []},
  "profile": {"sourceNote": "...", "facts": [], "skills": [], "focusSkills": [], "strengths": [], "risks": []},
  "japan": {"visa": "...", "visaExpiry": "YYYY-MM", "jlpt": "...", "relocation": false, "note": ""},
  "baseline": {"monthlyBase": 0, "fixedOtPay": 0, "fixedOtHours": 0, "allowances": 0, "allowanceNote": "", "commuteMonthly": 0, "bonusAnnual": 0, "dailyHours": 8, "note": ""},
  "criteria": {"overtime": {"label": "Overtime", "max": 15, "desc": "..."}},
  "directionLabel": "...",
  "sources": [{"id": "R", "name": "Recruit Agent", "color": "#2D5BD3"}],
  "rules": {"minGuaranteedYen": 0, "maxFixedOtHours": 45, "areas": ["Greater Tokyo"], "allowClientSite": false, "other": []},
  "artifact": {"want": false, "url": ""}
}
```

`rules` is not used by the report; the `analyze` skill uses it to decide exclusions. `artifact` isn't either; it tells the `report` skill whether to make a phone view and which link to update. After saving, show the scoring table (criterion, max points, rule) as a table and ask whether to start collecting postings with it.
