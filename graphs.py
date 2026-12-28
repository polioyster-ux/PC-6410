"""Independent integer check via inclusion-exclusion over edges."""
from itertools import combinations
from collections import Counter
if not __debug__: raise RuntimeError('Assertions required')
def terms(V,edges):
    counts=Counter()
    for mask in range(1<<len(edges)):
        blocks=[i for i in V]
        for j,(a,b) in enumerate(edges):
            if mask>>j&1:
                u=next(c for c in blocks if c&a)
                v=next(c for c in blocks if c&b)
                if u!=v:
                    blocks.remove(u)
                    blocks.remove(v)
                    blocks.append(u|v)
        counts[tuple(sorted(blocks))]+=(-1)**mask.bit_count()
    return [(b,t) for b,t in counts.items() if t]
def test(n,edges):
    V=[1<<i for i in range(n)]
    N={x:sum(b for a,b in edges if a==x)+sum(a for a,b in edges if b==x) for x in V}
    graphs={x:terms([a for a in V if a!=x],[(a,b) for a,b in edges if x not in (a,b)]) for x in [0]+V}
    for q in range(n+1,2*n+3):
        B,D={},{}
        for x,termsx in graphs.items():
            for S in range(1<<n):
                if S&x:continue
                B[x,S]=0
                for v in V:D[x,S,v]=0
                for blocks,t in termsx:
                    hit=[b for b in blocks if b&S]
                    weight=t*(q-1)**len(hit)*q**(len(blocks)-len(hit))
                    B[x,S]+=weight
                    # A free component has zero centered difference.
                    union=sum(hit)
                    for v in V:
                        if v&union:D[x,S,v]+=weight
        for x in V:
            assert B[0,0]==q*B[x,N[x]]
            for v in V:
                if x==v:continue
                E=sum(t*q**(len(b)-int(not any(c&x and c&v for c in b))) for b,t in graphs[0])
                assert q*E-B[0,0]==-q*D[x,N[x],v]
            for S in range(1<<n):
                if not x&S:continue
                L=S^x
                T=L|N[x]
                assert q*B[0,S]==(q-1)*B[0,L]+D[0,L,x]
                assert B[0,S]==B[0,L]-B[x,T]
                for v in V:
                    if v!=x:assert D[0,S,v]==D[0,L,v]-D[x,T,v]
for n in range(2,6):
    pairs=list(combinations([1<<j for j in range(n)],2))
    for mask in range(1<<len(pairs)):
        test(n,[e for j,e in enumerate(pairs) if mask>>j&1])
    print(n,1<<len(pairs),'graphs, all x, S, v and',n+2,'values PASS',flush=True)
# x=0, S={0,4,5}, N={1,2,3}, v=6. Both hard branches with l=5.
for extra in [[],[(1,2)]]:
    pairs=[(0,1),(0,2),(0,3),(1,4),(2,5),(3,6),(4,6),(5,6)]+extra
    test(7,[(1<<i,1<<j) for i,j in pairs])
    print("order 7, edge within N:",bool(extra),"PASS")
