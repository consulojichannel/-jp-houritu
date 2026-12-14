from pathlib import Path
import hashlib,json,gzip,collections,sys,zipfile
if not __debug__:raise RuntimeError('enable assertions')
from lxml import etree
def body(ar):return '\n'.join(''.join(x.itertext()).strip() for x in ar.iter('Sentence'))
a=collections.defaultdict(list)
records=json.loads(Path(__file__).with_name('grid15.json').read_bytes())
for i,(rev,h,n,pos,ph,col,w,width,accepted) in records.items():
 a[rev].append(dict(ID=i,元XML_SHA256=h,元条=n,位置=pos,物理列=ph,論理列=col))
out={};err=[]
with zipfile.ZipFile(sys.argv[1]) as z:
 for rev,items in a.items():
  raw=z.read(rev+'/'+rev+'.xml')
  assert hashlib.sha256(raw).hexdigest()==items[0]['元XML_SHA256']
  law=etree.fromstring(raw,etree.XMLParser(huge_tree=True)).find('LawBody/MainProvision')
  for n in {r['元条'] for r in items}:
   ar=law.find(".//Article[@Num='"+n+"']")
   pos=0;loc={}
   for x in ar.iter('Sentence'):
    t=''.join(x.itertext()).strip()
    loc[x]=(pos,pos+len(t));pos+=len(t)+1
   assert pos==len(body(ar))+1
   ix={}
   for table in ar.iter('Table'):
    occupied={}
    for j,row in enumerate(table.findall('TableRow'),1):
     col=1;extra=0
     for phy,cell in enumerate(row.findall('TableColumn'),1):
      while occupied.get(col,0)>=j:col+=1
      w=int(cell.get('colspan',1));h=int(cell.get('rowspan',1))
      for g in range(col,col+w):
       assert occupied.get(g,0)<j
       occupied[g]=j+h-1
      for x in cell.iter('Sentence'):
       if next(x.iterancestors('TableColumn'))!=cell:continue
       ix[x]=(phy,col,extra,w)
      extra+=w-1;col+=w
   for r in items:
    if r['元条']!=n:continue
    x=next(x for x,(start,end) in loc.items() if start<=r['位置']<end)
    ph,c,e,w=ix[x]
    if (ph,c)!=(r['物理列'],r['論理列']):err.append((r['ID'],ph,c,e,r['物理列'],r['論理列']))
    i=r['ID'];out[i]=[ph,c,e]
    if records[i][6] is not None:assert records[i][6:8]==[e,w],i
print(len(out),len(err),err[:4],collections.Counter((bool(w),c!=ph+w)for ph,c,w in out.values()))
assert not err and len(out)==len(records)
assert sum(v[-1] for v in records.values())==1242
assert sum(v[6] is not None for v in records.values())==1029
assert sum(bool(v[6]) and v[5]!=v[4]+v[6] for v in records.values())==18
