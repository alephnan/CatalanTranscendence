# Certified enclosures and finite exclusions

This track serves the transcendence question by certifying individual nonzero values $P(G)$ and challenging candidate algebraic relations. Its certificates also feed the nonvanishing requirement in the [resultant criterion](../determinants/README.md). The track owns `approaches/enclosures/`. The shared primitive is maintained in [shared/catalan.py](../../shared/catalan.py).

## ENC-0001 � A rational interval for every shifted tail

**Proved here.** Fix integers $k,N\ge0$, put $a=2k+1$, and write

$$u_k=\sum_{j=0}^\infty \frac{(-1)^j}{(a+2j)^2}
=\int_0^1 \frac{x^{a-1}(-\log x)}{1+x^2}\,dx.$$

In particular $u_0=G$. To justify the integral, expand the finite geometric sum for $1/(1+x^2)$. After $m$ terms the integrated absolute remainder is at most $\int_0^1 x^{a+2m-1}(-\log x)\,dx=(a+2m)^{-2}$, which tends to zero.

Let $J_n=\int_0^1x^{a-1}(1-x^2)^n\,dx$ and let $I_n$ be the same integral with the extra factor $-\log x$. Both are positive. For $J_0=1/a$, $I_0=1/a^2$, $n\ge1$ and $f_n=2n/(a+2n)$ we have

$$J_n=f_nJ_{n-1},\qquad I_n=f_n\left(I_{n-1}+\frac{J_{n-1}}{a+2n}\right).$$

Integration by parts gives $aJ_n=2n(J_{n-1}-J_n)$. Expanding the binomial shows that $J_n$ is a finite sum of terms $(-1)^j\binom nj/(a+2j)$ and $I_n=-dJ_n/da$. Differentiating the rational recurrence gives the second formula. These recurrences compute each pair in a constant number of rational operations.

Set $T_N=\sum_{n=0}^{N-1} I_n/2^{n+1}$, with the empty sum equal to zero. Then

$$L_N=T_N+\frac{I_N}{2^{N+1}} < u_k < T_N+\frac{I_N}{2^N}=U_N,\qquad
U_N-L_N \le \frac{1}{a^2\,2^{N+1}}.$$

Indeed, with $r=(1-x^2)/2$, the exact geometric remainder in $1/(1+x^2)=\frac12\sum_{n=0}^{N-1}r^n+r^N/(1+x^2)$ is positive. On $0<x<1$ its final factor $1/(1+x^2)$ lies strictly between $1/2$ and $1$. Integration gives the two endpoints. The width bound uses $I_N\le I_0$. All inputs to the recurrence and both endpoints are rational.

For $k=0,N=64$, rounding the lower endpoint down and the upper endpoint up gives

$$0.9159655941772190150455 < G < 0.9159655941772190150547.$$

The tests compare against direct binomial sums and the original alternating series. They also check that the two independently enclosed sides of $u_{k+1}=1/(2k+1)^2-u_k$ intersect for $0\le k<55$. Test cases illustrate the general proof above. [Shared tests](../../shared/tests/test_catalan.py)

## ENC-0002 � Fixed-degree experiment

**Finite certificate on MSI, 2026-11-22.** The interval Horner step multiplies two closed intervals by taking the smallest and largest of the four endpoint products, then adds the next coefficient. Induction puts $P(G)$ in the final interval. A strictly positive lower endpoint or strictly negative upper endpoint certifies nonvanishing. An interval containing zero is recorded as unresolved.

Run from the project root with Python 3.10 or later.

~~~powershell
python -B -m approaches.enclosures.scan --terms 64 --height 10
~~~

We enumerated $P(X)=a+bX+cX^2$ with $|a|,|b|\le10$, $1\le c\le10$ and $\gcd(a,b,c)=1$. The leading sign and content give one representative per primitive polynomial up to sign. All **3,617 of 3,617** had a sign certificate. As a count check, start with $10\cdot21^2$ and use inclusion-exclusion for the primes $2,3,5,7$ dividing all three coefficients.

The witness with the smallest certified upper bound on $\|P\|_1|P(G)|$ was $(X-1)^2$. Its coefficient norm is 4 and its score lies strictly between 0.02824712 and 0.02824713. The output records full rational bounds. Height 10 leaves every higher shell open. A finite nonzero score supplies no sequence tending to zero. [Exact output](output/ENC-0002.txt) � [Experiment](scan.py) � [Track tests](tests/test_scan.py)

The next computational contribution should test a named family from another track, reporting primitive coefficients, degree, norm, a sign-separated interval and a score upper bound for every witness. Preserve the inputs to any inconclusive test.
