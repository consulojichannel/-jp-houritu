"""Round 12 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('eleven');after=load('twelve')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open12');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==216692 and len(moved)==1954
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('twelveheads');acts=json.loads((p/'acts12.json').read_bytes())
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or titles[title]!=1 or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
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

# Evidence about amendments is not sufficient to populate a target.
def supported(k,article,phase,record):
 entry=detail['追補'][k]
 if k not in remaining or k in moved or record is not None:return False
 pages={x.split('minId=')[-1] for x in entry['資料'] if 'detailPDF?' in x}
 if k=='652387':
  return {'110214410X00519850221&page=61','110214410X01719850423&page=32'}<=pages and '附則108～114条を一条ずつ繰下げ、成立111条' in entry['追跡'] and article==str(110+1) and phase=='成立'
 if k=='180828':
  return {'101905254X05319540521&page=5','101915254X06219540615&page=6'}<=pages and '衆修正で35条の次に35条の2を追加' in entry['追跡'] and article=='35_2' and phase=='衆修正'
 return False
assert supported('652387','111','成立',None)
assert not supported('652387','110','成立',None)
assert supported('180828','35_2','衆修正',None)
assert not supported('180828','35_2','原議案',None)
assert not supported('180828','35_2','衆修正','現行先')
print('3 legislative-history controls rejected')
