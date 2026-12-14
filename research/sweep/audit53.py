"""Round 53 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('fiftytwo');after=load('fiftythree')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open53');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==163800 and len(moved)==603
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('fiftythreeheads');acts=json.loads((p/'acts53.json').read_bytes())
elections={'JP261214-797513': ('426CO0000000377', 627, '426AC0000000125', '平成二十六年法律第百二十五号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（平成二十六年法律第百二十五号）第八条の規定に基づき、この政令を制定する。'), 'JP261214-797522': ('426CO0000000377', 884, '426AC0000000125', '平成二十六年法律第百二十五号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（平成二十六年法律第百二十五号）第八条の規定に基づき、この政令を制定する。'), 'JP261214-884534': ('508CO0000000351', 544, '508AC0000000083', '令和八年法律第八十三号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（令和八年法律第八十三号）第八条の規定に基づき、この政令を制定する。'), 'JP261214-884543': ('508CO0000000351', 798, '508AC0000000083', '令和八年法律第八十三号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（令和八年法律第八十三号）第八条の規定に基づき、この政令を制定する。'), 'JP261214-860767': ('504CO0000000352', 571, '504AC0000000084', '令和四年法律第八十四号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（令和四年法律第八十四号）第八条の規定に基づき、この政令を制定する。'), 'JP261214-860776': ('504CO0000000352', 825, '504AC0000000084', '令和四年法律第八十四号', '内閣は、地方公共団体の議会の議員及び長の選挙期日等の臨時特例に関する法律（令和四年法律第八十四号）第八条の規定に基づき、この政令を制定する。')}
def named(r,t,title):
 if titles[title]==1:return True
 case=elections.get(r['ID'])
 if not case:return False
 k,pos,dst,num,statement=case
 return (r['元'],r['元条'],int(r['位置']),t,r['先番号'],r['先条'],r['直結項'],r['附則'])==(k,'1',pos,dst,num,'1','1',0) and title+'（'+num+'）第八条' in statement and title+'第一条第一項' in r['前後']
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or not named(r,t,title) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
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


for uid,(_,_,dst,_,_) in elections.items():
 row=moved[uid.split('-')[-1]]
 for k,v in catalog.items():
  if k!=dst and v['title']==row['先名称']:
   assert not valid(dict(row,先=k,先出典='https://laws.e-gov.go.jp/law/'+k+'/'+v['rev'][16:]))
print('6 enactment controls passed')
