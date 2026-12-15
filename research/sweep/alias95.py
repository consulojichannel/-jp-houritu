"""Regression for the local definition of Okinawa Income Tax Act."""
from verify import load
if not __debug__:raise RuntimeError('enable assertions')
for n,name in enumerate(('ninetythree','ninetyfour','ninetyfive'),93):
 remaining=load('open'+str(n))['未確定']
 assert '沖縄所得税法' in remaining['214402'][1]
 assert '214401' in remaining
 for k in (name,name+'web'):
  d=load(k)
  assert '214402' not in d and '214401' not in d
  assert len(remaining)+len(d)==288169
  del d
 print(n,len(remaining))
