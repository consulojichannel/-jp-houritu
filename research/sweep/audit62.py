"""Round 62 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('sixtyone');after=load('sixtytwo')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open62');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==158728 and len(moved)==705
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('sixtytwoheads');acts=json.loads((p/'acts62.json').read_bytes())
pinned={'JP261214-448413': ('361CO0000000054', '57', 660, '361CO0000000054', '昭和六十一年政令第五十四号', '86', 0), 'JP261214-493785': ('406CO0000000348', '2', 364, '406CO0000000348', '平成六年政令第三百四十八号', '5', 0), 'JP261214-493789': ('406CO0000000348', '2', 618, '406CO0000000348', '平成六年政令第三百四十八号', '5', 0), 'JP261214-493793': ('406CO0000000348', '2', 871, '406CO0000000348', '平成六年政令第三百四十八号', '5', 0), 'JP261214-493814': ('406CO0000000348', '3', 417, '406CO0000000348', '平成六年政令第三百四十八号', '7', 0), 'JP261214-652439': ('416CO0000000298', '30', 3348, '406CO0000000348', '平成六年政令第三百四十八号', '23', 0), 'JP261214-652440': ('416CO0000000298', '30', 3355, '406CO0000000348', '平成六年政令第三百四十八号', '24', 0)}
def identified(r,title):
 if titles[title]==1:return True
 return {k for k,v in catalog.items() if v['title']==title}=={'361CO0000000054','401CO0000000337','406CO0000000348'} and pinned.get(r['ID'])==tuple(r[k] for k in ('元','元条','位置','先','先番号','先条','附則'))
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
for rid in pinned:
 row=moved[str(int(rid.split('-')[-1]))]
 for change in [dict(位置=row['位置']+1),dict(先番号='平成元年政令第三百三十七号'),dict(元='401CO0000000337')]:assert not valid(row|change)
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

