#!/usr/bin/env python3
"""Calculate descriptive GEO protocol metrics using recorded observations only.

No network connections, AI services or external packages are used.
Run python reproduce.py --examples for hypothetical Wilson intervals.
Run python reproduce.py --attempts attempts.csv for your own observations.
"""
import argparse
import csv
import itertools
import json
import math
from collections import defaultdict
from pathlib import Path

Z = 1.959963984540054
STATUSES = {"unrun", "completed", "timeout", "blocked", "unavailable", "error"}
BINARY = {"brand_mentioned", "brand_recommended", "first_listed",
          "ordered_list_eligible", "citation_assessable", "target_domain_cited",
          "recommended_entity_set_assessable"}
REQUIRED = {"run_id", "prompt_id", "exact_prompt", "engine", "surface", "target_brand",
            "target_domain", "status", "recommended_entities"} | BINARY

def interval(k, n):
    """Approximate 95% Wilson interval, in fractions rather than percentages."""
    if not n:
        return None
    if not 0 <= k <= n:
        raise ValueError("Successes must be between zero and denominator.")
    p, d = k / n, 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / d
    radius = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return [max(0.0, centre - radius), min(1.0, centre + radius)]

def summary(k, n):
    ci = interval(k, n)
    return {"successes": k, "assessable": n,
            "rate_percent": round(k / n * 100, 1) if n else None,
            "wilson_95_percent": [round(x * 100, 1) for x in ci] if ci else None}

def outcome(records, key, eligible=None):
    assessed = [int(r[key]) for r in records if r[key] in {"0", "1"}
                and (eligible is None or r[eligible] == "1")]
    return summary(sum(assessed), len(assessed))

def load_attempts(path):
    rows = []
    seen = set()
    with Path(path).open(newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Required columns missing: {', '.join(sorted(missing))}")
        for raw in reader:
            row = {key: (value or "").strip() for key, value in raw.items() if key}
            run = row["run_id"]
            if not run or run in seen:
                raise ValueError("Every planned attempt needs a unique nonempty run_id.")
            seen.add(run)
            for key in REQUIRED - BINARY - {"recommended_entities"}:
                if not row[key]:
                    raise ValueError(f"{run}: missing {key}")
            if row["status"] not in STATUSES:
                raise ValueError(f"{run}: invalid status")
            for key in BINARY:
                if row[key] not in {"", "0", "1"}:
                    raise ValueError(f"{run}: {key} must be 0, 1 or blank")
            if row["status"] != "completed" and (
                    any(row[key] for key in BINARY) or row["recommended_entities"]):
                raise ValueError(f"{run}: non-completed attempt has outcome data")
            if row["first_listed"] and row["ordered_list_eligible"] != "1":
                raise ValueError(f"{run}: first-listed outcome requires ordered list eligibility")
            if row["target_domain_cited"] and row["citation_assessable"] != "1":
                raise ValueError(f"{run}: citation outcome requires assessable citations")
            if row["recommended_entities"] and row["recommended_entity_set_assessable"] != "1":
                raise ValueError(f"{run}: entity list requires assessable set")
            if row["first_listed"] == "1" and row["brand_recommended"] != "1":
                raise ValueError(f"{run}: first-listed requires recommended brand")
            if row["brand_recommended"] == "1" and row["brand_mentioned"] != "1":
                raise ValueError(f"{run}: recommendation requires mention")
            rows.append(row)
    return rows

def jaccard(records):
    sets = [{v.strip().casefold() for v in r["recommended_entities"].split("|") if v.strip()}
            for r in records if r["recommended_entity_set_assessable"] == "1"]
    potential = len(records) * (len(records) - 1) // 2
    scores = [len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2) if a | b]
    return {"mean_overlap": round(sum(scores) / len(scores), 4) if scores else None,
            "eligible_pairs": len(scores), "excluded_pairs": potential - len(scores)}

def analyse(rows):
    grouped = defaultdict(list)
    keys = ("prompt_id", "exact_prompt", "engine", "surface", "target_brand", "target_domain")
    for row in rows:
        grouped[tuple(row[k] for k in keys)].append(row)
    result = []
    for key, records in sorted(grouped.items()):
        complete = [r for r in records if r["status"] == "completed"]
        statuses = {s: sum(r["status"] == s for r in records) for s in sorted(STATUSES)}
        result.append({
            **dict(zip(keys, key)), "planned": len(records), "completed": len(complete),
            "coverage_percent": round(len(complete) * 100 / len(records), 1),
            "statuses": statuses,
            "mention": outcome(complete, "brand_mentioned"),
            "recommendation": outcome(complete, "brand_recommended"),
            "first_listed": outcome(complete, "first_listed", "ordered_list_eligible"),
            "ordered_list_eligible": sum(r["ordered_list_eligible"] == "1" for r in complete),
            "citation": outcome(complete, "target_domain_cited", "citation_assessable"),
            "citation_assessable": sum(r["citation_assessable"] == "1" for r in complete),
            "recommended_entity_set_jaccard": jaccard(complete)
        })
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--examples", action="store_true")
    p.add_argument("--attempts", default=str(Path(__file__).with_name("attempts.csv")))
    args = p.parse_args()
    if args.examples:
        output = {"scope": "hypothetical arithmetic only, no empirical GEO observations",
                  "examples": [summary(k, 8) for k in (0, 3, 6, 8)]}
    else:
        output = {"scope": "descriptive summaries of supplied observations only",
                  "groups": analyse(load_attempts(args.attempts)),
                  "warning": "Wilson intervals assume stable independent Bernoulli sampling; GEO repetitions may violate these assumptions."}
    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()

