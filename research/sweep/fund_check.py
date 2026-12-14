"""Run python fund_check.py [e-Gov ZIP] to reproduce the 14 row/column checks."""
import json,hashlib,zipfile,sys,gzip
import xml.etree.ElementTree as ET
from pathlib import Path
if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).parent
def data(n):return json.loads(gzip.decompress((p.parent.parent/'data'/(n+'.bin')).read_bytes()))
def check(f,z=None):
 rows=data('sweep79')
 assert len(f['修正'])==14
 if z:
  with zipfile.ZipFile(z) as archive:raw=archive.read(f['version'])
  assert hashlib.sha256(raw).hexdigest()==f['sha256']
  section=ET.fromstring(raw).find(".//MainProvision//Article[@Num='3']")
  startpos={};length=0
  for node in section.iter('Sentence'):
   startpos[node]=length
   length+=len(''.join(node.itertext()).strip())+1
  table=[None]+list(section.iter('TableRow'))
 for i,(row,physical,col,old,start) in f['修正'].items():
  r=rows[i]
  assert r['元']=='426CO0000000074' and r['元条']=='3' and start!=old
  if not z:continue
  origin=table[start][0]
  end=start+int(origin.get('rowspan','1'))-1
  assert end>=start+1 and ''.join(origin.itertext()).strip()
  if end>=row:assert physical+1==col and len(table[row])==2
  else:
   assert physical==col and len(table[row])==3
   prev=origin
   for j in range(end+1,row+1):
    blank=table[j][0]
    assert not ''.join(blank.itertext()).strip()
    assert prev.get('BorderBottom')==blank.get('BorderTop')=='none'
    prev=blank
  assert any(startpos[x]<=r['位置']<startpos[x]+len(''.join(x.itertext()).strip()) for x in table[row][physical-1].iter('Sentence')),i
 assert sum(a!=b for _,a,b,_,_ in f['修正'].values())==6
 assert f['修正']['792305'][2]==f['修正']['792960'][2]==2
 assert [f['修正'][i][-1] for i in ('792309','792971')]==[9,252]
 print('6 rowspan / 8 borders')
if __name__=='__main__':
 f=json.loads((p/'fund14.json').read_bytes());check(f,sys.argv[1] if len(sys.argv)>1 else None)
