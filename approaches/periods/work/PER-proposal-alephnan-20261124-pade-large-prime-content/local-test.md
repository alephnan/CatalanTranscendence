# Which good primes in the square border survive specialization?

The input here is (3) in the [border bound](border-bound.md) at an index with $\det H\ne0$ over $\mathbb Q$. A *good prime* means $p>6n+3$; this is a condition on Taylor denominators, not on ranks or the final coefficient.

## Two output rows distinguish forcing from evaluation

Take $C(1)=1$. Let the two rows of $T$ be
$$
 \begin{aligned}
 T_{A,B_j}&=-\sum_{k=0}^{n-j} f_k, & T_{A,Q_j}&=-s_{n-j},\\
 T_{B,B_j}&=1, & T_{B,Q_j}&=0 .
 \end{aligned}
$$
Indeed $A(1)$ is minus the sum of the first $n+1$ coefficients of $BF+CF^2$. The $(1-z)Q$ term telescopes and the constant $C(1)$ contributes $-\sum_{k=0}^n s_k$. Thus the two monic outputs are
$$ (\alpha,\beta)^\top=(-\textstyle\sum_{k=0}^n s_k,0)^\top - T H^{-1}h. \tag{1} $$
All the displayed input data are in $\mathbb Z_{(p)}$. The leading coefficient of the **primitive specialized** polynomial is the lcm of the two output denominators. Bounding denominators of the whole vector $H^{-1}h$ instead can miss cancellation at $z=1$.

**Corank-one test (proved here).** Suppose $\operatorname{rank}_{\mathbb F_p}H=m-1$ and $d=v_p(\det H)>0$. Take invertible matrices $U,V$ over $\mathbb Z_{(p)}$ that split off $m-1$ unit pivots, so $UHV=\operatorname{diag}(I_{m-1},t)$ with $v_p(t)=d$. Define
$$ u=v_p((Uh)_m),\qquad v=\min_{i=A,B}v_p((TV)_{im}). $$
Then, with $v_p(0)=+\infty$,
$$ \boxed{\,v_p(c_n)=\max(0,d-u-v).\,} \tag{2} $$
In (1) insert $H^{-1}=V\operatorname{diag}(I,t^{-1})U$. All but the last coordinate contribute only $p$-integral terms. The last term in output $i$ has valuation $u+v_p((TV)_{im})-d$. If this is negative, an integral term cannot cancel it; otherwise the output is integral. Taking the least common denominator proves (2), independently of the choices of pivots. This test works at any multiplicity $d$ under its stated corank hypothesis. It is not asserted for higher corank: contributions from multiple singular directions can then cancel.

In particular, at a simple determinant zero ($d=1$), let $\ell$ and $r$ be nonzero left and right nullvectors of $H\bmod p$. The prime survives if and only if **both** $\ell^\top h\ne0$ and $Tr\ne0$ modulo $p$. The first test asks whether the forcing column reaches the missing row direction; the second asks whether at least one specialized coefficient sees the missing column direction. At larger $d$, (2) measures partial loss from either source, not just vanishing modulo $p$. This is a test with a square matrix and two projections instead of three full bordered determinants.

## Finite corollary without factoring a large integer

For $1\le n\le24$, $R_n$ equals the part of $|\operatorname{num}\det H|$ supported on good primes, as an **exact integer**. The comparison is by full primitive normalization, division by every small prime to exhaustion and equality of the two remaining integers, not by a search cutoff on large primes. By equation (5) of the [bound](border-bound.md), $\min_i v_p(D_i)=0$ at **every** good prime for each of these indices. Some border is therefore a unit, so $[H\mid h]$ has full row rank modulo every such prime. If a good prime divides $\det H$, the corank of $H$ is exactly one, and its full determinant valuation survives in the specialized leading coefficient. No all-index coprimality or squarefreeness is claimed.

To exercise (2) a separate calculation sieves the finite certificates at good primes through $10,000$. It tests all 21 hits by unit pivots modulo $p^{d+1}$ from an alternative partial-fraction expression for $[z^k]F^2$. All 21 have $d=1$ and positive leading valuation. Seven synthetic cases at $p=11,d=4$ exercise partial cancellation, complete cancellation, and a truncated coordinate past the precision cap; those seven examples are linear-algebra tests, **not** extra Catalan indices. [Code](verify.py) · [record format and remaining obligation](README.md)
