"""python energy24.py folder
folder contains revision-id.xml (unmodified XML) and 19620180613045.htm.
The checks concern wording, not applicability or legal interpretation.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys,hashlib,json,re
base=Path(sys.argv[1])
manifest=json.loads(Path(__file__).with_suffix('.json').read_bytes())
def raw(file,digest):
    b=(base/file).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    return b

def articles(rev,digest):
    a=ET.fromstring(raw(rev+'.xml',digest)).find('LawBody/MainProvision')
    return {el.get('Num'):'\n'.join(''.join(s.itertext()).strip() for s in el.iter('Sentence')) for el in a.iter('Article')}

old,mid,new=[articles(k,h) for k,h in sorted(manifest['xml'].items())]
assert new['3']=='削除' and mid['7']==new['7'] and len(mid['7'])==4239
law=raw('19620180613045.htm',manifest['html']).decode('cp932')
amend=law.split('NAME="DA00528"')[1].split('NAME="DA00529"')[0].split('に改め')[0]
parts=re.findall('を「([^」]+)」',amend)
assert len(parts)==3 and '同条を第九十五条とする' in law
count=0
for key,(pos,ref) in manifest['locations'].items():
    assert mid['7'].startswith(ref,pos) and any(ref in p for p in parts)
    matches=[m for m in re.finditer('第三条中「([^」]+)」とあるのは「([^」]+)」',mid['7']) if m.start(2)<=pos<m.end(2)]
    m,=matches
    for a,c in [(old,0),(mid,1),(new,1)]:
        assert a['7'].count(m[0])==c and a['3'].count(m[1])==int(a is not new)
    article,q=ref.split('条第')
    if article in ['第四十八','第百十九','第百三十六']:
        block,=re.findall('^'+article+'条　.*',law,re.M)
        lines=law[law.index(block):].splitlines()
        paras=[v for v in lines[:11] if v.startswith((article+'条　','２　','３　','　２　','　３　'))]
        previous=re.findall('第[一二三四五六七八九十百]+条第[一二三四五六七八九十]+項',mid['7'][:pos])[-1]
        assert previous+'の規定の適用' in paras['一二三'.index(q[0])] and previous+'（同法'+ref in amend
        count+=1
assert len(manifest['locations'])==20 and count==8
print('20 positions, 8 corresponding clauses. Applicability unresolved.')
