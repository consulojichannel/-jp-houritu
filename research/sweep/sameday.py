"""Run python sameday.py FOLDER. Save HTML originals as tax2021.htm and kaso19.htm."""
from tax_versions import Path,json,hashlib,sys,re,ET,body,base64
if not __debug__:raise RuntimeError('enable assertions')
p=Path(__file__).parent
def tree(node):
 t=ET.Element(node['tag'],node.get('attr') or {})
 for c in node.get('children',[]):
  if isinstance(c,dict):t.append(tree(c))
  elif len(t):t[-1].tail=(t[-1].tail or '')+c
  else:t.text=(t.text or '')+c
 return t
def check(d,extract=body):
 x=json.loads((p/'tax-sameday21.json').read_bytes())
 for f,doc,op in zip(['tax2021.htm','kaso19.htm'],x['原本'],['第四号を削り','第三号を同表第四号とし']):
  raw=(d/f).read_bytes()
  assert hashlib.sha256(raw).hexdigest()==doc['sha256']
  text=raw.decode('cp932','replace')
  for anchor in doc['anchors']:
   segment=text.lower().split('name="'+anchor.lower()+'"',1)[1].split('<a name=',1)[0]
   assert ('同項の表の第四号を削る。' if anchor=='CA00462' else op) in segment,(anchor,op)
 versions=x['追加版'].copy()
 k='332AC0000000026_20210401_503AC0000000011'
 versions[k]=json.loads((p/'tax-versions21.json').read_bytes())[k]
 expected={'502AC0000000008':'山村振興法','503AC0000000011':None,'503AC1000000019':'奄美群島振興'}
 seen={}
 for rev,m in versions.items():
  raw=(d/(rev+'.json')).read_bytes()
  if 'response_sha256' in m:assert hashlib.sha256(raw).hexdigest()==m['response_sha256']
  res=json.loads(raw);assert res['revision_info']['law_revision_id']==rev
  a=res['law_full_text']
  root=tree(a) if isinstance(a,dict) else ET.fromstring(base64.b64decode(a))
  for n,q in [('12','3'),('45','2')]:
   ar=root.find(f".//MainProvision//Article[@Num='{n}']")
   sha=m['articles'][n]
   assert hashlib.sha256(extract(ar).encode()).hexdigest()==(sha['body'] if isinstance(sha,dict) else sha)
   rows=[''.join(r.itertext()).strip() for r in ar.find(f"Paragraph[@Num='{q}']").iter('TableRow')]
   assert rows[0].startswith('地区') and rows[1].startswith('一')
   val=expected[rev.split('_')[-1]]
   if val:assert len(rows)==5 and rows[4].startswith('四　'+val)
   else:assert len(rows)==4 and rows[-1].startswith('三')
   seen[rev,n,q,'4']=val
 assert len(seen)==6
 for n,q in [('12','3'),('45','2')]:
  assert len({v for (rev,t,u,it),v in seen.items() if (t,u,it)==(n,q,'4') and rev.split('_')[1]=='20210401'})==3
 print('3 revisions / 6 rows / 4 amendment anchors / 2 date-only joins rejected')
if __name__=='__main__':check(Path(sys.argv[1]))

