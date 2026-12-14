"""Run python pension_check.py [FOLDER] with p181.htm, p152.htm, p34.htm."""
import sys,json,hashlib,re,gzip
from pathlib import Path
if not __debug__:raise RuntimeError("enable assertions")
p=Path(__file__).parent
def read(f):return json.loads((p/f).read_bytes())
a=read('pension181.json')
b=read('pension181-scope.json')
first=set(b['廃止前の指定']);second=set(b['旧の接頭辞'])
assert len(first)==41 and len(second)==12 and not first&second and first|second==a['照合'].keys()
def data(name):return json.loads(gzip.decompress((p.parent.parent/'data'/(name+'.bin')).read_bytes()))
def check(d=None):
 if d:
  parts={}
  for file,doc in zip(['p181.htm','p152.htm','p34.htm'],a['出典']+[b]):
   raw=(Path(d)/file).read_bytes()
   assert hashlib.sha256(raw).hexdigest()==doc['sha256']
   for q in doc['anchors']:
    text=raw.decode('cp932','replace').split(q,1)[1].split('</P>',1)[0]
    parts[q]=re.sub(r'<[^>]*>|\s+','',text)
  assert '市町村職員共済組合' in parts['CA00022'] and '地方公務員共済組合' in parts['DA01112']
  assert '第四条第一項第五号' in parts['DA01111'] and '市町村職員共済組合法' in parts['CA00012'] and '地方公務員共済組合法' in parts['DA01110']
  assert '改正' in parts['DA01117'] and '廃止する' in parts['DA00847'] and '通算年金通則法' in parts['DA00848']
  assert '共済組合' in parts['DA00850'] and '支給する長期給付については、なおその効力を有する' in parts['DA00850']
  assert parts['CA00022']!=parts['DA01112']
 result={};last=None
 for i,(g,law,n,pos,ref) in sorted(a['照合'].items()):
  chunk=int(i)//10000
  if last!=chunk:last=chunk;rows=data('sweep'+str(chunk))
  r=rows[i];assert (r['元'],r['元条'],r['位置'])==(law,n,pos)
  assert ref in r['前後'],i
  result[i]=dict(追跡=('廃止前を明示。' if i in first else '旧の接頭辞。')+a['限界']+b['注意'],資料=[doc['url']+'#'+q for doc in a['出典']+[b] for q in doc['anchors']])
 return result
if __name__=='__main__':
 rows=check(sys.argv[1] if len(sys.argv)>1 else None)
 remaining=data('open14')
 for i,r in rows.items():
  assert i in remaining['未確定'] and r['追跡'] in remaining['追補'][i]['追跡']
 print('53 held / 41 explicit / 12 prefix')

