#!/usr/bin/env python3
"""Earlier private triangle residual replay, reproduced and extended (stdlib)."""
from fractions import Fraction as F
from math import comb, isqrt


def log_small(x):
    t = (x - 1) / (x + 1)
    lo = 2 * sum(t**(2*j+1) / (2*j+1) for j in range(48))
    hi = lo + 2 * t**97 / (97 * (1-t*t))
    return lo, hi


def scale(x, interval):
    a, b = (x*u for u in interval)
    return min(a,b), max(a,b)


def add(*intervals):
    return sum(l for l,_ in intervals), sum(u for _,u in intervals)


def log_interval(x):
    x = F(x)
    if x < 1:
        return scale(-1, log_interval(1/x))
    c = 0
    while x >= 2:
        x /= 2
        c += 1
    return add(log_small(x), scale(c, log_small(F(2))))


def W_F(x):
    if not x:
        return F(0),F(0)
    return add(scale(x*x/2, log_interval(x)), (-3*x*x/4, -3*x*x/4))


def rate(a):
    beta = add(W_F(2*a+2), scale(-1,W_F(2*a+1)), scale(-1,W_F(a+2)),
               W_F(a), W_F(F(1)))
    return add((F(4),F(4)), scale(-1-a,log_interval(4)), beta,
               scale(a*(a+1)/(a+2),log_interval(F(3,4))))


def curvature_gain(a):
    return scale(a*(a+1)**2/(a+2)**3,
                 add(log_interval(F(4,3)), (-F(1,4), -F(1,4))))


def check_rate():
    br = rate(F(57,8))
    assert br[0] > F('0.00017739')
    assert curvature_gain(F(57,8))[0] > F('0.02332747')
    endpoint = rate(F(719,100))
    assert endpoint[0] > F('-0.02181696')
    old = rate(F(8))
    assert F('-0.294188924624') < old[0] < old[1] < F('-0.294188924623')
    needed = scale(-F(1,4), add(old, curvature_gain(F(8))))
    assert F('0.067442735418') < needed[0] < needed[1] < F('0.067442735419')
    assert F(2,25)*F(7,8) > needed[1]


