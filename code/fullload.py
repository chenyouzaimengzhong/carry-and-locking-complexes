import itertools, sys
from functools import lru_cache
def counts(p,m):
    target=tuple([p-1]*m)
    vecs=[v for v in itertools.product(range(p),repeat=m) if any(v) and not (sum(v)==1)]
    vecs.sort()
    res={}
    def rec(i,rem,size):
        if all(x==0 for x in rem):
            res[size]=res.get(size,0)+1; return
        for k in range(i,len(vecs)):
            v=vecs[k]
            if all(a<=b for a,b in zip(v,rem)):
                rec(k+1,tuple(b-a for a,b in zip(v,rem)),size+1)
    rec(0,target,0)
    return dict(sorted(res.items()))
for p in (2,3,4,5):
    for m in range(1,{2:7,3:5,4:4,5:3}[p]+1):
        f=counts(p,m)
        chi=sum((-1)**(j-1)*c for j,c in f.items())
        print(p,m,f,"total",sum(f.values()),"chi~",chi,flush=True)
