'use strict'
const $=id=>document.getElementById(id),esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;")
const hub='https://github.com/consulojichannel/-jp-houritu/'
let amendmentRows={}
function amendmentProof(d,displayID){
 const i=Number(d?.ID?.slice(-6)),r=amendmentRows[i]
 if(!r||i!==Number(displayID)||C[d.元]?.rev!==r.元版||C[r.掲載版.slice(0,15)]?.rev!==r.掲載版||!openReasons.未確定?.[i]||d.ID!==r.ID||d.先||d.結果!=='未確定'||Number(d.位置)!==r.位置||d.元条!==r.元条)return ''
 return '<details class="amend-proof" style="overflow-wrap:anywhere"><summary>改正法附則の掲載箇所を確認する（'+(r.抄録?'抄録・':'')+'参照先は未確定）</summary>'+
 '<p>'+esc(C[r.掲載版.slice(0,15)].title)+'に収録された改正法附則との照合です。独立した改正法の版と適用時点は未確認です。</p>'+
 '<p>元の第'+esc(r.元条)+'条、位置 '+esc(r.位置)+'　'+esc(r.前後)+'</p>'+
 '<p>'+esc(r.改正番号)+'　'+esc(r.参照)+'（附則ブロック '+esc(r.附則位置)+'）</p>'+
 '<div class="proof-body">'+esc(r.本文)+'</div><p>'+ext(r.出典,'e-Gov 掲載版XML')+'</p>'+
 '<p>元版 '+esc(r.元版)+'　'+esc(r.元XPath)+'<br>掲載版 '+esc(r.掲載版)+'　'+esc(r.掲載XPath)+'<br>表示本文 SHA-256 '+esc(r.本文SHA256)+'</p></details>'
}
const ext=(u,n)=>'<a href="'+esc(u)+'" target="_blank" rel="noopener noreferrer">'+esc(n)+' ↗</a>'
const id=i=>'JP261214-'+String(i).padStart(6,'0'),num=n=>(n.startsWith('S')?'附則 ':'')+'第'+n.replace(/^S/,'').replaceAll('_','の')+'条'
const v2NodeLabel=(n,w)=>(w?'附則 ':'')+'第'+String(n.article).replaceAll('_','の')+'条'+(n.para?'第'+n.para+'項':'')+(n.item?'第'+String(n.item).replaceAll('_','の')+'号':'')+(n.part?' '+n.part:'')
const v2PolLabel={exclude:'除外',limit:'限定',include:'包含',cond:'条件',heading:'見出し'}
function renderV2Block(z,b,w){
 const v2=z?.v2;if(!v2)return ''
 const nodes=(v2.nodes||[]).map(n=>'<span class="v2-node">'+(b?link(key(b,(w?'S':'')+n.article),v2NodeLabel(n,w)):esc(v2NodeLabel(n,w)))+'</span>')
 const head=nodes.slice(0,24).join(' '),more=nodes.length>24?'<details><summary>残り'+(nodes.length-24)+'件を表示</summary>'+nodes.slice(24).join(' ')+'</details>':''
 const sk=(v2.skipped||[]).length?'<p class="v2-skip">削除スキップ（非補間）: '+v2.skipped.map(n=>esc(v2NodeLabel(n,w))).join('・')+'</p>':''
 const mods=(v2.mods||[]).length?'<ul class="v2-mods">'+v2.mods.map(m=>'<li><span class="chip">'+esc((m.polarity||[]).map(p=>v2PolLabel[p]||p).join('・'))+'</span> '+esc(m.clause_text||'')+'</li>').join('')+'</ul>':''
 return '<section class="v2-block"><h3>複数・修飾参照（Schema v2 / '+esc(v2.cls)+'）</h3><p>展開対象 '+nodes.length+' 件: '+head+'</p>'+more+sk+mods+'</section>'
}
const cache=new Map()
async function openSnapshot(name, spec) {
 const {base,n,baseSHA,patchSHA,fullSHA,pin}=spec
 if(name!=='open'+n||!Number.isSafeInteger(n)||!Number.isSafeInteger(base)||n<=base||!/^[0-9a-f]{40}$/.test(pin))throw Error('wrong pin')
 async function read(url,expected) {
  const r=await fetch(url,{signal:AbortSignal.timeout(30000)})
  if(!r.ok)throw Error('HTTP '+r.status)
  const b=await r.arrayBuffer()
  const h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',b))].map(x=>x.toString(16).padStart(2,'0')).join('')
  if(h!==expected)throw Error('digest')
  return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).json()
 }
 const valid=id=>/^[1-9][0-9]*$/.test(id)&&Number(id)<4294967295
 try {
  const [source,[from,to,keys,fields,edits]]=await Promise.all([read('data/open'+base+'.bin',baseSHA),read('data/diff'+n+'.bin',patchSHA)])
  if(from!==base||to!==n||new Set(keys).size!==keys.length)throw Error('version')
  for(const key of ['未確定','追補']){
   const rows=source[key], [removed,changed]=edits[key]
   if(!keys.includes(key)||Object.hasOwn(fields,key))throw Error('field')
   for(const id of removed){
    if(!valid(id)||!Object.hasOwn(rows,id)||Object.hasOwn(changed,id))throw Error('deletion')
    delete rows[id]
   }
   for(const [id,v] of Object.entries(changed)){
    if(!valid(id))throw Error('id')
    rows[id]=v
   }
  }
  return Object.fromEntries(keys.map(k=>{
   if(!Object.hasOwn(fields,k)&&!Object.hasOwn(source,k))throw Error('key')
   return [k,Object.hasOwn(fields,k)?fields[k]:source[k]]
  }))
 }catch(e){
  return read('https://raw.githubusercontent.com/consulojichannel/-jp-houritu/'+pin+'/data/'+name+'.bin',fullSHA)
 }
}

