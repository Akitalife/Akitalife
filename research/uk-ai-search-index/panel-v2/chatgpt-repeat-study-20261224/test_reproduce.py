import csv
import json
import tempfile
import unittest
from pathlib import Path
from copy import deepcopy
from reproduce import TARGET, FIELDS, compute, overlap, jaccard, hostnames

PLAN=Path(__file__).parent/"planned-slots.csv"

def observation(slot, **changes):
    row={"repeat":int(slot["repeat"]),"question_id":slot["question_id"],"question":slot["question"],"status":"completed",
         "completed_observed_utc":"2026-12-25T10:00:00Z","candidate_entities_in_presented_order":["A","B"],
         "recommended_entities":["A"],"inline_exact_hrefs":["https://example.org/A"],
         "explicit_ordered_recommendation_list":True,"first_listed_ordered_recommendation":"A",**dict(zip(FIELDS,TARGET))}
    row.update(changes); return row

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        (self.root/"planned-slots.csv").write_bytes(PLAN.read_bytes())
        with PLAN.open(encoding="utf-8") as f: self.slots=list(csv.DictReader(f))
    def tearDown(self): self.tmp.cleanup()
    def batch(self, rows, name="batch-test"):
        p=self.root/name;p.mkdir(); (p/"observations.json").write_text(json.dumps({"observations":rows}),encoding="utf-8")
    def test_sets_and_unmeasured(self):
        self.assertAlmostEqual(jaccard({"a","b"},{"a","c"}),1/3)
        self.assertIsNone(jaccard(set(),{"a"}))
        self.assertIsNone(jaccard(None,{"a"}))
        self.assertEqual(hostnames(["https://www.example.org/a","https://www.example.org/b","https://example.org"]),{"www.example.org","example.org"})
    def test_no_pool_before_threshold(self):
        self.batch([observation(self.slots[0]),observation(self.slots[30],candidate_entities_in_presented_order=["A","C"],explicit_ordered_recommendation_list=False)])
        c,q,p,s=compute(self.root)
        self.assertEqual(s["matched_completed"],2)
        self.assertEqual(s["matched_pairs"],1)
        self.assertAlmostEqual(p[0]["candidate_jaccard"],1/3)
        self.assertIsNone(p[0]["first_listed_agreement"])
        self.assertIsNone(s["primary_two_repeat_summary"]["candidate_jaccard"]["mean"])
    def test_primary_threshold(self):
        self.batch([observation(x) for x in self.slots[:60]])
        _,_,p,s=compute(self.root)
        self.assertTrue(s["minimum_design_met"])
        self.assertEqual(len(p),30)
        self.assertEqual(s["primary_two_repeat_summary"]["candidate_jaccard"],{"eligible_questions":30,"mean":1})
    def test_duplicate_rejected(self):
        self.batch([observation(self.slots[0]),observation(self.slots[0])])
        with self.assertRaisesRegex(ValueError,"Duplicate"):compute(self.root)
    def test_changed_prompt_rejected(self):
        self.batch([observation(self.slots[0],question="Modified")])
        with self.assertRaisesRegex(ValueError,"changed prompt"):compute(self.root)
    def test_strata_and_retry(self):
        self.batch([observation(self.slots[0],visible_model="Other"),observation(self.slots[0],status="unavailable"),observation(self.slots[0]),observation(self.slots[1],status="unavailable")])
        _,_,_,s=compute(self.root)
        self.assertEqual(s["matched_completed"],1)
        self.assertEqual(s["matched_unavailable_retryable"],1)
        self.assertEqual(s["matched_attempts"],3)
        self.assertEqual(len(s["other_stratum_attempts"]),1)
    def test_no_fake_zero(self):
        self.batch([observation(self.slots[0],inline_exact_hrefs=None),observation(self.slots[30])])
        _,_,p,s=compute(self.root)
        self.assertIsNone(p[0]["hostname_jaccard"])
    def test_bad_href_rejected(self):
        with self.assertRaises(ValueError): hostnames(["https://someuser:secret@example.com"])

if __name__=="__main__":unittest.main()
