"""Round 47 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('fortysix');after=load('fortyseven')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open47');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==166353 and len(moved)==576
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('fortysevenheads');acts=json.loads((p/'acts47.json').read_bytes())
# 427CO0000000343第2条34～37号。改正前の定義にある略称を次号の改正後指定が用いる。
namesakes={'361CO0000000054':('昭和六十一年政令第五十四号','昭和六十一年','第三条'),
 '406CO0000000348':('平成六年政令第三百四十八号','平成六年','第四条')}
def identified(r):
 if r['元']!='427CO0000000343' or r['先'] not in namesakes:return False
 num,era,section=namesakes[r['先']]
 alias=era+'経過措置政令'
 return (num==r['先番号'] and '改正後'+alias+'第' in r['前後']
  and r['定義根拠']=='平成二十七年整備政令'+section+'の規定による改正後の'+alias+'をいう。'
  and set(k for k,v in catalog.items() if v['title']==r['先名称'])==set(namesakes)|{'401CO0000000337'})
def valid(r):
 t=r['先'];h='S'*r['附則']+r['先条'];q=r['直結項'] or '1';it=r['直結号']
 if t is None:
  doc=acts[r['先番号']]
  return r['結果']=='制定時のみ' and r['先名称']==doc['title'] and r['指定箇所出典'].split('#')[0]==doc['url'] and h+'/'+q+('/'+it if it else '') in doc['coordinates']
 law=catalog[t];rev=law['rev'];title=law['title']
 if r['結果']!='存在' or title!=r['先名称'] or (titles[title]!=1 and not identified(r)) or r['先出典'].split('#')[0]!='https://laws.e-gov.go.jp/law/'+t+'/'+rev[16:]:return False
 target=xml.get(rev+'/'+h)
 return target is not None and (not r['直結項'] or q in target) and (not it or it in target.get(q,[]))
for k,r in moved.items():assert valid(r),k
twins=[v for v in moved.values() if v['先'] in namesakes];assert len(twins)==7
for r in twins:
 for t in (set(namesakes)|{'401CO0000000337'})-{r['先']}:
  assert not valid(r|dict(先=t,先番号=catalog[t].get('number','平成元年政令第三百三十七号') if t not in namesakes else namesakes[t][0],先出典='https://laws.e-gov.go.jp/law/'+t+'/'+catalog[t]['rev'][16:]))
 assert not valid(r|dict(定義根拠=r['定義根拠'].replace('改正後','改正前')))
 assert not valid(r|dict(前後=''))
live=next(r for r in moved.values() if r['先'] and r['直結号'])
acts.update(json.loads((p/'acts7.json').read_bytes()))
old=after['236214']
for mutation in [dict(先出典=live['先出典']+'0'),dict(直結項='9999'),dict(直結号='9999'),dict(先名称='別法')]:assert not valid(live|mutation)
titles[live['先名称']]+=1
assert not valid(live)
assert not valid(old|dict(先=live['元'])) and not valid(old|dict(附則=0)) and not valid(old|dict(直結項='9999'))
assert all(after[k]['先'] is None for k in ('236214','372306','809483'))
print(len(remaining),collections.Counter(r['結果'] for r in moved.values()),'8 controls rejected')

