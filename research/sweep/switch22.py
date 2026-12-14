"""python switch22.py laws.zip で準用元・参照先の25組を再検査する。"""
import sys,json,zipfile,hashlib,functools
from pathlib import Path
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parent
data=json.loads((root/'switch22.json').read_bytes())
archive=zipfile.ZipFile(sys.argv[1])

@functools.lru_cache(4)
def law(rev,sha):
    raw=archive.read(f'{rev}/{rev}.xml')
    assert hashlib.sha256(raw).hexdigest()==sha
    return ET.fromstring(raw).find('LawBody')

def text(el):
    return ''.join(''.join(el.itertext()).split())

assert len(data)==25
for key,(rev,n,p,phrase,child,t,q,item,h1,h2) in data.items():
    articles=list(law(rev,h1).find('MainProvision').iter('Article'))
    parent,=[a for a in articles if a.get('Num')==n]
    scope=text(parent.find(f'Paragraph[@Num="{p}"]'))
    assert phrase in scope and '準用' in scope
    target=law(child,h2)
    if key=='223961':
        assert child==rev and target.findtext('LawTitle')=='森林法'
        assert articles.index(parent)>0 and articles[articles.index(parent)-1].get('Num')==t=='11'
        assert '同条第五項中' in scope
    else:
        assert text(target.find('LawTitle')) in scope
    main=target.find('MainProvision')
    a,=main.findall(f'.//Article[@Num="{t}"]')
    assert a.get('Delete')!='true'
    if key=='154662':
        assert a in main.findall('.//Chapter[@Num="4"]//Section[@Num="2"]//Subsection[@Num="1"]//Article')
    if q:a=a.find(f'Paragraph[@Num="{q}"]')
    if item:a=a.find(f'Item[@Num="{item}"]')
    assert text(a)
    if key in ('163251','378739'):assert 'ただし、' in text(a)
print('PASS',len(data),law.cache_info())
