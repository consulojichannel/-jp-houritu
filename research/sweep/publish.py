"""Package the frozen cohort separately from the original classification."""
from resolve_extra import *
def write(p,o):p.write_bytes((json.dumps(o,ensure_ascii=False,indent=1)+'\n').encode())
def store(n,o):(data/(n+'.bin')).write_bytes(gzip.compress(dump(o).encode(),compresslevel=5,mtime=0))
def publish(db):
 d=sqlite3.connect(db)
 assert d.execute("select count(*) from result join edge using(i) where state='未解決'").fetchone()==(293419,)
 assert d.execute("select count(*) from result").fetchone()==(293419,)
 idx={(k,n):v for k,n,v in d.execute('select k,n,deleted from art')}
 nums={k:(n,c,p) for k,n,c,p in d.execute('select k,n,sup,partial from law')}
 ranges={(k,'S' if n.startswith('S') else ''):1 for k,n in idx if ':' in n}
 docs=json.loads((here/'docs.json').read_bytes())
 counts=Counter();rules=Counter();flags=Counter();observed=Counter();samples=defaultdict(list);matrix=defaultdict(Counter)
 index={};batch={};keys={k:i for i,k in enumerate(cat)};refs=defaultdict(dict);chunk=-1
 # Only resolved neighbours in the same XML article are compared as alternatives.
 neighbours=defaultdict(list)
 for i,k,s,pos,dst in d.execute("select i,k,s,pos,dst from edge where dst is not null order by i"):neighbours[k,s].append((i,dst,pos))
 priorarticle=None
 for i,k,s,t,prior,raw in d.execute("select i,k,s,t,prior,detail from result join edge using(i) order by i"):
  r=json.loads(raw);_,dst,_,l,st,rule,ev,pos,par,line,col,tags,context,h,doc,aliases,versions=r
  if priorarticle!=(k,s):
   body=d.execute('select b from art where k=? and n=?',(k,s)).fetchone()[0]
   priorarticle=k,s
  m=pat.match(body,pos);assert number(m)==t and context==body[max(0,pos-75):m.end()+65]
  # Self references and aliases in replacement text can belong to a different law.
  if dst and rule=='同文直前明示':
   # 同法 need not refer to the closest 法 abbreviation or a closed parenthesis.
   ref=int(ev.split('行')[0])
   pp=d.execute('select pos from edge where i=?',(ref,)).fetchone()[0]
   gap=body[pp:pos]
   if re.search(r'行 [0-9_:]+条 ',ev) or gap.count('）')>gap.count('（') or re.search('改正前|施行前|廃止前|旧[^、。「」]{0,24}$',body[max(0,pp-60):pp]):
    ev='競合する先行詞 '+ev;rule='同法等の先行詞不明・競合';dst='';st='未確定'
  if dst and rule=='定義照合':
   key=ev.split('条 ')[0]
   source=d.execute('select b,layout from art where k=? and n=?',(k,key)).fetchone()
   definition=ev.split('条 ',1)[1]
   start=source[0].find(definition) if source else -1
   pre=source[0][:start] if source else ''
   if start<0 or json.loads(source[1])[pre.count('\n')][1] or pre.count('「')>pre.count('」'):
    ev='定義の適用範囲要確認 '+ev;rule='略称・名称の根拠不足';dst='';st='未確定'
  if dst and rule not in ('正式名','名称番号一致') and ('引用' in tags or '読替' in tags or col and re.search('読替|読み替|とあるのは|改める|読み換|字句|中欄|規定中|適用について|適用する場合',body)):
   ev='保留した字面 '+ev;rule='引用・読替内';dst='';st='未確定'
  alt=[]
  if not dst:
   nbs=neighbours[k,s];j=bisect_right(nbs,(i,'~',10**9))
   choices=[(i,k,pos)]+nbs[max(0,j-1):j+1]
   if r[1]:choices.insert(0,(0,r[1],pos))
   seen=set()
   for ri,a,p in choices:
    if abs(p-pos)>300 or a in seen:continue
    seen.add(a);v=classify(a,t,l,nums,idx,ranges)
    alt.append([ri,a,'同番号あり' if v=='存在' else '削除表記' if v=='削除' else '確認できず'])
   assert rule in reason
  assert st=='未確定' or st==classify(dst,t,l,nums,idx,ranges)
  if st in ('存在','削除','不存在候補'):
   refs[dst,l][t]={'存在':'+','削除':'!','不存在候補':'-'}[st]
  if h:observed['沿革同文']+=1
  if versions:observed['沿革抜粋あり']+=1
  if k in docs:observed['制定本文照合']+=1
  if doc:observed['制定同文']+=1
  if r[1] and not dst:observed['文脈再保留']+=1
  flags.update(tags);counts[st]+=1;rules[rule]+=1;matrix[prior][st]+=1
  if len(samples[rule])<5:samples[rule].append(i)
  if chunk!=i//10000:
   if batch:store('sweep'+str(chunk),batch)
   chunk=i//10000;batch={}
  index[i]=[keys.get(dst,-1),st,l,rule]
  doclink=docs.get(k,{}).get('出典','')
  detail=dict(ID=f'JP261214-{i:06}',元=k,元条=s,先=dst,先条=t,附則=l,結果=st,規則=rule,根拠=ev,追加確認=reason.get(rule,'適用版、引用の趣旨及び項号の対応は別途確認'),元分類=prior,位置=pos,項=par,行=line,表列=col,周辺標識=tags,前後=context,略称種類=aliases,履歴抜粋数=versions,沿革一致=h,制定資料=doclink,制定一致=doc,比較のみ=alt)
  batch[i]=detail
 store('sweep'+str(chunk),batch);store('sweepindex',index)
 summary=dict(結果=counts,規則=rules,標識重複あり=flags,確認=observed,初版別=matrix,規則別例=samples,番号組=sum(map(len,refs.values())))
 print(summary['結果'],rules,observed,summary['番号組'],flush=True)
 write(here/'counts.json',summary)
 out=[(here/'Base.lean').read_text(encoding='utf-8-sig')];a=[];b=[];r=[]
 for j,((k,l),targets) in enumerate(sorted(refs.items())):
  prefix=k+('/S/' if l else '/M/')
  for n,delete in d.execute('select n,deleted from art where k=? order by n',(k,)):
   if n.startswith('S')!=bool(l):continue
   n=n[int(l):];assert re.fullmatch('[A-Za-z0-9_:.-]*',n)
   (b if delete else a).append(prefix+n)
  r.extend(sign+prefix+t for t,sign in sorted(targets.items()))
  if len(a)+len(r)>8500 or j==len(refs)-1:
   out.append(f'theorem sweep{j} : check "{" ".join(a)}" "{" ".join(b)}" "{" ".join(r)}" = true := by native_decide\n')
   a=[];b=[];r=[]
 (here/'Sweep.lean').write_bytes(''.join(out).encode())
if __name__=='__main__':publish(sys.argv[1])
