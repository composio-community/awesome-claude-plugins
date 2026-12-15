---
name: search-console
description: Answers questions from the site's own Google Search Console data: what moved, which pages are close to page one, which queries lost clicks and whether a URL is indexed. Use when the human asks how their site is doing on Google, or before buying any keyword data.
---

# Search Console

**Expected spend:** $0. Every tool in this skill is free.

**Stop rule:** this skill never calls a paid tool. If the answer needs paid data (keyword volumes, competitor rankings), stop, name the tool and its price, and let the human choose. If Search Console is not linked and the human does not want to link it, stop.

## Tools

- `gsc_sites`
- `gsc_connect`
- `gsc_overview`
- `gsc_insights`
- `gsc_performance`
- `gsc_inspect_url`
- `results_get`

## Steps

1. Call `gsc_sites`. If nothing is linked, call `gsc_connect`, show the link and wait for the human to say it is done.
2. For a summary of every site, call `gsc_overview` with `days: 28`.
3. For one site, call `gsc_insights`. It returns what rose, what fell and the queries sitting in positions 5 to 20.
4. For a custom cut, call `gsc_performance` with the `dimensions`, `days` and `filters` you need. Set `compare: true` to see the change against the previous period.
5. When a page is missing from results, call `gsc_inspect_url` with its `url`.
6. Long tables are trimmed in the reply. Read every row with `results_get` and the `result_id`.
7. Report at most five findings, each with the number behind it and one action.

## Rules

- Search Console data runs about three days behind. Say so when the human asks about today.
- Do not guess search volumes from impressions. Offer `keywords_metrics` with its price if they matter.
