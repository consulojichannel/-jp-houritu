"""Round 36 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('thirtyfive');after=load('thirtysix')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open36');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==173980 and len(moved)==902
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('thirtysixheads');acts=json.loads((p/'acts36.json').read_bytes())
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 unique=titles[title]==1
 if r['ID']=='JP261214-614985':
  unique=(r['元']==t=='414CO0000000292' and r['位置']==1001 and r['元条']=='8'
   and rev=='414CO0000000292_20021101_000000000000000' and h=='1' and q=='2'
   and '第一条第二項中「施行日前区分掛金納付月数」' in r['前後'])
 if r['結果']!='存在' or title!=r['先名称'] or not unique or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
for k,r in moved.items():assert valid(r),k
for i in ('391844','707160'):
 region=after[i]
 assert region['先']=='325AC1000000095' and region['先条']=='11_3'
 assert '第十一条の三第二項第一号の一級地に係る地域' in region['前後']
 assert region['直結項']=='2' and region['直結号']=='1' and not valid(dict(region,直結号='1_1'))
twin=after['614985']
assert valid(twin) and not valid(dict(twin,先='411CO0000000105',先出典='https://laws.e-gov.go.jp/law/411CO0000000105/19990401_000000000000000'))
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

