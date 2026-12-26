import sys; sys.path.insert(0,'/tmp/k2/ros/testi/X-20261220-kape-zunaj')
from modeli import bank41
open('bank.txt','w').write(''.join(' '.join(map(str,x))+'\n' for x in bank41()))
