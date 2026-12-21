import json
from pathlib import Path
import unittest
from audit import audit, count_pairs


class AuditTests(unittest.TestCase):
    def test_crosswalk(self):
        for pair, key in (("AB", "tuned_both"), ("BA", "stock_both"),
                          ("AA", "changed_winner"), ("BB", "changed_winner")):
            item = dict(item="demo", tuned_first=pair[0], stock_first=pair[1])
            self.assertEqual(audit(count_pairs([item]))[key], 1)

    def test_missing_or_duplicate(self):
        row = dict(item="demo", tuned_first="A", stock_first="B")
        with self.assertRaises(ValueError):
            count_pairs([row, row])
        with self.assertRaises(ValueError):
            count_pairs([dict(row, stock_first=None)])

    def test_invalid_counts(self):
        for table in ({}, {"CC": 1}, {"AA": -1}, {"BB": 1.2}, {"AB": True}):
            with self.assertRaises(ValueError):
                audit(table)

    def test_reconstruction(self):
        stats = audit(json.loads(Path(__file__).with_name("counts.json").read_text("utf-8")))
        self.assertEqual((stats["stock_both"], stats["tuned_both"], stats["changed_winner"]),
                         (26, 10, 14))
        self.assertEqual(stats["tuned_share_split_half_credit"], 0.34)
        self.assertEqual(stats["tuned_share_presented_first"], 0.42)
        self.assertEqual(stats["tuned_share_presented_second"], 0.26)
