"""原本照合専用。当時の laws.zip、med22.xml、medrule22.xml、med87.htm を引数に指定。"""
from pathlib import Path
import xml.etree.ElementTree as et,zipfile,re,hashlib,json,gzip,sys
if not __debug__:raise RuntimeError('enable assertions')
base=Path(__file__).resolve().parent
proof=json.loads((base/'medpins.json').read_bytes())
def verified(raw,key):
 assert hashlib.sha256(raw).hexdigest()==proof[key][0],key
 return raw
def article(root,n):
 node,=root.findall('.//MainProvision//Article[@Num="'+str(n)+'"]')
 return {p.get('Num'):''.join(''.join(p.itertext()).split()) for p in node.findall('Paragraph')}
z=zipfile.ZipFile(sys.argv[1])
def live(key):
 rev=proof[key][1];return et.fromstring(verified(z.read(rev+'/'+rev+'.xml'),key))
def old(key,f):
 root=et.fromstring(verified(Path(f).read_bytes(),key));assert root.findtext('.//law_revision_id')==proof[key][1]
 return root
prev=old('prev',sys.argv[2]);reg=old('reg',sys.argv[3]);now=live('live');recent=live('recent')
raw=verified(Path(sys.argv[4]).read_bytes(),'bill').decode('cp932')
anchors={a:re.sub(r'\s+','',b) for a,b in re.findall('<A NAME="(\\w+)">\\s*</A>\\s*<P[^>]*>(.*?)</P>',raw,re.S|re.I)}
assert anchors['CA01270'].startswith('第二十九条社会保険診療報酬支払基金法') and '第二十九条' in anchors['DA01435']
count=0
for a,b,key,x,y,where in [(16,19,'CA01341','十六','十九','1111'),(18,21,'CA01339','十八','二十一','23'),(19,22,'CA01338','十九','二十二','*'),(21,24,'CA01336','二十一','二十四','11112')]:
 t=anchors[key];assert t.startswith('第'+x+'条') and t.endswith('同条を第'+y+'条とする。')
 src=article(prev,a);dst=article(now,b)
 for q,(u,v) in zip(where,re.findall('「([^」]+)」を「([^」]+)」',t),strict=True):
  qs=list(src) if q=='*' else [q]
  assert any(u in src[j] for j in qs)
  for j in qs:src[j]=src[j].replace(u,v)
 assert src==dst,(a,b);count+=len(src)
assert count==9
assert article(reg,13)==article(recent,13)
for n,x,y in [(5,'十八','二十一'),(6,'十九','二十二')]:
 before=''.join(article(reg,n).values());after=''.join(article(recent,n).values())
 assert before.count('法第'+x+'条')==1 and '法第'+x+'条' not in after and '法第'+y+'条' in after
assert '旅費' in article(now,21)['2'] and '準用' not in article(now,21)['2']
assert '前条まで' in article(now,24)['2'] and '前条まで' in article(prev,21)['2']
assert '令和八年十月一日' in ''.join(recent.itertext())
print('4条',count,'項、規程5・6・13条を照合。適用・正誤の認定なし。')
