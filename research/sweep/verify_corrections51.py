"""Round 51 separately reviewed references within lists."""
import json
from pathlib import Path
from check_partition import read, validate, negative_tests
negative_tests()
old, new = read('fifty'), read('fiftyone')
changes = json.loads(Path(__file__).with_name('corrections51.json').read_bytes())
assert {i for i,r in old.items() if new.get(i)!=r} == set(changes) == {'395958','481812','481816'}
for i, src, prior, loc, pos, n, q in [
    ('395958','350AC0000000067','329AC0000000119','109_2',780,'83',''),
    ('481812','405AC0000000044','417AC0000000086','61',749,'40','2'),
    ('481816','405AC0000000044','417AC0000000086','61',801,'40','3')]:
    a, b = old[i], new[i]
    assert (a['元'],a['元条'],int(a['位置']),a['先条'],a['直結項'])==(src,loc,pos,n,q)
    assert a['先']==prior and b['先']==src
    assert b['先出典'].endswith('#Mp-At_'+n+('-Pr_'+q if q else ''))
    assert set(changes[i]['new'])=={'先','先版','先番号','先名称','先出典','方式','根拠'}
    assert dict(a, **changes[i]['new'])==b
    old[i]=b
for i,n,q in [('481814','311','3'),('481815','312','4')]:
    assert (new[i]['先'],new[i]['先条'],new[i]['直結項'])==('417AC0000000086',n,q)
assert '481813' not in new
counts, pending = validate(read('sweepindex'),old,new)
assert counts=={'存在':459} and pending==164148
print('3 corrections',counts,pending)
