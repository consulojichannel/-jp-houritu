"""Verify that only eight reviewed target changes precede the round 42 additions."""
from check_partition import read, validate, unique, negative_tests
from pathlib import Path
import json
expected = {'430441': ('413AC0000000075', '148'), '430443': ('413AC0000000075', '148'), '433246': ('413AC0000000075', '148'), '433248': ('413AC0000000075', '148'), '600141': ('413AC0000000075', '148'), '600143': ('413AC0000000075', '148'), '853852': ('413AC0000000075', '148'), '853858': ('413AC0000000075', '148')}
negative_tests()
patch = json.loads(Path(__file__).with_name('corrections42.json').read_bytes(), object_pairs_hook=unique)
assert patch.keys() == expected.keys()
old, new = read('fortyone'), read('fortytwo')
assert {i for i,r in old.items() if new.get(i)!=r} == expected.keys()
base = read('sweepindex')
try:
    validate(base,old,new)
except ValueError as ex:
    assert 'prior evidence changed' in str(ex)
else:
    raise AssertionError('unreviewed change accepted')
catalog = read('catalog')['laws']
heads = read('fortytwoheads')
web = read('fortytwoweb')
for i,(law,article) in expected.items():
    a,b,m=old[i],new[i],patch[i]
    assert a['元']==a['先']==m['old']!=law
    assert set(m['new'])==set('先 先出典 先名称 先番号 先抜粋 方式 規則 根拠'.split())
    assert b==dict(a,**m['new']) and b['先']==law and b['先条']==article
    assert b['直結項']=='1' and b['附則']==0 and b['結果']=='存在'
    assert b['先名称']==catalog[law]['title'] and catalog[law]['rev']==m['version']
    assert catalog[a['元']]['rev']==m['sourceVersion']
    assert m['clause'] in a['根拠'] and m['unchanged'] in b['根拠']
    assert '1' in heads[m['version']+'/'+article]
    assert all(web[i][k]==b[k] for k in ('先','先名称','先出典','根拠'))
    a.update(m['new'])
counts, pending = validate(base,old,new)
assert counts=={'存在': 147, '制定時のみ': 30} and pending==167908
print('8 corrections verified',counts,pending)
