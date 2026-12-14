"""Literal target identification. No determination of applicable law."""
from extract import *
from bisect import bisect_right
from collections import Counter,defaultdict

titles=defaultdict(set);trie={}
for k,v in cat.items():
 t=v['title'];titles[t].add(k);a=trie
 for c in t[::-1]:a=a.setdefault(c,{})
 a['']=t
boundary=re.compile(r'(?:^|[ィヲニハノガ「」『』（）　、。・\nぁ-ん]|及ビ|又ハ|若クハ|並ニ)$')
def title(p):
 a=trie;t=''
 for c in p[::-1]:
  if c not in a:break
  a=a[c]
  if '' in a:t=a['']
 if t and boundary.search(p[:-len(t)]) and len(titles[t])==1:return next(iter(titles[t]))
era=r'(?:明治|大正|昭和|平成|令和)[^「」（）、。\n]{1,55}号'
defs=re.compile(rf'（(?:({era})。)?以下、?(単に|この条において|この章において|この項において|本条において|本章において)?「([^「」\n]{{1,50}})」という。?）')
brackets=re.compile(rf'（({era})(?:。[^（）\n]{{0,140}})?）$')
old=re.compile('改正前|廃止前|施行前|改正後|従前|旧法|旧令|旧規則|新法|新令|旧[^、。「」（）]{0,30}第|施行当時|なお効力|なおその効力')
selfword=re.compile('(この法律|この政令|この省令|この府令|この規則|この命令|本法|本令|本規則)$')
same=re.compile('(同法|同法律|同政令|同省令|同規則|同府令|同令)$')
legal=re.compile('法律|法令|法|令|規則|規程|条約|条例|協定|協約|条文|命令')
reason={
 '表・列挙の文脈不足':'表頭、結合セル又は列挙を支配する条文と対応する列の確認',
 '列挙先の切替不明':'列挙で前の法令名が及ぶ範囲と自法への切替点',
 '他法と自法の競合':'他法・自法の境界と省略された法令名の補完根拠',
 '引用・読替内':'引用元原文、置換前後の文言と適用対象',
 '略称・名称の根拠不足':'正式名又は同じ適用範囲にある一意の略称定義',
 '同法等の先行詞不明・競合':'同法等に対応する一意の先行法令名と引用範囲',
 '旧法・改正時点':'施行時期、経過規定と当時の条文の対照',
 '名称境界・括弧不明':'括弧外の係り先や名称境界の確認',
 '引用・改正周辺':'改正指示の対象、置換の前後と適用版',
 '他法の編章節・括弧':'編章節の修飾先法令と括弧の射程',
 '列挙見出し・定義語の疑い':'列挙の見出しと定義語に埋め込まれた番号の区別',
 '附則の帰属不明':'基本附則か個別の改正附則かを示す改正番号と原本'}
def sections(p):
 return [0]+[m.end() for m in re.finditer('\n',p)]
def collect(items,nums):
 seen=Counter();found=defaultdict(list)
 for j,(s,b,lay,ch) in enumerate(items):
  seen.update(re.findall('「([^「」\n]{1,50})」という',b))
  for m in defs.finditer(b):
   no,scope,t=m.groups();p=b[max(0,m.start()-280):m.start()];dst=title(p)
   if not dst or (no and nums[dst][0]!=no) or old.search(p[-45:]+t+'第') or t.startswith(('この','同','旧','新')):continue
   para=lay[b.count('\n',0,m.start())][0]
   found[t].append((j,m.end(),s,ch,para,scope or '全体',dst,cat[dst]['title']+m[0]))
 return {t:found[t] for t in sorted(found,key=lambda t:(-len(t),t)) if seen[t]==len(found[t])}
def explicit(k,p,aliases,nums,j,pos,ch,par):
 if (m:=selfword.search(p)) and boundary.search(p[:m.start()]):return k,'自法明記',m[0]
 if (m:=brackets.search(p)):
  dst=title(p[:m.start()])
  if dst and nums[dst][0]==m[1]:return dst,'名称番号一致',cat[dst]['title']+m[0]
  return None
 if (dst:=title(p)):return dst,'正式名',cat[dst]['title']
 for t,li in aliases.items():
  if not p.endswith(t) or not boundary.search(p[:-len(t)]):continue
  ok=[]
  for a,e,s,c,f,scope,dst,text in li:
   if (a,e)>(j,pos):continue
   if '章' in scope and (not ch or c!=ch):continue
   if '条' in scope and a!=j:continue
   if '項' in scope and (a!=j or f!=par or not f):continue
   ok.append((dst,s,text))
  if len({v[0] for v in ok})==1:
   dst,s,text=ok[-1];return dst,'定義照合',s+'条 '+text
  return None
def classify(k,t,layer,nums,idx,ranges):
 pref='S' if layer else ''
 if (k,pref+t) in idx:return '削除' if idx[k,pref+t] else '存在'
 if layer and (nums[k][1]!=1 or nums[k][2]):return '附則資料不足'
 if not layer and cat[k]['status']!=1:return '対象外'
 if ranges.get((k,pref)):return '範囲要確認'
 return '不存在候補'
