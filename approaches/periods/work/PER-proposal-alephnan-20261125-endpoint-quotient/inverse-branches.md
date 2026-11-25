# A bounded number of parameter rows still forces a large endpoint content

Let \(0=b_0<b_1<\cdots<b_{s-1}\le n\) be the centered parameter exponents in an integral form
\[
       P(y,X)=\sum_{j=0}^{s-1}y^{b_j}Q_j(X),\qquad W=Q_0\ne0,
       \qquad r=\deg W,\quad s\ge2.
\]
Assume \(P(Y(z),F(z))=O(z^M)\). The positive parameter rows have unrestricted functional degrees and coefficients. The exponents may vary with \(M\).

**Theorem 8.** For an odd prime \(p\ge5\) put \(\ell=(p-1)/2\) and \(a=\ell-1\). Whenever \(s\le\ell\),
\[
 v_p(\operatorname{cont}(W))\ \ge\
   \frac{2M}{a\ell}-\frac{2(r+s-1)}{a}-\sum_{j=1}^{s-1}v_p(b_j).           \tag{22}
\]
In particular there are absolute constants \(c,C>0\) such that
\[
 \log\operatorname{cont}(W)\ge cM/s-C(r+s)-\sum_{j=1}^{s-1}\log b_j.       \tag{23}
\]
For every fixed number of rows and \(r+\log n=o(M)\), the raw content therefore has logarithm at least \(c_s M\) eventually, with \(c_s>0\). This rules out any fixed number of arbitrarily located interior rows for the low-endpoint transcendence criterion, even when each of them can use every auxiliary power. For varying \(s\), short forms with \(r+\log H=o(R)\) are also impossible if \(sR=O(M)\) and \(s^2\log(2+n)=o(M)\). These last claims follow immediately from (23), \(\log H\ge\log\operatorname{cont}(W)\) and \(R=o(M)\).

## The inverse images and their outer disk

Normalize the valuation by \(v(p)=1\) and work in the complete algebraic closure \(\mathbb C_p\). On the closed disk \(v(z)\ge2/\ell\), both \(F(z)\) and \(Y(z)\) have Gauss norm at most one. For \(F\), a denominator of depth \(e=v(2k+1)>0\) has \(k\ge(p^e-1)/2\ge e\ell\). The terms tend uniformly to zero on this closed disk since \(v(2k+1)=O(\log(k+1))\). The geometric series for \(Y\) is integral on every smaller-than-unit disk. Consequently the composed matched form has Gauss norm at most one there even if \(\deg_X P\) is arbitrarily large. Removing its initial \(M\) zero terms shows
\[
 v(P(Y(z),F(z)))\ge (2/a-2/\ell)M=2M/(a\ell)
          \qquad\text{whenever }v(z)\ge2/a.                               \tag{24}
\]
This is the elementary nonarchimedean disk estimate from PR #53. Here the outer disk has norm one for \(F\), and all the inverse images lie over targets very close to the rational source value 1. [PR #53, inverse domains and disk inequality (1)](https://github.com/alephnan/CatalanTranscendence/blob/5b2d875d6c4d06e2c50cdc79e85bfe39ca6da502/approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/inverse-branches.md)

