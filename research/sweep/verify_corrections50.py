"""Check both corrected destinations before testing the round 50 partition."""
import json
from pathlib import Path
from check_partition import read, validate, negative_tests

negative_tests()
old = read("fortynine")
new = read("fifty")
changes = json.loads(Path(__file__).with_name("corrections50.json").read_bytes())
assert {i for i, r in old.items() if new.get(i) != r} == set(changes) == {"838227", "838244"}
for i, pos, article, para, phrase in [
    ("838227", 227, "36", "1", "第三十六条第一項"),
    ("838244", 509, "37", "4", "第三十七条第四項において準用する第三十六条第一項"),
]:
    before, after = old[i], new[i]
    assert before["先"] == changes[i]["old"] == "326AC0100000219"
    assert after["先"] == before["元"] == "430AC0000000049"
    assert after["先版"] == "430AC0000000049_20260401_507AC0000000047"
    assert after["先出典"].endswith("#Mp-At_" + article + "-Pr_" + para)
    assert (before["元条"], int(before["位置"]), before["先条"], before["直結項"]) == ("58", pos, article, para)
    assert changes[i]["phrase"] == phrase and phrase in before["前後"]
    assert set(changes[i]["new"]) == {"先", "先版", "先番号", "先名称", "先出典", "方式", "根拠"}
    assert after == dict(before, **changes[i]["new"])
    old[i] = after
counts, pending = validate(read("sweepindex"), old, new)
assert counts == {"存在": 375, "制定時のみ": 7} and pending == 164607
print("2 corrections", counts, pending)
