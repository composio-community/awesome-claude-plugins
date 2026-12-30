---
name: advertised-pay
description: Compare employer salary ranges in job posting JSON by country, currency and pay period. Use for posted pay benchmarks or a pay disclosure audit.
---

# Advertised Pay

## When to Use This Skill

Use this when a hiring team wants to check how comparable roles advertise pay or a candidate wants to understand the posted range. This measures offers in listings. For actual earnings, use a wage survey or payroll records.

## What This Skill Does

Group employer pay by country, currency and period. Count each posting once even if it appears in two cities. Keep hourly rates, annual salaries and day rates separate. Count offers with only a floor or ceiling separately so missing bounds never become zero.

## How to Use

Start with a user-supplied JSON export. Keep it local. Use one role family, location and seniority band at a time. Require an ID per posting. Map fields to this example only if the source identifies the amount as employer pay. Keep estimates separate. The script expects positive amounts and treats zero as missing.

```json
{"jobs":[
  {"id":1,"country":"US","salary":{"source":"employer","currency":"USD","period":"HOUR","min":24,"max":30}},
  {"id":2,"country":"US","salary":{"source":"employer","currency":"USD","period":"HOUR","min":0,"max":32}},
  {"id":3,"country":"US","salary":{"source":"employer","currency":"USD","period":"HOUR","min":28,"max":28}},
  {"id":4,"country":"US","salary":null}
]}
```

Run the bundled Python 3 script from this skill directory. It reads standard input and writes JSON to standard output. It uses no network or third-party packages.

```sh
python3 scripts/pay.py < jobs.json
```

For a demonstration without a file, use the rotating [US sample](https://thejobsapi.com/docs/skills/salary-research). The command sends only the page size. Never send a user's data to this endpoint.

```sh
curl -fsS 'https://api.thejobsapi.com/v1/demo/jobs?limit=100' | python3 scripts/pay.py
```

## Example

> Do these four hourly ads support a typical offer of $32?

Two ads provide both bounds. The median lower bound is $26 and the median upper bound is $29. One of those two offers is fixed at $28. The third ad gives only a ceiling of $32. The fourth has no salary. There is no evidence that $32 is typical.

## Tips

- Report the count behind each median, including the number of fixed rates. Do not infer individual earnings from the midpoint.
- A single page is a subset unless completeness has been verified. Treat the demo as a workflow check only.
- To measure disclosure, start with all ads, including those without salaries. Inspect exclusions before labeling a posting as missing pay. Invalid ranges or estimates can also be excluded.
- If the same ID has conflicting salaries, resolve its current version before running the script. It keeps the first record.

## Common Use Cases

Compare posted hourly ranges across store locations, audit missing pay by role, or check whether a proposed range overlaps comparable listings.

Adapted from the [salary research skill](https://github.com/thejobsapi/skills/tree/main/skills/salary-research) by The [Jobs API](https://thejobsapi.com) under MIT.
