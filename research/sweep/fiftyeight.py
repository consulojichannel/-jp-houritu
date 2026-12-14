"""Check the combined evidence and regenerate the separate version-bound statements."""
from verify import *
def run():
 c=load('catalog')['laws'];reg=load('register');init=load('sweepindex');delta=load('fiftyeight')
 statutes=json.loads((p/'statutes.json').read_bytes());docs=list(statutes);heads=load('fiftyeightheads')
 pending=sorted(int(i) for i,x in init.items() if x[1]=='未確定')
 assert len(pending)==288168 and len(reg['rows'])==887430
 prior=load('recheck')
 assert set(prior)<=set(delta) and len(prior)==17835
 for k,v in prior.items():
  assert all(delta[k][f]==val for f,val in v.items())
 assert sum('掲載照合' in v for v in delta.values())==3891
 assignments={}
 for g in range(6):
  for count,key in enumerate(i for i in pending[g::6] if str(i) not in prior):
   assignments[key]='T%02d'%(1+g+6*(count%2))
 assert len(assignments)==270333
 before=load('third')
 step=load('fiftyseven')
 assert len(delta)-len(step)==377 and all(delta[i]==v for i,v in step.items())
 assert collections.Counter(r['区分'] for k,r in delta.items() if k not in step)=={'W58-02': 9, 'W58-01': 52, 'W58-03': 152, 'W58-04': 63, 'W58-05': 51, 'W58-06': 50}
 overlap=delta.keys()&load('notices').keys()
 assert len(overlap)==887 and all(delta[i]['先'] is None and delta[i]['結果']=='制定時のみ' for i in overlap)
 batches={'W'+str(i):json.loads((p/('acts'+str(i)+'.json')).read_bytes()) for i in range(7,59)}
 stage=load('fourth')
 for k,r in stage.items():assert all(delta[k][n]==v for n,v in r.items())
 assert sum('附則追跡' in v for v in delta.values())==147
 assert len(before)==28123 and len(stage)-len(before)==2628
 for i in assignments:
  if str(i) not in before:assignments[i]='Q'+assignments[i][1:]
 for k in delta.keys()-stage.keys():
  assert int(k) in assignments
  assignments[int(k)]=delta[k]['区分']
 counters=collections.Counter();needs=collections.defaultdict(set);have=collections.defaultdict(set);part=-1;extra=0
 for i in sorted(map(int,delta)):
  r=delta[str(i)];o=r['ordinal'];j=r['区分']
  assert i==pending[o] and j==(assignments[i] if i in assignments else 'ABC'[o%3] if str(i) in load_first else 'DEFGHI'[o%6])
  if i//10000!=part:part=i//10000;shard=load('sweep'+str(part))
  base=shard[str(i)]
  if i in (461219,561540,561545):
   k0,n0,o0,t0,a0,literal={461219:('363CO0000000360','72',183,'322AC0000000067','285','第二百八十五条の一部事務組合'),561540:('411AC0000000225','232',1183,'411AC0000000225','156','第百五十六条の一般的基準'),561545:('411AC0000000225','232',1425,'411AC0000000225','156','第百五十六条の一般的基準')}[i]
   assert base['先条']==r['元抽出先条']==a0+'_1' and literal in base['前後']
   assert (r['元'],r['元条'],r['位置'],r['先'],r['先条'])==(k0,n0,o0,t0,a0)
   base=dict(base,先条=a0)
  assert all(base[k]==r[k] for k in ['ID','元','元条','位置','先条','前後']),i
  if 54235<=i<=54241:
   assert r['元']==r['先']=='323M40000100050' and r['元条']=='43_3' and r['先条']=='48_2 50 51_2 52_2 53_2 54_2 55_2'.split()[i-54235]
   assert r['位置']==[126,134,139,147,155,163,173][i-54235] and '第五十五条の二中「都道府県知事」' in r['根拠']
   assert base['附則']==r['元抽出附則']==r['元附則']==0 and r['先附則']==r['附則']==1
   assert '/MainProvision/' in r['元XPath'] and r['先XPath']==f"/Law/LawBody/SupplProvision[1]/Article[{4+2*(i-54235)}]"
   assert r['元XML_SHA256']==r['先XML_SHA256']=='3977a11ef702eea3f6a9ab9a3235206dd2f86ab659d26cb21b65350702f21f91'
  elif '元抽出附則' in r and r['先']:
   assert base['附則']==r['元抽出附則']==r['元附則']==0 and r['先附則']==r['附則']==1
   assert '/MainProvision/' in r['元XPath'] and '/SupplProvision[' in r['先XPath'] and '附則' in r['起点'] and '附則' in r['根拠']
  elif '元抽出附則' in r:
   assert base['附則']==r['元抽出附則']==0 and r['附則']==1 and not r['先']
   assert '附則' in r['起点原文'] and '#DA' in r['先出典'] and any(t[0]==r['位置'] for t in r['列挙原文位置'])
  n='S'*r['附則']+r['先条'];k=r['先'];st=r['結果']
  counters[st]+=1
  if st=='未確定':
   assert i==11476 and k is None;continue
  if k:
   rev=c[k]['rev'];assert st=='存在' and r['先出典'].startswith('https://laws.e-gov.go.jp/law/'+k+'/'+rev[16:])
   prefix=rev+'/'+n
   pp=heads[prefix]
   have['xml'].add(prefix);needs['xml'].add(prefix)
   for para,items in pp.items():
    have['structure'].add(prefix+'/'+para)
    for t in items:
     if t:have['structure'].add(prefix+'/'+para+'/'+t)
   if r['直結項'] or r['直結号']:
    t=prefix+'/'+(r['直結項'] or '1')
    if r['直結号']:t+='/'+r['直結号']
    needs['structure'].add(t)
  else:
   d=batches.get(j.split('-')[0],statutes)[r['先番号']]
   assert r['先出典'].split('#')[0]==d['url'] and r['先名称']==d['title'] and st=='制定時のみ'
   prefix=d['sha256']+'/'
   needs['house'].add(prefix+n)
   if j.split('-')[0] in batches:
    assert r['指定箇所出典'].split('#')[0]==d['url']
    needs['section'].add(prefix+n+'/'+(r['直結項'] or '1')+('/'+r['直結号'] if r['直結号'] else ''))
   if '改正附則照合' in r:
    extra+=1
    assert r['附則'] and all(v['番号']==r['先番号'] and v['条']==r['先条'] for v in r['改正附則照合'])
 for latest in batches.values():
  for d in latest.values():
   have['house'].update(d['sha256']+'/'+h for h in d['heads'])
   have['section'].update(d['sha256']+'/'+h for h in d['coordinates'])
 for d in statutes.values():have['house'].update(d['sha256']+'/'+h for h in d['heads'])
 assert extra==1009 and counters=={'存在': 119092, '制定時のみ': 9091, '未確定': 1}
 assert len(pending)-len(delta)+1==159985
 out=[(p/'Base.lean').read_text(encoding='utf-8-sig')]
 for group in sorted(needs):
  assert needs[group]<=have[group]
  keys=sorted(have[group])
  for j in range(0,len(keys),6000):
   a=keys[j:j+6000];b=['+'+k for k in a if k in needs[group]]
   if b:out.append('theorem '+group+str(j)+' : check "'+' '.join(a)+'" "" "'+' '.join(b)+'" = true := by native_decide\n')
 expected=''.join(out).encode()
 if '--write' in sys.argv:(p/'Fiftyeight.lean').write_bytes(expected)
 assert (p/'Fiftyeight.lean').read_bytes()==expected
 print({k:len(v) for k,v in needs.items()},hashlib.sha256(expected).hexdigest(),len(expected))
if __name__=='__main__':
 load_first=load('further')
 run()
