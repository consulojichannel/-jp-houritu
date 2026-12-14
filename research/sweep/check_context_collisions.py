"""Find negative controls for 39-character context matching.
Run with the path to parallel_A/xml.db. Prints candidates only, no ledger edits.
"""
import gzip,json,sqlite3,functools,sys
from pathlib import Path
db=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True)
@functools.lru_cache(3)
def body(k,n):return db.execute('select b from art where k=? and n=?',(k,n)).fetchone()[0]
import time
t=time.perf_counter()
def rows():
 dec=json.JSONDecoder()
 with gzip.open(Path(__file__).resolve().parents[2]/'data/fourteen.bin','rt',encoding='utf8') as f:
  s=''
  while chunk:=f.read(262144):
   s+=chunk
   p=0
   while True:
    try:
     k,v=dec.raw_decode(s,p+1)
     r,end=dec.raw_decode(s,v+1)
    except ValueError:break
    p=end
    if r.get('先') and not r['附則']:yield (r['元'],str(r['元条']),int(r['位置']),k,r['先'],str(r['先条']))
   s=s[p:]
  assert s.strip()=='}'
index={}
for k,n,p,i,y,a in sorted(rows()):
 b=body(k,n)
 if not b or p<15 or len(b)<p+24 or b[p]!='第':continue
 index.setdefault((k,b[p-15:p+24]),[]).append([i,n,p,y,a])
out=[[k,s,vs] for (k,s),vs in index.items() if len({v[3] for v in vs})>1]
print(len(index),len(out),body.cache_info(),time.perf_counter()-t,file=sys.stderr)
print(json.dumps(out,ensure_ascii=False))

