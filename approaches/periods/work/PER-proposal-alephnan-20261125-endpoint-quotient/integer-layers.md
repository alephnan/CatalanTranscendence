# A sharp integral height for forms with few active parameter powers

Keep \(F,f,y\) from [the endpoint quotient](quotient.md). An integer polynomial of exact \(X\)-degree \(m\ge1\) may have arbitrary pure-parameter part \(S(y)\). Write
\[
 P(y,X)=S(y)+\sum_{i\in I}y^i\sum_{a=1}^m c_{ia}X^a,\qquad
 I\subset\{0,\ldots,n\},\quad |I|=r\ge1,\quad \deg S\le n.                  \tag{5}
\]
Thus \(r\) counts only those distinct centered \(y\)-exponents carrying a positive \(X\)-degree. The exponents in \(I\) may be anywhere up to \(n\), while \(S\) may use every exponent. At least one \(c_{im}\) is nonzero. Write \(\mathcal H_m=\sum_{a=1}^m1/a\).

**Theorem 4.** Suppose \(\operatorname{ord}_{u=0}P(u-1,f(u))\ge M\), \(1\le M\le n\), \(M\to\infty\). Along any sequence satisfying
\[
       r^3(m+1)^6\log(2+n+m)=o(M),
\]
every nonzero top coefficient \(c_{im}\) obeys
\[
             \log |c_{im}|\ \ge\ (4-o(1))M\mathcal H_m.                     \tag{6}
\]
The bound is uniform over the allowed exponents and coefficients. It also applies if \(W=P(0,X)\) has zero value at \(G\), or even if \(W=0\) as a polynomial. This is a cost of the integer Taylor equations themselves. The constant \(4\) is sharp for the least raw height among forms with at most \(r\) active powers. It is attained asymptotically with one active power and a nonzero endpoint polynomial. No bound on the heights of the rational minimizers in Theorem 1 after clearing denominators is implicit there.

## Good odd primes constrain whole coefficient polynomials

Make the change \(u=2z/(1+z)\), so \(y=Y(z)\) from [Lemma 3](jets.md). It preserves the characteristic-zero order. Write \(U(z,X)=\sum_{i\in I}Y(z)^i\sum_{a=1}^m c_{ia}X^a\). As \(S(Y)\) has integral Taylor coefficients, the coefficients of \(U(z,F(z))\) below degree \(M\) are integral, in particular over \(\mathbb Z_p\).

For the \(T,\Delta\) of Lemma 3 let \(p>2T+3\) be an odd prime with \(p\nmid\Delta\). Put \(\ell=(p-1)/2\). For each \(1\le j\le m\) such that \(j\ell+T<M\), we prove
\[
        p^{2j}\mid c_{ia}\qquad(i\in I,\ j\le a\le m).                     \tag{7}
\]
Through degree \(j\ell+T\) the power series \(F\) can be written
\(A+p^{-2}z^\ell V\), with \(A,V\in\mathbb Z_p[[z]]\) and \(V(0)=(-1)^\ell\) a unit. Indeed no index in this range reaches the next pole of denominator divisible by \(p^2\), which is \((p^2-1)/2\); \(T<\ell\) and \(j\le m<p\) suffice. Remove the terms whose \(2k+1\) is a multiple of \(p\) to form \(A\) up to this order. Also \(A\equiv F\pmod{z^{T+1}}\).

Induct on \(j\). For \(a<j\), all coefficients of the divided derivative \(U^{[a]}(z,A)\) are \(p^{2a}\)-integral multiples by (7) at the preceding indices; this includes the automatic \(a=0\) integrality. For \(a=j\), its coefficients are all divisible by \(p^{2(j-1)}\). In the finite expansion
\[
 U(z,F)=\sum_{a=0}^m U^{[a]}(z,A)\,p^{-2a}z^{a\ell} V^a,
\]
the terms \(a<j\) are integral. Terms \(a>j\) start beyond \(j\ell+T\). Since \(V\) is a unit, integrality of the remaining term through that degree shows that the first \(T+1\) coefficients of \(p^{-2(j-1)}U^{[j]}(z,A)\) are zero modulo \(p^2\). Up to that order,
\[
 p^{-2(j-1)}U^{[j]}(z,A)
 = \sum_{i\in I}\sum_{a=j}^m
       p^{-2(j-1)}c_{ia}\binom aj\,Y^i F^{a-j}\pmod{z^{T+1}} .
\]
These columns are a subset of the full-rank jet matrix modulo \(p^2\). Each displayed scalar is zero modulo \(p^2\), and the binomials are units since \(p>m\). This proves (7). The argument permits cancellations between arbitrary integer coefficients at all allowed parameter exponents.

