"""Build a restartable private SQLite cache from the original bulk XML and ledger."""
import collections,gzip,hashlib,json,re,sqlite3,sys,zipfile
from pathlib import Path
from lxml import etree as et
root=Path(__file__).resolve().parents[2]
data=root/'data'
here=Path(__file__).resolve().parent
def pack(name):return json.loads(gzip.decompress((data/(name+'.bin')).read_bytes()))
def dump(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
cat=pack('catalog')['laws']
kan='[一二三四五六七八九十百千万]+'
pat=re.compile(rf'第({kan})条((?:[のノ]{kan})*)')
def num(s):
 v=d=0
 for c in s:
  if c in '十百千':v+=(d or 1)*10**(' 十百千'.index(c));d=0
  elif c=='万':v=(v+d)*10000;d=0
  else:d='〇一二三四五六七八九'.index(c)
 return str(v+d)
def number(m):return '_'.join([num(m[1])]+[num(v) for v in re.findall(kan,m[2])])
def plain(s):
 # Only leaf Sentence nodes use the short path. Mixed markup retains the original itertext semantics.
 if s.tag=='Sentence' and len(s)==0:return (s.text or '').strip()
 return ''.join(s.itertext()).strip()
def run(archive,db):
 assert digest(archive)=='ce1307f4784bedbf25f5ebda2598202e5d5de5b0ebc555339e9ac31d9d2726ee'
 assert digest(data/'register.bin')=='8ad41e7150e5ca2fd8252b4c101771dc4ecb3db3b1358858f65c6ce3454825d1'
 d=sqlite3.connect(db)
 d.executescript("""
 create table if not exists law(k primary key,n,pre,sup,partial);
 create table if not exists art(k,n,b,deleted,layout,ch,primary key(k,n));
 create table if not exists edge(i integer primary key,k,s,t,pos,prior,dst,state);
 create index if not exists bylaw on edge(k,i);
 """)
 z=zipfile.ZipFile(archive)
 reg=pack('register');states=list(reg['states']);ids=reg['keys']
 done={k for k, in d.execute('select k from law')}
 for g in sorted({x['g'] for x in cat.values()}):
  edges=pack('e'+str(g))
  for k,rows in edges.items():
   if k in done:continue
   rev=cat[k]['rev']
   law=et.fromstring(z.read(rev+'/'+rev+'.xml'),et.XMLParser(huge_tree=True))
   sup=[s for s in law.findall('LawBody/SupplProvision') if not s.get('AmendLawNum')]
   pre='\n'.join(plain(s) for s in law.findall('LawBody/Preamble//Sentence'))
   d.execute('insert into law values(?,?,?,?,?)',(k,law.findtext('LawNum'),pre,len(sup),int(any(s.get('Extract')=='true' for s in sup))))
   stream=iter(rows)
   for region,sec in [('',law.find('LawBody/MainProvision'))]+([('S',sup[0])] if len(sup)==1 else []):
    if sec is None:continue
    for a in sec.iter('Article'):
     n=a.get('Num','');ls=[];lay=[]
     for sentence in a.iter('Sentence'):
      ls.append(plain(sentence))
      if not region:
       par=next((v.get('Num','') for v in sentence.iterancestors('Paragraph')),'')
       cell=next(sentence.iterancestors('TableColumn'),None)
       lay.extend([[par,cell.getparent().index(cell)+1 if cell is not None else 0]]*(1+ls[-1].count('\n')))
     b='\n'.join(ls)
     ch='/'.join(v.tag+v.get('Num','') for v in a.iterancestors() if v.tag in ('Part','Chapter'))
     keys=[n]
     if re.fullmatch(r'\d+:\d+',n):
      l,h=map(int,n.split(':'));keys=list(map(str,range(l,h+1)))
     for j in keys:d.execute('insert or ignore into art values(?,?,?,?,?,?)',(k,region+j,b,int(b=='削除' or a.get('Delete')=='true'),dump(lay),ch))
     if region:continue
     for m in pat.finditer(b):
      i,s,dst,t,q,st,layer,rule,*_=next(stream)
      x,src,y,target,v,w=reg['rows'][i-1]
      assert i>0 and ids[x]==k and src==s==n and target==t==number(m) and states[v]==st and (ids[y] if y>=0 else None)==dst and w==int(layer=='附則'),(i,k)
      assert q==b[max(0,m.start()-55):m.end()+48],i
      d.execute('insert into edge values(?,?,?,?,?,?,?,?)',(i,k,s,t,m.start(),rule,dst,st))
   assert next(stream,None) is None,k
   done.add(k)
   if len(done)%200==0:d.commit();print(len(done),d.execute('select max(i) from edge').fetchone(),flush=True)
  d.commit()
 print(len(done),d.execute('select count(*),min(i),max(i),sum(state="未解決") from edge').fetchone())
 assert len(done)==9003 and d.execute('select count(*),min(i),max(i),sum(state="未解決") from edge').fetchone()==(887430,1,887430,293419)
if __name__=='__main__':run(*sys.argv[1:])
