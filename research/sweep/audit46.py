"""Round 46 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('fortyfive');after=load('fortysix')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open46');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==166755 and len(moved)==402
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('fortysixheads');acts=json.loads((p/'acts46.json').read_bytes())
# 同一題名の三政令を法令番号と定義の位置で区別する。
twin={'JP261214-448990':('361CO0000000054','93',10358,'26',''),
      'JP261214-450022':('361CO0000000054','116',10441,'26',''),
      'JP261214-716993':('419CO0000000347','103',4975,'29','5'),
      'JP261214-717357':('419CO0000000347','117',2083,'78','2')}
def explicit(r):
 t=r['先']
 if t!='361CO0000000054' or r['先番号']!='昭和六十一年政令第五十四号':return False
 if twin.get(r['ID'])!=(r['元'],r['元条'],r['位置'],r['先条'],r['直結項']):return False
 if {k for k,v in catalog.items() if v['title']==r['先名称']}!={'361CO0000000054','401CO0000000337','406CO0000000348'}:return False
 local=r['元']==t
 alias=('' if local else '昭和六十一年')+'経過措置政令'
 definition=r['先名称']+'（'+r['先番号']+('。以下「経過措置政令」という。）' if local else '）をいう。')
 return definition in str(r['根拠']) and alias in r['前後']
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or (titles[title]!=1 and not explicit(r)) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
for k,r in moved.items():assert valid(r),k
for r in moved.values():
 if r['ID'] in twin:
  for t in ['401CO0000000337','406CO0000000348']:
   assert not valid(r|dict(先=t,先出典='https://laws.e-gov.go.jp/law/'+t+'/'+catalog[t]['rev'][16:]))
  assert not valid(r|dict(根拠=[])) and not valid(r|dict(位置=r['位置']+1))
  assert not valid(r|dict(先番号='平成元年政令第三百三十七号'))
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

