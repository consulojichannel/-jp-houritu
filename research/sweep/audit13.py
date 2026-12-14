"""Round 13 transition and negative controls. Run without -O."""
from verify import load,p,json,collections
if not __debug__:raise RuntimeError('enable assertions')
base=load('sweepindex');before=load('twelve');after=load('thirteen')
pending={k for k,v in base.items() if before.get(k,{}).get('結果',v[1])=='未確定'}
detail=load('open13');remaining=detail['未確定']
moved={k:v for k,v in after.items() if k not in before}
assert len(base)==293419 and len(pending)==214738 and len(moved)==1778
assert not moved.keys()&remaining.keys() and pending==remaining.keys()|moved.keys()
assert all(1<=g<=7 and reason and detail['方法と再開条件'][g-1] for g,reason in remaining.values())
catalog=load('catalog')['laws'];titles=collections.Counter(v['title'] for v in catalog.values())
xml=load('thirteenheads');acts=json.loads((p/'acts13.json').read_bytes())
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

tax=json.loads((p/'tax-sameday21.json').read_bytes())
chain=json.loads((p/'tax-chain21.json').read_bytes())
for i,(law,n,pos,h,anchor,old,who,limit) in chain['照合'].items():
 r=moved[i]
 assert (r['元'],r['元条'],r['位置'],r['先'],r['結果'])==(law,n,pos,None,'制定時のみ')
 assert r['改正出典'].endswith('#'+anchor) and who in r['根拠'] and limit in r['根拠']
 assert (i in tax['対象'])==(limit=='表第四号限定')
 assert who=={'32':'個人','50':'法人','90':'個人','102':'法人'}[r['先条']]
def food_match(no):
 return no==json.loads((p/'food101.json').read_bytes())['対象']
assert food_match('平成七年法律第百一号') and not food_match('平成十三年法律第百一号')
for i,s in [('652387','同日の附則抄'),('180828','異文'),('819198','81条・82条'),('152608','令和5法36'),('509802','平成15法55')]+[(j,'昭和55年法律39号') for j in ('163597','248522','451228','652479')]:
 assert i in remaining and i not in moved and s in detail['追補'][i]['追跡'],i
print('10 tax records / 9 supplements / wrong enactment year rejected')
