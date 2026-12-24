"""Reproduce the descriptive source-diversity counts from the archived observations."""
import csv
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

source = Path(__file__).with_name("UK-AI-Search-Index-2026-12.csv")
with source.open(newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
groups = defaultdict(list)
for row in rows:
    groups[row["Exact question"]].append(row)
for question, records in groups.items():
    urls = [urlsplit(r["URL"]) for r in records]
    n = len(urls)
    hosts = {u.hostname.lower() for u in urls}
    paths = {(u.hostname.lower(), u.path or "/") for u in urls}
    print(question)
    print(f"  Links: {n}; distinct hosts: {len(hosts)}; distinct host/path: {len(paths)}; diversity: {len(hosts)/n:.1%}")
all_urls = [urlsplit(r["URL"]) for r in rows]
print(f"Total: {len(rows)} links, {len({u.hostname.lower() for u in all_urls})} distinct hosts, {len({(u.hostname.lower(), u.path or '/') for u in all_urls})} distinct host/path pairs")
