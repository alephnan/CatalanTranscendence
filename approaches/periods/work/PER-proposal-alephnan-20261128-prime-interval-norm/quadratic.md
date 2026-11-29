# Quantifying the exceptional quadratic resultant

Let $P=P_{n,h,k}$ be the positive-leading primitive triangle polynomial and $m=h+k$. Fix positive $0<c_0<c_1<1$, and assume $m$ tends to infinity through indices with
\[
 \max\{\max(h,k)+n,\,2(\min(h,k)+n)\}<c_0m .                 \tag{10}
\]
Fix a primitive irreducible $aX^2+bX+c$ with $a>0$ and real roots $\alpha,\beta$. Put $K=\mathbb Q(\alpha)$ and write $S=\operatorname{Res}(aX^2+bX+c,P)$. Let $\mathfrak d$ be the denominator ideal of $\alpha$ and $w=P(\alpha)/P(\beta)$.

**Theorem 2.** There exists $\kappa>0$ depending only on the fixed quadratic and interval such that $|S|>m^\kappa$ for all sufficiently large indices under any one of the following conditions:

1. $\mathfrak d=\bar{\mathfrak d}$.
2. $f(n)\le\eta\log m$, where $f(y)=\log(3+y)\log(2+\log(3+y))$ and $\eta>0$ is a sufficiently small constant depending only on the fixed quadratic and interval. This includes every bounded order and every $n\le m^{\eta'/\log\log m}$ for some fixed $\eta'>0$.
3. Some finite prime of $K$ above a rational prime not dividing $a$ has $v_{\mathfrak q}(w)\ne0$.

Under Dedekind GRH for the fields used in the proof, **every** sequence satisfying (10) has $\log|S|\gg\sqrt m$. The GRH conclusion permits unbounded orders and unequal denominator ideals.

## 1. Algebraic input from the triangle pencil

PR #93, §§1-3, reduces the algebraic integer $a^nP(\alpha)$ in the basis $1,a\alpha$. For every prime $p\in(c_0m,c_1m)$ beyond a fixed finite set, the constant coefficient of this remainder is a $p$-unit and the linear coefficient has valuation exactly two. Hence $S\ne0$, $w\ne\pm1$, and $w\equiv1$ at every prime above every $p$ in this interval. Section 2 of that predecessor gives $\log(2\|P\|_1)=O(n(m+n)+n\log(n+1))$. Since (10) implies $n<m$, we have
\[
 \log\max(|w|,|w|^{-1})=O_T(m^2).
\]
Indeed the larger absolute embedding of $P(\alpha)$ is bounded by $\|P\|_1\max(1,|\alpha|,|\beta|)^n$ and the product of the two absolute embeddings is $|S|a^{-n}\ge a^{-n}$. [PR #93, proof at 1b39a47843a64d5423d5b90a446bda2eaa508560](https://github.com/alephnan/CatalanTranscendence/blob/1b39a47843a64d5423d5b90a446bda2eaa508560/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-growth/proof.md)

For large $m$, $w$ cannot be a global unit. Otherwise write $w=\pm\epsilon^j$ for a fixed fundamental unit $\epsilon>1$. Then $0<N=2|j|=O_T(m^2)$. At the $\asymp m/\log m$ split rational primes of the interval, the order of $\epsilon$ in a residue field divides $N$ and $p-1$. For $d\mid N$, $d\le\sqrt m$, primes of order $d$ divide the nonzero integer $N_{K/\mathbb Q}(\epsilon^d-1)$, whose log absolute value is $O_T(d+1)$. For $d>\sqrt m$ there are at most $1+c_1m/d$ integers congruent to $1\bmod d$ in the interval. These bounds give $O_T(\sqrt m\,\tau(N))=m^{1/2+o(1)}$ possible primes. This is uniform in the level $S$ and contradicts the required split-prime count. [PR #90, §2b, at b37bf00c268ed0632f40b730d34f0919257468bf](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/quadratic.md)

The integral ideal $I=\mathfrak d^n(P(\alpha))$ satisfies $I\bar I=(S)$, as $\mathfrak d\bar{\mathfrak d}=(a)$. In particular $NI=|S|$. From
\[
 (w)=(I/\bar I)(\bar{\mathfrak d}/\mathfrak d)^n
\]
we get, with the notation of [Theorem 1](prime-interval.md),
\[
 B_{\rm out}:=\sum_{\mathfrak q\nmid a}|v_{\mathfrak q}(w)|\log N\mathfrak q
       \le2\log |S|,\qquad B_K(w)\le2\log |S|+2n\log a .    \tag{11}
\]
Indeed each integral ideal's total weighted valuation is its log norm and $N\mathfrak d=N\bar{\mathfrak d}=a$. In the balanced case $\mathfrak d=\bar{\mathfrak d}$ the first bound holds for *all* primes. Theorem 1 gives assertion 1 immediately. In particular it applies at every order in (10) for an integral-trace quadratic.

## 2. The support at primes of the leading coefficient is fixed

For an unbalanced denominator ideal it is possible to improve on substituting the second, linear-in-$n$ bound of (11) directly into Theorem 1. Use its construction with $F=K$. Since $\bar w=w^{-1}$ only one radical is needed:
\[
 L=K(\zeta_\ell),\qquad E=L(w^{1/\ell}),\qquad
 N_E=\ell N_L\le2\ell(\ell-1).
\]
The possible ramification at rationals dividing $a$ has fixed support, even if its valuations grow with $n$. At the other primes supporting $w$, the log-sum of rational primes is at most $B_{\rm out}/g$, where $g$ is the gcd of all nonzero finite valuations. The discriminant argument (4) of Theorem 1 gives
\[
 \log(D_E N_E^{N_E})
 \ll_{T,I}\ell^2\big(1+\log\ell+B_{\rm out}/g\big).         \tag{12}
\]

For the unconditional upper prime count use the abelian subgroup $H=\operatorname{Gal}(E/L)$ of $\operatorname{Gal}(E/\mathbb Q)$. It is cyclic of prime order $\ell$. All its nontrivial characters are coprime powers of one primitive character. Their kernels on every local unit subgroup coincide, so they have the same finite conductor $\mathfrak f$. Let $Q=N_{L/\mathbb Q}\mathfrak f$. The conductor-discriminant formula gives $D_E=D_L^\ell Q^{\ell-1}$. From (7) of Theorem 1 and (12) we deduce
\[
 \begin{aligned}
 \log(D_L Q N_L^{N_L})
 &\ll_{T,I}\ell\big(1+\log\ell+B_{\rm out}/g\big)\\
 &\ll_{T,I} f(g)+\log(2|S|)
 \ll_{T,I} f(n)+\log(2|S|).                                 \tag{12a}
 \end{aligned}
\]
Indeed $\ell\ll\log(2g)$, $\ell/g$ is bounded, (11) gives $g\ll_T n+\log(2|S|)$, and $f(2z)\ll f(z)$, $f(z)\ll 1+z$. If $B_{\rm out}>0$, then $g\le B_{\rm out}/\log2$, so the final bound in (12a) improves to $O_{T,I}(\log(2|S|))$ for arbitrary $n$. Thorner and Zaman's Theorem 1.4 applied to this $H$ and the identity conjugacy class gives $\pi_E(y)\le C_1\operatorname{Li}(y)/N_E$ for $y\ge(D_L Q N_L^{N_L})^{b_1}$, with absolute $b_1,C_1$. The signed exceptional-zero term and multiplicative error have the same absolute upper bounds as in (6). [Thorner and Zaman, Theorem 1.4 and (2-18)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

For the unconditional comparison with $|S|\le m^\kappa$, $\ell\ll_T\log m$ because $n<m$. Here $K$ is quadratic, so a count in rational arithmetic progressions supplies the lower bound even at this larger modulus. Every $p\equiv1\pmod {|D_K|\ell}$ splits in $L$, outside the fixed ramified primes. Indeed these primes split in the quadratic field of discriminant $D_K$ by the quadratic splitting criterion, and split in the cyclotomic field by their residue modulo $\ell$. Take the cutoff larger than $|D_K|$ so $\ell$ is coprime to this discriminant. By Siegel–Walfisz at **both** proportional endpoints, uniformly for the modulus $q=|D_K|\ell\ll_T\log m$, the number in $(c_0m,c_1m)$ is at least
\[
 \frac{(c_1-c_0)m}{2\,|D_K|\,\ell\log m}                    \tag{13}
\]
for all sufficiently large $m$. For example, use the theorem with modulus bound $(\log y)^2$ at $y=c_im$ and the absolute error $O(y\exp(-c\sqrt{\log y}))$. The modulus is admissible at the smaller endpoint as well. [Koukoulopoulos, *The Distribution of Prime Numbers*, Theorem 12.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Every counted prime splits completely in $E$, as in Theorem 1. Under hypothesis 2, (12a) places $c_1m$ above $(D_L Q N_L^{N_L})^{b_1}$ if $\eta$ and $\kappa$ are sufficiently small. Indeed if the final implied constant in (12a) is $A$, take $b_1 A(\eta+2\kappa)<1/2$ and then increase $m_0$. Hypothesis 3 gives that range independently of $n$. The resulting upper bound allows at most $2C_1c_1m/(\ell(\ell-1)\log m)$ such primes, since $N_L\ge\ell-1$. Choose the fixed cutoff so $\ell-1>8C_1c_1|D_K|/(c_1-c_0)$, before choosing $\eta,\kappa$. This contradicts (13). Decrease $\kappa$ to cover all three cases. For $n\le m^{\eta'/\log\log m}$, $f(n)\le(2\eta'+o(1))\log m$, so $\eta'<\eta/3$ suffices.

In particular, if an unbalanced quadratic at larger orders gave subpolynomial $|S|$, every nonzero valuation of $w$ would eventually lie above a prime dividing $a$. At a rational prime away from $aD_K$, this makes the exponents in $I$ and $\bar I$ equal. Its exponent in $NI=|S|$ is then even, either because the two split prime ideals occur with equal exponents or because an inert prime ideal has residue degree two. Thus the squarefree kernel of such a level is supported on primes dividing $aD_K$. This necessary condition concerns the exceptional orders left after Theorem 2.

## 3. A different scale under Dedekind GRH

Assume as in Theorem 1, §3, GRH for the Dedekind zeta functions of $L,E$. If $\log|S|\le\kappa_1\sqrt m$ then $\ell=O_T(\log m)$ even for $n$ proportional to $m$. Formula (12), (11) and the boundedness of $\ell^2/g$ give
\[
 \log(D_E N_E^{N_E})\ll_T
 \kappa_1\sqrt m+O_T((\log m)^2\log\log m).
\]
The second term is $o(\sqrt m)$. With the nonnegative interval weight in (9) of Theorem 1, the contribution from $\log D_E$ to the upper bound for $V_E$ is at most $(O_T(\kappa_1)+o(1))m/N_E$. The other upper error is $O_I(\sqrt m)=o(m/N_L)$. The same weighted lower bound $V_L\ge(h^2-o(1))m/N_L$ follows from (7) and $\ell=O_T(\log m)$. Choose $\kappa_1$ as in that proof. This gives the claimed GRH contradiction for every order in the prime interval.

## What remains open

For a hypothetical quadratic $G$, the exceptional slope of #89 has $0<x<1/4$ and satisfies (10) for bounded orders and, more generally, for $n=o(m)$. At order one, this supplies an unconditional power lower bound in $m$ in the precise varying-level problem of #90. A rate $\log|S|\gg m$ would be strictly stronger than the unconditional or the Dedekind-GRH results here. The bounded-order $abc$-conditional linear lower bound in #93 uses another hypothesis. The mathematics here limits these triangle resultant searches and does not decide the degree of $G$.
