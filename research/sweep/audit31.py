"""Round 31 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('thirty');after=load('thirtyone')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open31');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==186280 and len(moved)==4881
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('thirtyoneheads');acts=json.loads((p/'acts31.json').read_bytes())
self_refs={'JP261214-447767': ['361CO0000000054', '15', 51, '9', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-447836': ['361CO0000000054', '22', 529, '14', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-447839': ['361CO0000000054', '22', 629, '14', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-448376': ['361CO0000000054', '55', 1079, '57', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-448391': ['361CO0000000054', '56', 2569, '24', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-448764': ['361CO0000000054', '87', 35, '85', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449219': ['361CO0000000054', '100', 687, '55', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449222': ['361CO0000000054', '100', 951, '55', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449231': ['361CO0000000054', '100', 1410, '55', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449234': ['361CO0000000054', '100', 1591, '55', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449265': ['361CO0000000054', '100', 5813, '55', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449397': ['361CO0000000054', '101_2', 92, '100', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-449402': ['361CO0000000054', '101_3', 90, '100', '361CO0000000054_20261001_508CO0000000276'], 'JP261214-464176': ['401CO0000000337', '2', 59, '10', '401CO0000000337_20220401_503CO0000000229'], 'JP261214-464278': ['401CO0000000337', '14', 76, '18', '401CO0000000337_20220401_503CO0000000229'], 'JP261214-493797': ['406CO0000000348', '2', 1232, '5', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493799': ['406CO0000000348', '2', 1293, '5', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493805': ['406CO0000000348', '3', 142, '6', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493807': ['406CO0000000348', '3', 229, '7', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493882': ['406CO0000000348', '11', 29, '1', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493985': ['406CO0000000348', '15', 127, '16_2', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-493989': ['406CO0000000348', '15', 210, '16_2', '406CO0000000348_20220401_503CO0000000229'], 'JP261214-614962': ['414CO0000000292', '6', 6726, '8', '414CO0000000292_20021101_000000000000000'], 'JP261214-614980': ['414CO0000000292', '8', 367, '6', '414CO0000000292_20021101_000000000000000'], 'JP261214-866098': ['505CO0000000362', '6', 37, '8', '505CO0000000362_20231220_000000000000000']}
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or (titles[title]!=1 and not (t==r['元'] and self_refs.get(r['ID'])==[t,r['元条'],r['位置'],h,rev] and r.get('識別根拠'))) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
for k,r in moved.items():assert valid(r),k
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

