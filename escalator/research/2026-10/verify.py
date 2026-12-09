"""Enumerate boarding slots and check the stationary polynomial exactly."""
from fractions import Fraction as Q
from itertools import product


def check_finite():
    count=0
    for n in range(2,102,2):
        for u in range(n+1):
            v=n-u
            pooled=sum((j+1)//2 for j in range(1,n+1))
            split=sum(range(1,u+1))+sum(range(1,v+1))
            assert Q(split-pooled,n)==Q((u-v)**2,4*n)
            count+=1
    return count


def check_cubic():
    count=0
    for a,f,k,r in product([Q(j,8) for j in range(16)], [Q(j,10) for j in range(11)],
                           [Q(2,3),Q(17,5)], [Q(0),Q(3,2),Q(10)]):
        A,B=1-a*f,1-a*(1-f)
        if min(A,B)<=0:
            continue
        cleared=A*B*(f/A+(1-f)/B-k-2*f*r)
        cubic=2*r*a*a*f**3+(2*a+k*a*a-2*r*a*a)*f*f-(2*r*(1-a)+2*a+k*a*a)*f+1-k*(1-a)
        assert cleared==cubic
        count+=1
    return count


if __name__=='__main__':
    print(f'{check_finite()} finite crowd splits and {check_cubic()} exact cubic checks')
