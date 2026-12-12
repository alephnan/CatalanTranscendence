"""Exact test of the prime-ratio intervals in proof.md. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, lcm, isqrt, log, fsum

BANDS = [(Q(a,b), Q(c,d)) for a,b,c,d in (
    (128,63,106,51), (128,61,67,31), (59,27,11,5), (29,13,59,26),
    (67,29,59,25), (128,53,32,13), (5,2,61,23), (8,3,11,4),
    (58,21,59,21), (29,10,59,20),
    (64,21,53,17), (16,5,128,39), (10,3,58,17), (59,17,29,8),
    (11,3,59,16), (67,18,4,1), (128,31,30,7), (128,29,32,7),
    (75,16,64,13), (5,1,58,11), (59,11,11,2), (67,12,59,10),
    (73,12,25,4), (32,5,61,9), (64,9,53,7), (8,1,146,17),
    (150,17,128,13), (10,1,11,1), (67,6,59,5), (146,11,150,11),
    (128,9,106,7), (128,7,64,3), (53,2,59,2))]
BORDERS = [22,78,70,9]


# Integer row reduction over Q. An empty row space is ().
def primitive(v):
    g = gcd(*v)
    if not g:
        return ()
    if next(x for x in v if x)<0:
        g = -g
    return tuple(x//g for x in v)


def integer_row(row):
    d = lcm(*(x.denominator for x in row))
    return primitive(tuple(int(d*x) for x in row))


def pivot(y):
    return next(i for i,x in enumerate(y) if x)


def eliminate(x,y,i):
    if not x[i]:
        return x
    return primitive(tuple(y[i]*a-x[i]*b for a,b in zip(x,y)))


def add(rows, extra):
    for v in extra:
        if not v:
            continue
        for y in rows:
            v = eliminate(v,y,pivot(y))
            if not v:
                break
        if v:
            i = pivot(v)
            rows = tuple(sorted([eliminate(x,v,i) for x in rows]+[v],
                                key=pivot))
    return rows


def basis(rows):
    return add((),[integer_row(x) for x in rows])


def null(rows,n):
    reduced = basis(rows)
    piv = [pivot(v) for v in reduced]
    out = []
    for j in range(n):
        if j not in piv:
            v = [0]*n
            v[j] = 1
            for r,i in zip(reduced,piv):
                v[i] = Q(-r[j],r[i])
            out.append(integer_row(v))
    return tuple(out)


def eye(n):
    return [tuple(int(i==j) for j in range(n)) for i in range(n)]


def dot(a,b):
    assert len(a)==len(b)
    return sum(u*v for u,v in zip(a,b))


# Raw entries (P1)–(P2), including M^0(-1,j).
def c(i):
    return Q(comb(i,i//2),1<<i) if i>=0 and not i%2 else Q(0)


def moment(i):
    return 2/((i+1)*c(i)) if i>=0 and not i%2 else Q(0)


@lru_cache(None)
def M(i,j):
    if i<0:
        assert i==-1
        return M(0,j+1)
    if i and j:
        return M(i-1,j-1)-moment(i-1)/j
    if i>0:
        prev = (i-1)*M(i-2,0) if i>=2 else Q(0)
        return (prev+moment(i-2)+moment(i-1))/i
    if j>=2:
        return ((j-2)*M(0,j-2)+Q(2,j-1))/(j-1)
    return Q(0)


@lru_cache(None)
def Z(i,j):
    if i==j:
        return -sum(Q(1,k*k) for k in range(1,i+1))
    l,r = sorted([i,j])
    return sum(Q(1,k) for k in range(l+1,r+1))/(r-l)


@lru_cache(None)
def q_entry(i,j,L):
    return M(i-1,j)-Q(3,2)*sum(c(k-i)*Z(k,j) for k in range(i,L,2))


def factors(x):
    assert 2<x and x not in (3,6)
    return int(x<6),int(x<3)


# Column order: filtered moment labels, local row constraints,
# three endpoint evaluations. The last row introduces lambda in (R5).
@lru_cache(None)
def block(kind):
    lo,hi,L,b,m,n = kind
    assert 0<=lo<=L<=hi and 0<=b<L-n
    rows = []

    def make(raw,u,v,minus):
        if n:
            raw = [a-b for a,b in zip(raw,raw[1:])]
        return raw+u[:m]+v[:n]+[u[m],minus,v[n]]

    for i in range(lo,hi+1):
        d = [c(k-i) for k in range(L)]
        raw = [q_entry(i,j,L) for j in range(b,L)]
        v = [sum(d),sum(k*z for k,z in enumerate(d))]
        rows.append(make(raw,[1,i],v,(-1)**i))
    for i in range(L,hi):
        raw = [-Q(3,2)*Z(i,j) for j in range(b,L)]
        rows.append(make(raw,[0,0],[1,i],0))
    rows.append([-1]*(L-b-n)+[0]*(m+n+3))
    columns = list(zip(*rows))
    ker = null(columns[:-3],len(rows))
    assert len(ker)==len(rows)-(L-b+m)
    E = basis([[dot(v,x) for x in columns[-3:]]+[v[-1]] for v in ker])
    assert len(E)==len(ker)
    return E


def intervals(x):
    m,n = factors(x)
    points = sorted(set([Q(0),x]+[y%x for y in BORDERS]))
    out = []
    for a,b in zip(points,points[1:]):
        z = (a+b)/2
        kind = tuple(int(-((z-y)//x)) for y in BORDERS)+(m,n)
        out.append((b-a, kind))
    assert sum(w*len(block(k)) for w,k in out)==(2-m)*x+3
    return out


@lru_cache(None)
def subsets(s,dim):
    return tuple(combinations(range(dim),s))


# Contract the exterior vector v successively with the linear forms F.
def contract(v,s,F,dim):
    for y in F:
        w = dict.fromkeys(subsets(s-1,dim),0)
        for I,q in zip(subsets(s,dim),v):
            for j,i in enumerate(I):
                w[I[:j]+I[j+1:]] += (-1)**j*y[i]*q
        v = list(w.values())
        s -= 1
    return v


# Intersect E with lambda=0 and retain the first three coordinates.
@lru_cache(None)
def projection(kind):
    E = block(kind)
    v = next((x for x in E if x[-1]),None)
    assert (v is None)==(kind==(1,2,2,0,0,0))
    if v is None:
        return tuple(x[:-1] for x in E)
    return basis([[v[-1]*b-x[-1]*a for a,b in zip(v[:-1],x[:-1])]
                  for x in E if x!=v])


@lru_cache(None)
def conditions(kind,s,sign,dim):
    Y = block(kind) if dim==4 else projection(kind)
    E = [(v[0],sign*v[1])+v[2:] for v in Y]
    forms = null(E,dim)
    out = []
    for k in range(1,min(len(E),s)+1):
        rows = []
        for F in combinations(forms,s-k+1):
            matrix = [contract(v,s,F,dim) for v in eye(len(subsets(s,dim)))]
            rows.extend(zip(*matrix))
        out.append(basis(rows))
    return tuple(out)


def costs(s,x,dim=4):
    m,n = factors(x)
    d = [x/2+3-m*x,x/2,3-n*x,x-3+n*x]
    return [sum(d[i] for i in I) for I in subsets(s,dim)]


def maximum(x,s,dim=4):
    # Each pair (system of forms, nonnegative weight) earns its
    # weight when every form vanishes on the same nonzero vector.
    n = len(subsets(s,dim))
    scores = {}
    for width,kind in intervals(x):
        for sign in [1,-1]:
            for test in conditions(kind,s,sign,dim):
                scores[test] = scores.get(test,0)+width/2
    cost = costs(s,x,dim)
    levels = sorted(set(cost))
    for lo,hi in zip(levels,levels[1:]):
        test = tuple(v for v,q in zip(eye(n),cost) if q>lo)
        scores[test] = scores.get(test,0)+hi-lo
    pool = {():-max(cost)}
    for rows,w in scores.items():
        updated = pool.copy()
        for R,z in pool.items():
            new = add(R,rows)
            if len(new)<n:
                updated[new] = max(updated.get(new,z+w),z+w)
        pool = updated
    return max(pool.values())


def crossings(l,r):
    pts = {l,r}
    for i,j in combinations(BORDERS+[0],2):
        for k in range(1,int(78/l)+1):
            x = Q(abs(i-j),k)
            if l<x<r:
                pts.add(x)
    for s in range(1,4):
        a,b = costs(s,l),costs(s,r)
        for i,j in combinations(range(len(a)),2):
            u,v = a[i]-a[j], b[i]-b[j]
            if u*v<0:
                pts.add((u*r-v*l)/(u-v))
    return sorted(pts)


def certificate():
    width = Q(0)
    all_kinds = set()
    for left,right in BANDS:
        assert 2<left<right<Q(81,2) and factors(left)==factors(right)
        pts = crossings(left,right)
        maxes = []
        for x in pts:
            all_kinds.update(k for w,k in intervals(x))
            maxes.append([maximum(x,s) for s in range(1,4)])
        for a,b in zip(pts,pts[1:]):
            # Check the local ranks in every open chamber as well.
            all_kinds.update(k for w,k in intervals((a+b)/2))
        high = [max(y) for y in zip(*maxes)]
        assert all(u<=0 for u in high)
        width += right-left
        print(f'{left}..{right}: vertices={len(pts)}, maxima',
              *map(str,high))
    assert all(r<s for (_,r),(s,_) in zip(BANDS,BANDS[1:]))
    assert width==Q(86811680099425273,6142851138223800)
    print(f'block types={len(all_kinds)}, width={width}, twice={2*width}')


def paired_certificate():
    pts = crossings(Q(59,2),Q(39))
    scores = []
    types = set()
    for x in pts:
        types.update(k for w,k in intervals(x))
        offset = x+6-sum(w*len(projection(k)) for w,k in intervals(x))
        scores.append([offset]+[offset+maximum(x,s,3) for s in (1,2)])
    for a,b in zip(pts,pts[1:]):
        for w,k in intervals((a+b)/2):
            projection(k)
            types.add(k)
    high = [max(v) for v in zip(*scores)]
    assert all(q<=0 for q in high)
    print(f'paired 59/2..39: vertices={len(pts)}, types={len(types)}, maxima',
          *map(str,high))


def raw_check(p):
    # Exact rational monomial entries on the square 0 <= i,j < p^2/4.
    def reduce_at(z):
        assert z.denominator%p
        return z.numerator*pow(z.denominator,-1,p)%p

    e = (p-1)//2
    H = (p*p-1)//4
    for i in range(H):
        for j in range(H):
            J,l = divmod(j,p)
            I = (i-l)//p
            r = (j-i-1)%p
            coeff = 0 if r%2 else (-1)**(r//2)*comb(e,r//2)
            assert reduce_at(p*p*M(i,j))==reduce_at(coeff*M(I,J))
            z = Z(i//p,J) if i%p==l else 0
            assert reduce_at(p*p*Z(i,j))==reduce_at(z)
    print(f'p={p}, H={H}, checked pairs={H*H}')


def rates(N):
    end = 39*N
    prime = bytearray(b'\1')*end
    for i in range(2,isqrt(end-1)+1):
        if prime[i]:
            prime[i*i:end:i]=bytes(1+(end-1-i*i)//i)
    pool = [p for l,r in BANDS
            for p in range(-((-l*N)//1),1+r*N//1) if prime[p]]
    rate = 2*fsum(log(p) for p in pool)/N
    extra = [p for p in range(59*N//2+1,end) if prime[p]]
    full = fsum(log(p) for p in extra)/N
    prefix = fsum(log(p) for p in extra if 2*p<69*N-125-isqrt(N))/N
    print(f'N={N}, primes={len(pool)}, log Gamma/N={rate:.6f},',
          f'paired={full:.6f}, prefix={prefix:.6f}')


if __name__=='__main__':
    certificate()
    paired_certificate()
    for p in (13,19,23):
        raw_check(p)
    for N in (4096,16384,65536):
        rates(N)
