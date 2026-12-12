# Two Gaussian paths for Catalan's constant

## 1. Rate check and theorem

Can the logarithms in a family of Jacobi integrals be removed by
joining several endpoints? For a fixed rational $\kappa$ we would
want integer linear forms in $1,G-\kappa\pi^2$ with nonzero values
tending to zero. This suffices for irrationality by multiplying by
a hypothetical fixed denominator. Obtaining it for every rational
slope would settle M2, since $\pi^2$ is irrational. Here
$G=L(2,\chi_{-4})$ and $\chi_{-4}$ has signs $+,-$ at residues
$1,3$ and vanishes on even integers. We will see a loss even
before requiring an exponential decay rate.

Take the principal logarithm on the segments from $1$ to $s$ and put
$$
 \begin{split}
 F(M)&=\sum_{s=i,-i}\int_1^s M(y)
             \frac{\log y-\log s}{y-i}\,dy,\\
 V(y)&=(y-1)(y^2+1),\qquad
 P_n(y)=\frac1{n!}\left(\frac{d}{dy}\right)^n V(y)^n,\qquad
 \omega=V'(i)=-2-2i.
 \end{split}                                                   \tag{1}
$$
The endpoint at $i$ is removable. The $n$ derivatives are available
at all three endpoints. The price is a third factor in $V$.

**Theorem.** Fix $J\ge0$ and any $A_j\in\mathbb Z[i][n,y]$ for
$0\le j\le J$. Put
$$
 M_n=\sum_{j=0}^J A_j(n,y)P_{n+j}(y),\quad
 B(n)=\sum_{j=0}^J\omega^j A_j(n,i),\quad
 L_n=\operatorname{Re} F(M_n).
$$
Assume $B$ is not the zero polynomial. By §2 the only formal
slots of $L_n$ are $1,G,\pi^2$ with rational coefficients.
The last two are $-2\operatorname{Im}(\omega^n B(n))$ and
$\operatorname{Re}(\omega^n B(n))/8$. Let $h_n>0$ be the
unique rational multiplier giving integer coefficients of gcd
one for all sufficiently large $n$.

* **Arithmetic.** For every $\epsilon>0$, up to $X$ with
  $O_\epsilon(X^{3/4})$ exceptions,
  $$
      \frac{\log h_n}{n}\ge 2-\tfrac32\log2-\epsilon .
                                                               \tag{2}
  $$
  The exceptional count improves to $O_\epsilon(X^{2/3})$ if
  the coefficients of $B$ lie on a single rational line in
  $\mathbb Q(i)$. This includes every fixed slope on a
  residue class modulo eight. All implied constants can depend
  on the chosen polynomials.
* **Integral.** Let $z$ be the root of $2z^3-z^2+1=0$ in the
  upper half-plane and $\lambda=V(z)/z$. Then $1.052<|\lambda|<1.053$.
  Outside $O(X/\log X)$ exceptions up to $X$,
  $$
                \log|L_n|=n\log|\lambda|+O(\log n).
                                                               \tag{3}
  $$
* **Primitive values.** Outside the combined exceptions,
  $$
      \log|h_n L_n|/n>1.010
  $$
  for sufficiently large $n$, by taking $\epsilon$ small.
  The log of the primitive coefficient height divided by $n$
  is between $2-o(1)$ and $4+\tfrac32\log2+o(1)$ in the sense
  of (2), allowing an arbitrary fixed positive tolerance. Indeed
  the two target slots together have size
  $\exp((\tfrac32\log2+o(1))n)$ and (3) has smaller exponent.
  For the upper bound use (4) below with degree $2n+O(1)$
  and the prime number theorem.

All statements apply to a fixed finite menu of such choices,
even if a different one is selected at every $n$. Clearing
fixed rational functions of $n$ before the test changes raw
rates by $o(1)$. Fixed backward shifts are covered by reindexing.
In particular, to produce $G-\kappa\pi^2$, one can take $J=0$
and for each residue $r=n\bmod 8$ multiply $P_n$ by a constant
proportional over $\mathbb Q$ to $(16\kappa+i)/\omega^r$.
Passing to primitive coefficients in the two slots
$1,G-\kappa\pi^2$ only changes the multiplier by a bounded
factor depending on $\kappa$.

Here are the [exact controls](witnesses.json) with $A_0=i$
and $2+3i$, degree $2n$ and $8\mid n$. Entries are natural
logarithms divided by $n$. Decay uses a minus sign.

| $n$ | $\kappa$ | primitive multiplier | raw decay | primitive height | primitive value |
|---:|---:|---:|---:|---:|---:|
|48|0|2.453319|.056270|3.507481|2.397049|
|96|0|2.758043|.020850|3.804984|2.737194|
|192|0|2.881074|.011037|3.924405|2.870037|
|48|1/24|2.394801|.033345|3.471851|2.361456|
|96|1/24|2.750165|.009255|3.808550|2.740910|
|192|1/24|2.896223|.003902|3.945276|2.892322|

The table uses the two-slot normalization. The raw decay in these
examples is still positive, so the sign of its limiting rate
requires proof. [The saddle calculation](integral.md) treats all
fixed combinations, including cancellations of the first
asymptotic terms. [The prime calculation](primes.md) measures
the actual primitive loss after all common factors. Stop this
family on every set of positive upper density. The result leaves
open specially selected sparse subsequences, growing lists of
shifts and other path systems.

## 2. Exact removal of the logarithms

Let $T=\pi^2/8+2iG$. For $M=\sum_j m_j y^j$ over $\mathbb Q(i)$,
$$
 F(M)=M(i)T+\mathcal R(M),\qquad
 \mathcal R(M)=-\sum_j m_j i^j\sum_{k=1}^j
            \frac{i^{-k}(i^k+(-i)^k-2)}{k^2}.
                                                               \tag{4}
$$
In particular, if $M$ has Gaussian integer coefficients,
$\operatorname{lcm}(1,\dots,\deg M)^2\mathcal R(M)\in\mathbb Z[i]$.

For $M=1$ use the primitive
$$
 (\log y-\log s)\log(1-y/i)+\operatorname{Li}_2(y/i)
$$
along the interiors, taking endpoint limits. Its logarithmic
product vanishes at $s$ and cancels between the two lower
endpoints because $\log i+\log(-i)=0$. The result is
$\operatorname{Li}_2(1)+\operatorname{Li}_2(-1)-2\operatorname{Li}_2(-i)=T$.
This follows directly from the absolutely convergent series and
$\sum m^{-2}=\pi^2/6$. For example the latter follows by Parseval
on the sine series of $x$ on $[-\pi,\pi]$, with coefficients
$2(-1)^{m+1}/m$.

For $M=y^j$ subtract the value $i^j$ inside the integral. The
quotient $(y^j-i^j)/(y-i)$ has antiderivative
$\sum_{k=1}^j i^{j-k}y^k/k$. Integration by parts again kills
both endpoint logarithms together, giving (4). Finally
$P_m(i)=\omega^m$ by the order-$m$ zero of $V^m$ at $i$.
This proves the slot assertion. No assumed independence of
any of the constants is used.
