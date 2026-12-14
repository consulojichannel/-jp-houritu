"""Run with a directory containing both law_revision_id.xml files from transport20.json."""
import hashlib,json,sys,xml.etree.ElementTree as ET
from pathlib import Path
if not __debug__:raise RuntimeError('enable assertions')
pins=json.loads(Path(__file__).with_suffix('.json').read_bytes())
def clean(node):return ''.join(''.join(node.itertext()).split())
def read(k):
 rev,url,sha=pins[k]
 raw=(Path(sys.argv[1])/(rev+'.xml')).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==sha
 root=ET.fromstring(raw)
 assert root.findtext('revision_info/law_revision_id')==rev
 return {a.get('Num'):a for a in root.find('.//MainProvision').iter('Article')}
def terms(d,n):
 item=d['6'].find('./Paragraph[@Num="1"]/Item[@Num="'+str(n)+'"]')
 return ''.join(clean(e) for e in item if e.tag!='ItemTitle')
def direct(d,n):
 return clean(d[n].find('./Paragraph[@Num="2"]/Item[@Num="3"]/ItemSentence'))
def verify(a,b):
 lengths=[]
 for i in range(8,12):
  x=terms(a,i);assert x and x==terms(b,i+2)
  lengths.append(len(x))
 assert lengths==[68,159,46,29]
 for n in ('21','22','23'):
  src,dst=('第八号又は第九号','第十号又は第十一号') if n=='23' else ('第八号から第十一号','第十号から第十三号')
  assert '第六条第一項'+src in direct(a,n)
  assert direct(a,n).replace(src,dst)==direct(b,n)
 key='第二十一条第二項第三号及び第二十二条第二項第三号中'
 for r in (a,b):
  t=clean(r['33']);assert t.count(key)==1
  snippet=t[t.index(key):].split('第二十四条第二項第二号中')[0]
  assert snippet.count('第六条第一項第八号')==4
  if r is a:first=snippet
  else:assert snippet==first
 print('6条',lengths,'21–23条3箇所、33条の読替4箇所')
if __name__=='__main__':verify(read('11'),read('10'))
