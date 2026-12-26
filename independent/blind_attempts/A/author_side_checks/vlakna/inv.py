# vsaka polna 41-kapa, ki jo je naslo okno A z nakljucnim iskanjem, mora imeti invarianto enega od 278 modelov
import numpy as np, collections
D=np.array([[a//3**i%3 for i in range(5)] for a in range(243)]); w=3**np.arange(5); T=((-D[:,None]-D[None])%3)@w
def inv(X):
    s=np.bincount(T[np.ix_(X,X)][~np.eye(len(X),dtype=bool)],minlength=243)//2; out=[z for z in range(243) if z not in set(X)]
    lab=[tuple(sorted(s[T[x,[y for y in X if y!=x]]])) for x in X]
    return tuple(sorted(s[out])),hash(tuple(sorted(lab)))
bank=[list(map(int,l.split())) for l in open('bank.txt')]; B=collections.Counter(map(inv,bank)); comp=[k for k in B if k[0][0]>0]
W=collections.Counter(inv(list(map(int,l.split(':')[1].split()))) for l in open('../A/c41.txt') if ':' in l)
print('modelov',len(bank),'razlicnih invariant',len(B),'polnih',sum(B[k] for k in comp),'| okno A: kap',sum(W.values()),'invariant',len(W),'od tega brez modela',sum(k not in B for k in W),'| polni modeli, ki jih okno ni nasl o',sum(k not in W for k in comp))
