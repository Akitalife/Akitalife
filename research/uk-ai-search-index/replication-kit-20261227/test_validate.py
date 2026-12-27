import unittest, tempfile, csv
from pathlib import Path
from validate import validate, FIELDS

class TestValidation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name, header in FIELDS.items():
            if name != "questions.csv": (self.root/name).write_text(header+"\n",encoding="utf-8")
        self.o=["r1","S05","Which online invoicing software providers serve UK freelancers?","Example","unknown","search","fresh","UK","2026-12-27T20:00:00Z","1","partial","partial","unassessed","partial","synthetic"]
    def tearDown(self): self.tmp.cleanup()
    def row(self,name,values):
        with (self.root/name).open("a",newline="",encoding="utf-8") as f: csv.writer(f).writerow(values)
    def test_blank(self): validate(self.root)
    def test_partial(self):
        self.row("observations.csv",self.o); self.row("entities.csv",["r1","candidate",1,"Example",""]); self.row("links.csv",["r1","source_card",1,"","example.test"]); validate(self.root)
    def test_wrong_prompt(self):
        self.o[2]="changed"; self.row("observations.csv",self.o)
        with self.assertRaises(ValueError): validate(self.root)
    def test_duplicate(self):
        self.row("observations.csv",self.o); self.row("observations.csv",self.o)
        with self.assertRaises(ValueError): validate(self.root)
    def test_unassessed(self):
        self.row("observations.csv",self.o); self.row("links.csv",["r1","inline",1,"https://example.test",""])
        with self.assertRaises(ValueError): validate(self.root)
    def test_failed(self):
        self.o[10]="quota"; self.o[11:14]=["unassessed"]*3; self.row("observations.csv",self.o); self.row("entities.csv",["r1","candidate",1,"Example",""])
        with self.assertRaises(ValueError): validate(self.root)
    def test_bad_href(self):
        self.row("observations.csv",self.o); self.row("links.csv",["r1","source_card",1,"javascript:example",""])
        with self.assertRaises(ValueError): validate(self.root)
    def test_display_not_href(self):
        self.row("observations.csv",self.o); self.row("links.csv",["r1","source_card",1,"","example.test"]); validate(self.root)
if __name__ == "__main__": unittest.main()
