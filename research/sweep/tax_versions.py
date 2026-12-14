"""python tax_versions.py FOLDER after saving five JSON responses as <revision>.json."""
import base64,json,re,sys,hashlib
from pathlib import Path
import xml.etree.ElementTree as ET
if not __debug__:raise RuntimeError('enable assertions')
def body(a):return '\n'.join(''.join(t.itertext()).strip() for t in a.iter('Sentence'))
def check(folder,extract=body):
 records=json.loads(Path(__file__).with_name('tax-versions21.json').read_bytes())
 by={}
 for k,d in records.items():
  if not isinstance(d,dict):continue
  res=json.loads((Path(folder)/(k+'.json')).read_bytes())
  assert res['revision_info']['law_revision_id']==k
  src=base64.b64decode(res['law_full_text'])
  assert hashlib.sha256(src).hexdigest()==d['xml']
  root=ET.fromstring(src)
  for n,h in d['articles'].items():
   a=root.find(f".//MainProvision//Article[@Num='{n}']")
   assert hashlib.sha256(extract(a).encode()).hexdigest()==h
   by[k,n]=h
   if n in ('12','45') and '503AC0000000011' in k:
    para='3' if n=='12' else '2'
    lines=[re.sub(r'\s+','',''.join(t.itertext())) for t in a.find(f"Paragraph[@Num='{para}']").iter('TableRow')]
    assert not lines[0].startswith('一') and lines[1].startswith('一')
    if '20210331' in k:assert lines[4].startswith('四山村振興法') and '第七条第一項' in lines[4]
    else:assert len(lines)==4 and lines[-1].startswith('三')
 assert len(by)==10
 for n in ('11_2','18_2'):assert len({v for (k,a),v in by.items() if a==n})==2
 print('5 XML revisions, 10 articles, 4 table checks')
if __name__=='__main__':check(sys.argv[1])
