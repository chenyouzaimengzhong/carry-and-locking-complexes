# Independent check (Claude): reduced persistent homology of carry filtrations by naive
# column reduction over GF(2) and GF(3), compared with the closed-form full barcode.
import itertools, sys
from collections import Counter
def ds(x,p):
    s=0
    while x: s+=x%p; x//=p
    return s
def kappa(S,p): return (sum(ds(a,p) for a in S)-ds(sum(S),p))//(p-1)
def persistence(n,p,F):
    simp=[()]+[c for d in range(1,n+1) for c in itertools.combinations(range(1,n+1),d)]
    w={s:(kappa(s,p) if s else 0) for s in simp}
    simp.sort(key=lambda s:(w[s],len(s),s))
    idx={s:i for i,s in enumerate(simp)}
    low_of={}; bars=Counter()
    cols={}
    for j,s in enumerate(simp):
        col={}
        if s:
            for t in range(len(s)):
                f=s[:t]+s[t+1:]
                col[idx[f]]=(col.get(idx[f],0)+(-1)**t)%F
            col={k:v for k,v in col.items() if v}
        while col:
            lo=max(col)
            if lo not in low_of: break
            k=low_of[lo]; other=cols[k]; c=col[lo]*pow(other[lo],F-2,F)%F
            for r,v in other.items():
                nv=(col.get(r,0)-c*v)%F
                if nv: col[r]=nv
                else: col.pop(r,None)
        if col:
            lo=max(col); low_of[lo]=j; cols[j]=col
            b=w[simp[lo]]; d=w[s]
            if d>b: bars[(len(simp[lo])-1,b,d)]+=1
    paired=set(low_of)|set(cols)
    for i,s in enumerate(simp):
        if i not in paired: bars[(len(s)-1,w[s],None)]+=1
    return bars
def formula(n,p):
    m=0
    while p**(m+1)<=n: m+=1
    U={p**j for j in range(m+1)}; B=[a for a in range(1,n+1) if a not in U]
    bars=Counter()
    for r in range(len(B)+1):
        for F in itertools.combinations(B,r):
            N=sum(F); d=[(N//p**j)%p for j in range(m+1)]
            if d[0]!=p-1 or any(x not in (p-2,p-1) for x in d[1:]): continue
            u=sum(1 for x in d[1:] if x==p-2)
            L=1; y=N//p**(m+1)
            while y%p==p-1: L+=1; y//=p
            b=kappa(F,p)+u
            bars[(len(F)+u-1,b,b+L)]+=1
    return bars
cases=0
for p in range(2,9):
    for n in range(1,14 if p<=3 else 13):
        f=formula(n,p)
        for F in (2,3,5):
            g=persistence(n,p,F)
            assert g==f,(p,n,F,g-f,f-g)
        cases+=1
print("all",cases,"cases agree over GF(2), GF(3) and GF(5)")
