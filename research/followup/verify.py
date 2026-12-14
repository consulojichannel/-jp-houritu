"""Run python research/followup/verify.py at repository root without -O."""
import gzip, json
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
read = lambda name: json.loads((here / name).read_bytes())
f = json.loads(gzip.decompress((root / 'data/findings.bin').read_bytes()))
d = read('evidence.json')
assert d == f['followup'] and f['sources'] == read('../sources.json')
notes = {i:x for i,x in f['notes'].items() if x['state'] != '存在'}
sides = lambda x: {x['src'],x['dst']}
p = {i for i,x in notes.items() if not sides(x).intersection(f['sources'])}
s = {i for i,x in notes.items() if x['layer']=='附則'}
assert len(p)==257 and p==set(d['initial']) and len(p&s)==9
assert s==d['series'].keys() and len(s)==183
assert all(sides(notes[i])<=d['docs'].keys() for i in p)
direct={'制定法律','制定原本の目録','改正原本の目録','改正法本文','改正資料'}
assert sum(any(d['docs'][k].get('種別') in direct for k in sides(notes[i])) for i in p)==43
a={i for i,r in d['series'].items() if '#DA' in r.get('衆議院・制定時の附則','')}
b={i for i,r in d['series'].items() if '#L' in r.get('houritsu・旧版見出し','')}
assert (len(a),len(b),len(a&b),len(a|b))==(116,12,5,123)
assert set(d['open'])==s-a-b
assert Counter(notes[i]['state'] for i in d['open'])=={'附則資料不足':53,'不存在候補':7}
assert set(d['links'])=={'1','14312'}
changes=read('corrections.json')
assert len(changes)==6
for k,v in changes.items():
    url=f['sources'][k]['制定法律']
    assert k.startswith('431AC') and v['key'].startswith('平成31-')
    assert v['old']!=url==v['new']['制定法律'] and '198201901' <= url.split('/')[-1] < '198201905'
rows=p|s|d['links'].keys()
for i in rows:
    record=(root/f['notes'][i]['file']).read_text(encoding='utf8')
    assert record.count('## 追跡調査　2026-12-14')==1
    for item in [d['series'].get(i,{}),d['links'].get(i,{})]+[d['docs'].get(k,{}) for k in sides(f['notes'][i])]:
        assert all(url in record for url in item.values() if url.startswith('https://'))
print(len(rows), 'records OK',d['counts'])
