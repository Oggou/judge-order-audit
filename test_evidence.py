"""Replay the anonymous A/B decisions shipped with this export."""
import csv, json, unittest
from pathlib import Path
from audit import audit, count_pairs
ROOT=Path(__file__).parent

class Evidence(unittest.TestCase):
    def test_export(self):
        with (ROOT/"evidence/verdicts.csv").open(newline="",encoding="utf8") as f:
            rows=[dict(row,item=str(i)) for i,row in enumerate(csv.DictReader(f),1)]
        counts=count_pairs(rows)
        self.assertEqual(counts,json.loads((ROOT/"counts.json").read_text()))
        self.assertEqual(len(rows),50)
        self.assertEqual(audit(counts)["changed_winner"],14)

if __name__=="__main__":
    unittest.main()
