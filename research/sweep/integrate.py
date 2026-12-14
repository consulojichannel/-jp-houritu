"""Reconcile the immutable original and first pass with independently inspected evidence."""
from verify import *
def run():
 c=load('catalog')['laws'];reg=load('register');init=load('sweepindex');delta=load('further')
 statutes=json.loads((p/'statutes.json').read_bytes());docs=list(statutes)
 pending=sorted(int(i) for i,x in init.items() if x[1]=='未確定')
 assert len(pending)==288168 and len(reg['rows'])==887430
 counters=collections.Counter();targets=collections.defaultdict(set);part=-1
 for i in sorted(map(int,delta)):
  r=delta[str(i)];o=r['ordinal'];j='ABC'[o%3];assert i==pending[o] and j==r['区分']
  if i//10000!=part:part=i//10000;shard=load('sweep'+str(part))
  base=shard[str(i)]
  assert all(base[k]==r[k] for k in ['ID','元','元条','先条','位置','前後']),i
  assert r['元出典'].startswith('https://laws.e-gov.go.jp/law/'+r['元']+'/'+c[r['元']]['rev'][16:])
  t='S'*r['附則']+r['先条'];k=r['先']
  if k:
   assert r['先出典'].startswith('https://laws.e-gov.go.jp/law/'+k+'/'+c[k]['rev'][16:])
   assert r['結果']=='存在' and r['照合版']=='収録版'
   token='xml-'+c[k]['rev']
  else:
   d=statutes[r['先番号']]
   assert r['先出典'].split('#')[0]==d['url'] and r['先名称']==d['title'] and r['結果']=='制定時のみ'
   token='house-'+d['sha256']
  targets[token].add(t);counters[j,r['照合版']]+=1
 assert counters=={('A','収録版'):1541,('B','収録版'):11,('B','制定時'):1340,('C','収録版'):1833}
 assert len(pending)-len(delta)==283443
 out=[(p/'Base.lean').read_text(encoding='utf-8-sig')];counts=collections.Counter()
 for group in ['xml','house']:
  a=[];b=[];batch=0
  names=sorted(x for x in targets if x.startswith(group+'-'))
  for index,key in enumerate(names):
   if group=='xml':
    k=key[4:19];heads=load('b'+str(c[k]['g']))[k]
    heads=[n for n,t in heads.items() if t!='削除']
   else:heads=next(x['heads'] for x in statutes.values() if x['sha256']==key[6:])
   assert targets[key]<=set(heads)
   a.extend(key+'/'+n for n in sorted(heads));b.extend('+'+key+'/'+t for t in sorted(targets[key]))
   counts[group]+=len(targets[key])
   if len(a)>3500 or index==len(names)-1:
    out.append('theorem '+group+str(batch)+' : check "'+' '.join(a)+'" "" "'+' '.join(b)+'" = true := by native_decide\n')
    a=[];b=[];batch+=1
 expected=''.join(out).encode()
 if '--write' in sys.argv:(p/'Further.lean').write_bytes(expected)
 assert (p/'Further.lean').read_bytes()==expected
 print(dict(counts),hashlib.sha256(expected).hexdigest(),len(pending)-len(delta))
if __name__=='__main__':run()
