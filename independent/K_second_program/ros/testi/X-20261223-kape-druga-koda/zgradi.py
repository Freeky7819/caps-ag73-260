"""Hillova kapa iz osmih orbit ciklične permutacije in negacije."""
from itertools import combinations, product

def code(t):
    # F3^7 / <(1,...,1)>, zadnja koordinata v predstavniku je 0.
    return sum((x-t[-1]) % 3 * 3**j for j, x in enumerate(t[:-1]))

def orbit(t):
    return frozenset(code([sign*x for x in t[i:]+t[:i]])
                     for i in range(7) for sign in (-1, 1))

def third(x, y):
    return sum((- (x//p) - (y//p)) % 3 * p for p in (1,3,9,27,81,243))

def search():
    pool = sorted({orbit(t+(0,)) for t in product(range(3), repeat=6) if any(t)}, key=min)
    owner = {x:i for i, block in enumerate(pool) for x in block}
    assert len(pool) == 52 and len(owner) == 728
    blocked = [[{owner[third(x,y)] for x in a for y in b if x != y and third(x,y)}
                for b in pool] for a in pool]

    def visit(selected, possible):
        if len(selected) == 8:
            return sorted(x for i in selected for x in pool[i])
        while len(possible)+len(selected) >= 8:
            i = min(possible)
            possible.remove(i)
            ban = blocked[i][i].union(*(blocked[i][j] for j in selected))
            rest = {k for k in possible-ban if i not in blocked[k][k]}
            found = visit(selected+[i], rest)
            if found:
                return found

    h = visit([], {i for i in range(52) if i not in blocked[i][i]})
    assert h and len(set(h)) == 112 and all(third(x,y) not in h for x,y in combinations(h,2))
    return h

if __name__ == '__main__':
    print(*search(), sep=',')
