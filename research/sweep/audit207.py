"""Round 207 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('round206');after=load('round207')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open207');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==139726 and len(moved)==62
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('round207heads');acts=json.loads((p/'acts207.json').read_bytes())
pinned={'JP261214-652606': ['416CO0000000298', '39', 1206, '361CO0000000054', '昭和六十一年政令第五十四号', '88', 0, '4', ''], 'JP261214-652608': ['416CO0000000298', '39', 1280, '406CO0000000348', '平成六年政令第三百四十八号', '19_2', 0, '1', '2'], 'JP261214-652610': ['416CO0000000298', '39', 1366, '406CO0000000348', '平成六年政令第三百四十八号', '23', 0, '', ''], 'JP261214-652611': ['416CO0000000298', '39', 1373, '406CO0000000348', '平成六年政令第三百四十八号', '24', 0, '', '']}
def identified(r,title):
 if r['ID'] not in pinned:return titles[title]==1
 return titles[title]==3 and {k for k,v in catalog.items() if v['title']==title}=={'361CO0000000054','401CO0000000337','406CO0000000348'} and pinned[r['ID']]==[r[k] for k in ('元','元条','位置','先','先番号','先条','附則','直結項','直結号')]
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or not identified(r,title) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
for k,r in moved.items():assert valid(r),k
for name in pinned:
 r=moved[name.split('-')[1]]
 assert name==r['ID']
 for other in {'361CO0000000054','401CO0000000337','406CO0000000348'}-{r['先']}:
  assert not identified(r|dict(先=other),r['先名称'])
 assert not valid(r|dict(位置=r['位置']+1))
 assert not valid(r|dict(先番号=''))
print('16 title controls rejected')
live=max((r for r in moved.values() if r['先']),key=lambda r:(bool(r['直結号']),bool(r['直結項'])))
assert valid(live)
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

