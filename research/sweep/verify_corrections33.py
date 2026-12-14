"""Verify that only five reviewed target changes precede the round 33 additions."""
from check_partition import read, validate, unique, negative_tests
from pathlib import Path
import json
expected = {
    '474393': ('403AC0000000036','12'), '551220': ('409AC0000000132','12'),
    '480726': ('336AC0000000048','6'), '454827': ('338RJNJ09040000','5'),
    '454828': ('338RJNJ09040000','11')
}
negative_tests()
patch = json.loads(Path(__file__).with_name('corrections33.json').read_bytes(), object_pairs_hook=unique)
assert patch.keys() == expected.keys()
old, new = read('thirtytwo'), read('thirtythree')
assert {i for i,r in old.items() if new.get(i)!=r} == expected.keys()
base = read('sweepindex')
try:
    validate(base,old,new)
except ValueError as ex:
    assert 'prior evidence changed' in str(ex)
else:
    raise AssertionError('unreviewed change accepted')
catalog = read('catalog')['laws']
heads = read('thirtythreeheads')
web = read('thirtythreeweb')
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
assert counts=={'存在':1040,'制定時のみ':71} and pending==178083
print('5 corrections verified',counts,pending)
