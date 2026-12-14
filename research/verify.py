"""Run with Python 3.10+ from a complete checkout. No network."""
from pathlib import Path
import json,gzip,hashlib,collections,re
root=Path(__file__).resolve().parent
def pack(name):
 return json.loads(gzip.decompress((root.parent/'data'/(name+'.bin')).read_bytes()))
def check(ok,where):
 if not ok:raise ValueError(where)
def run():
 cat=pack('catalog');idx=pack('register');F=pack('findings');notes=F['notes']
 keys=idx['keys'];states=idx['states'];rows=idx['rows'];seen=bytearray(len(rows))
 check(len(keys)==9003 and keys==list(cat['laws']),'catalog')
 count=collections.Counter()
 for g,(ids,*_) in enumerate(cat['groups']):
  e=pack('e'+str(g));b=pack('b'+str(g));a=pack('anchors'+str(g))
  check(set(e)==set(a)==set(ids)==set(b),g)
  for k in ids:
   for i,s,d,t,q,st,l,*_ in e[k]:
    check(1<=i<=len(rows) and not seen[i-1],i)
    seen[i-1]=1
    x,y,z,u,v,w=rows[i-1]
    check((keys[x],y,keys[z] if z>=0 else None,u,list(states)[v],w)==(k,s,d,t,st,int(l=='附則')),i)
    count[st]+=1
    if st not in ('存在','未解決'):check(str(i) in notes,i)
    if str(i) in notes:
     f=notes[str(i)]
     check(q in b[k][s] and f['quote']==q and f['state']==st and f['src']==k and f['dst']==d and f['t']==t and f['s']==s,i)
     check((root.parent/f['file']).read_text(encoding='utf8').startswith('# '+f['id']+'　'+st),i)
 check(all(seen) and count==states and sum(count.values())==887430,'totals')
 check(len(notes)==F['counts']['記録'],'coverage')
 check(hashlib.sha256((root/'Reviewed.lean').read_bytes()).hexdigest()==json.loads((root/'verified.json').read_bytes())['sha256'],'proof')
 print(len(keys),len(rows),len(notes),dict(count))
if __name__=='__main__':run()
