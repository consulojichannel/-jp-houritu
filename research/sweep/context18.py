"""再現には当時のe-Gov一括ZIPを指定。"""
import sys,zipfile,xml.etree.ElementTree as ET
from verify import load
if not __debug__:raise RuntimeError('enable assertions')
c=load('catalog')['laws']
z=zipfile.ZipFile(sys.argv[1])
def art(k,n):
 v=c[k]['rev']
 a,=ET.fromstring(z.read(v+'/'+v+'.xml')).findall('.//MainProvision//Article[@Num="'+n+'"]')
 return a
def txt(a):return ''.join(''.join(a.itertext()).split())
def rows(a):
 for r in a.iter('TableRow'):
  yield list(map(txt,r.findall('TableColumn')))
s='325M50004000040';d='428M60000800005'
a=art(s,'8_2_2')
u='、第三条第四項又は第四条第二項'
v='又は同令第九条第一項において読み替えて準用する同令第三条第四項若しくは第四条第二項'
line,=[r for r in rows(a) if r[-2:]==[u,v]]
assert line[0].startswith('第四条第一項第四号ハ')
t=txt(art(s,'4').find('./Paragraph[@Num="1"]/Item[@Num="4"]/Subitem1[@Num="3"]'))
assert t.count(u)==1 and c[d]['title']+'第二条第一項第二号'+v in t.replace(u,v)
assert '第三条及び第四条の規定は' in txt(art(d,'9').find('./Paragraph[@Num="1"]'))
assert art(d,'3').find('./Paragraph[@Num="4"]') is not None and art(d,'4').find('./Paragraph[@Num="2"]') is not None
delta=load('eighteen')
for i,h,q in [('107463','9','1'),('107464','3','4')]:
 r=delta[i];assert (r['先'],r['先条'],r['直結項'])==(d,h,q)
table=next(row for row in rows(art('336CO0000000285','4')) if row[0]=='第二十七条' and '第九十五条' in row[1])
law=txt(art('336AC0000000150','27'))
assert '第九十五条第一項、第二項（第三号を除く。）' in table[1] and '第二項（第四号を除く。）' in law
assert '第百条の二' in law and '第百条の二' not in table[1]
pending=load('open18')['未確定'];initial=load('sweep27')
ids=[i for i,r in initial.items() if r['元']=='336CO0000000285' and i in pending and pending[i][1].startswith('95条2項の除外号')]
assert len(ids)==41 and not delta.keys()&set(ids)
print('置換後2件、保留',len(ids))
