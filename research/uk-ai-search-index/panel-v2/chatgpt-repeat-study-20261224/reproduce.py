#!/usr/bin/env python3
"""Reproduce coverage and descriptive overlap for the preregistered named-model panel.
Python 3.10+, standard library only. Offline; never searches or calls an AI model."""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

TARGET = ("GPT-6.2 Sol", "Instant", "ChatGPT consumer Search",
          "signed-in; fresh unpersonalized Temporary Chat", "explicit Web search tool",
          "UK intent; actual localisation not separately displayed")
FIELDS = ("visible_model", "model_mode", "surface", "session", "search_mode", "region")
METRICS = ("candidate_jaccard", "recommendation_jaccard", "hostname_jaccard", "first_listed_agreement")
LINK_FIELDS = ("inline_href_capture_status", "raw_inline_href_entries", "distinct_exact_inline_urls", "distinct_inline_hostnames")
DERIVATION_VERSION = "1.1.0"

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def normal_names(value):
    if value is None:
        return None
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise ValueError("Names must be a list of non-empty strings or null")
    return {" ".join(x.split()).casefold() for x in value}

def hostnames(value):
    if value is None:
        return None
    if not isinstance(value, list):
        raise ValueError("Exact hrefs must be a list or null")
    hosts = set()
    for url in value:
        if not isinstance(url, str):
            raise ValueError("Non-string href")
        p = urlsplit(url)
        if p.scheme not in ("http", "https") or not p.hostname or p.username or p.password:
            raise ValueError("Non-public or malformed exact href")
        hosts.add(p.hostname.lower().rstrip("."))
    return hosts

def inline_link_counts(value, slot_status="completed"):
    """Count exact recorded hrefs, not citation accuracy or title-only source cards.
    Null means unavailable. An explicit empty list is a recorded empty list, not
    evidence that a consumer answer had no citations.
    """
    if slot_status != "completed" or value is None:
        return dict(zip(LINK_FIELDS, (slot_status if slot_status != "completed" else "unavailable", None, None, None)))
    hosts = hostnames(value)
    return dict(zip(LINK_FIELDS, ("recorded_nonempty" if value else "recorded_empty",
                                 len(value), len(set(value)), len(hosts))))

def summarize_inline_links(selected):
    lists = [row.get("inline_exact_hrefs") for row in selected.values()]
    measured = [v for v in lists if v is not None]
    counts = [inline_link_counts(v) for v in measured]
    all_urls = {u for v in measured for u in v}
    all_hosts = {h for v in measured for h in hostnames(v)}
    raw = sum(c["raw_inline_href_entries"] for c in counts) if measured else None
    within = sum(c["distinct_exact_inline_urls"] for c in counts) if measured else None
    return {
        "completed_matched_answers": len(lists),
        "answers_with_recorded_inline_href_list": len(measured),
        "answers_with_nonempty_inline_href_list": sum(bool(v) for v in measured),
        "answers_with_recorded_empty_inline_href_list": sum(not v for v in measured),
        "completed_answers_with_unavailable_inline_href_list": len(lists)-len(measured),
        "raw_inline_href_entries": raw,
        "sum_distinct_exact_inline_urls_within_answers": within,
        "globally_distinct_exact_inline_urls": len(all_urls) if measured else None,
        "globally_distinct_inline_hostnames": len(all_hosts) if measured else None,
        "within_answer_duplicate_href_entries": raw-within if measured else None,
        "across_answer_duplicate_exact_url_occurrences": within-len(all_urls) if measured else None,
        "scope": "Only exact archived inline href strings from completed matched answers with recorded lists; title-only source cards excluded. Empty is recorded empty, not confirmed absence of all citations. Null means unavailable; unrun slots are not included.",
    }

def jaccard(a, b):
    """Only two nonempty, measured sets are eligible; empty and null are unassessed."""
    return len(a & b) / len(a | b) if a and b else None

def first(row):
    if row.get("explicit_ordered_recommendation_list") is not True:
        return None
    value = row.get("first_listed_ordered_recommendation")
    if not isinstance(value, str) or not value.strip():
        return None
    return " ".join(value.split()).casefold()

def overlap(a, b):
    fa, fb = first(a), first(b)
    return {
        "candidate_jaccard": jaccard(normal_names(a.get("candidate_entities_in_presented_order")), normal_names(b.get("candidate_entities_in_presented_order"))),
        "recommendation_jaccard": jaccard(normal_names(a.get("recommended_entities")), normal_names(b.get("recommended_entities"))),
        "hostname_jaccard": jaccard(hostnames(a.get("inline_exact_hrefs")), hostnames(b.get("inline_exact_hrefs"))),
        "first_listed_agreement": int(fa == fb) if fa is not None and fb is not None else None,
    }

