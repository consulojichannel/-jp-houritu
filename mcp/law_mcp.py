"""法譜。 Local read-only MCP via newline-delimited JSON-RPC."""
import argparse,functools,gzip,hashlib,json,os,re,sys,tempfile,unicodedata,urllib.request
from pathlib import Path
REPO='consulojichannel/-jp-houritu'
GH='https://github.com/'+REPO
API='https://api.github.com/'
DAY='2026-12-14'
def fetch(url):
 if offline:raise RuntimeError('オフライン。未取得のデータは --sync で取得してください')
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'LawAtlas-MCP/1'}),timeout=90) as r:return r.read()
def atomic(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:f.write(b)
 os.replace(f.name,p)
def pin(v):
 if not re.fullmatch('[0-9a-f]{40}',v):raise ValueError('コミットは40桁の小文字のSHAを指定')
 return v
def choose():
 global sha
 if sha:return sha
 ref=cache/'current'
 if ref.exists():sha=pin(ref.read_text().strip())
 else:update()
 return sha
def update():
 global sha
 obj=json.loads(fetch(API+'repositories/1495865619'))
 if obj['full_name']!=REPO:raise ValueError('リポジトリ移転を確認してください')
 new=pin(json.loads(fetch(API+'repos/'+REPO+'/commits/main'))['sha'])
 path=cache/new/'catalog.bin'
 data=fetch('https://raw.githubusercontent.com/'+REPO+'/'+new+'/data/catalog.bin')
 if 'laws' not in json.loads(gzip.decompress(data)):raise ValueError('版不一致')
 atomic(path,data);atomic(cache/'current',new.encode());sha=new
def sync():
 rev=choose()
 tree=json.loads(fetch(API+'repos/'+REPO+'/git/trees/'+rev+'?recursive=1'))
 if tree.get('truncated',True):raise ValueError('データ一覧が不完全です')
 files=[f for f in tree['tree'] if f['type']=='blob' and re.fullmatch(r'data/[a-z0-9]+\.bin',f['path'])]
 if not any(f['path']=='data/catalog.bin' for f in files):raise ValueError('目録がありません')
 for f in files:
  dest=cache/rev/Path(f['path']).name
  def valid(raw):
   head=f'blob {len(raw)}\0'.encode()
   return hashlib.sha1(head+raw).hexdigest()==f['sha']
  if dest.exists() and valid(dest.read_bytes()):continue
  raw=fetch('https://raw.githubusercontent.com/'+REPO+'/'+rev+'/'+f['path'])
  if not valid(raw):raise ValueError('データ不一致 '+f['path'])
  atomic(dest,raw)
 atomic(cache/rev/'complete',rev.encode())
def unpack_data(rev,key):
 if not re.fullmatch('[a-z0-9]+',key):raise ValueError('無効なデータ名')
 file=cache/rev/(key+'.bin')
 raw=file.read_bytes() if file.exists() else fetch('https://raw.githubusercontent.com/'+REPO+'/'+rev+'/data/'+file.name)
 if key=='blockamendb' and hashlib.sha256(raw).hexdigest()!='0a7c58851e02a850b5f629085b3b74e55d85639335b37472b410948689e22640':raise ValueError('改正附則の照合記録が不一致')
 try:data=json.loads(gzip.decompress(raw))
 except Exception as e:raise ValueError('キャッシュ破損。--sync で再取得してください') from e
 if not file.exists():atomic(file,raw)
 return data
# Bound both pools together to 12 entries. Include the pinned commit in every key.
shared_data=functools.lru_cache(6)(unpack_data)
shard_data=functools.lru_cache(6)(unpack_data)
def packed(rev,key):
 shared=key in ('register','catalog','findings','notices') or key.startswith(('open','eighty','round352'))
 return (shared_data if shared else shard_data)(rev,key)
def get(key):return packed(choose(),key)
def fixed(file):return GH+'/blob/'+choose()+'/'+file
def ident(i):return f'JP261214-{i:06}'
def norm(s):return unicodedata.normalize('NFKC',s).strip()
def number(s):return re.sub('[のノ-]','_',re.sub('[第条 ]','',norm(s)))
def entry(k,n='',supp=False):
 l=get('catalog')['laws'][k];g=str(l['g'])
 u='https://laws.e-gov.go.jp/law/'+k+'/'+l['rev'][16:]
 result=dict(法令ID=k,法令名=l['title'],版=l['rev'],出典=u,資料=fixed('data/b'+g+'.bin'))
 if n:
  a=None if supp else get('anchors'+g)[k].get(n)
  body=get('b'+g)[k].get(('S' if supp else '')+n)
  if a:result['出典']+='#'+a[0]
  result.update(条=n,区分='附則' if supp else '本則',原文=body[:1800] if body else '本文未取得',省略=bool(body and len(body)>1800))
 return result
def detail(id,accept_schema='1'):
 if re.fullmatch('[0-9A-Z]{15}',id):
  if id not in get('catalog')['laws']:raise ValueError('該当法令なし')
  return entry(id)
 if not re.fullmatch('JP261214-[0-9]{6}',id):raise ValueError('ID形式を確認')
 i=int(id[-6:]);r=get('register')
 if not 1<=i<=len(r['rows']):raise ValueError('該当記録なし')
 x,s,y,t,v,w=r['rows'][i-1];a=r['keys'][x];b=r['keys'][y] if y>=0 else None
 g=str(get('catalog')['laws'][a]['g'])
 row=next(z for z in get('e'+g)[a] if z[0]==i)
 f=get('findings');note=f['notes'].get(str(i),{})
 more=f.get('followup',{})
 j=str(i)
 extra={}
 if any(j in more.get(key,()) for key in ('initial','links','series')):
  extra={'附則':more['series'].get(j),'画面再確認':more['links'].get(j),'資料':{k:more['docs'][k] for k in (a,b) if k in more['docs']},'方法':fixed('research/followup/README.md'),'限界':'関連法令・過去の同番号だけでは引用の正否や起草者は確定できません。'}
 if row[5]=='未解決':
  key='sweep'+str(i//10000)
  data=get(key)[j]
  if data['ID']!=id:raise ValueError('再照合IDの不一致')
  reasons=get('open352')
  if j in reasons['未確定']:
   group,reason=reasons['未確定'][j]
   method,need=reasons['方法と再開条件'][group-1]
   data={**data,'第352次':dict(追補=reasons.get("追補",{}).get(j),試行=method,理由=reason,再開条件=need,記録=fixed('data/open352.bin'))}
  notice=get('notices').get(j)
  if notice:data={**data,'追跡':notice,'追加確認':notice['理由']+'。'+data['追加確認']}
  later=get('round352').get(j)
  if later:
   later_clean={k:v for k,v in later.items() if k not in ('v2','schema_version')} if accept_schema!='2' else later
   data={**data,**later_clean,'規則':later['方式'],'比較のみ':[],'追加確認':'制定時は現在の法令IDと分離。適用時期、文意、項号は未証明。'}
   key='round352'
  note={"104937": "表の物理4列目は結合を反映すると論理6列目。", "104949": "表の物理4列目は結合を反映すると論理6列目。", "104961": "表の物理4列目は結合を反映すると論理6列目。", "105021": "表の物理4列目は結合を反映すると論理6列目。", "105371": "表の物理4列目は結合を反映すると論理6列目。", "105527": "表の物理3列目は結合を反映すると論理6列目。", "748269": "末尾の第3セルの縦結合が表を越えるため版面は未確認。参照位置は第1セル。", "748271": "末尾の第3セルの縦結合が表を越えるため版面は未確認。参照位置は第1セル。"}.get(str(j))
  if note:data={**data,'列注記':note}
  if not later and j in reasons['未確定'] and j in {'452539','452540','452541','452542','452543','452544','452545','452546','452547','452552','452553','452554','452555','452556','452557','494171','494183','494187','494193','494194','494196','494197','494202','494212','494213','494217','494218','494225','494226','494230','494231','494234','494241','494252','494288','494295','494296','494305','494308','494316','494320','494328','494329','494331','494332','494337','494349','494350','494354','494355','494362','494363','494367','494368','494371','494379','494392','494409','494432','494439','531198','531199','531200','531209','531212','531213','531221','531222','531223','531225'} and not data['先'] and data['結果']=='未確定':
   try:proof=get('blockamendb')[j]
   except (OSError,RuntimeError):proof=None  # Older snapshots lack this supplement.
   laws=get('catalog')['laws']
   if proof and a==data['元'] and laws[a]['rev']==proof['元版'] and laws.get(proof['掲載版'][:15],{}).get('rev')==proof['掲載版']:
    if proof['ID']!=id or proof['元条']!=data['元条'] or proof['位置']!=int(data['位置']):raise ValueError('改正附則の元位置が不一致')
    data={**data,'改正附則補証':proof}
  target=data['先']
  out=dict(ID=id,初版='未解決',状態=data['結果'],参照元=entry(a,s),参照先=dict(時点=later['照合版'],照合時点=later.get('照合時点'),版=later['固定版'],番号=later['先番号'],名称=later['先名称'],出典=later['先出典'],条=data['先条'],区分='附則' if data['附則'] else '本則',現行法令=entry(target) if target else '収録版なし（廃止法令・外部資料）',注記='参照先は固定版（履歴XML・最高裁判所規則PDF・衆議院制定法律HTML）で照合。現行本文とは異なる場合があります。') if later and later.get('固定版') else entry(target,t,data['附則']) if target else (dict(時点='制定時のみ',番号=later['先番号'],名称=later['先名称'],出典=later['先出典']) if later and later['結果']=='制定時のみ' else '未確定'),再照合=data,公文書=get('sweepnotes').get(j,'個別精査未確認'),証明='制定時番号表のみ・現行未確定' if data['結果']=='制定時のみ' else '番号表のみ' if data['結果'] in ('存在','削除','不存在候補') else '判定外',記録=fixed('data/'+key+'.bin'),手順=fixed('research/sweep/ROUND352.md'))
  if accept_schema=='2' and later and 'v2' in later:
   out['schema_version']=2;out['v2']=later['v2']
  return out
 return dict(ID=id,追跡調査=extra,状態=row[5],抽出=row[4],規則=row[7],根拠=row[8],参照元=entry(a,s),参照先=entry(b,t,w) if b else '未特定',調査=note.get('finding','個別史料未調査'),証明=note.get('proof','Lean 4 番号表のみ' if row[5]=='存在' else '判定対象外'),元履歴=note.get('before',[])[-2:],先履歴=note.get('after',[])[-2:],提出資料=[f['sources'].get(k,'未確認') for k in (a,b)],判例=f['cases'].get(str(b)+'/'+t,'未調査') if not w else '未調査',記録=fixed(note.get('file','data/e'+g+'.bin')))
scopes=['再照合','法令','条文','参照','候補','調査','履歴','判例']
def search(scope='法令',query='',law='',article='',target='',target_article='',state='',offset=0,limit=10,accept_schema='1'):
 c=get('catalog')['laws'];query=norm(query);article=number(article);target_article=number(target_article)
 m=re.fullmatch(r'(.+?)\s*第?([0-9]+)条((?:の[0-9]+)*)',query)
 if m and not law and not article and scope not in ('法令','履歴'):
  law=m[1].strip();article=number(m[2]+m[3]);query=''
 if scope in ('法令','条文','履歴','判例') and (target or target_article or state):raise ValueError('先と状態は参照・候補・調査で指定')
 if scope in ('法令','履歴') and article:raise ValueError('条は条文・参照・調査・候補・判例で指定。履歴はqueryで抜粋を検索')
 if scope=='候補' and state and state!='不存在候補':raise ValueError('候補の対象は不存在候補のみ')
 def match(k,q):return not q or k==q or q in c.get(k,{}).get('title','')
 def records():
  if scope=='判例':
   for key,obj in get('findings')['cases'].items():
    k,n=key.split('/')
    if not match(k,law) or article and n!=article:continue
    if query in c[k]['title']+key+str(obj):yield dict(法令=c[k]['title'],条=n,裁判例=obj,出典=fixed('research/cases.json'))
  elif scope in ['法令','条文','履歴']:
   if scope!='法令' and not law and not offline and not (cache/choose()/'complete').exists():raise ValueError('条文・履歴の全体検索は --sync 後に実行、または law で法令名・IDを指定')
   for k,l in c.items():
    if not match(k,law):continue
    group=str(l['g'])
    if scope=='法令':
     if match(k,query):yield entry(k)
    elif scope=='条文':
     for n,body in get('b'+group)[k].items():
      if (not article or article==n.lstrip('S') or article==n) and query in body+l['title']+n:yield entry(k,n.lstrip('S'),n.startswith('S'))
    else:
     for day,commit,body,diff,links in get('h'+group)[k]:
      if query in day+body+diff+l['title'] and (not article or article in diff):
       yield dict(法令ID=k,法令名=l['title'],施行日=day,版=commit,抜粋=body[:400],差分=diff[:800],出典='https://github.com/Kohei-Wada/houritsu/commit/'+commit,記録=fixed('data/h'+group+'.bin'))
  else:
   r=get('register');keys=r['keys'];states=list(r['states'])
   notes=get('findings')['notes'] if scope=='調査' else {}
   sweep=get('sweepindex') if scope=='再照合' else None
   later=get('round352') if sweep is not None else {}
   for i,(x,s,y,t,v,w) in enumerate(r['rows'],1):
    st=states[v];a=keys[x];b=keys[y] if y>=0 else ''
    if sweep is not None:
     item=sweep.get(str(i))
     if not item:continue
     y,st,w,method=item;b=keys[y] if y>=0 else ''
     z=later.get(str(i))
     if z:b=z['先'] or '';st=z['結果'];w=z['附則'];method=z['方式']
     historical=z['先名称']+' '+z['先番号'] if z and (z['結果']=='制定時のみ' or z.get('固定版')) else ''
    if scope=='候補' and st!='不存在候補' or state and state!=st:continue
    if article and s!=article or target_article and t!=target_article or not match(a,law) or not (match(b,target) or sweep is not None and target in historical):continue
    f=notes.get(str(i))
    if sweep is not None:
     if query and query not in ident(i)+a+b+c[a]['title']+c.get(b,{}).get('title','')+method+st+historical:continue
     item_out=dict(ID=ident(i),元=c[a]['title'],元ID=a,元条=s,先=historical or c.get(b,{}).get('title','未確定'),先ID=b,先条=t,状態=st,区分='附則' if w else '本則',規則=method,記録=fixed('data/round352.bin' if z else 'data/sweep'+str(i//10000)+'.bin'))
     if accept_schema=='2' and z and 'v2' in z:item_out.update(v2構造=z['v2']['cls'],v2ノード数=len(z['v2']['nodes']))
     yield item_out
     continue
    if scope=='調査' and not f:continue
    dest=c.get(b,{}).get('title','未特定')
    if query and query not in ident(i)+a+b+c[a]['title']+dest+st+str(f or ''):continue
    yield dict(ID=ident(i),元=c[a]['title'],元ID=a,元条=s,先=dest,先ID=b,先条=t,状態=st,区分='附則' if w else '本則',調査=f['finding'] if f else '詳細はIDで取得',記録=fixed(f['file'] if f else 'data/register.bin'))
 import itertools
 a=list(itertools.islice(records(),offset,offset+limit+1))
 return dict(結果=a[:limit],次のoffset=offset+limit if len(a)>limit else None)
fields={k:{'type':'string','maxLength':180} for k in ['query','law','article','target','target_article','state']}
fields.update(scope={'type':'string','enum':scopes},offset={'type':'integer','minimum':0,'maximum':1000000},limit={'type':'integer','minimum':1,'maximum':30},accept_schema={'type':'string','enum':['1','2']})
tools=[dict(name='search',description='法譜。再照合（初版未解決293419行）・法令・条文・参照・候補・調査・履歴・判例を検索。lawは元法令名かID、articleは条、targetとtarget_articleは先、stateは状態。枝は12_2。履歴は抜粋検索。',inputSchema={'type':'object','properties':fields,'additionalProperties':False}),dict(name='detail',description='JP261214-000674 等の記録ID、または法令IDで取得。',inputSchema={'type':'object','properties':{'id':{'type':'string','maxLength':32},'accept_schema':{'type':'string','enum':['1','2']}},'required':['id'],'additionalProperties':False})]
for t in tools:t['annotations']={'readOnlyHint':True,'destructiveHint':False}
def invoke(name,args):
 spec=next((t['inputSchema'] for t in tools if t['name']==name),None)
 if not spec or not isinstance(args,dict) or not all(k in args for k in spec.get('required',[])):raise ValueError('ツール名・必須項目を確認')
 for k,v in args.items():
  rule=spec['properties'].get(k)
  if not rule:raise ValueError('未知の引数')
  if rule['type']=='integer':
   if type(v)!=int or not rule['minimum']<=v<=rule['maximum']:raise ValueError('ページ範囲外')
  elif type(v)!=str or len(v)>rule.get('maxLength',180) or 'enum' in rule and v not in rule['enum']:raise ValueError('検索条件を確認')
 data=(search if name=='search' else detail)(**args)
 return dict(基準日=DAY,資料区分=dict(新規取得="e-Gov 法令API v2",API="https://laws.e-gov.go.jp/api/2/swagger-ui/",利用規約="PDL1.0",規約URL="https://www.digital.go.jp/resources/open_data/public_data_license_v1.0",現行法令数=9003,未施行版数=1311,附則="版別XMLの出現順と改正法令番号で区別",公開台帳="旧一括XMLを加工",履歴="Git由来51,596版",移行="照合待ち。直接取得資料は個別の出典を参照"),データ版=choose(),固定出典=fixed('research/README.md'),限界='Lean 4 は採用番号表の存在・削除・不存在候補のみ。抽出、旧法の適用、解釈は対象外。掲載のない判例・個人起草者は未確認。',**data)
def respond(req):
 if not isinstance(req,dict):return {'jsonrpc':'2.0','id':None,'error':{'code':-32600,'message':'Invalid Request'}}
 if 'id' not in req:return
 out=dict(jsonrpc='2.0',id=req['id']);method=req.get('method');p=req.get('params') or {}
 if not isinstance(p,dict):out['error']=dict(code=-32602,message='Invalid params')
 elif method=='initialize':
  ver=p.get('protocolVersion')
  out['result']=dict(protocolVersion=ver if ver in ['2024-11-05','2025-03-26','2025-06-18','2025-11-25'] else '2025-11-25',capabilities={'tools':{}},serverInfo={'name':'law-atlas-jp','version':'1.0.0'})
 elif method=='ping':out['result']={}
 elif method=='tools/list':out['result']=dict(tools=tools)
 elif method=='tools/call':
  try:value=json.dumps(invoke(p.get('name'),p.get('arguments',{})),ensure_ascii=False);err=False
  except Exception as e:
   value=str(e) if type(e) in [ValueError,RuntimeError] else 'データ取得失敗。ネットワークまたはキャッシュを確認してください';err=True
  out['result']=dict(content=[dict(type='text',text=value)],isError=err)
 else:out['error']=dict(code=-32601,message='Method not found')
 return out
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 for option in ('sync','update','offline'):parser.add_argument('--'+option,action='store_true')
 parser.add_argument('--commit',type=pin);parser.add_argument('--cache',type=Path,default=Path.home()/'.law-atlas-jp')
 options=parser.parse_args();cache=options.cache;sha=options.commit;offline=options.offline
 if options.update and sha or offline and (options.update or options.sync):parser.error('版固定・更新・オフラインの組合せを確認')
 if options.update:update()
 if options.sync:sync()
 if options.update or options.sync:print(choose(),file=sys.stderr);sys.exit(0)
 for line in sys.stdin.buffer:
  try:reply=respond(json.loads(line))
  except Exception:reply={'jsonrpc':'2.0','id':None,'error':dict(code=-32700,message='Parse error')}
  if reply:print(json.dumps(reply,ensure_ascii=True),flush=True)
