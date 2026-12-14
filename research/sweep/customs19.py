"""当時の一括ZIPを指定。"""
from verify import load
import sys,zipfile,xml.etree.ElementTree as ET
if not __debug__:raise RuntimeError('enable assertions')
c=load('catalog')['laws']
z=zipfile.ZipFile(sys.argv[1])
def art(k,n):
 v=c[k]['rev'];a,=ET.fromstring(z.read(v+'/'+v+'.xml')).findall('.//MainProvision//Article[@Num="'+n+'"]')
 return {p.get('Num'):''.join(''.join(p.itertext()).split()) for p in a.findall('Paragraph')}
k='344M50000040016';t='329CO0000000155'
assert '関税定率法施行令（昭和二十九年政令第百五十五号。以下「令」という。）' in ''.join(art(k,'2').values())
rule=art(k,'15');order=art(t,'54')
quoted='令第五十四条第二項において準用する令第五十二条第一項'
assert '第五十二条' not in order['2'] and '提出' in order['2']
assert '第五十二条の規定は' in order['3'] and '準用する' in order['3']
initial=load('sweep34');ledger=load('open19')
for i,q,n in [('347076','1','54'),('347077','1','52'),('347081','2','54'),('347082','2','52')]:
 r=initial[i]
 assert r['元']==k and r['元条']=='15' and r['先条']==n and quoted in r['前後']
 assert rule[q].count(quoted)==1 and i in ledger['未確定'] and i in ledger['追補']
assert len(ledger['作業区分'])==38904
for i in ledger['作業区分']:
 assert '初回の保留理由' in ledger['未確定'][i][1] and '確認事項' in ledger['未確定'][i][1]
print('項違い4件、作業区分',len(ledger['作業区分']))
