"""Round 270 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('round269');after=load('round270')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open270');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==135281 and len(moved)==58
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('round270heads');acts=json.loads((p/'acts270.json').read_bytes())
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 if titles[title]!=1 or r.get('ID')=='JP261214-494026':
  if not (r.get('ID')=='JP261214-494026' and r['元']==t=='406CO0000000348' and r['元条']=='16_4' and r['位置']==727 and h=='15' and r['先番号']=='平成六年政令第三百四十八号' and r['先番号'] in r['根拠'] and r['元XML_SHA256']==r['先XML_SHA256']=='fb31fdf815e1a1eb88e66f299c22ba908dea34ce6bb3ae9a4432091f36c54fc4' and set(k for k,v in catalog.items() if v['title']==title)=={'361CO0000000054','401CO0000000337','406CO0000000348'}):return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
if '494026' in moved:
 a=moved['494026']
 for other in ('361CO0000000054','401CO0000000337'):
  assert not valid(a|dict(先=other,先出典='https://laws.e-gov.go.jp/law/'+other+'/'+catalog[other]['rev'][16:]))
 for patch in (dict(先番号='平成元年政令第三百三十七号'),dict(位置=726),dict(先XML_SHA256='0'*64),dict(根拠='')):assert not valid(a|patch)
for k,r in moved.items():assert valid(r),k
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

\n