For computation one may replace \(T\) by the maximum index in **any** selected full-rank set of rows for these columns, and replace \(\Delta\) by the numerator of that rational minor. Require \(\ell>T,\ p>m,\ p>2T+1\), and that the minor be a \(p\)-adic unit. Denominators through row \(T\) are prime to such \(p\).

## Summation and sharpness

For \(x\ge0\) put \(\vartheta(x)=\sum_{p\le x}\log p\). Apply (7) to one nonzero \(c_{im}\), one factor \(p^2\) for each eligible \(j\). Put \(x_j=1+2\lfloor(M-1-T)/j\rfloor\) for positive \(M-1-T\). This gives
\[
 \log |c_{im}|\ge
 2\sum_{j=1}^m\vartheta(x_j)
       -2m\big(\vartheta(2T+3)+\log|\Delta|\big).                          \tag{8}
\]
The hypothesis implies \(m=o(M)\), \(T=o(M)\), \(M/m\to\infty\) and \(m(T+\log|\Delta|)=o(M)\) by (4). Thus \(x_j\sim2M/j\) uniformly and their smallest member tends to infinity. The prime number theorem \(\vartheta(x)/x\to1\), uniformly on the tail \(x\ge\min_j x_j\), gives (6), also for fixed \(m\). [Prime number theorem in Chebyshev notation, DLMF §25.16(i), (3)](https://dlmf.nist.gov/25.16.E3)

For the matching upper bound, let \(S_m(y)\) be the truncated Taylor expansion of \(f(u)^m\) through \(M-1\), with \(u=1+y\). The rational lift \(X^m-S_m(y)\) has one active parameter power and contact at least \(M\). Its height is at most \(1+2(4/3)^m\) by the binomial row-sum argument. The following integer clears it:
\[
 C=2^m\prod_{h=1}^{\min(m,M-1)}
   \operatorname{lcm}\{1,3,\dots,2\lfloor (M-1)/h\rfloor+1\}^{\,2}.
\]
At odd primes the substitution \(z=u/(2-u)\) is integral with zero constant, and the descending-index argument of Lemma 3 applies. At two, \(2f\) has coefficients in \(\mathbb Z_2\). For completeness, the coefficient of \(u^j\) for \(j\ge1\) in \(\sum_{k\ge0}(-u/(2-u))^k(1+2k)^{-2}\) is \((-1)^j2^{-j}\Delta^{j-1}h(1)\), where \(h(k)=(1+2k)^{-2}\) and \(\Delta h(k)=h(k+1)-h(k)\). The binomial expansion \(h(k)=\sum_{b\ge0}(-1)^b(b+1)2^b k^b\) converges in \(\mathbb Z_2\). Differences of order \(j-1\) kill all powers of degree below \(j-1\), so the numerator is divisible by \(2^{j-1}\). Thus \(2^m f^m\) is integral at two. [Predecessor dyadic formula, PR #55](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/dyadic-weights.md)

The prime number theorem for \(\log\operatorname{lcm}(1,\dots,x)\) gives \(\log C\le(4+o(1))M\mathcal H_m\) whenever \(m=o(M)\), since the least lcm cutoff tends to infinity and removing powers of two can only decrease the size. The additional \(m\log(4/3)+O(1)\) is \(o(M)\). The integral polynomial \(C(X^m-S_m(y))\) has the advertised sharp order of height; the actual common denominator may be smaller by subleading factors. Its endpoint has \(X^m\)-coefficient \(C\ne0\). Requiring this integer form to be primitive changes no leading exponent: primitive division preserves the hypotheses and (6) holds again for its top coefficient.

## Sharper separated statement when there is one fixed \(X\)-polynomial

If \(P(y,X)=S(y)+Y_0(y)W(X)\) with \(Y_0=y^i\) a single centered monomial, \(Y(z)^i\) is an integral unit in \(\mathbb Z_p[[z]]\). The first \(M\) coefficients of \(W(F(z))\) are therefore integral. For \(p>2m+3\), the first \(m-j+1\) coefficients of the divided derivative \(W^{[j]}(A)\) determine that derivative modulo \(p^2\). Indeed \(A(0)=1\), \(A'(0)=-1/9\) is a unit, and substitution \(X=1+(A(z)-1)\) is invertible as a truncated change of variable. This applies when \(\ell>m\) so the truncated \(A\) agrees with \(F\) in those degrees. Repeating the proof of (7) gives
\[
 p^{2j}\mid [X^a]W\quad(j\le a\le m)
 \quad\text{if } 1\le j\le m,\quad j\ell+m-j<M .
\]
In particular, (6) and its sharpness hold for **all** \(m\) with \(m^2=o(M)\), with no condition on \(n\) beyond \(M\le n\), by subtracting only \(O(m^2)\) prime mass in (8). For arbitrary \(m\to\infty\), \(m=o(M)\), set \(b=\min(m,\lfloor M/(4m)\rfloor)\to\infty\). Summing the displayed condition over \(j\le b\) gives, by the same prime number theorem estimate and \(mb=O(M)\),
\[
 \log|\operatorname{lc}(W)|\ge (4-o(1))M\log\min(m,M/m).
\]
Each sharpness statement above concerns the original centered bivariate coefficient height. An unbounded cutoff \(M\) with integral separated lifts and logarithmic height \(o(M)\) is impossible throughout these regimes, even though the rational solutions in (1) may be small for the same degree and contact. Outside the proved bounds, dense mixed dependence on \(y\) remains available.

## The projected integer lattice and its local diagonal form

For a prescribed allowed set \(I\) containing 0, allow zero coefficients in any slots. Let \(\mathcal L_I\subset\mathbb Z^{rm}\) be the lattice of nonlinear coefficients that can be completed by some \(S\in\mathbb Z[y]\) to Taylor order \(M\). Existence of such an \(S\) is equivalent to integrality of the first \(M\) Taylor coefficients of the nonlinear part in \(u\): negate their Taylor polynomial and write \(u=1+y\). Its degree is at most \(M-1\le n\). Let \(\mathcal E_I\subset\mathbb Z^m\) be the projection onto the positive-degree coefficients of the endpoint. Its coordinates are exactly \(c_{0,a}\). The constant coefficient of this endpoint can independently be shifted by any integer via a multiple of \((1+y)^M\). Both lattices have finite index.

For \(1\le a\le m\) define \(d_a\) by inserting a factor \(p^2\) for each good odd prime and each \(1\le j\le a\) with \(j\ell+T<M\). Define \(C_a\) by the upper clearing formula for \(C\) above with \(m\) replaced by \(a\). Then
\[
 \bigoplus_{i,a} C_a\mathbb Z\ \subseteq\ \mathcal L_I\
       \subseteq\ \bigoplus_{i,a}d_a\mathbb Z,\qquad
 \bigoplus_a C_a\mathbb Z\ \subseteq\ \mathcal E_I\
       \subseteq\ \bigoplus_a d_a\mathbb Z .                                \tag{9}
\]
The lower inclusions hold for each individual monomial because \(Y^i=(u-1)^i\) is integral in the \(u\)-basis. The upper inclusions are (7). Under the hypotheses of Theorem 4 the estimates for \(d_a,C_a\) give \(\log d_a,\log C_a=(4+o(1))M\mathcal H_a\) uniformly in \(a\). The error from bad primes is bounded uniformly by \(o(M)\). Taking indices gives
\[
 \log[\mathbb Z^m:\mathcal E_I]
     =(4+o(1))M\sum_{a=1}^m\mathcal H_a,\qquad
 \log[\mathbb Z^{rm}:\mathcal L_I]
     =(4+o(1))rM\sum_{a=1}^m\mathcal H_a.                                  \tag{10}
\]
For comparison, allowing every centered exponent \(0,\ldots,n\) makes the unrestricted positive-degree endpoint lattice all of \(\mathbb Z^m\), via \((1+y)^M W(X)\). Formula (10) describes precisely which sparse projection is losing the index.

At a good odd prime put \(k=\min(m,\lfloor(M-1)/\ell\rfloor)\), and assume \(M\le(p^2-1)/2\) and \(k\ell+T<M\) if \(k>0\). Then the completion \(\mathcal L_I\otimes\mathbb Z_p\) is **exactly**
\(\bigoplus_{i,a}p^{2\min(a,k)}\mathbb Z_p\), and \(\mathcal E_I\otimes\mathbb Z_p=\bigoplus_a p^{2\min(a,k)}\mathbb Z_p\). For sufficiency, every coefficient through the cutoff in a monomial \(F^a\) contains at most \(k\) nonintegral factors, since each starts at order \(\ell\), and each costs at most two \(p\)-adic digits under the square cutoff. Multiplication by \(Y^i\) is integral at \(p\). The change between \(z\) and \(u\) is integral with unit linear coefficient at odd primes. Necessity follows from (7). The local solution lattice equals the completion of the global one, since the finite rational Taylor matrix defines \(\mathcal L_I\) by coordinatewise denominator congruences. Equivalently clear all other primes by a single integer that is a unit at \(p\). The definition of good prime here also allows the smaller tested row cutoff at the end of the proof of (7).

## The linear case permits almost \(M/\log n\) mixed layers

For \(m=1\), write \(Q(y)=\sum_{i\in I}c_i y^i\). No matrix minor depending on \(F\) is needed. At an odd prime with \(p^2>2M-1\) and \(\ell<M\), the first \(M\) coefficients of \(Q(Y)F\) are \(p\)-integral precisely when the first \(M-\ell\) coefficients of \(Q(-1+u)\) vanish modulo \(p^2\). This follows by removing the \(p\)-integral part of \(F\), leaving \(p^{-2}z^\ell\) times a unit, and using the odd-prime change of variable between \(z,u\).

Fix a target \(i_0\in I\). If \(M-\ell\ge r\), these congruences annihilate the sums \(\sum_i(-1)^i c_i\binom it\) for \(0\le t<r\) modulo \(p^2\). Every polynomial with integer coefficients of degree \(<r\) is an integer linear combination of these binomial polynomials by successive finite differences. Taking \(\prod_{j\in I\setminus\{i_0\}}(x-j)\) shows
\[
                p^2\ \bigm|\ c_{i_0}\prod_{j\ne i_0}(i_0-j).
\]
Consequently, for \(M-r\ge1\) and \(c_{i_0}\ne0\),
\[
 \log |c_{i_0}|
 \ge 2\big[\vartheta(2(M-r)+1)-\vartheta(\sqrt{2M-1})\big]
       -\sum_{j\ne i_0}\log|i_0-j|.                                        \tag{11}
\]
The lower endpoint includes \(p=2\) in the removed primes for \(M\ge3\), and the statement for smaller \(M\) can instead simply omit that prime in the two sums. In particular if \(r\log(2+n)=o(M)\), **every** nonzero \(c_{i_0}\) satisfies \(\log |c_{i_0}|\ge(4-o(1))M\), uniformly in the positions of the layers. The individual-component divisors in (11), with \(p^2/\gcd(p^2,\prod_{j\ne i_0}(i_0-j))\) in place of \(p^2\), give (10) for \(m=1\) throughout the same larger range. A sequence of linear lifts with a nonzero nonlinear part and \(\log H=o(M)\) must have \(r\log(2+n)\ge(4-o(1))M\) when \(r=o(M)\). This argument permits collisions among many other exponent classes modulo a tested prime.