def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def compute(root):
    with (root / "planned-slots.csv").open(newline="", encoding="utf-8") as f:
        plan = list(csv.DictReader(f))
    planned = {(int(x["repeat"]), x["question_id"]): x for x in plan}
    ids = {x["question_id"] for x in plan}
    if len(plan) != 90 or len(planned) != 90 or len(ids) != 30 or {k[0] for k in planned} != {1,2,3}:
        raise ValueError("Expected exactly 30 frozen questions x 3 repeats")
    for qid in ids:
        if len({planned[(rep,qid)]["question"] for rep in (1,2,3)}) != 1:
            raise ValueError("Planned prompts differ between repeats")
    selected, attempts, other_strata, batches = {}, defaultdict(list), [], []
    for path in sorted(root.glob("batch-*/observations.json")):
        payload = read_json(path)
        if isinstance(payload, list) or not isinstance(payload.get("observations"), list):
            raise ValueError(f"{path}: missing observations array")
        batches.append({"file": str(path.relative_to(root)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        for row in payload["observations"]:
            key = (int(row["repeat"]), row["question_id"])
            if key not in planned or row["question"] != planned[key]["question"]:
                raise ValueError(f"{path}: unplanned or changed prompt {key}")
            if tuple(row.get(f) for f in FIELDS) != TARGET:
                other_strata.append({"file": str(path.relative_to(root)), "repeat": key[0], "question_id": key[1], "status":row.get("status"), "settings":[row.get(f) for f in FIELDS]})
                continue
            status = row.get("status")
            if status not in ("completed", "unavailable", "unavailable/retryable", "retryable"):
                raise ValueError(f"{path}: unknown attempt status {status!r}")
            attempts[key].append((path, row))
            if status != "completed":
                continue
            if key in selected:
                raise ValueError(f"Duplicate completed matched slot {key}: refuse selective replacement")
            if not row.get("completed_observed_utc"):
                raise ValueError(f"Completed answer has no observation timestamp: {key}")
            normal_names(row.get("candidate_entities_in_presented_order"))
            normal_names(row.get("recommended_entities"))
            hostnames(row.get("inline_exact_hrefs"))
            selected[key] = row
    coverage = []
    for key, slot in planned.items():
        rows = attempts[key]
        status = "completed" if key in selected else ("unavailable/retryable" if rows else "not_run")
        coverage.append({**slot, "status":status, "attempts":len(rows), "completed_observed_utc":selected.get(key,{}).get("completed_observed_utc",""),
                         **inline_link_counts(selected.get(key,{}).get("inline_exact_hrefs"), status)})
    pairs, questions = [], []
    for qid in sorted(ids, key=lambda q: list(planned).index((1,q))):
        rows = [(rep,selected[(rep,qid)]) for rep in (1,2,3) if (rep,qid) in selected]
        local = []
        for (rep1,a),(rep2,b) in itertools.combinations(rows,2):
            pair = {"question_id":qid,"repeat_a":rep1,"repeat_b":rep2,"date_a":a["completed_observed_utc"][:10],"date_b":b["completed_observed_utc"][:10],"minimum_two_pair":(rep1,rep2)==tuple(r for r,_ in rows[:2]),**overlap(a,b)}
            local.append(pair);pairs.append(pair)
        row = {"question_id":qid,"sector":planned[(1,qid)]["sector"],"matched_completed":len(rows)}
        for metric in METRICS:
            values = [p[metric] for p in local if p[metric] is not None]
            row[metric+"_eligible_pairs"]=len(values)
            row[metric+"_mean"]=sum(values)/len(values) if values else None
        questions.append(row)
    outcomes = Counter(x["status"] for x in coverage)
    minimum = all(x["matched_completed"] >= 2 for x in questions)
    # Do not produce a pooled primary estimate until the minimum design has been fulfilled.
    primary = {}
    for metric in METRICS:
        vals = [p[metric] for p in pairs if p["minimum_two_pair"] and p[metric] is not None]
        primary[metric] = {"eligible_questions":len(vals), "mean":sum(vals)/len(vals) if vals and minimum else None}
    summary = {
        "planned_slots":len(plan), "matched_completed":outcomes["completed"],
        "matched_unavailable_retryable":outcomes["unavailable/retryable"], "matched_not_run":outcomes["not_run"],
        "matched_attempts":sum(map(len,attempts.values())), "other_stratum_attempts":other_strata,
        "questions_with_at_least_one":sum(x["matched_completed"]>=1 for x in questions),
        "questions_with_at_least_two":sum(x["matched_completed"]>=2 for x in questions),
        "questions_with_three":sum(x["matched_completed"]==3 for x in questions),
        "minimum_design_met":minimum, "matched_pairs":len(pairs), "primary_two_repeat_summary":primary,
        "derivation_version": DERIVATION_VERSION, "inline_link_counts": summarize_inline_links(selected),
        "target_settings":dict(zip(FIELDS,TARGET)), "batch_manifest":batches,
        "limitations":["Partial coverage is not a final result.", "Exact inline href hostnames only; source-card titles excluded.", "Names are case/whitespace-normalised without guessing aliases; candidates, recommendations and other mentions are distinct.", "Matched observational data, not population inference, claim verification, or causal effect."]
    }
    return coverage, questions, pairs, summary

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument("--out",type=Path,required=True,help="New or existing empty output directory; archive files never modified")
    args=parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("--out must be empty to preserve previous results")
    coverage, questions, pairs, summary = compute(args.root)
    args.out.mkdir(parents=True,exist_ok=True)
    write_csv(args.out/"coverage.csv",coverage,list(coverage[0]))
    link_fields = ["repeat","question_id","status","completed_observed_utc",*LINK_FIELDS]
    write_csv(args.out/"answer_link_counts.csv", [{k:r[k] for k in link_fields} for r in coverage], link_fields)
    write_csv(args.out/"question_summary.csv",questions,list(questions[0]))
    write_csv(args.out/"matched_pairs.csv",pairs,["question_id","repeat_a","repeat_b","date_a","date_b","minimum_two_pair",*METRICS])
    (args.out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in summary.items() if k not in ("batch_manifest","limitations","target_settings","other_stratum_attempts")},indent=2))

if __name__ == "__main__":
    main()