function load(n){
 if(!cache.has(n)){
 const job=n==='open342'?openSnapshot(n,{"n":342,"base":160,"baseSHA":"3353a42a4656c39124e99cd14a830655360fde73b9e70170eba817a0361fc559","patchSHA":"31f8d29bb7cff85f4b339c7a890b3c906786d9ed757625a9ae27696e39e957af","fullSHA":"2961120b7891224827c9aaab0fd8b60956eabf2a93d42cab341b7d553079ec41","pin":"2252e815089bdbd60a5409f06e358ad2170a5f2c"}):fetch('data/'+n+'.bin').then(async r=>{
 if(!r.ok)throw Error(n)
 let b=await r.arrayBuffer()
   if(n==='blockamendb'&&Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),x=>x.toString(16).padStart(2,'0')).join('')!=='0a7c58851e02a850b5f629085b3b74e55d85639335b37472b410948689e22640')throw Error('改正附則の照合記録が不一致')
 return new Uint8Array(b)[0]===31?new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).json():JSON.parse(new TextDecoder().decode(b))
 })
 cache.set(n,job);job.catch(()=>cache.delete(n));if(cache.size>22)cache.delete(cache.keys().next().value)
 }
 return cache.get(n)
}
function applyFurther(u,z,keys){
 const map=new Map(keys.map((k,i)=>[k,i]))
 for(const [i,v] of Object.entries(z))u[i]=[map.get(v.先)??-1,v.結果,v.附則,v.方式]
}
let evidence={}
let openReasons={}
function patched(d,z){
 const entry=d&&openReasons.未確定?.[Number(d.ID.slice(-6))]
 if(entry){const more=openReasons.追補?.[Number(d.ID.slice(-6))]?.追跡;if(more&&!entry[1].includes(more))d={...d,追加確認:'前次追補　'+more+'。 '+d.追加確認};const [test,need]=openReasons.方法と再開条件[entry[0]-1];d={...d,追加確認:'第342次の試行　'+test+' ／ 保留　'+entry[1]+' ／ 再開に必要な資料　'+need+'。 '+d.追加確認}}
 const v=d&&evidence[Number(d.ID.slice(-6))];if(v&&!z)return {...d,追加確認:v.理由+'。適用時点は未確定。 '+d.追加確認,附則追跡:v};return z?{...d,...z,附則追跡:z.附則追跡||v,規則:z.方式,比較のみ:[],追加確認:(z.再構成?'初回は本則として抽出。'+z.再構成+' 起点の原文「'+(z.起点原文||z.根拠)+'」 ':'')+'確認したのは'+z.照合版+'の番号表です。適用時点や文意は未確定です。'+(z.掲載照合?' 掲載先の追跡（追加計上なし） '+z.掲載照合.理由:'')+(z.附則追跡?' ／ 個別資料の照合　'+z.附則追跡.根拠+' 個別の適用条件は未確定。':'')}:d}
