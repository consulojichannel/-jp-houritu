"""Independent ledger check. Run python research/sweep/check_partition.py six seven."""
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read(name):
    with gzip.open(DATA / (name + ".bin")) as f:
        return json.load(f, object_pairs_hook=unique)


def validate(base, old, new):
    for key, row in old.items():
        if new.get(key) != row:
            raise ValueError(f"{key}: prior evidence changed, review correction separately")
    counts = Counter()
    for key, row in new.items():
        if key not in base or base[key][1] != "未確定":
            raise ValueError(f"{key}: outside initial pending set")
        if ("i" in row and str(row["i"]) != key) or row["ID"] != f"JP261214-{int(key):06d}":
            raise ValueError(f"{key}: ID mismatch")
        state = row["結果"]
        if state == "存在":
            if not row["先"] or not row["先出典"].startswith("https://laws.e-gov.go.jp/law/" + row["先"] + "/"):
                raise ValueError(f"{key}: target/source mismatch")
        elif state not in ("制定時のみ", "未確定") or row["先"] is not None:
            raise ValueError(f"{key}: invalid state or target")
        if key not in old:
            counts[state] += 1
    pending = sum((new[k]["結果"] if k in new else v[1]) == "未確定"
                  for k, v in base.items())
    return dict(counts), pending


def negative_tests():
    base = {"1": [0, "未確定"], "2": [0, "存在"]}
    row = dict(i=1, ID="JP261214-000001", 結果="制定時のみ", 先=None)
    good = {"1": row}
    for old, new in [(good, {}), ({}, {"1": dict(row, 先="x")}),
                     ({}, {"1": dict(row, i=2)}), ({}, {"2": row}),
                     ({}, {"1": dict(row, 結果="存在", 先="x", 先出典="https://laws.e-gov.go.jp/law/y/1")})]:
        try:
            validate(base, old, new)
        except ValueError:
            continue
        raise RuntimeError("invalid ledger accepted")


if __name__ == "__main__":
    negative_tests()
    previous, current = sys.argv[1:]
    print(validate(read("sweepindex"), read(previous), read(current)))
