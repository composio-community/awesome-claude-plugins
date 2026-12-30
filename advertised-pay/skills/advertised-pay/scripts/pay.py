"""Read search JSON from stdin. Summarize comparable employer ranges."""
import json
import math
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from statistics import median as middle


def median(values):
    value = middle(Decimal(str(v)) for v in values)
    return float(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def amount(value):
    return type(value) in (float, int) and math.isfinite(value) and value > 0


def summarize(data):
    groups = defaultdict(list)
    seen = set()
    excluded = 0
    for job in data["jobs"]:
        country = job.get("country") or data.get("country")
        if not country:
            countries = {loc["country"] for loc in job.get("locations") or []
                         if isinstance(loc, dict) and loc.get("country")}
            if len(countries) == 1:
                country = countries.pop()
        key = (country, str(job["id"]))
        if key in seen:
            continue
        seen.add(key)
        pay = job.get("salary") or {}
        unit = country, pay.get("currency"), pay.get("period")
        lo, hi = pay.get("min"), pay.get("max")
        if (not all(unit) or pay.get("source") != "employer" or
                not (amount(lo) or amount(hi)) or
                (amount(lo) and amount(hi) and lo > hi)):
            excluded += 1
            continue
        groups[unit].append((lo, hi))
    result = []
    for (country, currency, period), rows in sorted(groups.items()):
        both = [(a, b) for a, b in rows if amount(a) and amount(b)]
        result.append(dict(country=country, currency=currency, period=period,
                           both_bounds=len(both), fixed=sum(a == b for a, b in both),
                           floors_only=sum(not amount(b) for a, b in rows),
                           ceilings_only=sum(not amount(a) for a, b in rows),
                           lower_median=median(a for a, b in both) if both else None,
                           upper_median=median(b for a, b in both) if both else None))
    return dict(mode=data.get("mode") or ("sample" if data.get("sample") else "unknown"),
                complete=data.get("complete", False), distinct=len(seen),
                excluded=excluded, groups=result)


if __name__ == "__main__":
    print(json.dumps(summarize(json.load(sys.stdin)), indent=2))
