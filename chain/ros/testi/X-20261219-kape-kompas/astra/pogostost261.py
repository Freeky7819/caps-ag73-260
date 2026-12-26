"""Razcep h za neničelno vsoto. Potrebujemo tudi VLAKNA, OBROBJE261 in OBROBJE2_261."""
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
    group(data,False,B,[(1,2),(15,1093)])
    print('Število smeri H pri neničelni vsoti je med 3 in 14.')


if __name__=='__main__':
    verify()
