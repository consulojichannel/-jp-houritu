"""Audit explicit table references in the read-only art(k,n,b) text index.
Run python -B -X utf8 check_table_reverse.py parallel_A/xml.db
Groups are lexical leads only. The source law need not own the cited table.
Relative citations and implicit range members are outside this scan.
"""
import json
import re
import sqlite3
import sys
from collections import defaultdict
from contextlib import closing
from pathlib import Path

NUM = r"[一二三四五六七八九十百千]+"
REF = re.compile(rf"第({NUM}条(?:の{NUM})*)の表の?({NUM}(?:の{NUM})*)の項")


def collisions(rows):
    index = defaultdict(set)
    for law, article, body in rows:
        for match in REF.finditer(body):
            index[law, *match.groups()].add(article)
    return len(index), [(key, sorted(articles)) for key, articles in sorted(index.items())
                        if len(articles) > 1]


def check():
    rows = [
        ("A", "1", "第四条の表一の項、第四条の表一の項"),
        ("A", "2", "第四条の表の一の項から四の項まで"),
        ("A", "3", "第四条の表一の二の項"),
        ("A", "4", "第四条の二の表一の項"),
        ("B", "1", "第四条の表一の項"),
        ("A", "5", "第四条の表のの項"),
    ]
    if collisions(rows) != (4, [(("A", "四条", "一"), ["1", "2"])]):
        raise ValueError("table boundary or grouping regression")


if __name__ == "__main__":
    check()
    uri = Path(sys.argv[1]).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        count, conflicts = collisions(db.execute(
            "SELECT k,n,b FROM art WHERE b LIKE '%の表%の項%'"))
    print(json.dumps(dict(groups=count, conflicts=conflicts), ensure_ascii=False))
