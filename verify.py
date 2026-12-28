"""Independent finite reduction of the scalar induction, with no truncation in k.
Run with standard Python 3.10+ without -O. No manuscript modules imported.
"""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Enable assertions")

def review(w):
    a=(w+1)/w
    b=3*a/2
    z=Q(11,12)
    # Construct by increments, including the transition from size 2 to 3.
    d=[Q(0)]
    for j in range(1,4):
        d.append(a*d[-1]+a**(j-1)/w)
    for j in range(4,7):
        d.append(b*d[-1])
    assert d[3]==b*d[2] and all(d[j+1]>=b*d[j] for j in range(6))
    M=w-sum(d[:3])
    assert w>1 and b>1 and M>d[3] and M*(b-1)>d[3]
    # Avoidance estimate for independent sets, calculated from two moves.
    nonadj1=d[3]/M
    nonadj2=a*nonadj1+d[4]/M
    Y=nonadj1+nonadj2
    assert 0<Y<w-M and min(M,w-Y)>0
    print('W =',w,'M =',M,'Y =',Y)
    gaps=[]
    for k in (1,2,3,4):
        ratios=[]
        for m in range(4):
            for i in range(min(m,k-1)+1):
                h=k-1-i
                ell=m+h
                # If v enters T, bound the telescoping increment at m+j by d[3+j].
                hit=a**i*(1+sum(d[3:3+h])/M)/w
                # Otherwise split only by presence of an edge in N.
                for edge in (False,True):
                    if edge and m<2: continue
                    denominator=w-Y if m==3 and not edge else M
                    miss=a**i*d[ell]/denominator
                    if edge and ell>=4: miss*=z
                    for branch,r in [('miss',miss),('hit',hit)]:
                        if branch=='hit' and m==0: continue
                        bound=(a*d[k-1]+r)/d[k]
                        target=z if i>=1 and k==4 else Q(1)
                        assert bound<=target,(k,m,i,edge,branch,bound,target)
                        ratios.append(bound/target)
                        if bound<target:
                            gaps.append((1-bound/target,k,m,i,edge,branch))
                        if k==4:
                            # For k>=4 ell>=3. For ell=3 the saving can only improve.
                            assert ell>=3 and d[4]==b*d[3]
                            assert (b-1)*(1+sum(d[3:3+h])/M)>=d[3+h]/M
        print('k',k,'branches',len(ratios),'max relative load',max(ratios))
    print('Smallest strictly positive relative gap and case',min(gaps))
    print('Denominator gap',w-Y-3*b*b,'~',float(w-Y-3*b*b))

def gap(w):
    # Equivalent sign after clearing the positive denominator 4 w^2 (w^3-3w-2).
    return (4*w**3-27*(w+1)**2)*(w**3-3*w-2)-6*(7*w+5)*(w+1)**2
review(Q('8.61'))
review(Q('8.60905'))
low,high=Q('8.609'),Q('8.60905')
assert gap(low)<0<gap(high)
for _ in range(42):
    mid=(low+high)/2
    if gap(mid)<0: low=mid
    else: high=mid
print('Exact enclosure of crossover:',low,high)
print('Approximation',float(mid))

