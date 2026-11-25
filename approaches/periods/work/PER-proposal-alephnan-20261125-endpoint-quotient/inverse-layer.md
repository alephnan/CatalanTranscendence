# A sharp cost for one interior parameter power at any functional degree

Use the true source series \(F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2\), \(Y(z)=(z-1)/(z+1)\). The source change \(u=2z/(1+z)\) preserves order. Consider
\[
 P(y,X)=W(X)+y^b Q(X),\qquad 1\le b,\qquad W,Q\in\mathbb Z[X],\quad W\ne0.
\]
The exponent \(b\) may move, and there is **no restriction** on \(\deg Q\). Let \(r=\deg W\). Write \(\operatorname{cont}(W)>0\) for the gcd of all coefficients of the raw endpoint.

**Theorem 7.** Suppose \(P(Y(z),F(z))=O(z^M)\), \(M\to\infty\), \(r=o(M)\) and \(\log b=O(\log M)\). Then
\[
  \log\operatorname{cont}(W)\ge (4-o(1))M\log\frac{M}{r+1}.                 \tag{17}
\]
For any fixed \(b\ge1\) and prescribed nonzero primitive endpoint \(W_0\), the constant is sharp. There are such integral forms of contact at least \(M\) whose raw endpoint is \(C_M W_0\), whose high row has degree at most \(M-1\), and whose true centered logarithmic height is at most \((4+o(1))M\log M\). This includes every fixed primitive squarefree endpoint. In the sparse regime \(b\le n<M^2\) eventually, so the stated exponent condition is automatic. Corollary 6 allows arbitrary \(y^2Q(y,X)\); (17) treats the case of a *single* interior parameter power and permits every power of \(X\) in that row.

## An odd-prime leading coefficient of the inverse branch

Put \(h=F(z)-1\). Since \([z]h=-1/9\), the inverse \(Z(h)\in h\mathbb Q[[h]]\) exists. Define \(L_b(h)=Y(Z(h))^{-b}\). Matching is equivalent to
\[
                Q(1+h)+W(1+h)L_b(h)=O(h^M).                                \tag{18}
\]
For a prime \(p\ge5\), write \(a=(p-3)/2\), \(\ell=a+1\), and \(v=v_p\). For every \(s\ge1\),
\[
       v([h^s]L_b)\ge-2\lfloor(s-1)/a\rfloor.                               \tag{19}
\]
Indeed the coefficient of \(z^i\) in \(U(z)=(F(z)-1)/z\) is \((-1)^{i+1}/(2i+3)^2\). If \(p^e\mid 2i+3\), then \(i\ge(p^e-3)/2\ge ea\). For \(e\ge2\) the last inequality is strict. The series with valuations of the coefficient at \(i\) bounded below by \(-2\lfloor i/a\rfloor\) form a ring closed under inversion of a series with unit constant. If \(D\) belongs to that ring, so does \(U(hD)\), by the same floor inequality. In particular \(D=Z(h)/h\) belongs to the ring: iterate \(D\mapsto1/U(hD)\) from the constant \(-9\). Each iteration fixes one additional coefficient in the unique inverse. The coefficients of \(Y(z)^{-b}=(-1)^b((1+z)/(1-z))^b\) are integers. In its composition with \(Z=hD\), every term of positive degree begins with at least one power of \(h\), giving (19).

