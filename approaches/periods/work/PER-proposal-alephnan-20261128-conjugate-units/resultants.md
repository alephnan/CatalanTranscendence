# Prime factors of the actual resultant in every fixed algebraic degree

Use the weighted triangle Hankel determinant of #12 in its primitive integer normalization with positive leading coefficient:
\[
   P(X)=\sum_{j=0}^{n}C_jX^j,\qquad m=h+k,\qquad
   L=\max\{\max(h,k)+n,\;2(\min(h,k)+n)\}.
\]
Here $h,k$ are nonnegative integers and $n\ge1$ is the matrix order. Fix a primitive irreducible $T\in\mathbb Z[X]$ of degree $d\ge2$, positive leading coefficient $a$, and let $R=\operatorname{Res}(T,P)$. Write $P^+(s)$ for the largest prime factor of $|s|$, taking $P^+(\pm1)=1$.

**Theorem 2 (proved here).** Along every sequence $m\to\infty$ with bounded $n$ and $\limsup L/m<1$, the resultant is eventually nonzero and
\[
                        P^+(R)\longrightarrow\infty .                  \tag{2}
\]
This holds for each fixed $T$ of any finite degree $d\ge2$, with complex roots or a nonmonic leading coefficient allowed. In particular, even unbounded norms supported on a fixed set of primes are impossible.

**Corollary for the project.** If $T$ were the minimal polynomial of the real $G=L(2,\chi_{-4})$, then $|R|\to\infty$ at bounded order along **all** integer shifts with $m\to\infty$. In the possible exceptional directions of #89 we have the stronger (2). The conclusion in unqualified directions concerns the size of the resultant.

## Passage from a prime interval to an S-unit

