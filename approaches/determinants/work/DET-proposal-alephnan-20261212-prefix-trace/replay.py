"""Raw leading and secondary digit checks, pure and filtered matrices."""
from fractions import Fraction as Q
from math import comb, isqrt, lcm, log, fsum


def raw(N):
    H, L = 78*N, 70*N
    mul = 2**(2*H) * lcm(*range(1, H+1))**3
    def scaled(x):
        a, r = divmod(mul, x.denominator)
        assert not r
        return a*x.numerator
    m = [Q(2 << i, (i+1)*comb(i, i//2)) if i%2 == 0 else Q(0) for i in range(H)]
    M = [[Q(0)]*L for _ in range(H)]
    M[1][0] = m[0]
    for i in range(2, H):
        M[i][0] = ((i-1)*M[i-2][0] + m[i-2] + m[i-1])/i
    for j in range(2, L):
        M[0][j] = ((j-2)*M[0][j-2] + Q(2, j-1))/(j-1)
    for i in range(1, H):
        for j in range(1, L):
            M[i][j] = M[i-1][j-1] - m[i-1]/j
    h1, h2 = [Q(0)], [Q(0)]
    for i in range(1,H):
        h1.append(h1[-1] + Q(1,i))
        h2.append(h2[-1] + Q(1,i*i))
    Z = [[scaled((h1[i]-h1[j])/(i-j) if i != j else -h2[i])
          for j in range(L)] for i in range(H)]
    M = [[scaled(z) for z in row] for row in M]
    return mul, M, Z


def check(N,p,tables):
    H, L, lo = 78*N, 70*N, 22*N
    mul, M, Z = tables
    unit = mul//(p**3)
    v = pow(unit,-1,p)
    def digit(x, shift=1):
        s, rem = divmod(x, p**shift)
        assert not rem
        return s*v%p
    e, eps = (p-1)//2, (-1)**((p-1)//2)
    E = [0]*(2*p+2)
    for j in range(e+1):
        E[2*j] = (-1)**j * comb(e,j) % p
    log = [0]+[pow(j,-1,p) for j in range(1,p)]
    A = [pow(i*E[i-1],-1,p) if i%2 else 0 for i in range(p)]
    EL = [sum(E[i-j]*log[j] for j in range(1,p) if j <= i)%p
          for i in range(2*p)]
    R = [(eps*A[j]-EL[p+j])%p for j in range(p)]
    assert R[0] == sum(log[1::2])%p
    for h in range(p+1):
        # t(1-t^2)R'-t^2 R=(1+t)E-1-t^p
        value = (h*R[h] if h<p else 0) - ((h-1)*R[h-2] if h>=2 else 0)
        assert (value-E[h]-E[h-1]+(h==0)+(h==p))%p == 0
    count = central = paired = 0
    for i in range(lo,H):
        for j in range(L):
            s = j%p
            if j<p:
                x = 2*eps*E[i-j-p] if i-j>=p else 0
                y = int(i==p+j)
            else:
                x = 2*E[s-i-1] if s>i else -2*eps*E[i-s-p] if i-s>=p else 0
                y = int(i==s)-int(i==p+s)
            assert digit(M[i][j]) == x%p
            assert digit(Z[i][j]) == y%p
            if H-p <= j < p:
                # Secondary digit of the central columns in (A2).
                sec = sum(E[i-p-l]*log[j-l] for l in range(i-p+1))
                assert digit(M[i][j],2) == -2*eps*sec%p
                inv = log[j+p-i] if i>=p else 0
                assert digit(Z[i][j],2) == -inv%p
                central += 1
        for l in range(9*N,min(22*N+1,L-p)):
            s=i-l
            x = -2*A[s] if s<p else 2*eps*(R[s-p]+EL[s-p])
            x -= 4*eps*sum(E[s+h-p]*log[h] for h in range(1,l+1) if s+h>=p)
            y = 0 if i==p+l else (1 if i>=p else -1)*log[s%p]
            assert digit(M[i][l]+M[i][p+l],2) == x%p,(N,p,i,l,x%p,digit(M[i][l]+M[i][p+l],2))
            if i>l:
                assert digit(Z[i][l]+Z[i][p+l],2) == y%p
            count+=1
    # Evaluate (L8) independently on S=t^s using both raw tables.
    poly = [(-1)**a*comb(e+1,a) for a in range(e+2)]
    for s in range(max(L-p,lo+1),H-p):
        for l in range(9*N,min(lo+1,L-p)):
            value = sum(c*(M[s-1+2*a][l]+M[s-1+2*a][p+l])
                        for a,c in enumerate(poly))
            twice = (2*value-3*(Z[s][l]+Z[s][p+l])
                     +4*(Z[p+s][l]+Z[p+s][p+l]))
            assert digit(twice,2) == -log[s-l]%p
            paired += 1
    return count, central, paired


def primes(N):
    return [p for p in range(39*N+1,70*N)
            if all(p%i for i in range(2,isqrt(p)+1))]



def filtered(N, tables):
    """Scaled constant matrix with the exact split basis."""
    _, M, Z = tables
    H, L, C, lo, h, b, n = 78*N, 70*N, 75*N, 22*N, 3*N, 9*N, 58*N
    def transform(a):
        for _ in range(h):
            a = [[x-y for x,y in zip(r,s)] for r,s in zip(a,a[1:])]
            a = [[x-y for x,y in zip(row,row[1:])] for row in a]
        return [row[b:b+n] for row in a]
    m, z = transform(M), transform(Z)
    assert all(x%2 == 0 for row in z for x in row)
    z = [[-3*x//2 for x in row] for row in z]
    B = []
    for i in range(lo,C):
        row = m[i]
        for k in range(i+1,L,2):
            j = k-i-1
            assert all(x%(1<<j)==0 for x in z[k])
            a = comb(j,j//2)
            row = [x+a*(y>>j) for x,y in zip(row,z[k])]
        B.append(row)
    B.extend(z[L:C])
    return B


def slope(N,p):
    """Slope modulo p from the exact binomial coefficients in (M1)."""
    n = 58*N
    u = [Q(comb(i,i//2),1<<i) if i%2==0 else Q(0) for i in range(69*N)]
    u = [x.numerator * pow(x.denominator,-1,p)%p for x in u]
    for _ in range(6*N):
        u = [u[0]]+[(x-y)%p for x,y in zip(u[1:],u)]
    return [[u[i-j] if i>=j else 0 for j in range(n)]
            for i in range(16*N,69*N)]+[[0]*n for _ in range(5*N)]


def rank(a,p):
    count = 0
    for j in range(len(a[0])):
        k = next((i for i in range(count,len(a)) if a[i][j]),None)
        if k is None:
            continue
        a[k],a[count] = a[count],a[k]
        u = pow(a[count][j],-1,p)
        for i in range(count+1,len(a)):
            t = a[i][j]*u%p
            if t:
                a[i] = [(x-t*y)%p for x,y in zip(a[i],a[count])]
        count += 1
    return count


def lift_check(N,p,B):
    """Two Smith layers on B followed by the residual slope rank."""
    n = 58*N
    m = p*p
    assert all(x%p == 0 for row in B for x in row)
    # The scale used for B has valuation 3, so B/p is p^2 times
    # the true matrix, up to a common unit.
    x = [[z//p%m for z in row] for row in B]
    y = slope(N,p)
    pivot = []
    for level in (0,1):
        for j in range(n):
            i = len(pivot)
            k = next((r for r in range(i,n) if x[r][j]%p),None)
            if k is None:
                continue
            pivot.append(j)
            x[i],x[k] = x[k],x[i]
            y[i],y[k] = y[k],y[i]
            u = pow(x[i][j],-1,m)
            x[i] = [(z*u)%m for z in x[i]]
            y[i] = [(z*u)%p for z in y[i]]
            for r in range(n):
                t = x[r][j]
                if r != i and t:
                    x[r] = [(a-t*b)%m for a,b in zip(x[r],x[i])]
                    if r>i:
                        y[r] = [(a-t*b)%p for a,b in zip(y[r],y[i])]
        if level==0:
            r0 = len(pivot)
            assert all(z%p == 0 for row in x[r0:] for z in row)
            x = [[z%p for z in row] for row in x[:r0]]+[
                [z//p for z in row] for row in x[r0:]]
            m = p
    r = len(pivot)
    assert all(x[i][j]==(i==h) for i in range(r) for h,j in enumerate(pivot))
    assert rank(y[r:],p) == n-r
    j0 = max(78*N-p,9*N)
    L = 70*N
    c = p-j0-3*N
    a = max(0,min(22*N+1,L-p)-9*N)
    f = max(0,min(9*N,78*N-p)-(L-p))
    assert (r0,r-r0) == (n-c-a,a+f)
    free = sorted(set(range(n))-set(pivot))
    active = set(free)
    for j in free:
        z = [0]*n
        z[j] = 1
        for i,k in enumerate(pivot):
            z[k] = (-x[i][j])%p
            if z[k]:
                active.add(k)
        phi = [0]*(9*N)+z
        for _ in range(3*N):
            phi = [(u-v)%p for u,v in zip(phi+[0],[0]+phi)]
        assert not any(phi[:j0]+phi[p:])
        for l in range(L-p,min(9*N,78*N-p)):
            assert sum(phi[t]*pow(t-l,-1,p) for t in range(j0,p))%p == 0
    assert active == set(range(j0-9*N,p-12*N))
    return r0,r-r0,n-r


def matrix_controls():
    for N in (1,2,3):
        tables = raw(N)
        B = filtered(N,tables)
        counts = [0,0,0]
        checks = [0,0,0]
        for p in primes(N):
            checks = [x+y for x,y in zip(checks,check(N,p,tables))]
            if 2*p>81*N+3:
                ranks = lift_check(N,p,B)
                counts = [x+y for x,y in zip(counts,ranks)]
        total = sum(2*p>81*N+3 for p in primes(N))
        print(f"N={N}: raw primes={len(primes(N))}, A3/A2/L8={checks}, "
              f"lift primes={total}, summed ranks={counts}")


def dyadic():
    """Independent initial recurrence and truncation checks for eta.md."""
    def order(q):
        a, b = abs(q.numerator), q.denominator
        assert a
        return (a & -a).bit_length() - (b & -b).bit_length()

    cut = 288
    d = [Q(4**j,(2*j+1)*comb(2*j,j)) for j in range(cut)]
    theta = sum(x/(4*j+2) for j,x in enumerate(d))
    square = sum(x*x for x in d)
    assert order(square+2*theta) == 2*cut-cut.bit_count()
    a, b = [Q(1)], [Q(0)]
    for m in range(1,65):
        def step(seq,rhs):
            last = seq[-2] if m>=2 else 0
            seq.append((rhs+(4-32*(m-1)**2)*seq[-1]
                        -256*(m-2)**2*last)/(m*m))
        step(a,0)
        step(b,1 if m==1 else 16 if m==2 else 0)
        assert a[m].denominator == 1
        assert lcm(*range(1,m+1))**2 % b[m].denominator == 0
        assert order(b[m]+theta*a[m]/2) == 8*m-6-2*(m-1).bit_count()
    print(f"Ramanujan cutoff={cut}, elliptic recurrence indices=1..64")



def rates(N):
    m = isqrt(N)
    stop = 69*N-m
    marks = bytearray(b'\1')*stop
    for i in range(2,isqrt(stop-1)+1):
        if marks[i]:
            marks[i*i:stop:i] = bytes(1+(stop-1-i*i)//i)
    pool = [p for p in range((81*N+3)//2+1, stop) if marks[p]]
    d = fsum(log(p) for p in pool)/N
    B0 = (156*N+1).bit_length()
    K = 2*B0+10
    bits = ((127*N+3)//4-m-4*K)
    s = bits*log(2)/N
    beta = 1/16+d+s
    first = 1/8+2*d+s
    second = 1/8+2*d+2*s
    print(f"N={N}, m={m}, primes={len(pool)}, D={d:.6f}, two={s:.6f}, "
          f"single={beta:.6f}, congruence={first:.6f}, zero={second:.6f}")


if __name__=='__main__':
    matrix_controls()
    dyadic()
    for N in (4096,16384,65536):
        rates(N)