def resolve(k,items,edges,nums,idx,ranges,hist,doc):
 aliases=collect(items,nums)
 chunks=defaultdict(list)
 for row in edges:chunks[row[1]].append(row)
 for j,(s,b,lay,ch) in enumerate(items):
  if s not in chunks:continue
  starts=sections(b)
  before=[];qdepth=0
  marks=list(re.finditer('[「」]',b));mi=0
  for i,_,t,pos,prior,state in chunks[s]:
   while mi<len(marks) and marks[mi].start()<pos:
    qdepth=max(0,qdepth+(1 if marks[mi][0]=='「' else -1));mi+=1
   m=pat.match(b,pos);end=m.end();line=bisect_right(starts,pos)-1
   par,col=lay[line];head=starts[line];tail=starts[line+1]-1 if line+1<len(starts) else len(b)
   p=b[max(head,pos-320):pos];layer=p.endswith('附則');q=p[:-2] if layer else p
   ex=explicit(k,q,aliases,nums,j,pos,ch,par)
   prev=before[-1] if before and before[-1][1]>=head else None
   before.append((i,end,ex,layer,pos,t))
   if state!='未解決':continue
   context=b[max(head,pos-140):min(tail,end+100)]
   local=b[max(head,pos-45):min(tail,end+30)]
   flags=[a for a,r in [('準用','準用'),('読替','読替|読み替|とあるのは|改める'),('時点','改正前|改正後|廃止|施行前|従前|旧|経過措置'),('附則','附則')] if re.search(r,context)]
   if col:flags.append('表')
   if qdepth:flags.append('引用')
   why=prior;pick=ex
   if not pick and prev and prev[2] and not layer and b[prev[1]:pos] in ('から','乃至') and (b[prev[1]:pos]=='乃至' or re.match('(?:第'+kan+'項)?まで',b[end:end+16])):
    pick=(prev[2][0],'明示範囲終点',str(prev[0])+'行 '+prev[2][2]);layer=prev[3]
   if not pick and prev and prev[2] and (sm:=same.search(q)) and not col and not qdepth:
    gap=b[prev[1]:pos-len(sm[0])-(2 if layer else 0)]
    dst=prev[2][0];kind=cat[dst]['kind']
    if len(gap)<120 and '。' not in gap and not re.search('[「」]',gap) and not legal.search(gap.replace(sm[0],'')) and kind=={'同法':'法律','同法律':'法律','同政令':'政令','同省令':'省令','同府令':'府令','同規則':'規則'}.get(sm[0]):
     pick=(dst,'同文直前明示',str(prev[0])+'行 '+prev[2][2]+' → '+sm[0])
   if old.search(context) or prior=='旧法・改正時点' or (pick and old.search(pick[2])):why='旧法・改正時点';pick=None
   if re.search('条[のノ]一$',m[0]) and re.match('部|般|定|括|団|切',b[end:end+3]):pick=None;why='名称境界・括弧不明'
   if layer and pick and re.search('改正する法律|改正法|改正する政令',pick[2]):pick=None;why='附則の帰属不明'
   dst,rule,evidence=pick or ('',why,'')
   st=classify(dst,t,layer,nums,idx,ranges) if dst else '未確定'
   near=[r for r in before[-5:-1] if r[2] and r[1]>=head]
   if not pick and near:
    v=near[-1];evidence='先行明示のみ '+str(v[0])+'行 '+v[2][2]
   if not pick and not evidence and (a:=brackets.search(q)):evidence='括弧内の番号 '+a[1]
   if not pick and not evidence:evidence='直前 '+(p[-30:] or '文頭')+' ／ '+('自法同番号あり' if (k,('S' if layer else '')+t) in idx else '自法同番号未検出')
   token=b[max(head,pos-8):min(tail,end+8)]
   h=next(([day,sha] for day,sha,_,diff,*_ in reversed(hist) if len(token)>=16 and token in diff),[])
   yield [i,dst,t,int(layer),st,rule,evidence,pos,par,line+1,col,flags,b[max(0,pos-75):min(len(b),end+65)],h,doc.get(str(i),[]),len(aliases),len(hist)]
def run(db):
 d=sqlite3.connect(db)
 nums={k:(n,c,p) for k,n,c,p in d.execute('select k,n,sup,partial from law')}
 assert len(nums)==9003
 idx={(k,n):v for k,n,v in d.execute('select k,n,deleted from art')}
 ranges={(k,'S' if n.startswith('S') else ''):1 for k,n in idx if ':' in n}
 docs=json.loads((here/'docs.json').read_bytes())
 d.executescript('create table if not exists result(i integer primary key,detail);create table if not exists complete(k primary key);')
 done={k for k, in d.execute('select k from complete')}
 for g in sorted({v['g'] for v in cat.values()}):
  hist=pack('h'+str(g))
  for k in hist:
   if k in done:continue
   rows=list(d.execute('select i,s,t,pos,prior,state from edge where k=? order by i',(k,)))
   if not any(r[-1]=='未解決' for r in rows):continue
   items=[(s,b,json.loads(l),c) for s,b,l,c in d.execute("select n,b,layout,ch from art where k=? and n not like 'S%' order by rowid",(k,))]
   results=list(resolve(k,items,rows,nums,idx,ranges,hist[k],docs.get(k,{}).get('一致',{})))
   assert len(results)==sum(r[-1]=='未解決' for r in rows),k
   d.executemany('insert into result values(?,?)',[(r[0],dump(r)) for r in results])
   d.execute('insert into complete values(?)',(k,));done.add(k)
   if len(done)%150==0:d.commit();print(len(done),d.execute('select count(*) from result').fetchone(),flush=True)
  d.commit()
 print(len(done),d.execute('select count(*) from result').fetchone())
if __name__=='__main__':run(sys.argv[1])
