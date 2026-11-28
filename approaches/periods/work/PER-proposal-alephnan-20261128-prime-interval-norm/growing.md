# What survives at growing triangle order in every fixed degree

Use the notation of [Corollary 4](radical.md), now allowing all orders $n\ge1$ in (10). Let $F$ be the fixed normal splitting field of $T$ and $k=[F:\mathbb Q]$.

**Corollary 5.** If any quotient $w=P(\alpha_i)/P(\alpha_j)$ for distinct roots of $T$ has a nonzero valuation at a prime outside the divisors of $a$, then $|R|>m^\kappa$ for all sufficiently large indices with that property. The constants depend only on $T,c_0,c_1$. On any sequence with $\log|R|=o(\log m)$, the prime factorization of $|R|$ is eventually a $d$th power away from the divisors of $aD_F$.

Under Dedekind GRH for the fields $L,E$ constructed for these quotients, every order satisfying (10) instead has
\[
          \log|R|\gg\sqrt m,\qquad
          \log\operatorname{rad}|R|\gg\frac{\sqrt m}{\log m},\qquad
          P^+(R)\gg\frac{\sqrt m}{\log m}.                         \tag{19}
\]
At bounded order (16) gives the larger lower bound $\gg\sqrt m$ also for the latter two quantities. The full-order bound (19) is conditional. The first assertion of Corollary 5 is unconditional.

## Maximal powers and finite valuations

Equations (3)–(4) of #97 apply at every order in (10). In particular $p>n$, so the linear coefficient in the scaled monic power is a unit and $v_{\mathfrak p}(w-1)=2$ for all primes above $I_m$ at sufficiently large $m$. Thus $w$ is defined, $R\ne0$ and $w\ne1$. Since $F$ has only finitely many roots of unity, the interval congruences also exclude nonidentity torsion for sufficiently large $m$. Equation (5) of #93 gives $\log\|P\|_1=O(n(m+n)+n\log(n+1))$. As (10) implies $n<m$, the inequalities $h(P(\alpha_i))\le\log\|P\|_1+n h(\alpha_i)$ and $h(w)\le h(P(\alpha_i))+h(P(\alpha_j))$ give $h(w)=O_T(m^2)$. This quadratic upper bound is insufficient for Theorem 3's order count. [#97, coefficient and height calculations](https://github.com/alephnan/CatalanTranscendence/blob/80fc10a26350f2c8992783633b6fcfb7a909aee0/approaches/periods/work/PER-proposal-alephnan-20261128-conjugate-units/resultants.md) · [#93, uniform height bound](https://github.com/alephnan/CatalanTranscendence/blob/1b39a47843a64d5423d5b90a446bda2eaa508560/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-growth/proof.md)

Let $g$ now be the largest positive integer such that $w=v^g$ in $F^\times$. It exists for every nontorsion $w$, because the positive height gap in $F$ gives $g\ll_F h(w)=O_T(m^2)$. For any $\ell\nmid g$, an $\ell$th root in $F$ would combine with the $g$th root by Bézout to give a $g\ell$th root. Take the prime $\ell$ of (2) and construct $L,E$ as before. Then $w$ is a nonpower already in $L$ by the norm argument in Theorem 3, and $N_E\ge\ell N_L$. This choice applies to a global unit as well. Also $\ell=O_T(\log m)$ and every finite valuation of $w$ is divisible by $g$.

For each rational $p\nmid a$ all $P(\alpha_i)$ are integral at every $\mathfrak p\mid p$, and their product is $a^{-n}R$. It follows that $|v_{\mathfrak p}(w)|\le v_{\mathfrak p}(R)$ there, even for nonreal roots. Summing over $p\nmid a$ gives
\[
 B_{\rm out}=\sum_{\mathfrak p\nmid a}|v_{\mathfrak p}(w)|\log N\mathfrak p
                  \le k\log|R| .                                    \tag{20}
\]
Consequently the rational primes supporting $w$ outside $a$ have log-sum at most $k\log|R|/g$. At primes of $a$ the support is fixed. Equations (2)–(4) and Serre's root-discriminant inequality give the two simultaneous estimates
\[
 \begin{aligned}
 \log(D_E N_E^{N_E})&\ll_T\ell^{k+1}(1+\log\ell+k\log|R|/g)\\
 &\ll_{T,I}(\log m)^{k+1}\log(2+\log m)+\log(2|R|),                \tag{21}\\
 \log D_E/N_E&\ll_{T,I}1+\log\ell+\log\operatorname{rad}|R|.      \tag{22}
 \end{aligned}
\]
For (21), $\ell^{k+1}/g$ is bounded by (2). For (22) the ramification set is contained in the rational divisors of $D_F\ell aR$. The additional factors above $a$ have constant log-sum for fixed $T$.

If $B_{\rm out}>0$, then $g\le B_{\rm out}/\log2$. In (21) the first line is now $O_{T,I}(\log(2|R|))$, since $\ell^{k+1}(1+\log\ell)\ll_{F,I}g$. Under $|R|\le m^\kappa$ this puts the upper count (6) in range for small fixed $\kappa$. Also $\ell=O_{T,I}(\log\log m)$ so (7)–(8) give the lower count throughout the interval. This contradiction proves the first assertion. On a subpolynomial sequence every pair of quotients must therefore eventually have zero valuations outside $a$, because there are only finitely many pairs. At any $p\nmid aD_F$ and $\mathfrak p\mid p$ the $d$ evaluations $P(\alpha_i)$ have common valuation. Their product has valuation $v_p(R)$, as the ramification index is one. Thus $d\mid v_p(R)$, proving the stated factorization restriction.

## The conditional bounds

Take the weighted counts $V_L,V_E$ from [Theorem 1, Section 3](prime-interval.md#3-conditional-comparison-under-dedekind-grh). Since $N_L=O_{T,I}(\log m)$, the same estimate gives $V_L\ge(h_I^2-o(1))m/N_L$ with $h_I=(c_1-c_0)/2$. It also gives
\[
 V_E\le h_I^2 m/N_E+O_I\big(\sqrt m(\log D_E/N_E+1)\big),\qquad V_E\ge V_L .
\]
If $\log|R|\le\kappa_1\sqrt m$, (21) makes the logarithmic discriminant error at most $(O_{T,I}(\kappa_1)+o(1))m/N_E$. The polylogarithmic term in (21) is $o(\sqrt m)$ for this fixed $F$. The remaining $O_I(\sqrt m)$ is $o(m/N_L)$, and $N_E\ge\ell N_L$ with $\ell\ge5$. A sufficiently small fixed $\kappa_1$ gives a contradiction.

If $\log\operatorname{rad}|R|\le\kappa_2\sqrt m/\log m$, (22) bounds the error instead by $O_{T,I}(\kappa_2)m/\log m+O_{T,I}(\sqrt m\log(2+\log m))$. The latter term is $o(m/N_L)$ and $m/\log m\ll_{T,I}m/N_L$. Again small fixed $\kappa_2$ contradicts the lower count. Chebyshev's bound for the largest prime factor now completes (19). Only the weighted estimates in this subsection require Dedekind GRH.
