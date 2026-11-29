# A power of the index from distinct prime divisors in every fixed degree

For $w\in K^\times$ in a fixed number field, let $s_K(w)$ be the product of the *distinct rational primes* below its nonzero finite valuations, with empty product $1$. Keep the proportional interval $I_m=(c_0m,c_1m)$ and the requirement that $w$ reduce to $1$ at every prime above every $p\in I_m$. Write $h$ for absolute logarithmic Weil height.

**Theorem 3.** Fix $K$, $0<c_0<c_1$ and $C>0$. There exist $\kappa>0$ and $m_0$ depending only on these data such that, for every $m\ge m_0$, every $w\ne1$ satisfying the interval congruences and $h(w)\le Cm$ has
\[
                          \log s_K(w)>\kappa\log m .                 \tag{14}
\]
Under GRH for the Dedekind zeta functions of the normal fields $L,E$ in the proof, one instead has $\log s_K(w)>\kappa\sqrt m$, with a possibly different constant. The support away from the interval is free to vary. The linear height bound is part of both claims.

**Corollary 4.** Fix any primitive irreducible $T\in\mathbb Z[X]$ of degree $d\ge2$, with positive leading coefficient $a$. Fix an order bound $N$ and a positive-width prime interval as in (10) of the [quadratic application](quadratic.md). For the positive-leading primitive triangle pencils $P_{n,h,k}$ with $1\le n\le N$, let $m=h+k$ and $R=\operatorname{Res}(T,P_{n,h,k})$. For all sufficiently large $m$ in this strip, $R\ne0$ and
\[
 \operatorname{rad}(|R|)>m^\kappa,\qquad P^+(R)\gg\log m.         \tag{15}
\]
Here $P^+(R)$ is the largest rational prime factor and $\operatorname{rad}(s)=\prod_{p\mid s}p$ for $s\ge1$. Under the Dedekind GRH in Theorem 3,
\[
            \log\operatorname{rad}(|R|)\gg\sqrt m,\qquad
            P^+(R)\gg\sqrt m.                                      \tag{16}
\]
All constants can depend on $T,N,c_0,c_1$. The roots of $T$ may be nonreal, the leading coefficient may exceed one and the degree is fixed separately for each $T$. This strengthens the fixed-prime-support obstruction in submitted #97. Its separate fixed-field $abc$ argument gives a linear conditional rate in $m$.

## Fixed Kummer exponents with moving ramification

Extend to a fixed normal closure $F$ of $K$. Both the height and $s_K(w)$ remain the same, and the congruences persist at all primes of $F$ above the interval. Write $s=s_F(w)$. We argue by contradiction, taking a sequence $m\to\infty$ with $\log s=o(\log m)$ in the unconditional case, or $\log s=o(\sqrt m)$ under GRH. Nonidentity roots of unity are excluded eventually. Indeed they form a finite set in $F$ and each difference from $1$ has only finitely many rational prime divisors.

