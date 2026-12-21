#!/usr/bin/env python3
"""Embed a data JSON into the report template to make one self-contained HTML file.

Usage: python3 build_report.py <data.json> [output.html]
- Template: ../assets/report-template.html next to this script
- The data goes only inside the HTML; it is never sent outside the browser that opens the file.
"""
import json, math, sys, pathlib

SCORES = ["overtime", "salary", "ownProduct", "commute", "direction", "chance"]
STATUS = ["applied", "todo", "rejected", "declined"]
TYPE = ["own", "inhouse", "mixed", "si", "ses"]

def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)

def check(d):
    """Same rules as check() in report-template.html. Keep the two in step."""
    if not isinstance(d, dict): return ["The top level is not a { } object"]
    errs = []
    if d.get("schemaVersion") != 1: errs.append("schemaVersion must be 1")
    jobs, sources = d.get("jobs"), d.get("sources")
    if not isinstance(jobs, list) or not jobs: errs.append("jobs is empty"); jobs = []
    if not isinstance(sources, list) or not sources: errs.append("sources is empty"); sources = []
    if any(not isinstance(s, dict) or not s.get("id") for s in sources): errs.append("every source needs an id")
    ids = [s.get("id") for s in sources if isinstance(s, dict)]
    seen = []
    for i, j in enumerate(jobs):
        w = f"jobs[{i}]"
        if not isinstance(j, dict): errs.append(f"{w} is not an object"); continue
        if not j.get("id"): errs.append(f"{w}.id is missing")
        elif j["id"] in seen: errs.append(f"{w}.id is duplicated: {j['id']}")
        else: seen.append(j["id"])
        if not j.get("company"): errs.append(f"{w}.company is missing")
        if j.get("source") not in ids: errs.append(f"{w}.source is not in sources: {j.get('source')}")
        sc = j.get("scores")
        if not isinstance(sc, dict) or any(not is_num(sc.get(k)) for k in SCORES): errs.append(f"{w}.scores needs all six numbers")
        if j.get("status") and j["status"] not in STATUS: errs.append(f"{w}.status must be one of {', '.join(STATUS)}: {j['status']}")
        if j.get("type") and j["type"] not in TYPE: errs.append(f"{w}.type must be one of {', '.join(TYPE)}, or left out if not stated: {j['type']}")
    return errs

def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 build_report.py <data.json> [output.html]")
    src = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name("tenshoku-report.html")
    tpl = pathlib.Path(__file__).resolve().parent.parent / "assets" / "report-template.html"
    data = json.loads(src.read_text(encoding="utf-8"))
    errs = check(data)
    if errs:
        sys.exit("Please fix the data:\n- " + "\n- ".join(errs[:10]))
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    html = tpl.read_text(encoding="utf-8")
    marker = '<script id="report-data" type="application/json">null</script>'
    if marker not in html:
        sys.exit("Could not find the data slot in the template")
    out.write_text(html.replace(marker, f'<script id="report-data" type="application/json">{payload}</script>'), encoding="utf-8")
    print(f"Built: {out}")

if __name__ == "__main__":
    main()
