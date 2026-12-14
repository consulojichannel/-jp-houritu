"""Check preservation of source offsets and the boundary of each reclassified list."""
from verify import load,sys,re,collections
if not __debug__:raise RuntimeError('enable assertions')
def check(row):
 if row.get('元抽出附則')!=0 or row['附則']!=1 or row['先'] is not None or row['結果']!='制定時のみ':return False
 if '#DA' not in row['先出典']:return False
 text=row['起点原文'];pairs=row['列挙原文位置']
 if '附則' not in text or not any(i==row['位置'] for i,t in pairs):return False
 start=pairs[0][0]-text.index(pairs[0][1])
 if not text[:pairs[0][0]-start].endswith('附則'):return False
 end=pairs[0][0]
 for i,t in pairs:
  if i<end or not text.startswith(t,i-start):return False
  if text[end-start:i-start] not in ('','及び','、','又は','若しくは','並びに','から','まで及び','又ハ'):return False
  end=i+len(t)
 return end==start+len(text)
rows=load(sys.argv[1] if len(sys.argv)>1 else 'eleven')
seen=collections.Counter()
for k,row in rows.items():
 if '元抽出附則' not in row:continue
 assert check(row),k
 seen[row['区分']]+=1
assert seen['W10-04']==104 and seen['W11-04']==67
r=rows['173207']
for mutation in [dict(先=r['元']),dict(附則=0),dict(元抽出附則=1),dict(先出典=r['先出典'].replace('#DA','#CA')),dict(位置=-1)]:
 assert not check(r|mutation)
print(dict(seen),'5 negative controls')

