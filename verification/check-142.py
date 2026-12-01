from fractions import Fraction
from math import comb
from random import Random
from collections import Counter
from functools import lru_cache
def prod(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def stable(a):
    d=len(a)-1
    w=(d+2)//2
    u=list(map(Fraction,a[::-2])); v=list(map(Fraction,a[-2::-2]))
    u += [0]*(w-len(u)); v += [0]*(w-len(v))
    for _ in range(d):
        if v[0]<=0: return False
        u,v=v,[u[j+1]-u[0]*v[j+1]/v[0] for j in range(w-1)]+[0]
    return True

def trim(f):
    while f and f[-1]==0:f.pop()
    return f

def remainder(a,b):
    a=list(map(Fraction,a))
    while len(a)>=len(b):
        c=a[-1]/b[-1]
        k=len(a)-len(b)
        for i,x in enumerate(b):a[k+i]-=c*x
        trim(a)
    return a

def sign_changes(values):
    signed=[x>0 for x in values if x]
    return sum(x!=y for x,y in zip(signed,signed[1:]))

def all_negative(f):
    # The Sturm chain counts distinct roots. Its final gcd contains
    # every repeated root with multiplicity one less.
    f=list(map(Fraction,f))
    while len(f)>1:
        seq=[f,[i*x for i,x in enumerate(f) if i]]
        while True:
            rem=remainder(*seq[-2:])
            if not rem:break
            seq.append([-x for x in rem])
        infinity=sign_changes(v[-1]*(-1)**(len(v)-1) for v in seq)
        zero=sign_changes(v[0] for v in seq)
        g=seq[-1]
        if f[0]==0 or infinity-zero !=len(f)-len(g):return False
        f=g
    return True

def quasi_odd(a):
    if stable(a):return True
    # All coefficients of all translated Hurwitz determinants are integers.
    # Their absolute coefficient sums are at most d! M^d by Leibniz,
    # where M bounds each entry's coefficient sum. At epsilon=1/(B+2)
    # the sign is therefore the sign of the first nonzero coefficient.
    from math import factorial,gcd
    d=len(a)-1
    m=max(sum(abs(a[j])*comb(j,i) for j in range(i,d+1)) for i in range(d+1))
    den=factorial(d)*m**d+2
    shifted=[sum(a[j]*comb(j,i)*den**(d+i-j) for j in range(i,d+1)) for i in range(d+1)]
    def normalize(row):
        g=0
        for x in row:g=gcd(g,x)
        return [x//(g or 1) for x in row]
    w=(d+2)//2
    u=normalize(shifted[::-2]);v=normalize(shifted[-2::-2])
    u += [0]*(w-len(u));v += [0]*(w-len(v))
    for _ in range(d):
        if v[0]<=0:return False
        u,v=v,normalize([u[j+1]*v[0]-u[0]*v[j+1] for j in range(w-1)]+[0])
    return True

@lru_cache(None)
def tests(b):
    n=len(b)-1
    for k in range(2,n+1):
        for m in range(n-k+1):
            d=k//2
            p=[comb(d,j)*b[m+2*j] for j in range(d+1)]
            if k%2==0:
                if not all_negative(p):return False
            else:
                a=[p[j//2] if j%2==0 else comb(d,j//2)*b[m+j] for j in range(k+1)]
                if not quasi_odd(a): return False
    return True

rng=Random(4566)
def stable_poly(n):
    p=[1]
    while n:
        if n==1 or rng.randrange(4)==0:
            q=[rng.randint(1,11),rng.randint(1,7)]
        else:
            q=[rng.randint(1,31),rng.randint(1,11),rng.randint(1,9)]
        p=prod(p,q)
        n-=len(q)-1
    assert stable(p)
    return p

count=Counter()
for n in range(2,11):
    candidates=[stable_poly(n) for _ in range(6)]
    # Parity-coincident boundary candidates and separated logarithmic weights.
    candidates += [
        [comb((n+1)//2,i//2) for i in range(n+1)],
        [2**(n*n-i*i) for i in range(n+1)],
        [2**(n*n-(i//2)**2) for i in range(n+1)],
        [1]*(n+1),
        [1,1,1,4]+[1]*max(0,n-3) if n>=3 else [1,1,1],
    ]
    for b in candidates:
        if not tests(tuple(b)):
            count['rejected_vectors']+=1
            continue
        count['admitted_vectors']+=1
        if not stable(b): count['admitted_nonstable_vectors']+=1
        for s in range(1,n+1):
            for _ in range(12):
                p=stable_poly(s)
                assert stable([a*c for a,c in zip(p,b)]), (p,b)
                count['exact_output_tests']+=1
assert count['admitted_nonstable_vectors']>0
assert count["rejected_vectors"]==8
print(dict(count))
