"""Round 14 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('thirteen');after=load('fourteen')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open14');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==212960 and len(moved)==1477
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('fourteenheads');acts=json.loads((p/'acts14.json').read_bytes())
numbers=json.loads((p/'homonym14.json').read_bytes())
def identifies(r):
 t=r['先'];title=r['先名称']
 if titles[title]==1:return True
 peers={id for id,v in catalog.items() if v['title']==title}
 if not peers<=numbers.keys() or not all(numbers[j][0]==catalog[j]['rev'] for j in peers):return False
 return [j for j in peers if numbers[j][1]==r['先番号']]==[t] and title+'（'+r['先番号'] in r['前後'] and r['先番号'] in r['根拠']
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or not identifies(r) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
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


same=[r for r in moved.values() if r['先'] and r['先'] in numbers]
assert len(same)==14
for r in same:
 other=next(k for k in numbers if k!=r['先'] and catalog[k]['title']==r['先名称'])
 assert not identifies(r|dict(先=other)) and not identifies(r|dict(先番号=numbers[other][1])) and not identifies(r|dict(前後=r['先名称']))
print('14 direct full titles and numbers, 42 rejected mutations')
for i,t in [('180828','指定本文が同日掲載と一致'),('612595','9項へ移動'),('612737','16項を18項へ'),('612465','新4項を挿入')]:
 assert i in remaining and i not in moved and t in detail['追補'][i]['追跡']
for r in moved.values():
 assert r['先出典'].startswith(('https://laws.e-gov.go.jp/','https://www.shugiin.go.jp/'))
assert len([x for x in detail['追補']['180828']['資料'] if x.startswith('https://www.digital.archives.go.jp/img/')])>=9
print('4 held, source URLs checked')
