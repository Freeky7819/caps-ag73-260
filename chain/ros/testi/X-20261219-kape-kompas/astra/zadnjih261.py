"""Zadnji trije intervali za h. Glej ZADNJIH261.md za vse vhode."""
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check
from obrobje2_261 import whole
from razprsenost261 import H,group


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    B=whole()
    check(len(B)==205 and H not in B)
    group(data,False,B,[(3,3),(4,5),(6,14)])
    print('Pri neničelni vsoti odpadejo tudi vsi h med 3 in 14.')


if __name__=='__main__':
    verify()
