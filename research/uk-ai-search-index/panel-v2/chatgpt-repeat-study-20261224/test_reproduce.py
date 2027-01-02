import csv
import json
import tempfile
import unittest
from pathlib import Path
from copy import deepcopy
from reproduce import TARGET, FIELDS, compute, overlap, jaccard, hostnames, read_json, inline_link_counts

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
    def test_inline_href_denominators(self):
        A="https://www.example.org/a"; B="https://example.org/b"
        self.batch([observation(self.slots[0],inline_exact_hrefs=[A,A,B]),
                    observation(self.slots[1],inline_exact_hrefs=[A]),
                    observation(self.slots[2],inline_exact_hrefs=None),
                    observation(self.slots[3],inline_exact_hrefs=[]),
                    observation(self.slots[4],status="unavailable",inline_exact_hrefs=[B])])
        coverage,_,_,s=compute(self.root)
        counts=s["inline_link_counts"]
        self.assertEqual(counts["raw_inline_href_entries"],4)
        self.assertEqual(counts["sum_distinct_exact_inline_urls_within_answers"],3)
        self.assertEqual(counts["globally_distinct_exact_inline_urls"],2)
        self.assertEqual(counts["globally_distinct_inline_hostnames"],2)
        self.assertEqual(counts["within_answer_duplicate_href_entries"],1)
        self.assertEqual(counts["across_answer_duplicate_exact_url_occurrences"],1)
        self.assertEqual(counts["answers_with_recorded_inline_href_list"],3)
        self.assertEqual(counts["completed_answers_with_unavailable_inline_href_list"],1)
        self.assertEqual(counts["answers_with_recorded_empty_inline_href_list"],1)
        self.assertEqual(coverage[0]["raw_inline_href_entries"],3)
        self.assertIsNone(coverage[2]["raw_inline_href_entries"])
        self.assertEqual(coverage[3]["raw_inline_href_entries"],0)
        self.assertEqual(coverage[3]["inline_href_capture_status"],"recorded_empty")
        self.assertIsNone(coverage[4]["raw_inline_href_entries"])
        self.assertEqual(coverage[5]["inline_href_capture_status"],"not_run")
    def test_all_inline_lists_unavailable(self):
        self.batch([observation(self.slots[0],inline_exact_hrefs=None)])
        _,_,_,s=compute(self.root)
        self.assertIsNone(s["inline_link_counts"]["raw_inline_href_entries"])
        self.assertIsNone(s["inline_link_counts"]["globally_distinct_exact_inline_urls"])
    def test_archived_december_25_denominators(self):
        archive=PLAN.parent
        for name in ("batch-20261225-1022","batch-20261225-1200"):
            target=self.root/name; target.mkdir()
            (target/"observations.json").write_bytes((archive/name/"observations.json").read_bytes())
        coverage,_,_,summary=compute(self.root)
        counts=summary["inline_link_counts"]
        self.assertEqual((summary["matched_completed"],summary["matched_not_run"],summary["matched_pairs"]),(12,78,0))
        self.assertFalse(summary["minimum_design_met"])
        self.assertEqual(tuple(counts[k] for k in ("raw_inline_href_entries","sum_distinct_exact_inline_urls_within_answers","globally_distinct_exact_inline_urls","globally_distinct_inline_hostnames")),(163,162,161,141))
        e02=next(r for r in coverage if r["repeat"]=="1" and r["question_id"]=="E02")
        self.assertEqual((e02["raw_inline_href_entries"],e02["distinct_exact_inline_urls"]),(13,12))
        batch=read_json(archive/"batch-20261225-1022"/"observations.json")["observations"]
        by_id={r["question_id"]:r["inline_exact_hrefs"] for r in batch}
        fmb="https://www.fmb.org.uk/homepicks/solar-panels/solar-panel-installers/?utm_source=chatgpt.com"
        gas="https://www.britishgas.co.uk/?utm_source=chatgpt.com"
        self.assertEqual(by_id["E02"].count(fmb),2)
        self.assertIn(gas,by_id["E03"])
        self.assertIn(gas,by_id["E05"])
    def test_bad_href_rejected(self):
        with self.assertRaises(ValueError): hostnames(["https://someuser:secret@example.com"])

if __name__=="__main__":unittest.main()
