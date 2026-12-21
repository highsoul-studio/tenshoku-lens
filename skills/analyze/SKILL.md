---
name: analyze
description: Analysis for the Japan job-change report. Scores postings in tenshoku/jobs.json with the scoring table and deal breakers in config.json, separates excluded jobs, and works out commute time, real pay, role fit, per-site profile checks and next steps. Use after collect.
---

# Analyze: scoring and filtering

Input: `tenshoku/config.json`, `tenshoku/jobs.json`. The `report` skill bundles the output into `data.json`.

## Language

Write every text value (reasons, `fitReason`, `pros`, `cons`, notes, next steps) in the report language, `display.lang` in `config.json`. Company and station names may stay as the posting writes them.

## 1. Filtering

Postings that break `config.rules` go to `excluded` (`company`, `position`, `salaryMin`, `salaryMax`, `location`, `reason`, `url`).

- Guaranteed salary (fixed monthly pay × 12) below `minGuaranteedYen` → "Guaranteed pay below minimum"
- Fixed overtime at or above `maxFixedOtHours` → "Fixed overtime over limit"
- Workplace outside `areas` → "Outside commuting area"
- Client-site work while `allowClientSite` is false → "Client-site (SES / dispatch)"
- Role completely different from what the user wants → "Role mismatch"

Don't loosen a rule or rewrite `rules` or `criteria` in `config.json` without asking. When a posting only might break a rule, keep it in `jobs`, put what to confirm first in `cons`, and list these jobs to the user when the analysis is done so they can decide:

- The posted pay is a range: exclude it only when even the top of the range is below `minGuaranteedYen`. When only the bottom is below, keep it.
- "Head office or client site", or client-site work described as possible: keep it. When client-site work is the normal arrangement, exclude it.

Keep jobs the user already applied to in `jobs` even if they break a rule, and note it in `cons`. Use the same reason wording each time so the report can group them (translated into the report language).

## 2. Commute

From the home station to the workplace's nearest station, leaving at 8:30 on a weekday morning: train time between stations plus the walk from the station to the office. Record the number of transfers. Use a route search site if the browser can read it; otherwise set `commuteStatus: "unknown"` and ask the user to check. Remote 3 or more days a week is `remote`, client-site work is `client`, outside the area is `outside`.

## 3. Real pay

The report does the math, so only enter the raw numbers accurately.
- With a monthly breakdown: `payType: "monthly"` with base pay, fixed overtime pay and allowances.
- Annual salary system (年俸制): `payType: "annual"` with the annual amount in yen.
- If overtime is paid in full and an average is stated: `avgOtHours` and an estimated `avgOtPay` (base pay ÷ (daily hours × 20.25) × 1.25 × average hours). Say in `note` that it is an estimate.
- No breakdown: `payType: "undisclosed"`.

## 4. Scores (`scores`)

Score with the max points and `desc` rules in `config.criteria`, as whole numbers from 0 to the max.

- **overtime**: higher with less fixed and average overtime. A discretionary work system hides the cap, so middle or lower. About half the max when not stated.
- **salary**: high when the guaranteed amount is at or above the current guaranteed amount (baseline), lower below it, about half the max when not stated.
- **ownProduct**: own gets full marks, inhouse 80%, mixed 60%, si 25%, ses 0. About half the max when `type` is not stated.
- **commute**: full marks within 25 minutes, less as it grows, full marks for remote 3+ days a week, 0 outside the area.
- **direction**: distance from the role levels and industry preferences in the interview.
- **chance**: chance of passing document screening, checking each required qualification against the user's history: years ("3+ years"), required skills, Japanese and English, lead experience. Leave the reasoning in `cons`.

The report computes the overall score, condition fit and chance percentages, so don't enter them. Say in `meta.disclaimer` that scores are estimates.

## 5. Judgment sentences

- `fit` (3 good fit, 2 partial, 1 poor fit) and a one-line `fitReason`
- 1 to 3 each of `pros` and `cons`. Discretionary work, fixed overtime of 45h or more, client-site work, too few years and fixed monthly pay below the current amount always go in `cons`.
- Notes per source (`notes`): 2 to 4 lines on standout companies, with company names in `**bold**`.

## 6. Profile checks and next steps

- `siteChecks`: `hi` or `md` when a site's registered current salary, target roles or self-PR differ from reality or are empty. Also mismatched career dates between sites.
- `nextSteps`: real actions, such as aligning the salary on every site, or confirming monthly base pay, fixed overtime hours and bonus track record first in interviews. For users on a work visa: after an offer, confirm with the company that the new work fits the current residence status, and notify the Immigration Services Agency of the change of affiliated organization within 14 days of joining (add that rules can change, so check the agency's guidance).

## What not to do

Don't promise an offer. Don't invent numbers a posting doesn't state. Don't take reputations from review sites.
