"""Offline audit, Python 3.11+. No external dependencies."""
from pathlib import Path
import json,hashlib,gzip,sys,re,collections
p=Path(__file__).resolve().parent
data=p.parents[1]/'data'
def load(s):return json.loads(gzip.decompress((data/(s+'.bin')).read_bytes()))
def get(i):return load('sweep'+str(i//10000))[str(i)]
def show(i):
 r=get(i);c=load('catalog')['laws']
 for side in ('元','先'):
  k=r[side]
  if not k:continue
  n=r[side+'条'];law=c[k];anchor=load('anchors'+str(law['g']))[k].get(n)
  r[side+'出典']='https://laws.e-gov.go.jp/law/'+k+'/'+law['rev'][16:]+('#'+anchor[0] if anchor and not(side=='先' and r['附則']) else '')
 print(json.dumps(r,ensure_ascii=False,indent=2))
def run():
 assert hashlib.sha256((data/'register.bin').read_bytes()).hexdigest()=='8ad41e7150e5ca2fd8252b4c101771dc4ecb3db3b1358858f65c6ce3454825d1'
 reg=load('register');idx=load('sweepindex');seen=set();counts=collections.Counter();rules=collections.Counter()
 states=list(reg['states']);keys=reg['keys'];targets=set();source=set()
 assert len(reg['rows'])==887430
 for g in range(89):
  for key,r in load('sweep'+str(g)).items():
   i=int(key);assert i//10000==g and key not in seen and r['ID']==f'JP261214-{i:06}'
   seen.add(key)
   x,s,y,t,v,w=reg['rows'][i-1]
   assert states[v]=='未解決' and y<0 and (keys[x],s,t)==(r['元'],r['元条'],r['先条'])
   z,st,l,rule=idx[key];source.add(x)
   assert (keys[z] if z>=0 else '',st,l,rule)==(r['先'],r['結果'],r['附則'],r['規則'])
   assert r['根拠'] and r['追加確認'] and r['前後'][min(75,r['位置'])]=='第'
   assert bool(r['先'])==(st!='未確定')
   if st=='未確定':assert r['比較のみ']
   if st in ('存在','削除','不存在候補'):
    targets.add({'存在':'+','削除':'!','不存在候補':'-'}[st]+keys[z]+('/S/' if l else '/M/')+t)
   counts[st]+=1;rules[rule]+=1
 assert seen==idx.keys()=={str(i) for i,row in enumerate(reg['rows'],1) if states[row[4]]=='未解決'}
 summary=json.loads((p/'counts.json').read_bytes())
 assert len(seen)==293419 and len(source)==5582 and summary['結果']==counts and summary['規則']==rules
 proof=(p/'Sweep.lean').read_bytes()
 lean=set()
 for s in re.findall('theorem sweep[0-9]+ : check "[^"]*" "[^"]*" "([^"]*)"',proof.decode()):lean.update(s.split())
 assert lean==targets and len(lean)==summary['番号組']
 for i,rule,term in [(535,'同文直前明示','公証人法'),(5109,'定義照合','健康保険法施行令'),(52404,'名称番号一致','総合確保法'),(111366,'明示範囲終点','超短波'),(1786,'正式名','刑法')]:
  r=get(i);assert r['規則']==rule and term in r['根拠'] and r['結果']=='存在'
 for i in [94,153,612,681,8933,104047,337330,683627,741964,852943]:assert get(i)['結果']=='未確定'
 assert get(10145)['結果']=='削除' and get(64617)['結果']=='不存在候補' and get(622073)['結果']=='附則資料不足'
 print(len(reg['rows']),len(seen),len(source),len(lean),dict(counts),hashlib.sha256(proof).hexdigest())
if __name__=='__main__':
 if len(sys.argv)>1:show(int(sys.argv[1].split('-')[-1]))
 else:run()
