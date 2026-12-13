# Independent check (Claude): carry-partition tensor constructions and small brute force.
import itertools, math
def tensor(m, r):
    M=1<<m; H=M>>1; L=H+r; full=M-1
    S=set()
    for x in range(1,L+1):
        for y in range(1,L+1):
            z=full-x-y
            if 1<=z<=L and (x&y)==0 and (x&z)==0 and (y&z)==0 and (x|y|z)==full:
                S.add((x,y,z))
    return S,L
def induced_matching_max(S,L,limit=None):
    # exact maximum induced matching (coordinate subrank) by branch and bound on small supports
    E=sorted(S); best=[0]
    def ok(chosen,e):
        X={c[0] for c in chosen}|{e[0]}; Y={c[1] for c in chosen}|{e[1]}; Z={c[2] for c in chosen}|{e[2]}
        if e[0] in {c[0] for c in chosen} or e[1] in {c[1] for c in chosen} or e[2] in {c[2] for c in chosen}: return False
        cnt=sum(1 for f in S if f[0] in X and f[1] in Y and f[2] in Z)
        return cnt==len(chosen)+1
    def rec(i,chosen):
        if len(chosen)+(len(E)-i)<=best[0]: return
        if len(chosen)>best[0]: best[0]=len(chosen)
        for j in range(i,len(E)):
            if ok(chosen,E[j]): rec(j+1,chosen+[E[j]])
    rec(0,[]); return best[0]
EXPECTED={(3,0):2,(4,0):3,(4,1):4,(5,0):3,(5,1):6}
for (m,r) in [(3,0),(4,0),(4,1),(5,0),(5,1)]:
    S,L=tensor(m,r)
    R=r+1; s=math.ceil(math.log2(R)) if R>1 else 0; h=m-1-s
    cond = (1<<(h-1))-1 >= 3*math.ceil(R/2)
    q = induced_matching_max(S,L) if len(S)<=200 else None
    assert q==EXPECTED[(m,r)], (m,r,q)
    print(f"m={m} r={r} n={(1<<m)+(1<<(m-1))+r} terms={len(S)} cond={cond} 3R={3*R} Qc_bruteforce={q}")
# square amplification m=5 r=0
m=5; S,L=tensor(m,0); H=1<<(m-1); q=H-2
Xs=[(H,i) for i in range(1,q+1)]; Ys=[(j,H) for j in range(1,q+1)]; Zs=[(H-1-k,H-1-k) for k in range(1,q+1)]
cnt=sum(1 for x in Xs for y in Ys for z in Zs if (x[0],y[0],z[0]) in S and (x[1],y[1],z[1]) in S)
diag=sum(1 for k in range(q) if (Xs[k][0],Ys[k][0],Zs[k][0]) in S and (Xs[k][1],Ys[k][1],Zs[k][1]) in S)
assert cnt==diag==q
print("square m=5: q=",q,"nonzero=",cnt,"diagonal=",diag)
b=q/2; print("asymptotic 3 b^(2/3) =",3*b**(2/3), " vs 2^{h(1/3)} q^{2/3} =", 2**(-(1/3)*math.log2(1/3)-(2/3)*math.log2(2/3))*q**(2/3))
assert abs(3*b**(2/3) - 2**(-(1/3)*math.log2(1/3)-(2/3)*math.log2(2/3))*q**(2/3))<1e-9
print("all checks passed")
