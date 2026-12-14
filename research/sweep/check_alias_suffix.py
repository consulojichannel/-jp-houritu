"""Lexical regression cases from open10. Run with parallel_A/xml.db as argument.
The explicit occurrence is a comparison point, never proof of a target.
"""
import gzip
import json
import sqlite3
import sys
from contextlib import closing
from functools import lru_cache
from pathlib import Path

MED = "医薬品医療機器等法"
TAX = "租税条約等実施特例省令"
LOCAL = "本土法"
CASES = [
    (52920, "323M40000100050", "1_11", 1507, 1550, MED),
    (804123, "426M60000100110", "85", 123, 680, MED),
    (779868, "424M60000040006", "8", 5218, 6147, TAX),
    (779884, "424M60000040006", "8", 5771, 7040, TAX),
    (373750, "347CO0000000112", "25", 2399, 1278, LOCAL),
    (373756, "347CO0000000112", "25", 2399, 1764, LOCAL),
    (381089, "347M50000800030", "6", 200, 619, LOCAL),
]


def longest(body, pos, aliases):
    """Return all ties. Caller must check definition scope and left boundary."""
    if not 0 <= pos < len(body) or body[pos] != "第":
        return []
    matches = [a for a in aliases if a and body.endswith(a, 0, pos)]
    width = max(map(len, matches), default=0)
    return [a for a in matches if len(a) == width]


def audit(db):
    @lru_cache(maxsize=2)
    def article(key, number):
        (row,) = db.execute("SELECT b FROM art WHERE k=? AND n=?", (key, number))
        return row[0]

    with gzip.open(Path(__file__).resolve().parents[2] / "data/open10.bin") as f:
        pending = json.load(f)["未確定"]
    aliases = ["法", "令", MED, TAX, LOCAL]
    for i, key, n, p, q, expected in CASES:
        b = article(key, n)
        if str(i) not in pending or b[p:p+12] != b[q:q+12]:
            raise ValueError(("snapshot mismatch", i))
        if longest(b, p, aliases) != [expected] or longest(b, q, aliases):
            raise ValueError(("alias boundary", i))
        if longest(b, p-1, aliases) or longest(b, p, aliases+[expected]) != [expected]*2:
            raise ValueError(("offset or tie", i))
    print(len(CASES), article.cache_info())


if __name__ == "__main__":
    uri = Path(sys.argv[1]).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as connection:
        audit(connection)
