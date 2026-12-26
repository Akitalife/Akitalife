"""Reproduce descriptive coverage of the first 12 matched answer records; no pooled repeat results."""
import json,csv
from pathlib import Path
base=Path(__file__).resolve().parent.parent
files=[base/"batch-20261225-1022"/"observations.json",base/"batch-20261225-1200"/"observations.json"]
obs=[o for f in files for o in json.loads(f.read_text())["observations"] if o["status"]=="completed"]
assert len(obs)==12 and len({o["question_id"] for o in obs})==12 and all(o["repeat"]==1 for o in obs)
rows=[(o["question_id"],len(o["candidate_entities_in_presented_order"]),len(o["recommended_entities"]),len(set(o["inline_exact_hrefs"])),bool(o["first_listed_ordered_recommendation"])) for o in obs]
print("question_id,candidates,recommended_entity_annotations,distinct_inline_hrefs_within_answer,explicit_ordered_buyer_shortlist")
for r in rows: print(",".join(str(x).lower() if isinstance(x,bool) else str(x) for x in r))
assert sum(r[1] for r in rows)==166 and sum(r[2] for r in rows)==90 and sum(r[3] for r in rows)==162
assert len([r for r in rows if r[2]>0])==11 and len([r for r in rows if r[3]>0])==12 and sum(r[4] for r in rows)==1
