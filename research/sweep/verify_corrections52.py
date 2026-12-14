"""Round 52 separately reviewed references within lists."""
import json
from pathlib import Path
from check_partition import read, validate, negative_tests
negative_tests()
old, new = read('fiftyone'), read('fiftytwo')
changes = json.loads(Path(__file__).with_name('corrections52.json').read_bytes())
assert {i for i,r in old.items() if new.get(i)!=r} == set(changes) == {'499836','499974'}
for i, src, prior, loc, pos, n, q in [
    ('499836','407AC0000000105','417AC0000000086','41',2232,'41','1'),
    ('499974','407AC0000000105','417AC0000000086','49',2342,'49','1')]:
    a, b = old[i], new[i]
    assert (a['元'],a['元条'],int(a['位置']),a['先条'],a['直結項'])==(src,loc,pos,n,q)
    assert a['先']==prior and b['先']==src
    assert b['先出典'].endswith('#Mp-At_'+n+('-Pr_'+q if q else ''))
    assert set(changes[i]['new'])=={'先','先版','先番号','先名称','先出典','方式','根拠'}
    assert dict(a, **changes[i]['new'])==b
    old[i]=b
counts, pending = validate(read('sweepindex'),old,new)
assert counts=={'存在':296,'制定時のみ':52} and pending==163800
print('2 corrections',counts,pending)
