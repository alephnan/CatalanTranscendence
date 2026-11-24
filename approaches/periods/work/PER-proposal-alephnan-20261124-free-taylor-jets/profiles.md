# A uniform rank obstruction for the two matched parameter sets

Use the two actual tests of [PR #50](https://github.com/alephnan/CatalanTranscendence/pull/50). Both $P$ and $P^{[1]}$ match through orders $<M=\lfloor\lambda n\rfloor$, $H(P)\le e^{hn}$ in the centered $y$-basis, and the degree bounds are $(n,s)$. The two triples $(s,\lambda,h)$ are $(65,19/12,7/10)$ and $(76,3/2,627/1000)$.

**Theorem.** For either triple, any representation of a sufficiently large-index nonzero qualifying $P$ in the $\mathbb Q(y)$-linear span of at most 15 profiles of $X$-degree at most $s$ requires a profile of $y$-degree at least $\epsilon_s n$ for some $\epsilon_s>0$ independent of the profiles and coefficients. The profiles may vary with $n$ and have arbitrarily large height. Thus a qualifying coefficient matrix in the $y^i X^j$ basis has rational rank at least 16. No nonzero qualifying form can have actual $X$-degree at most 14. These conclusions do not require squarefreeness.

## The first occupied coefficient row

Let $j=\min_v\operatorname{ord}_{u=0}[X^v]P(u-1,X)$; then $0\le j\le n$. Write
$$
 P(u-1,X)=u^j\sum_{i\ge0} u^i R_i(X),\qquad R_0\ne0 .
$$
For fixed $K$ and $0\le i\le K$ every integer coefficient of $R_i$ has absolute value at most $e^{hn}\binom{n+1}{j+i+1}$, interpreted as zero beyond the degree. This follows by translating the original $y^l$ into $(u-1)^l$ and summing $\binom l{j+i}$ over $l\le n$. With $z=j/n$ and $H(z)=-z\log z-(1-z)\log(1-z)$, the logarithm of this upper bound is at most $(h+H(z)+o(1))n$, uniformly in $j$. The entropy bound and uniform continuity on $[0,1]$ include $j=0,n$.

Write $\widetilde P=u^{-j}P(u-1,X)\in\mathbb Z[u,X]$. For any fixed $K$, every coefficient of $\widetilde P^{[a]}(u,f(u))$ through order $K$ has a fixed denominator bound depending only on $s,K$; it involves only the first $K+1$ rational coefficients of $f$. Its logarithmic numerator magnitude, if nonzero, is at most $(h+H(z)+o(1))n$ by the bound on $R_i$.

But $\widetilde P,\widetilde P^{[1]}$ now match to order $M-j$. For $a\ge2$, apply (1) of [the arithmetic proof](arithmetic.md) to the first $K+1$ rows, using only $b=0,1$. Its local proof holds without the centered height hypothesis, which is used only later in the global theorem. For $\ell>K$ the negative term is zero. All sufficiently large primes with $a\ell+K<M-j$ contribute at least four powers; those with $(a-1)\ell+K<M-j$ contribute at least two. These bounds yield a common divisor of each nonzero numerator with logarithm at least
$$
(c_a(\lambda-z)+o(1))n,\qquad c_a=4\left(\frac1{a-1}+\frac1a\right).
$$
The errors are uniform for $j\le n$ by uniform partial summation of the prime number theorem, and $\lambda>1$. Consequently all coefficients through $K$ must vanish whenever
$$
 h < \min_{0\le z\le1} \big(c_a(\lambda-z)-H(z)\big)
     = c_a\lambda-\log(1+e^{c_a}).                                       \tag{4}
$$
The maximum of $H(z)+cz$ occurs at $z=e^c/(1+e^c)$. The right side of (4) increases with $c>0$ for $\lambda>1$, and $c_a$ decreases with $a$. For $a=5$, $c_5=9/5$. Both parameter triples satisfy (4): already $\log(1+e^{9/5})<2$ follows from $e^2-e^{9/5}=e^{9/5}(e^{1/5}-1)>1$, for which $e^{9/5}>5$ by four positive Taylor terms beyond the constant. Thus the right side exceeds $17/20$ at $\lambda=19/12$ and $7/10$ at $\lambda=3/2$. In particular at $a=0,1,\ldots,5$,
$$
 \operatorname{ord}_{u=0}P^{[a]}(u-1,f(u))>j+K
$$
for every fixed $K$ once $n$ is large enough. For $a=0,1$ this uses just $M-j\to\infty$ uniformly. At $K=0$ the first nonzero row $R_0(X)$ is divisible by $(X-1)^6$.

## Projection after removing the common zero

There is a sharper archimedean bound once the first $j$ translated rows are zero. Uniformly for $0\le i\le I_n=o(n)$, every coefficient of $R_i$ has logarithmic magnitude at most
$$
 (h+B(j/n)+o(1))n,\qquad
 B(z)=\tfrac12\big[(1+z)\log(1+z)-(1-z)\log(1-z)-2z\log(4z)\big].\tag{5}
$$
Terms $0\log0$ are taken by continuity. Here is the derivation, which also covers $j/n$ near 0 or 1. Fix an $X$-column with $y$-coefficients $a_l$ and set $c_l=(-1)^l a_l$, $0\le l\le n$. The initial vanishing makes this vector orthogonal to all the rows $\binom l k$, $k<j$. For $m=j+i\le n$, the absolute value of the translated coefficient is $|\langle c,\binom{\cdot}{m}\rangle|$. It is at most $\sqrt{n+1}\,e^{hn}$ times the norm of the projection of that binomial row onto the orthogonal complement.

Use the discrete orthogonal basis $g_k$ and its squared norm $\binom{2k}{k}\binom{n+k+1}{2k+1}$ from [PR #50, scalar extremum proof](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/scalar.md). Summation by parts in that proof yields, for $m\ge k$,
$$
 \left\langle\binom{\cdot}{m},g_k\right\rangle
 =\sum_{l=k}^n\binom l k\binom{n+k-l}{k}\binom{l-k}{m-k}
 =\binom m k\binom{n+k+1}{m+k+1}.
$$
For $k>m$ the inner product vanishes by orthogonality. Thus the squared projection norm is
$$
 \sum_{k=j}^{m}\frac{\binom{m}{k}^{2}\binom{n+k+1}{m+k+1}^2}
 {\binom{2k}{k}\binom{n+k+1}{2k+1}}.                                    \tag{6}
$$
By uniform Stirling estimates $n^{-1}\log\binom A B$ differs by $O(\log(n+2)/n)$ from $L(A/n,B/n)$ where $L(x,y)=x\log x-y\log y-(x-y)\log(x-y)$ for $0\le y\le x\le3$. As $j\le k\le m\le j+I_n$, both $k/n$ and $m/n$ differ from $z=j/n$ by $o(1)$. Uniform continuity gives for each summand in (6) logarithmic rate $2L(z,z)+L(1+z,2z)-L(2z,z)=2B(z)+o(1)$. There are at most $n+1$ summands. Rows beyond degree $n$ vanish. This proves (5).

For every $a\le s$, the coefficients through $I_n$ of $\widetilde P^{[a]}(u,f(u))$ satisfy the same bound (5) in absolute value: they use at most $O_s(I_n+1)$ input terms, and each coefficient of a fixed power of $f$ is bounded independently of its index. Their common denominator has logarithm $o(n)$ by the [prefix denominator and dyadic bound in PR #46](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md) at index $I_n$. In particular (5) also bounds the numerator rate. The simple two-row arithmetic bound above retains its rate for these growing prefixes: requiring $\ell>I_n$ and tightening a band endpoint by $O(I_n)$ cost $o(n)$.

As a hand check, $B'(z)=\tfrac12\log(1-z^2)-\log(4z)$ and
$\max_{z\in[0,1]}(B(z)+cz)=\operatorname{arsinh}(e^c/4)$. Thus the two original rows alone force the translated jets through $a=10$ at degree 65, and through $a=11$ at degree 76. The inequalities are respectively $c_a\lambda-\operatorname{arsinh}(e^{c_a}/4)>h$. They use the projected coefficient comparison at $c_{10}=38/45$ and $c_{11}=42/55$. The following finite parameter certificate further improves both ranges.

## Additional matching *after* removing the common zero

Partition $z=j/n$ into the 50 closed bins $[i/50,(i+1)/50]$, $0\le i<50$. For a bin with upper endpoint $v$, $\widetilde P$ and $\widetilde P^{[1]}$ match to rate at least $\lambda-v$, with harmless integer floors. In the **$u$ basis** the complete coefficient array of $\widetilde P$ is bounded by $(n+1)2^n e^{hn}$ by its binomial translation. This gives
$$
 \log |[u^r]\widetilde P^{[a]}(u,f(u))|\le (h+\log2+o(1))n
$$
at any nonzero coefficient of a fixed linear-size prefix. Thus (2) of [the prime argument](arithmetic.md) applies to $\widetilde P$ with $h+7/10$ in place of $h+E_*(x)$. The local lemma uses integrality in $u$ and needs no shifted height hypothesis. The [exact replay](replay.py) performs two forward and backward sweeps over indices 2 through 18, accepting only strictly certified rational increases on the grid $1/120000$. Denote the resulting rates by $t_b$. All constants for the bin are independent of the coefficients and of the index $n$.

For a growing prefix $I_n=o(n)$ and every prime with $\ell>I_n$, a previously established $t_b$ with $b<a$ contributes a pair of powers in (1) for all the first $I_n+1$ rows whenever $(a-b)\ell+I_n<\lfloor t_b n\rfloor$. For a nonzero coefficient in this prefix the resulting lower rate for its numerator is at least $4\sum_{b<a}t_b/(a-b)$. The denominator costs $o(n)$ as above. Compare with (5). The certificate checks
$$
4\sum_{b<a}\frac{t_b}{a-b}>h+\sup_{z\text{ in the bin}}B(z)
\quad\text{for every bin and }2\le a\le14.                            \tag{7}
$$
On each bin $B$ is maximized at the endpoint nearest $1/\sqrt{17}$, or at that point if contained in the bin, with value then $\operatorname{arsinh}(1/4)<1/4$. The replay upper-bounds the logs by rational intervals and uses $1/4$ for a bin containing the maximum. The smallest certified positive gaps exceed $0.019166$ at degree 65 and $0.009548$ at degree 76. The [output](output.txt) records the number of successful rate updates and all 1,300 final checks across both parameter sets. These are checks on universal asymptotic inequalities, not a finite sample of input polynomials.

It follows uniformly along any sequence $I_n=o(n)$ that $\operatorname{ord} P^{[a]}(u-1,f(u))>j+I_n$ for all $0\le a\le14$ eventually. In particular $R_0$ is divisible by $(X-1)^{15}$. Equivalently some positive uniform linear excess beyond $j$ is necessary: a sequence along which the minimum excess divided by $n$ tends to zero would contradict the preceding arbitrary-$o(n)$ assertion (take a nonnegative integer prefix covering the offending excess). This does not specify the largest possible excess.

## Using the profile dimension

Assume there are $m\le15$ profiles, discarding $\mathbb Q(y)$-linear dependencies. Their Wronskian
$$
 W(y,Z)=\det(U_i^{[b]}(y,Z))_{0\le b<m,\,1\le i\le m}
$$
in the $X$ variable is nonzero. Indeed over $\mathbb Q(y)$ take a basis of the profile space with distinct degrees in $X$; the leading Wronskian coefficient is a nonzero Vandermonde in those distinct degrees times nonzero leading coefficients and fixed factorial factors. Let $D$ be the largest profile $y$-degree. Its bidegree is bounded by $(mD,ms)$. The functional transcendence of $f$ over $\mathbb Q(u)$ is proved from its logarithmic asymptotic in [PR #46, Theorem 1 and following argument](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md). Thus the map $V(y,Z)\mapsto V(u-1,f(u))$ is injective on this finite-dimensional bounded-bidegree polynomial space. Moreover the differential multiplicity estimate (F4) in [the factor proof](factor-profiles.md) bounds the order of the evaluated Wronskian by $O_s(D+1)$ uniformly over its coefficients, since $m\le15$; a pure-$y$ Wronskian has the same bound directly. If $D/n\to0$ along a sequence of representations, choose an integer $I_n=o(n)$ covering this order.

At independent variables $X,Z$ the adjugate identity gives
$$
 W(y,Z)P(y,X)
   =\sum_{b=0}^{m-1} S_b(y,X,Z)P^{[b]}(y,Z)
$$
with polynomial $S_b$ built from the profiles and cofactors. Denominators of the $\mathbb Q(y)$ multipliers in the original representation do not appear: Cramer's identity above is a polynomial identity after the multipliers are eliminated. Substitute $(y,Z)=(u-1,f(u))$. The left side, as a polynomial in the independent $X$ over formal series, has order $j+\operatorname{ord}W\le j+I_n$. Every term on the right has order $>j+I_n$, a contradiction. Hence no sequence can have $D/n\to0$, which yields the uniform positive lower bound in the theorem. For coefficient-matrix rank take the profiles independent of $y$; for the actual-degree corollary take the 15 monomials $1,X,\ldots,X^{14}$. The argument permits profiles to change with $n$ throughout.
