"""python source12.py [e-Gov ZIP]. Optional ZIP must match source12.json."""
from verify import load,p,json
import hashlib,sys,zipfile,collections,xml.etree.ElementTree as ET
if not __debug__:raise RuntimeError('enable assertions')
src=json.loads((p/'source12.json').read_bytes())
rows={k:r for k,r in load('twelve').items() if r['区分'].startswith('W12-') and r['附則']}
assert rows.keys()==src.keys() and len(rows)==69
laws=load('catalog')['laws']
group=collections.defaultdict(list)
def same(record,r):
 rev,sha,n,pos,origin,t,q=record
 return (rev,n,pos,origin,t,q,r['附則'])==(laws[r['元']]['rev'],r['元条'],r['位置'],'MainProvision',r['先条'],r['直結項'],1)
for k,r in rows.items():
 assert same(src[k],r)
 group[src[k][0]].append(k)
r=rows['876251']
assert r['先'] is None and (r['先番号'],r['先条'],r['直結項'])==('昭和六十年法律第三十四号','97','1')
fake=src['876251'][:];fake[4]='SupplProvision'
assert not same(fake,r) and not same(src['876251'],r|dict(附則=0))
print('69 index entries, 2 controls rejected')
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  for rev,ks in group.items():
   raw=z.read(rev+'/'+rev+'.xml')
   sha=hashlib.sha256(raw).hexdigest()
   law=ET.fromstring(raw)
   for k in ks:
    assert sha==src[k][1]
    r=rows[k];hits=[]
    for sec in law.find('LawBody'):
     if sec.tag not in ('MainProvision','SupplProvision'):continue
     for ar in sec.iter('Article'):
      if ar.get('Num')!=r['元条']:continue
      t='\n'.join(''.join(x.itertext()).strip() for x in ar.iter('Sentence'))
      a=r['位置']
      if r['前後'] in t and t[a:a+12] in r['前後'] and t[a:a+1]=='第':hits.append(sec.tag)
    assert hits==[src[k][4]],k
 print('69 XML locations verified across',len(group),'revisions')
