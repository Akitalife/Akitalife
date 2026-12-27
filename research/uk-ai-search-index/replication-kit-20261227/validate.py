#!/usr/bin/env python3
"""Validate the replication CSV structure; does not authenticate evidence."""
import csv, sys
from pathlib import Path
from datetime import datetime, timedelta
from urllib.parse import urlsplit

FIELDS = {
    "questions.csv": "question_id,sector,question",
    "observations.csv": "run_id,question_id,question,surface,visible_model,search_mode,session,region,observed_utc,wave,status,entity_coverage,inline_coverage,source_coverage,notes",
    "entities.csv": "run_id,role,ordinal,name,annotation",
    "links.csv": "run_id,kind,ordinal,exact_href,display_label",
}
def read(root, name):
    with (root / name).open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != FIELDS[name].split(","):
            raise ValueError(f"{name}: invalid header")
        rows = list(r)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{name}: malformed row")
        return rows

def validate(root):
    root = Path(root)
    frozen = {row["question_id"]: row["question"] for row in read(Path(__file__).resolve().parent, "questions.csv")}
    runs, seen = {}, set()
    coverage = {"complete", "partial", "unassessed"}
    statuses = {"completed", "partial", "unavailable", "quota", "error"}
    for o in read(root, "observations.csv"):
        i = o["run_id"]
        if not i or i in runs or o["question_id"] not in frozen or frozen[o["question_id"]] != o["question"]:
            raise ValueError(f"{i}: duplicate/missing ID or non-frozen question")
        if o["status"] not in statuses or any(o[k] not in coverage for k in ("entity_coverage","inline_coverage","source_coverage")):
            raise ValueError(f"{i}: invalid status or coverage")
        if not o["surface"].strip() or int(o["wave"]) < 1:
            raise ValueError(f"{i}: invalid surface or wave")
        if o["observed_utc"]:
            t = datetime.fromisoformat(o["observed_utc"].replace("Z","+00:00"))
            if t.utcoffset() != timedelta(0): raise ValueError(f"{i}: timestamp must be UTC")
        elif not o["notes"].strip():
            raise ValueError(f"{i}: explain unknown time")
        if o["status"] not in {"completed","partial"}:
            if not o["notes"].strip() or any(o[k] != "unassessed" for k in ("entity_coverage","inline_coverage","source_coverage")):
                raise ValueError(f"{i}: failed runs need reason and unassessed coverage")
        runs[i] = o
    counts = {}
    for filename, kindkey, kinds in (("entities.csv","role",{"candidate","recommended","other"}),("links.csv","kind",{"inline","source_card","unlinked_control"})):
        for r in read(root, filename):
            i, kind, ordinal = r["run_id"], r[kindkey], int(r["ordinal"])
            key = (filename,i,kind,ordinal)
            if i not in runs or runs[i]["status"] not in {"completed","partial"} or kind not in kinds or ordinal < 1 or key in seen:
                raise ValueError(f"{i}: invalid/duplicate derived row")
            seen.add(key)
            c = "entity_coverage" if filename == "entities.csv" else {"inline":"inline_coverage","source_card":"source_coverage","unlinked_control":None}[kind]
            if c and runs[i][c] == "unassessed": raise ValueError(f"{i}: derived row with unassessed coverage")
            if filename == "entities.csv" and not r["name"].strip(): raise ValueError(f"{i}: missing entity")
            if filename == "links.csv":
                href = r["exact_href"]
                if kind == "unlinked_control" and href: raise ValueError(f"{i}: unlinked control has href")
                if href:
                    u = urlsplit(href)
                    if u.scheme not in {"http","https"} or not u.hostname or u.username or u.password or any(ch.isspace() for ch in href):
                        raise ValueError(f"{i}: invalid URL")
                elif not r["display_label"].strip(): raise ValueError(f"{i}: link needs href or label")
            counts[kind] = counts.get(kind,0) + 1
    print(f"Validated {len(runs)} observation rows; positive derived records: {counts}. Not performance metrics.")
if __name__ == "__main__":
    try: validate(sys.argv[1] if len(sys.argv)>1 else ".")
    except (ValueError, OSError) as e:
        sys.exit(f"INVALID: {e}")
