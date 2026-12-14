"""Run with the original e-Gov bulk ZIP as the only argument."""
import sys,hashlib,zipfile,xml.etree.ElementTree as ET
from verify import load,p,json
if not __debug__:raise RuntimeError('enable assertions')
subset=json.loads((p/'reverse17.json').read_bytes())
rows=load('seventeen')
def article(rev,sha,n):
 raw=archive.read(rev+'/'+rev+'.xml')
 assert hashlib.sha256(raw).hexdigest()==sha
 node,=ET.fromstring(raw).findall('.//MainProvision//Article[@Num="'+n+'"]')
 return node
def txt(a):return ''.join(a.itertext())
with zipfile.ZipFile(sys.argv[1]) as archive:
 for i,(s,sh,t,th,definition,u,v) in subset['逆順'].items():
  r=rows[i];assert r['元']==s[:15] and r['先']==t[:15]
  src=txt(article(s,sh,r['元条']))
  a=article(t,th,'7')
  para=txt(a.find('./Paragraph[@Num="1"]/ParagraphSentence'))
  assert definition in src and definition.startswith(r['先名称']+'（'+r['先番号']+'。以下「選定指針等省令」')
  clause='選定指針等省令第六条及び第七条第一項中「'+u+'」'
  assert clause in src and '「'+v+'」' in src.split(clause)[1][:110]
  assert para.index(v)+len(v)<=para.index(u) and u not in v and v not in u
for i in subset['引用深度']:
 r=rows[i];assert r['元条']=='16' and r['先名称']=='特許法施行規則' and 'において準用する特許法施行規則' in r['根拠']
print(len(subset['逆順']),len(subset['引用深度']))