let Z,C,I,F,U,N,K,S,active,prior,tag='',tabs=[],saved=[],compare=false,serial=0
const title=k=>C[k]?.title||'未特定',short=(s,n=20)=>s.length>n?s.slice(0,n)+'…':s
function row(i){let [x,s,y,t,v,w]=I.rows[i-1],st=S[v];if(U[i])[y,st,w]=U[i];return [K[x],s,K[y],(w?'S':'')+t,st]}
function key(k,n){return k+(n?'/'+n:'')}
function label(v){
 if(v.startsWith('JP261214-')){let i=+v.slice(-6);if(!I.rows[i-1])return '';let [k,s]=row(i);return short(title(k),12)+' '+num(s)+' · '+i}
 if(v.startsWith('case-'))return F.cases[v.slice(5)]?'判例・'+num(v.split('/')[1]):''
 const [k,n]=v.split('/');return C[k]?short(title(k),18)+(n?' '+num(n):''):''
}
function valid(v){return typeof v==='string'&&/^(?:JP261214-\d{6}|(?:case-)?[A-Z0-9]{15}(?:\/S?[\d_:]+)?)$/.test(v)&&!!label(v)}
const link=(v,n)=>v?'<a href="#'+esc(v)+'">'+esc(n||label(v))+'</a>':''
function pane(n){document.querySelector('main').dataset.pane=n;for(let b of document.querySelectorAll('[data-pane]:is(button)'))b.setAttribute('aria-pressed',b.dataset.pane===n+'')}
$('switch').onclick=e=>{if(e.target.dataset.pane)pane(e.target.dataset.pane)}
function bookmarks(){
 $('saved').innerHTML=saved.map(v=>link(v)).join('')||'<small>☆ 保存でこの端末に追加</small>'
 $('star').textContent=saved.includes(active)?'★ 保存済':'☆ 保存'
}
function tree(){
 if(!C)return
 let q=$('q').value.trim().normalize('NFKC'),m=q.match(/^(.+?)\s*第?([0-9]+(?:[の_-]\d+)*)条?$/)
 if(C[q.toUpperCase()]||/^JP261214-|^\d+$/i.test(q))m=null
 $('tree').classList.toggle('filtering',!!q||!!tag)
 const t=(m?m[1]:q).trim(),n=m?.[2]?.replace(/の|-/g,'_')
 const all=K.filter(k=>(!tag||C[k].kind===tag)&&(title(k).normalize('NFKC').includes(t)||k.includes(t.toUpperCase()))).sort((a,b)=>Number(title(b)===t)-Number(title(a)===t))
 let i=+q.replace(/^JP261214-/i,'')
 $('lawcount').textContent='法令ツリー　'+all.length.toLocaleString()+'件'+(all.length>60?' ／ 先頭60件':'')
 $('laws').innerHTML=(Number.isInteger(i)&&i>0&&I.rows[i-1]?link(id(i),id(i)+' を開く'):'')+all.slice(0,60).map(k=>'<details data-k="'+k+'"><summary>'+esc(title(k))+'</summary><div></div></details>'+(n?link(key(k,n),'↳ '+num(n)+' を照合'):'')).join('')+(all.length>60?'<small>先頭60件。入力で絞り込み</small>':'')
 if(!$('laws').innerHTML)$('laws').textContent='該当なし。法令名・IDを確認してください。'
}
$('laws').addEventListener('toggle',async e=>{
 let d=e.target,k=d.dataset.k;if(!d.open||!k)return
 const box=d.querySelector('div');box.textContent='読込中…'
 const list=Object.keys((await load('b'+C[k].g))[k]).sort((a,b)=>a.localeCompare(b,'ja',{numeric:true}))
 box.innerHTML=link(k,'法令ノートを開く')+list.map(n=>link(key(k,n),num(n))).join('')
},true)
$('tags').onclick=e=>{if(e.target.dataset.tag==null)return;tag=e.target.dataset.tag;for(let a of $('tags').children)a.setAttribute('aria-pressed',a===e.target);tree()}
$('q').oninput=tree
$('q').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){($('laws').querySelector(':scope>a')||$('laws').querySelector('summary'))?.click()}}
function edges(k,n){
 const x=K.indexOf(k),back=[],out=[]
 for(let j=0;j<I.rows.length;j++){
 const [a,s,b,t,,w]=I.rows[j],u=U[j+1]
 if(x===a&&(!n||s===n))out.push(id(j+1))
 if(x===(u?u[0]:b)&&(!n||n===((u?u[2]:w)?'S':'')+t))back.push(id(j+1))
 }
 return [back,out]
}
function kind(v){return v.startsWith('JP')?1:v.startsWith('case-')?3:v.includes('/')?0:2}
const glyph=['●','◆','■','▲'],colors=['#80d8c8','#ceb6ff','#ffc585','#ffa68c']
function graph(v,refs){
 const rec=kind(v)===1?row(+v.slice(-6)):null,flag=k=>rec&&rec[2]&&k===key(rec[2],rec[3])&&rec[4]!=='存在'?'参照番号・'+rec[4]+' ／ ':''
 const nodes=[v,...Array.from(new Set(refs.filter(k=>k&&k!==v))).slice(0,6)],pts=nodes.map((_,j)=>j?[150+98*Math.cos((j-1)*Math.PI*2/(nodes.length-1)-1.57),133+91*Math.sin((j-1)*Math.PI*2/(nodes.length-1)-1.57)]:[150,133])
 $('graph').innerHTML='<svg viewBox="0 0 300 270" aria-label="選択周辺のノート">'+pts.slice(1).map(([x,y])=>'<path class="edge" d="M150 133L'+x+' '+y+'" fill="none" stroke="#847895" stroke-width="1.3"/>').join('')+nodes.map((k,j)=>{
  let [x,y]=pts[j],c=kind(k),l=c===1?k.slice(-6):c===0?num(k.split('/')[1]):label(k)
  if(flag(k))l='！'+l
  return '<g tabindex="0" role="button" aria-label="'+esc(flag(k)+label(k))+'" data-v="'+esc(k)+'" transform="translate('+x+' '+y+')"><circle r="24" fill="transparent"/><circle r="'+(j?13:18)+'" stroke="'+colors[c]+'" fill="#252432"/><text y="5" text-anchor="middle" style="fill:'+colors[c]+'">'+glyph[c]+'</text><text text-anchor="middle" y="32">'+esc(short(l,6))+'</text></g>'
 }).join('')+'</svg>'
 function preview(k){
 let snippet=flag(k)+label(k)
 if(kind(k)===1){let [a,s,b,t,st]=row(+k.slice(-6));snippet=title(a)+' '+num(s)+' → '+title(b)+' '+num(t)+' ／ '+st}
 if(kind(k)===3)snippet=F.cases[k.slice(5)].判断
 $('preview').innerHTML='<p>'+esc(snippet)+'</p>'+link(k,k===active?'選択中':'このノートを開く →')
 }
 preview(nodes.find(flag)||nodes[1]||v)
 for(let g of $('graph').querySelectorAll('g')){
  g.onmouseenter=g.onfocus=()=>preview(g.dataset.v)
  g.onclick=e=>{if(e.pointerType==='touch'||matchMedia('(hover:none)').matches)preview(g.dataset.v);else location.hash=g.dataset.v}
  g.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();location.hash=g.dataset.v}}
 }
}
async function note(v){
 const record=kind(v)===1,judgment=kind(v)===3,i=record?+v.slice(-6):0
 const [k,s,b,t,st]=record?row(i):v.replace(/^case-/,'').split('/')
 const law=C[k],g=law.g,art=key(k,s),decision=F.cases[art],target=b?key(b,t):'',refs=[],[back,out]=edges(k,s)
 const [body,anc,hist]=await Promise.all(['b','anchors','h'].map(a=>load(a+g)))
 const u='https://laws.e-gov.go.jp/law/'+k+'/'+law.rev.slice(16)+(anc[k][s]?'#'+anc[k][s][0]:'')
 let text='<div class=tag>'+['条文','調査ノート','法令','関連判例'][kind(v)]+'　／　'+esc(record?v:law.kind)+'</div><h1>'+esc(title(k))+' '+(s?num(s):'')+'</h1>'
 if(record){
  const r=(await load('e'+g))[k].find(x=>x[0]===i),d=U[i]?patched((await load('sweep'+Math.floor(i/10000)))[i],Z[i]):null
  refs.push(art,target,k,b)
  
  text+='<span class=chip>'+st+'</span> '+(d?'初版未解決・再照合':'初版の機械判定')+(st==='不存在候補'?'<p class=warning>収録版の番号表に一致なし。旧法の参照などがあり、法的な誤りとは限りません。</p>':'')+'<h2>参照元 → 参照先</h2>'+link(art)+' → '+(b?link(target):'法令未確定 '+num(t))
  text+='<div class=doc>'+esc(d?.前後||r[4])+'</div><h2>照合の根拠</h2><p>'+esc(d?d.規則+' ／ '+d.根拠:r[7]+' ／ '+(r[8]||F.notes[i]?.finding||''))+'</p>'
  if(d)text+='<p>'+esc(d.追加確認)+'</p>'
  text+=renderV2Block(Z[i],b,U[i]?U[i][2]:0)
  text+=amendmentProof(d,i)
  for(const u of openReasons.追補?.[i]?.資料||[])text+=ext(u,'保留の追補資料')
  if(Z[i]?.別作用域出典?.startsWith('https://github.com/consulojichannel/'))text+=ext(Z[i].別作用域出典,'旧版の比較資料')
  const cellNote={"104937": "表の物理4列目は結合を反映すると論理6列目。", "104949": "表の物理4列目は結合を反映すると論理6列目。", "104961": "表の物理4列目は結合を反映すると論理6列目。", "105021": "表の物理4列目は結合を反映すると論理6列目。", "105371": "表の物理4列目は結合を反映すると論理6列目。", "105527": "表の物理3列目は結合を反映すると論理6列目。", "748269": "末尾の第3セルの縦結合が表を越えるため版面は未確認。参照位置は第1セル。", "748271": "末尾の第3セルの縦結合が表を越えるため版面は未確認。参照位置は第1セル。"}[Number(i)];if(cellNote)text+='<p>'+cellNote+'</p>'
  if(Z[i]?.指定箇所出典)text+=ext(Z[i].指定箇所出典,'制定時の指定箇所')
  if(Z[i]?.先出典)text+=ext(Z[i].先出典,Z[i].照合版+' '+(Z[i].先名称||Z[i].先題名||Z[i].先法令名||'照合資料')+' '+(Z[i].先番号||''))
  if(Z[i]?.API?.startsWith('https://laws.e-gov.go.jp/api/2/law_data/'))text+=' '+ext(Z[i].API,'e-Gov API v2 ／ '+Z[i].取得+' ／ SHA-256 '+Z[i].元XML_SHA256.slice(0,12))+'\n'
  if(Z[i]?.先API!==Z[i]?.API && Z[i]?.先API?.startsWith('https://laws.e-gov.go.jp/api/2/law_data/'))text+=' '+ext(Z[i].先API,'参照先 e-Gov API v2 ／ '+Z[i].先取得+' ／ SHA-256 '+Z[i].先XML_SHA256.slice(0,12))+'\n'
  if(d?.附則追跡)for(let u of d.附則追跡.資料)text+=ext(u,'追跡資料')
  if(N[i])text+='<p>'+esc(N[i][0])+'</p>'+ext(N[i][1],'個別資料')
  text+='<p class=meta>番号の一致は、引用先の解釈や法的な正否を確定しません。</p><a href="research.html#'+v+'">根拠・年表・誤りの報告 →</a>'
 }else if(judgment){
  refs.push(art,k)
  text+='<h2>'+esc(decision.事件)+'</h2><p>'+esc(decision.判断)+'</p><p>'+esc(decision.関係)+'</p>'+ext(decision.判断箇所,'裁判所・判断箇所')+link(art)
 }else if(s){
  refs.push(k,...out.slice(0,3));text+='<div class=doc>'+esc(body[k][s]||'単独見出しを確認できません。削除・範囲・版の違いを確認してください。')+'</div>'+link(k,'法令全体を開く')
 }else{
  const entries=Object.keys(body[k]).sort((a,b)=>a.localeCompare(b,'ja',{numeric:true}));refs.push(...entries.slice(0,2).map(n=>key(k,n)));text+='<p>'+entries.length+'見出し ／ '+esc(law.kind)+'</p><details><summary>条文一覧</summary>'+entries.map(n=>link(key(k,n),num(n))).join('')+'</details>'
 }
 if(decision&&!judgment){refs.unshift('case-'+art);text+='<h2>関連判例</h2>'+link('case-'+art,decision.事件)}
 text+='<h2>出典</h2><small>参照元の収録版　'+esc(law.rev)+'</small><br>'+ext(u,'e-Gov 原文')+'<div class=timeline></div>'
 if(out.length)text+='<h2>この条文・法令からの参照　'+out.length+'件</h2>'+out.slice(0,12).map(k=>link(k)).join('')+'<p class=meta>先頭12件まで。全件は調査室で検索できます。</p>'
 return {text,refs:refs.concat(back.slice(0,3),out.slice(0,3)),back,history:hist[k],u}
}
function timeline(el,h){
 if(!h?.length){el.textContent='収録差分なし';return}
 el.innerHTML='<b>法令全体の履歴</b><input aria-label="施行版を選択" type="range" min="0" max="'+(h.length-1)+'" value="'+(h.length-1)+'"><div></div><small>主に2015年以降の抜粋。初回観測は文言の成立日ではありません。</small>'
 const bar=el.querySelector('input')
 bar.disabled=h.length===1
 bar.oninput=()=>{const [day,sha,reason,diff]=h[bar.value];el.querySelector('div').innerHTML=ext('https://github.com/Kohei-Wada/houritsu/commit/'+sha,day+' 施行版')+'<p>'+esc(short(reason,200))+'</p><details><summary>収録差分を読む</summary><pre>'+esc(diff)+'</pre></details>'}
 bar.oninput()
}
async function openNote(){
 const ticket=++serial,old=active
 active=location.hash.slice(1)||id(674)
 const invalid=!valid(active)
 if(invalid){active=id(674);$('notice').textContent='IDを確認してください。民法施行法93条を表示します。'}else $('notice').textContent='ノートを読込中…'
 if(!tabs.includes(active))tabs.push(active)
 if(tabs.length>12)tabs.shift()
 pane('writer');bookmarks()
 $('tabs').innerHTML=tabs.map(k=>'<a '+(k===active?'class="active" aria-current="page"':'')+' href="#'+k+'">'+esc(label(k))+'</a>').join('')
 $('tablist').innerHTML=tabs.map((k,i)=>'<option '+(k===active?'selected':'')+' value="'+k+'">'+(i+1)+' / '+tabs.length+'　'+esc(label(k))+'</option>').join('')
 $('tablist').onchange=()=>location.hash=$('tablist').value
 $('tabs').querySelector('.active').scrollIntoView({block:'nearest',inline:'nearest'})
 if(old&&old!==active&&tabs.includes(old))prior=old
 const prev=prior!==active&&tabs.includes(prior)?prior:tabs.filter(k=>k!==active).at(-1)
 $('compare').textContent=compare?'単独で読む':matchMedia('(max-width:960px)').matches?'縦に比較':'並べて読む'
 $('pages').setAttribute('aria-busy','true')
 const items=await Promise.all((compare&&prev?[active,prev]:[active]).map(note))
 if(ticket!==serial)return
 $('pages').removeAttribute('aria-busy');if(!invalid)$('notice').textContent=''
 $('pages').className=items.length>1?'twin':''
 $('pages').innerHTML=items.map(a=>'<article>'+a.text+'</article>').join('')
 $('pages').querySelectorAll('article').forEach((el,i)=>{if(el.querySelector('.timeline'))timeline(el.querySelector('.timeline'),items[i].history)})
 $('writer').scrollTop=0;$('links').scrollTop=0
 const a=items[0]
 graph(active,a.refs);$('related').innerHTML='<h3>関連資料</h3>'+[...new Set(a.refs.filter(k=>k&&k!==active))].slice(0,7).map(k=>link(k)).join('')
 $('inlabel').textContent='参照元へのリンク　'+a.back.length+'件（収録範囲）'
 $('backs').innerHTML=a.back.slice(0,24).map(k=>link(k)).join('')+(a.back.length>24?'<a href="research.html">先頭24件を表示・調査室へ</a>':'')
}
function fail(){$('notice').textContent='読込に失敗しました。接続とIDを確認し再読み込みしてください。'}
window.addEventListener('unhandledrejection',fail)
Promise.all(['catalog','register','findings','sweepindex','sweepnotes','round342web','notices','open342'].map(load).concat(load('blockamendb').then(rows=>{amendmentRows=rows}).catch(e=>console.warn('改正附則の補証を表示できません',e)))).then(([c,i,f,u,n,z,ev,why])=>{evidence=ev;openReasons=why;
 C=c.laws;I=i;F=f;U=u;N=n;K=i.keys;Z=z;applyFurther(U,Z,K);S=Object.keys(i.states);tabs=[id(674),id(535)]
 try{saved=JSON.parse(localStorage.getItem('law-notes1')||'[]').filter(valid)}catch{}
 $('special').innerHTML=[id(674),id(535),id(64617),...Object.keys(F.cases).map(k=>'case-'+k)].map(k=>link(k)).join('')
 tree();window.onhashchange=openNote
 $('star').onclick=()=>{saved=saved.includes(active)?saved.filter(v=>v!==active):[active,...saved];bookmarks();try{localStorage.setItem('law-notes1',JSON.stringify(saved))}catch{$('notice').textContent='保存はこの画面内のみです。'}}
 $('compare').onclick=()=>{if(tabs.length<2){$('notice').textContent='別のノートを開いてください。';return}compare=!compare;openNote()}
 $('close').onclick=()=>{if(tabs.length===1)return;tabs=tabs.filter(k=>k!==active);if(tabs.length<2)compare=false;location.hash=tabs.at(-1)}
 $('share').onclick=async()=>{let u=location.href.split('#')[0]+'#'+active;try{await navigator.clipboard.writeText(u);$('notice').textContent='リンクをコピーしました'}catch{$('notice').textContent=u}}
 document.addEventListener('click',e=>{if(e.target.closest('a')?.getAttribute('href')==='#'+active)pane('writer')})
 return openNote()
}).catch(fail)