Write \(\delta=2/a\), choose \(\varpi^a=p^2\), and fix any \(h\in\mathbb C_p\) with \(v(h)>\delta\). The restricted power series \((F(\varpi t)-1-h)/\varpi\) is integral for \(v(t)\ge0\). Its reduction is
\[
        (-1/9)t+(-1)^\ell t^\ell.
\]
Indeed \(k-1\ge ae\) for \(p^e\mid2k+1\) at positive \(k\) and \(e\ge1\), with equality only for \(k=\ell,e=1\). This polynomial has \(\ell\) simple roots in the algebraic closure of the residue field: zero, and the \(a\) distinct solutions of a nonzero \(a\)th-power equation, with \(p\nmid a\). Hensel lifting supplies roots \(z_i=\varpi t_i\) of \(F(z_i)=1+h\) for at least \(s\) distinct residue classes of \(t_i\). Thus \(v(z_i)\ge\delta\) and \(v(z_i-z_j)=\delta\) for \(i\ne j\). This argument uses the actual analytic source germ. [Simple-root lifting and Newton polygons, W. Cherry, *Lectures on non-Archimedean Function Theory*](https://arxiv.org/abs/0909.4509)

Put \(L_i=\log(-Y(z_i))=\log((1-z_i)/(1+z_i))\). On \(v(x-1)>1/(p-1)\) the logarithm and exponential power series are inverse isometries. Here \(\delta>1/(p-1)\), \(v(L_i)\ge\delta\) and \(v(L_i-L_j)=\delta\). For the last equality, the difference of the two units \(-Y(z_i)\) and \(-Y(z_j)\) has valuation \(v(2(z_i-z_j))=\delta\), since the factors \(1+z_i,1+z_j\) are units. The log isometry follows by comparing the linear term with the strictly smaller higher terms on this disk.

## The determinant also controls congruent parameter exponents

For any \(d\le s\) selected rows and distinct integer exponents \(c_1,\ldots,c_d\), let \(A_{ij}=\exp(c_jL_i)\). Then
\[
 v(\det A)=\delta\binom d2+\sum_{i<j}v_p(c_j-c_i).                         \tag{25}
\]
To see this, expand the determinant of the exponential series by Cauchy–Binet in the increasing indices \(0\le k_0<\cdots<k_{d-1}\). Divide by the two Vandermonde products in \(L_i\) and \(c_j\). Each resulting alternant quotient is a homogeneous polynomial over \(\mathbb Z\) of degree \(D=\sum_{i=0}^{d-1}(k_i-i)\): each linear difference divides the alternating polynomial, their product divides it over \(\mathbb Z\), and comparison of degrees gives homogeneity. Thus the quotient involving the \(L_i\) has valuation at least \(\delta D\) and the exponent quotient is integral. The term \(k_i=i\) is, up to sign, the unit \(1/\prod_{i=0}^{d-1}i!\).

For \(i<d\le s\) and \(j\ge0\), one has \(v_p((i+j)!)\le j/(p-s)\). If \(i+j<p\), the valuation is zero. Otherwise Legendre's formula gives at most \((i+j-1)/(p-1)\), and \(j\ge p-i\ge p-s+1\) implies this is at most \(j/(p-s)\). Hence every other term after dividing by the Vandermondes has valuation at least \((\delta-1/(p-s))D>0\), tending to infinity with \(D\). This also justifies passing from finite Cauchy–Binet to the convergent exponential series. The normalized determinant is a unit. As all \(L_i-L_j\) have valuation \(\delta\), this proves (25), including when arbitrarily many differences among integer exponents are divisible by high prime powers.

For the \(s\) equations \(P(Y(z_i),1+h)=\sum_j(-1)^{b_j}\exp(b_jL_i)Q_j(1+h)\), their left sides all have valuation at least (24). Cramer's rule for the coordinate \(W(1+h)\) uses (25) for the full determinant and cofactors deleting the column \(b_0=0\). Every difference between two positive exponents cancels in their valuation ratio. This yields
\[
 v(W(1+h))\ge 2M/(a\ell)-(s-1)\delta-\sum_{j=1}^{s-1}v_p(b_j)
          \quad(v(h)>\delta).
\]
For any rational \(t>\delta\), the supremum norm of \(W(1+h)\) on \(v(h)\ge t\) equals its Gauss norm there. Indeed rescale the disk to radius one and choose a residue avoiding the finitely many zeros of the normalized polynomial, possible in the infinite residue field of \(\mathbb C_p\). Each coefficient \([h^i]W(1+h)\) therefore satisfies the last valuation bound minus \(it\). Let \(t\downarrow\delta\), use \(i\le r\), and translate back by one to obtain the coefficient gcd bound (22).

Finally sum (22) over primes in \([4s+11,8s+22]\). Their total logarithm is bounded above and below by absolute multiples of \(s\), by the prime number theorem for growing \(s\), and by a prime between each integer and its double for the finitely many smaller \(s\). The positive weight \(2/(a\ell)\) is bounded below by an absolute constant times \(s^{-2}\); the negative weight \(2/a\) is at most a constant times \(s^{-1}\). The sum of \(v_p(b_j)\log p\) is at most \(\log b_j\). This proves (23).

The single-interior result [Theorem 7](inverse-layer.md) is stronger in that case and gives the sharp factorial-scale content for fixed endpoint degree. Inequality (23) addresses the cancellations between several arbitrary interior polynomials. With all centered parameter powers available, a small integral representative of the specific endpoint class remains unproved.

## A genuine exact-endpoint construction when the number of rows can grow

The linear-in-\(M\) log-height obstruction for fixed \(s\) can be escaped with unbounded support while keeping a prescribed primitive squarefree endpoint and a missing first parameter row. Suppose \(M=o(m)\), \(m=o(n)\), and \(M^2/n\to\infty\). For any fixed nonzero primitive \(W_0\), there exist integral forms of bidegree at most \((n,m)\) with endpoint exactly \(W_0\), first centered row zero, contact at least \(M\) and nonzero entire fiber \(P(-1,X)\). Their actual functional degree is at least \(M\) for large indices. They have
\[
 \log H(P)\ll_{W_0} 1+
       \frac{M^2}{n}\log^2(2n/M)+\frac{M^2}{m}\log^2(2m/M)=o(M).             \tag{26}
\]
For example one can take \(m=\lfloor n/\log(2n/M)\rfloor\); then (26) is \(O_{W_0}(1+R\log^3(2n/M))\). A fixed \(W_0\) with \(W_0(G)\ne0\) cannot meet the target \(\log H=o(R)\), by the uniform transfer. The construction locates a real difference between the fixed-support obstruction and the still-open height scale for varying squarefree endpoints.

For a self-contained scalar ingredient, binary vectors \((e_0,\ldots,e_d)\) give integer rows \(\sum_i e_i\binom it\) for \(0\le t<k\). They have at most \(\prod_{j=1}^k(1+\binom{d+1}j)\) joint values, fewer than \(2^{d+1}\) when \(d=\lceil Ck^2\log(2k)\rceil\) for a large absolute \(C\). Indeed the base-two log of the product is at most \(k+k(k+1)\log_2(d+1)/2\). A nonzero difference polynomial has coefficients in \(\{-1,0,1\}\) and vanishes at 1 to order at least \(k\). Strip any initial monomial and choose the sign so its constant is 1. Reflection supplies a height-one polynomial with constant 1 and order \(k\) at \(-1\). This is the classical Bloch–Pólya counting argument. [Borwein and Mossinghoff, *Polynomials with height 1 and prescribed vanishing at 1*, introduction, (2)](https://www.cecm.sfu.ca/~pborwein/PAPERS/P153.pdf)

For \(M=o(N)\), \(N=o(M^2)\), take \(k\) to be the integer part of a sufficiently small absolute multiple of \((N/M)/\log(2N/M)\). Raise the scalar polynomial to \(\lceil M/k\rceil\). Its degree is at most \(N\) by the choice of the constant, and the original coefficient length was at most \(d+1\). The resulting \(B_N\) has constant 1, order at least \(M\) at \(-1\), and logarithmic coefficient maximum \(O((M^2/N)\log^2(2N/M))\). Use two such factors in
\[
 P(y,X)=B_{\lfloor n/2\rfloor}(-y^2)W_0(X)+y^2 B_m(-X).
\]
The substitutions \(-y^2\) and \(-f(u)\) both take the value \(-1\) at the Taylor point, giving contact at least \(M\) term by term. At the source the full polynomial in \(X\) is \(B_m(-X)\ne0\); its contribution to the actual functional degree is at least \(M\), exceeding the fixed degree of \(W_0\). The two centered rows at the endpoint are \(W_0,0\), so the full form is primitive, and the scalar height bounds give (26). This is a mixed integral form even though one term has a scalar matching factor.

At \(p=7\) the [replay](inverse_check.py) constructs the three distinct actual inverse branches modulo \(7^{12}\) in the unramified quadratic ring \(\omega^2=3\), for each \(h=0,49,98\). It computes the determinant and every cofactor selecting \(W\) in 15 matrices. For exponents \((0,1,50)\) the higher exponents collide modulo \(49\), and the determinant and target-cofactor valuations are respectively 5 and 3. For \((0,49,98)\) they are 9 and 3. The two-parameter construction is tested exactly using the explicit order-six polynomial \(B(y)=\prod_{a\in\{1,2,4\}}(1-(-y)^a)^2\) in both slots and \(W_0=X-1\). [Exact valuations, integer coefficients and source check](output.txt)
