"""Optional rational checks for the paper. Python 3.10+, no dependencies."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Run without -O")
W = Q('8.60905')
a = 1+1/W
B = 3*a/2
eta = Q(11,12)
def e(k):
    if k < 3:
        return (0, 1/W, 2*a/W)[k]
    return 3*a*a/W*B**(k-3)
X = e(1)+e(2)
M = W-X
Y = (1+a+B)*e(3)/M

assert Q('1.116') < a < Q('1.11616') and B < Q('1.67424')
assert X < Q('.376') and M > Q('8.233')
assert e(3)<Q('.43413') and e(4)<Q('.727') and e(5)<Q('1.217')
assert M==(W**3-3*W-2)/W**2
assert Y==3*(7*W+5)*(W+1)**2/(2*W**2*(W**3-3*W-2))
assert Y==Q(783160200000000,3918677152165741)<Q('.200')
assert 3*B**2<Q('8.410') and 3*B**2<W-Y
assert W-Y-3*B**2==Q(450685274416121,78373543043314820000)>0
assert eta*3*B**2<M and 2*B**2<3*M/4
assert B>1 and a/B==Q(2,3) and 1/B<Q(2,3)
assert e(3)<M*(B-1)
assert M-e(3)>0
assert e(3)/M<1/W and max(e(4),a*e(3))/M<a/W
assert 2*e(4)/9 == a**3/W
assert Q(2,3)+Q(1,4)==eta
def F(h):
    return 1+e(3)*(B**h-1)/(M*(B-1))
for h,bound in enumerate(('1.053','1.142','1.289'),1):
    assert F(h)<Q(bound)<Q('1.116')**h
    assert (1+sum(map(Q,('.43413','.727','1.217')[:h]))/Q('8.233')) < Q(bound)
for name,value in [('M',M), ('Y',Y), ('3B^2',3*B**2), ('W-Y-3B^2',W-Y-3*B**2)]:
    print(name,value,'~',float(value))
print('All scalar checks passed')
# Redundant stress test: direct triangle bounds by case, no angular sampling.
for k in range(1,81):
    for m in range(4):
        for i in range(min(m,k-1)+1):
            h=k-1-i
            l=h+m
            for edge in (False,True):
                if edge and m<2: continue
                den=M if edge else W-Y
                if m<3: den=M
                outside=e(l)*(eta if edge and l>=4 else 1)/den
                inside=(1+sum(e(j) for j in range(m,l))/M)/W
                second=a**i*max(outside,inside)
                assert a*e(k-1)+second<=e(k), (k,m,i,edge)
                if i and k>=4:
                    assert a*e(k-1)+second<=eta*e(k)
print('Supplementary case checks through k=80 passed')