def raw(n,p):
    """Original factorial recurrence modulo p^3, no reflected coefficient formulas."""
    last, modulus = 18*n-2, p**3
    fac = [1]*(4*last+4)
    for j in range(1,len(fac)):
        fac[j] = fac[j-1]*(j if j%p else j//p) % modulus
    const,slope,u = [],[],0
    for m in range(last+1):
        v = 2*m//p - 2*(m//p)
        denom = pow(4,m,modulus)*fac[m]**2 % modulus
        b = fac[2*m]*pow(denom,-1,modulus)*p**v % modulus
        const.append(u*b % modulus)
        slope.append(b)
        if m == last:
            break
        v = 2+2*m//p+2*(m//p)-(4*m+3)//p
        assert v >= 0
        if v < 3:
            d = (p**v * pow(16,m,modulus)*fac[2*m]*fac[m]**2
                 *(6*m+5)*pow(fac[4*m+3],-1,modulus))
            u = (u-d) % modulus
    w = [(-1)**j*comb(8*n,j)%modulus for j in range(8*n+1)]
    a_rows,b_rows = [],[]
    for m in range(8*n,10*n-1):
        a = sum(v*t for v,t in zip(w,const[m:m+8*n+1])) % modulus
        b = sum(v*t for v,t in zip(w,slope[m:m+8*n+1])) % modulus
        assert a%p == b%p == 0
        a_rows.append(a//p)
        b_rows.append(b//p)
    return a_rows,b_rows


def reflected(n,p):
    """Coefficients of two universal power series, then a common small difference."""
    N = (p-1)//2
    e = (16*n-p+1)//2
    K = p-1-8*n
    qmin = p-10*n+1
    assert K == N-e and 0 <= e-1 <= qmin <= K < N
    eps = (-1)**N
    fac = [1]*(4*K+1)
    for j in range(1,len(fac)):
        fac[j] = fac[j-1]*j % p

    E, H, partial = [], [], 0
    for j in range(K+1):
        partial = (partial + (6*j+1)*fac[4*j]
                   * pow(pow(16,j,p)*fac[2*j+1]*fac[j]**2%p, -1,p)) % p
        E.append(pow(4,j,p)*fac[j]**2*pow(fac[2*j+1],-1,p)*partial % p)
        H.append((6*j+1)*fac[4*j]
                 *pow(2*(2*j+1)*pow(4,j,p)*fac[2*j]**2%p,-1,p) % p)
    sqrt,inv_sqrt = [1],[1]
    for j in range(1,K+1):
        sqrt.append(sqrt[-1]*(2*j-3)*pow(2*j,-1,p)%p)
        inv_sqrt.append(inv_sqrt[-1]*(2*j-1)*pow(2*j,-1,p)%p)
    Fn = [sum(E[j]*sqrt[i-j] for j in range(i+1))%p for i in range(K+1)]
    J = [2*pow(2*i+1,-1,p)%p for i in range(K+1)]
    assert Fn == [J[i]*sum(H[j]*inv_sqrt[i-j] for j in range(i+1))%p
                  for i in range(K+1)]
    w = [(-1)**j*comb(e-1,j)%p for j in range(e)]
    a_rows,b_rows = [],[]
    for q in range(K,qmin-1,-1):
        jv = sum(v*J[q-j] for j,v in enumerate(w)) % p
        fv = sum(v*Fn[q-j] for j,v in enumerate(w)) % p
        a_rows.append((5*pow(24,-1,p)*jv-pow(6,-1,p)*fv) % p)
        b_rows.append(-eps*pow(4,-1,p)*jv % p)
    return a_rows,b_rows


def determinant(values,n,p):
    """Full row and column pivoting on units modulo p^2."""
    mod=p*p
    mat=[values[i:i+n] for i in range(n)]
    det=1
    for j in range(n):
        pivot=next(((i,k) for i in range(j,n) for k in range(j,n) if mat[i][k]%p),None)
        if pivot is None:
            if j==n-1:
                return det*mat[j][j] % mod
            return 0  # Remaining dimension >= 2, entries all multiples of p.
        i,k = pivot
        if i!=j:
            mat[j],mat[i]=mat[i],mat[j]
            det=-det
        if k!=j:
            for row in mat:
                row[j],row[k]=row[k],row[j]
            det=-det
        unit=mat[j][j]
        inv=pow(unit,-1,mod)
        det=det*unit%mod
        for i in range(j+1,n):
            c=mat[i][j]*inv%mod
            for k in range(j+1,n):
                mat[i][k]=(mat[i][k]-c*mat[j][k])%mod
    return det


def prime(x):
    return all(x%d for d in range(2,isqrt(x)+1))


def check(n,p):
    a,b=raw(n,p)
    aa,bb=reflected(n,p)
    assert [v%p for v in a]==aa and [v%p for v in b]==bb, (n,p)
    return a,b


def main():
    if not __debug__:
        raise RuntimeError("Run without -O; assertions are part of the replay.")
    check_rate()
    print("PASS: exact rational log bounds, diagonal 719/100 margin, and adjusted slope-eight target.")
    count=0
    for n in range(1,31):
        for p in range(4*(18*n-2)//5+1,16*n):
            if prime(p):
                check(n,p)
                count+=1
    print("PASS: exact entry comparisons in",count,"crossed-band pencils (1 <= n <= 30).")
    n,p=89,1381
    a,b=check(n,p)
    da,db=determinant(a,n,p),determinant(b,n,p)
    quotient=da*pow(db,-1,p*p)%(p*p)
    assert (da,db,quotient)==(950128,1149864,1208375)
    assert da%p==0 and da!=0 and db%p!=0
    # Evaluate the original divided matrix at Y=p. Mod p^2 its difference
    # from Y=0 isolates the linear coefficient, including normalization.
    shifted=determinant([(x+p*y)%(p*p) for x,y in zip(a,b)],n,p)
    deriv=(shifted-da)//p*pow(db,-1,p)%p
    assert (shifted-da)%p==0 and (shifted,deriv)==(1887827,1263)
    print("PASS: singular (89,1381): monic constant 1208375 mod p^2, "
          "v_p(A)=177; monic linear coefficient 1263 mod p, order exactly 1.")


if __name__ == "__main__":
    main()
