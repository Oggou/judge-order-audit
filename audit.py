"""Reconstruct order sensitivity from a paired verdict table. Python 3.10+."""
from collections import Counter
import json
from pathlib import Path


def count_pairs(rows):
    """Each row has one unique anonymous item and two final A/B decisions."""
    seen = set()
    counts = Counter()
    for row in rows:
        key = row["item"]
        a, b = row["tuned_first"], row["stock_first"]
        if not key or key in seen or a not in ("A", "B") or b not in ("A", "B"):
            raise ValueError("Invalid or repeated pair")
        counts[a + b] += 1
        seen.add(key)
    return dict(counts)


def audit(counts):
    if set(counts) - {"AA", "AB", "BA", "BB"} or any(
            type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("Expected nonnegative integer counts for AA, AB, BA, BB")
    n = sum(counts.values())
    if not n:
        raise ValueError("No pairs")
    both_first, tuned, stock, both_second = (counts.get(k, 0) for k in ("AA", "AB", "BA", "BB"))
    switched = both_first + both_second
    return {
        "paired_items": n,
        "tuned_both": tuned,
        "stock_both": stock,
        "changed_winner": switched,
        "changed_fraction": switched / n,
        "tuned_share_presented_first": (tuned + both_first) / n,
        "tuned_share_presented_second": (tuned + both_second) / n,
        "tuned_share_split_half_credit": (tuned + switched / 2) / n,
    }


if __name__ == "__main__":
    table = json.loads(Path(__file__).with_name("counts.json").read_text("utf-8"))
    print(json.dumps(audit(table), indent=2))
