"""Check local candidate batches against the published assignment and pending TSV.
Usage: python check_batches.py open7 pending7.tsv 2=wave8_2/delta.jsonl ...
"""
import csv
import json
import sys
from collections import Counter
from check_partition import read, unique


def claim(groups, seen, group, row):
    key = row["ID"]
    if key in seen or groups.get(key) != group:
        raise ValueError(f"{key}: duplicate, unknown or wrong group {group}")
    if "i" in row and int(row["i"]) != int(key.split("-")[-1]):
        raise ValueError(f"{key}: numeric ID mismatch")
    seen.add(key)


def check(name, path, batches):
    ledger = read(name)
    mapping = ledger["未確定"]
    with open(path, encoding="utf-8-sig", newline="") as f:
        groups = {}
        for row in csv.DictReader(f, delimiter="\t"):
            i, key = row["i"], row["ID"]
            if key != f"JP261214-{int(i):06d}" or key in groups:
                raise ValueError(key)
            g, reason = mapping[i]
            if not reason.strip() or not 1 <= g <= len(ledger["方法と再開条件"]):
                raise ValueError(key)
            groups[key] = g
    if len(groups) != len(mapping):
        raise ValueError("incomplete pending TSV")
    seen = set()
    totals = Counter()
    for spec in batches:
        g, filename = spec.split("=", 1)
        with open(filename, encoding="utf-8-sig") as f:
            for line in f:
                claim(groups, seen, int(g), json.loads(line, object_pairs_hook=unique))
                totals[g] += 1
    print(len(groups), dict(totals), len(seen))


if __name__ == "__main__":
    for key, group, used in [("A", 1, {"A"}), ("B", 1, set()), ("A", 2, set())]:
        try:
            claim({"A": 1}, used, group, {"ID": key})
        except ValueError:
            continue
        raise RuntimeError("invalid assignment accepted")
    check(sys.argv[1], sys.argv[2], sys.argv[3:])