Fix any odd prime $\ell$ larger than the cutoff in [Theorem 1, Section 2](prime-interval.md#2-the-unconditional-comparison-is-uniform-in-both-fields). If $w$ is not an $\ell$th power in $F$, it remains a nonpower in $L=F(\zeta_\ell)$. In fact if $u^\ell=w$ in $L$, taking norms gives $w^{[L:F]}=N_{L/F}(u)^\ell$. Since $\gcd([L:F],\ell)=1$, Bézout's identity makes $w$ an $\ell$th power in $F$. Form $E=L((\sigma w)^{1/\ell}:\sigma\in\operatorname{Gal}(F/\mathbb Q))$ as in Theorem 1. The extension $L(w^{1/\ell})/L$ is Galois and its Galois group injects into the cyclic group of $\ell$th roots of unity. A nonpower therefore gives degree $\ell$, so $N_E\ge\ell N_L$.

The degrees are now bounded in terms of **fixed** $F,\ell$. Ramification belongs to the fixed rational primes ramified in $F$, to $\ell$, and to the divisors of $s$. Serre's inequality in Theorem 1 therefore gives
\[
                 \log(D_E N_E^{N_E})=O_{F,\ell}(1+\log s).         \tag{17}
\]
Here the prime support can change with $m$ or acquire arbitrarily large multiplicities. Every prime in $I_m$ splitting completely in $L$ splits in $E$ by the congruences and Hensel's lemma.

Unconditionally, (17) gives $\log(D_E N_E^{N_E})=o(\log m)$ for this fixed $\ell$. Thus $c_1m\ge(D_E N_E^{N_E})^b$ eventually. The fixed-field lower bound (8) and the varying-field upper bound (6) of Theorem 1 contradict complete splitting throughout $I_m$ when $N_E\ge\ell N_L$. Under GRH, (17) instead gives $\log D_E=o(\sqrt m)$, so the weighted estimate (9), applied at this fixed $\ell$, gives $V_E\le(h_I^2+o(1))m/N_E$, where $h_I=(c_1-c_0)/2$. For the fixed $L$ it gives $V_L\ge(h_I^2-o(1))m/N_L$. Uniformity in $E$ holds since its degrees for fixed $\ell$ are bounded. These inequalities contradict $V_E\ge V_L$. This use of GRH concerns only the Dedekind zeta functions of $L$ and $E$ for the fixed primes being tested and the varying example values $w$.

In either case, every fixed sufficiently large prime $\ell$ thus has $w\in F^{\times\ell}$ eventually on the putative sequence. The order of the quantifiers matters. Enumerate these primes and take a subsequence on which $w$ is simultaneously a power for each of the first $j$ at its $j$th index. Coprime powers combine by Bézout in the multiplicative group. If $x=a^u=b^v$ and $ku+lv=1$, then $x=(a^l b^k)^{uv}$. Thus on this subsequence $w=v^g$ for $v\in F^\times$ and integers $g\to\infty$. Northcott finiteness gives a positive height lower bound for nontorsion elements of $F$. Hence
\[
                  h(v)\le Cm/g,\qquad g=O_F(Cm).                   \tag{18}
\]

## Counting orders after extracting a high power

We use the final divisor count of #97. Its hypotheses at this stage are (18), fixed $F$, and local unit reductions at the interval primes. These reductions hold for $v$ because $w=v^g$ is a local unit there. For completeness, each split rational $p\in I_m$ gives a degree-one residue field, in which the order $d$ of $v$ divides both $g$ and $p-1$. [#97, Theorem 1, second part, 80fc10a26350f2c8992783633b6fcfb7a909aee0](https://github.com/alephnan/CatalanTranscendence/blob/80fc10a26350f2c8992783633b6fcfb7a909aee0/approaches/periods/work/PER-proposal-alephnan-20261128-conjugate-units/units.md)

* For $d\mid g$ with $d\le\sqrt g$, the rational primes of order $d$ divide the numerator ideal of $v^d-1$. Its log norm is at most $[F:\mathbb Q](d h(v)+\log2)$ by the height of $(v^d-1)^{-1}$. This numerator is nonzero since $v$ is nontorsion. In total there are $O(\tau(g)(m/\sqrt g+1)/\log m)$ such primes.
* For $\sqrt g<d\le\sqrt m$, Brun–Titchmarsh gives $O_I(m/(\varphi(d)\log m))$ primes in the residue class $1\bmod d$. As $d/\varphi(d)\le\tau(g)$ for $d\mid g$, the sum is $O_I(m\tau(g)^2/(\sqrt g\log m))$. [Maynard, *On the Brun–Titchmarsh theorem*, Theorem 1.1](https://ora.ox.ac.uk/objects/uuid%3Af34a2af4-c36d-4f9b-bad7-016a7a989203/files/m22685a8edf2e5142a452f7a8fd0f6ea3)
* For $d>\sqrt m$, counting all integers $1\bmod d$ suffices and gives $O_I(\tau(g)(1+\sqrt m))$ primes.

Since $g\to\infty$, $g=O(m)$ and $\tau(g)=g^{o(1)}$, the total is $o(m/\log m)$. But Chebotarev in the fixed field $F$ gives $\asymp_{F,I}m/\log m$ split primes in the interval. This contradiction excludes sequences with the stated little-oh support size. Failure of a uniform positive constant in (14) or its conditional counterpart would produce such a sequence, by choosing its $j$th ratio smaller than $1/j$ with $m\ge j$. This proves Theorem 3.

## Transfer to the primitive integer resultant

Let $F$ be the splitting field of $T$. Fix any two distinct roots $\alpha,\beta$. Equations (3)–(4) of #97 show that $R\ne0$ and $w=P(\alpha)/P(\beta)$ is different from $1$, with $v_{\mathfrak p}(w-1)=2$ for every prime above every rational $p\in I_m$ at sufficiently large $m$. The common denominator estimate of #93 and the bounded order give $h(w)=O_{T,N}(m)$. At every rational prime not dividing $aR$, all roots of $T$ are integral locally and their $P$-values have unit product $a^{-n}R$. Therefore all $P$-values are local units and $s_F(w)\mid\operatorname{rad}(aR)$. [#97, triangle remainder and height at 80fc10a26350f2c8992783633b6fcfb7a909aee0](https://github.com/alephnan/CatalanTranscendence/blob/80fc10a26350f2c8992783633b6fcfb7a909aee0/approaches/periods/work/PER-proposal-alephnan-20261128-conjugate-units/resultants.md)

Theorem 3 now gives $\log\operatorname{rad}|R|\ge\log s_F(w)-\log\operatorname{rad}(a)$. Removing this fixed additive constant proves the radical claims after shrinking the lower constants. Finally $\log\operatorname{rad}|R|\le\sum_{p\le P^+(R)}\log p\ll P^+(R)$ by the elementary Chebyshev bound (also by the prime number theorem). This proves the stated lower bounds for the largest prime. If $G$ were algebraic of degree at least two, every bounded-order interior exceptional slope identified by #89 has a positive-width prime interval, so (15) would hold there. The proof gives no exclusion of an algebraic degree of $G$.