Let $c_0,c_1$ be fixed with $\limsup L/m<c_0<c_1<1$. For every sufficiently large $m$ all $p\in(c_0m,c_1m)$ satisfy the hypotheses of #89, (8)–(9). Its scaled monic polynomial is a power of a linear polynomial with nonzero constant reduction; its primitive leading coefficient has valuation $2n$. In the original integer coefficients this gives
\[
 p\nmid C_0,\qquad v_p(C_1)=2,\qquad p^{2j}\mid C_j \quad(1\le j\le n).
 \tag{3}
\]
For the middle equality the linear term of the monic power is $n$ times a unit, and $p>n$. [#89, primitive pencil, Lemma (8)–(9), head b441884d4bcfa520e344fdad63728950203e37c5](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

In the fixed splitting field $K$ choose any two distinct roots $\alpha,\beta$ of $T$. All sufficiently large $p$ avoid $a$, the discriminant of $T$ and that of $K$. All roots are then integral at primes of $K$ above $p$ and pairwise distinct after reduction. Each $P(\alpha_i)$ reduces to the unit $C_0$. Thus $R\ne0$. For $w=P(\alpha)/P(\beta)$ and every such prime ideal,
\[
       v_{\mathfrak p}(w)=0,\qquad v_{\mathfrak p}(w-1)=2 .
       \tag{4}
\]
Indeed $(P(\alpha)-P(\beta))/(\alpha-\beta)$ equals $C_1$ modulo $p^4$, since each of its higher terms is a multiple of $p^4$ at the given place. This also proves $w\ne1$.

The height bound is uniform in the two exponents $h,k$ at bounded $n$. For completeness, let $j_*=m+2n-2$ and $D=4^{j_*}\operatorname{lcm}(1,\ldots,4j_*)^5$. This integer clears both coefficients of every unweighted affine moment up to $j_*$. The formula for the increment of its rational intercept divided by its slope in #93, (4), has three linear factors and two ordinary binomial coefficients in its denominator, each dividing the lcm. The slope has denominator dividing $4^{j_*}$. Binomial weighting preserves the resulting common denominator. The coefficient length of each weighted entry is at most three since its slope and its value at $G$ are integrals of a function between zero and one against positive measures of mass at most one. Consequently $\|P\|_1\le n!(3D)^n$ after division by the content. The prime number theorem gives $\log D=O(m+n)$, so bounded $n$ gives $\log\|P\|_1=O(m)$. From the archimedean triangle inequality and its nonarchimedean counterpart, $h(P(\alpha))\le\log\|P\|_1+n h(\alpha)$, and likewise for $\beta$. We obtain $h(w)=O_{T,\sup n}(m)$. [#93, raw denominator and height, (4)–(5), head 1b39a47843a64d5423d5b90a446bda2eaa508560](https://github.com/alephnan/CatalanTranscendence/blob/1b39a47843a64d5423d5b90a446bda2eaa508560/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-growth/proof.md)

Suppose $P^+(R)$ is bounded on a subsequence. For each rational $p\nmid aR$ every $\alpha_i$ is integral above $p$, and
\[
             \prod_{i=1}^dP(\alpha_i)=a^{-n}R
\]
is a unit there. Thus each factor is a unit. The prime ideals above the fixed possible divisors of $aR$ form a fixed finite $S$ containing the support of $w$. Equation (4), the height bound and [Theorem 1](units.md) now yield $w=1$ for large $m$, contradicting (4). This proves (2).

To prove the corollary, pass to a convergent subsequence of slopes $h/m\to x$. Section 3 of #89 proves divergence unless $F(x)=G-\alpha_i$ for a smaller real conjugate with $0<x<1/4$. At such a slope $L/m\to1-x<1$, so (2) gives divergence there as well. Subsequence compactness completes the argument. The proof holds separately for each possible minimal polynomial and does not assume any uniform bound in $d$. [#89, actual conjugates and exceptional directions](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

## A conditional bound on the radical

**Theorem 3 (conditional).** Assume the $abc$ conjecture for the fixed splitting field $K$. Under the hypotheses of Theorem 2,
\[
 \liminf_{m\to\infty}m^{-1}\log\operatorname{rad}(|R|)
              \ \ge\ 1-\limsup_{m\to\infty} L/m.
 \tag{5}
\]
Here $\operatorname{rad}(s)=\prod_{p\mid s}p$ for nonzero integers $s$. This conditional statement controls distinct primes, in any fixed degree, and does not enter Theorem 2.

Put $D_K=[K:\mathbb Q]$. Use the conductor of the triple $(w,1-w,1)$ in logarithmic absolute normalization: each finite prime ideal where the three valuations are not all equal contributes $\log N\mathfrak p/D_K$. Call the sum $r_K$. The fixed-field conjecture gives $h(w)\le(1+\epsilon)r_K+O_{K,\epsilon}(1)$ for every $\epsilon>0$. The usual triple height dominates $h(w)$. Fixed archimedean and discriminant terms can be absorbed in the constant. [Granville–Stark, *ABC implies no “Siegel zeros” for L-functions of characters with negative discriminant*, (1), specialized to fixed $K$](https://wstein.org/people/granville/seigel.pdf)

The prime ideals with $v(w)\ne0$ contribute at most $\log\operatorname{rad}(aR)$ by the support argument above and $\sum_{\mathfrak p\mid p} f_{\mathfrak p}\le D_K$. The remaining contributors have $v(1-w)>0$. Their total, counted **with** valuation multiplicity, is bounded by $h(1-w)$ by the product formula. For each forced unramified prime (4) gives two copies at every ideal above $p$, although only one is counted in $r_K$. Since $\sum_{\mathfrak p\mid p} f_{\mathfrak p}=D_K$ at an unramified prime, this saves at least $\log p$. Consequently
\[
 r_K\le\log\operatorname{rad}(aR)+h(1-w)
               -\sum_{c_0m<p<c_1m}\log p,\qquad h(1-w)\le h(w)+\log2 .
\]
Combining and using $h(w)=O(m)$ proves (5) by first sending $m\to\infty$, then $\epsilon\downarrow0$, then widening the fixed interval. At an actual interior exceptional direction its lower rate is at least $x$. The first quantitative question beyond Theorem 2 is an unconditional growth estimate for these distinct prime factors. The bounded-order argument does not give a small resultant; it explains why the specified small-norm strategy cannot exclude any fixed degree.