For \(j\ge1\) put \(T=1+ja\). If \(p\nmid bT\) and \(p\nmid\binom{j\ell}{j}\), then
\[
                     v([h^T]L_b)=-2j.                                      \tag{20}
\]
Write \(\phi(z)=Y(z)^{-b}\) and \(c=U(0)=-1/9\). Lagrange inversion gives \([h^T]L_b=T^{-1}[z^{ja}]\phi'(z)U(z)^{-T}\). In that coefficient the only contributions to valuation \(-2j\) select exactly \(j\) copies of the coefficient at index \(a\) in \(U-c\) and the constant of \(\phi'\). Each pole of depth \(e\) consumes an index at least \(ea\), with equality only at the first pole \(i=a,e=1\); using any positive-degree integral term also consumes index. All other contributions have valuation at least \(-2j+2\) before division by the unit \(T\). Thus upon multiplication by \(p^{2j}\), the reduction is
\[
 \frac{\phi'(0)}{T}c^{-T}\binom{-T}{j}
       \left(\frac{p^2[z^a]U}{c}\right)^j\pmod p .
\]
Here \(\phi'(0)=\pm2b\), \(p^2[z^a]U=(-1)^\ell\), and \(\binom{-T}{j}=(-1)^j\binom{j\ell}{j}\). This proves (20). Lagrange inversion is used only at the displayed unit-denominator index. [Lagrange inversion formula, DLMF §1.10(vii)](https://dlmf.nist.gov/1.10.vii)

Suppose in addition that \(r<a\) and \(T+r<M\). Then (19) bounds every coefficient below \(T\) by valuation at least \(-2j+2\) and those through \(T+r\) by \(-2j\). By (20), up to this cutoff the reduction of \(p^{2j}L_b\) modulo \(p\) is \(h^T\) times a unit. If \(v(\operatorname{cont}(W))=v_0<2j\), multiply (18) by \(p^{2j-v_0}\). The \(Q\)-term disappears modulo \(p\). Dividing the remaining series by the unit shows all \(r+1\) coefficients of \(p^{-v_0}W(1+h)\) vanish modulo \(p\). Translation by one is unimodular on integer polynomials, a contradiction. Consequently
\[
                p^{2j}\mid \operatorname{cont}(W).                          \tag{21}
\]
This test needs only one good \(j\) at a prime, even if intervening indices fail the binomial test.

## Recovering the full logarithmic prime sum

Let \(J_p=\lfloor(M-r-2)/a\rfloor\). An integer \(j=k p^t\le J_p\), with \(t\ge0\), \(k\ge1\) and \(3k<p\), passes the two unit tests on \(T\) and the binomial. Indeed \((1+x)^{p^t}\equiv1+x^{p^t}\pmod p\), hence \(\binom{j\ell}{j}\equiv\binom{k\ell}{k}\pmod p\). The numerator's \(k\) factors are congruent to \(-(k+2i)/2\), \(0\le i<k\), and the denominator \(k!\) is a unit. If \(t>0\), \(T\equiv1\pmod p\). Otherwise \(2T\equiv2-3k\not\equiv0\pmod p\).

First suppose \(r>\sqrt M\). At all primes \(4(r+1)<p\le M\) not dividing \(b\), one has \(r<a\), \(J_p\ge1\) eventually, and \(3J_p<p\); these follow from \(p^2>16M\) and \(r=o(M)\). Use \(j=J_p\). Rounding its defining floor costs \(O(\sum_{p\le M}\log p)=O(M)\). The prime number theorem and partial summation yield
\[
 \sum_{4(r+1)<p\le M}\frac{\log p}{p}
     =(1+o(1))\log\frac{M}{r+1} .
\]
Indeed integrate \(\vartheta(t)/t^2\) on this interval, using uniform \(\vartheta(t)/t\to1\) at its lower end and bounded endpoint terms. The omitted divisors of \(b\) have weighted sum at most \((\log b)/(4(r+1))=o(1)\). Formula (21) now gives (17).

Suppose \(r\le\sqrt M\). For \(\alpha=\log p/\log M\), first keep \(\delta\le\alpha\le1-\delta\) for fixed \(0<\delta<1/3\), and omit short intervals about the finitely many points there at which \(1/\alpha-1\) is integral. Fix these intervals with total length \(\lambda\), also omitting their endpoints. On the remaining compact subintervals \(t=\lfloor1/\alpha-1\rfloor\) is locally constant. Since \(\log J_p/\log p=1/\alpha-1+o(1)\) uniformly, \(J_p/p^t\) lies between \(p^\eta\) and \(p^{1-\eta}\) for some \(\eta>0\) and all sufficiently large \(M\). Choose \(k=\lfloor J_p/p^t\rfloor\). Then \(3k<p\), \(k\to\infty\), and \(j=k p^t=(1-o(1))J_p\) uniformly. Also impose \(p>2r+3\) and omit the divisors of \(b\). The latter have weighted sum at most \(M^{-\delta}\log b=o(1)\). Each remaining prime contributes at least \((4-o(1))M\log p/p\) in (21).

The weighted sum over \(2r+3<p\le M\) is \(\log(M/(r+1))+o(\log M)\), by the same partial summation, also if \(r\) stays bounded. Exponent intervals of total length \(2\delta+\lambda\) omit at most \((2\delta+\lambda+o(1))\log M\) of that sum. This follows by applying partial summation to their finitely many intervals with endpoints powers of \(M\); it also bounds the whole initial interval below \(M^\delta\). Since \(\log(M/(r+1))\ge(1/2-o(1))\log M\), first let \(M\to\infty\), then let \(\lambda\) and \(\delta\) decrease to zero. This proves (17) in this case and hence along arbitrary sequences. [Prime number theorem, DLMF §25.16(i)](https://dlmf.nist.gov/25.16.E3)

## An integral construction at the same scale

For fixed \(b\) and \(W_0\), truncate \(-W_0(1+h)L_b(h)\) before degree \(M\). Use this rational polynomial at \(h=X-1\) as the interior row, and clear its coefficients by \(C_M\). The primes 2 and 3 require no clearing. At 2, \(F(z)-1\) is integral with unit linear coefficient. At 3, \(F(9t)-1\) is integral with linear coefficient \(-1\), because \(v_3(2k+1)\le k\). Its inverse in \(t\) is therefore integral, giving integral \(Z\) at 3 as well. Composition with \(Y(Z)^{-b}\) preserves integrality. For all \(p\ge5\), (19) suffices, so one may take
\[
 C_M=\prod_{5\le p\le2M+1}p^{2\lfloor(M-2)/((p-3)/2)\rfloor} .
\]
The construction satisfies (18) and its endpoint is exactly \(C_M W_0\). Partial summation gives \(\log C_M\le4M\sum_{5\le p\le2M+1}(\log p)/(p-3)=(4+o(1))M\log M\). The inverse is complex analytic on some fixed disk around zero by the inverse function theorem. Since \(b,W_0\) are fixed, Cauchy's estimate there bounds the coefficient growth before clearing and after the shift \(h=X-1\) by \(\exp(O_{b,W_0}(M))\). This gives the required true centered height. Taking the least common denominator instead yields a primitive full form whenever \(W_0\) is primitive, and (17) forces the same leading constant for that denominator.

In particular the least common denominator of the first \(M\) coefficients of the actual inverse \(Z(h)\) itself also has logarithm \((4+o(1))M\log M\). In (19) its composition function is simply \(\phi(z)=z\), and \(\phi'(0)=1\) makes (20) and the same prime sum apply with \(r=0\). The upper clearing follows from (19) and the same direct checks at 2 and 3. Thus this factorial-scale denominator is already present in the local inverse before an endpoint polynomial is chosen.

The finite height-one example in [Corollary 6](uniform-degree.md) has just one interior row. The result here explains why even unbounded auxiliary degree cannot make that construction persist with the small raw height required for transcendence. With two or more interior powers, (18) allows cancellation between different powers of the inverse branch, so the one-row argument no longer makes a single known polynomial integral.

The [exact replay](inverse_check.py) computes the inverse action by solving the triangular composition in the original \(z\)-coefficients with no Lagrange formula. It checks 3,640 coefficient valuations and 156 exact leading grades through degree 91, three binomial exceptions and six weights stretched by nontrivial Frobenius powers. At \(M=10,b=2,W_0=X-1\), the least clearing for the truncated row is 4243636913385009765625 and the full primitive centered height is 4457194578716050971820087559701776. Its true Taylor match is recomputed before the change of variable. [Exact output](output.txt)
