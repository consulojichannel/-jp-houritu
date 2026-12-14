"""Round 75 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('seventyfour');after=load('seventyfive')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open75');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==153082 and len(moved)==105
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('seventyfiveheads');acts=json.loads((p/'acts75.json').read_bytes())
def identified(r,title):
 if titles[title]==1:return True
 if titles[title]!=2 or {k for k,v in catalog.items() if v['title']==title}!={'418CO0000000167','428CO0000000057'}:return False
 prefix=title+'（平成二十八年政令第五十七号）第二十五条第二項、第二十六条第二項及び第二十七条第二項に規定する添付書類'
 return (r['元'],r['元条'],r['先'],r['先番号'],r['附則'],r['直結項'])==('428M60000800024','8','428CO0000000057','平成二十八年政令第五十七号',0,'2') and (r['ID'],r['位置'],r['先条']) in [('JP261214-831662',86,'26'),('JP261214-831663',96,'27')] and r['根拠'].startswith(prefix) and prefix[30:] in r['前後']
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
for key in ['831662','831663']:
 row=moved[key]
 for change in [dict(位置=row['位置']+1),dict(先番号='平成十八年政令第百六十七号'),dict(先='418CO0000000167'),dict(根拠=row['根拠'].replace('二十八年','十八年'))]:
  assert not valid(row|change)
print('8 homonym controls rejected')
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

