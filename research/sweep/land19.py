"""当時の一括ZIPとland19.jsonの5ファイルを置いたフォルダを指定する。"""
from verify import load,p,json
from pathlib import Path
import hashlib,sys,zipfile,xml.etree.ElementTree as ET
if not __debug__:raise RuntimeError('enable assertions')
z=zipfile.ZipFile(sys.argv[1])
laws=load('catalog')['laws']
def text(el):return ''.join(''.join(el.itertext()).split())
def article(root,n):
 a,=root.findall('.//MainProvision//Article[@Num="'+n+'"]')
 return a
def live(k,n):
 v=laws[k]['rev'];return article(ET.fromstring(z.read(v+'/'+v+'.xml')),n)
old={}
for name,(url,digest) in json.loads((p/'land19.json').read_bytes()).items():
 raw=(Path(sys.argv[2])/name).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==digest
 root=ET.fromstring(raw)
 assert root.findtext('.//law_revision_id')==name[:-4]
 old[name[:20]]=root
def item(year,no):
 return text(article(old['326AC0100000219_'+year],'95').find('./Paragraph[@Num="2"]/Item[@Num="'+no+'"]/ItemSentence'))
assert item('2018','3')==item('2020','4')!=item('2020','3')
def wording(a):return text(a.find('./Paragraph/ParagraphSentence'))
a=wording(article(old['336AC0000000150_2018'],'27'))
b=wording(article(old['336AC0000000150_2020'],'27'))
assert a.replace('第三号を除く','第四号を除く')==b==wording(live('336AC0000000150','27'))
table=live('336CO0000000285','4')
assert text(article(old['336CO0000000285_2011'],'4'))==text(table)
rows=[[text(x) for x in row.findall('TableColumn')] for row in table.iter('TableRow')]
selected=[line for line in rows if line[0]=='第二十七条' and line[1].startswith('第九十五条第一項、第二項')]
assert len(selected)==3
for j,line in enumerate(selected):
 assert line[1] in a.replace('、第百条の二','') and line[1] not in b
 assert ('第百二条の二第三項' in line[2])==(j!=2)
ids={str(i) for lo,hi in [(271062,271075),(271102,271115),(271135,271147)] for i in range(lo,hi+1)}
before=load('open18')['未確定'];current=load('nineteen')
for k in ids:
 r=current[k];assert '95条2項の除外号' in before[k][1]
 assert r['先']==('336AC0000000150' if r['先条']=='27' else '326AC0100000219')
 assert r['先条']!='100_2' and (r['先条']!='95' or r['直結項']=='1')
assert sum(current[k]['先条']=='27' for k in ids)==3
print(len(ids),'直結参照を確認。中欄は収録文と異なる。')

