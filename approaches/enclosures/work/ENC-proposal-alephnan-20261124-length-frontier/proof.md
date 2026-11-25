# From a finite core to a minimum in every degree

Let $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$. For a nonzero integer polynomial $P$, remove its initial power of $X$ and choose the overall sign so the resulting $Q$ has positive constant term. Write $\ell(Q)=\sum|q_j|$. Define
$$
 m_L=\inf\{|Q(G)|: Q(0)>0,\ Q\in\mathbb Z[X],\ \ell(Q)\le L\}.
$$
This quantity uses normalized polynomials. An initial factor of $X^v$ multiplies the magnitude by $G^v$ and preserves nonvanishing. No restriction on primitive content, height, coefficient signs or degree enters the infimum. The first minima are $m_1=1$ and $m_2=1-G$. For the second, a positive-constant two-unit polynomial is $2$ or $1\pm X^e$ with $e\ge1$.

## Cutting off the degree

Represent each integer coefficient by units of the same sign and list them in nondecreasing exponent order. Deleting the final unit of a length-$L$ polynomial gives one of length $L-1$ whose constant is still positive, for $L\ge2$. If the last exponent is $e$, the triangle inequality gives
$$
 |Q(G)|\ge m_{L-1}-G^e.
$$
Suppose $b\le m_{L-1}$ was certified. Fix a positive threshold $T<b$, and take $D$ with an outward bound $\mathrm{upper}(G^{D+1})< b-T$. Every normalized polynomial of length at most $L$ with $|Q(G)|\le T$ has length exactly $L$ and degree at most $D$. The strict threshold in this step matters when a positive minimum is sought. Setting $T=0$ instead gives a cutoff only for exact zeros. The argument is the tail lemma of the length-nine contribution, reproved here. [Predecessor proof](../ENC-proposal-alephnan-20261122-length/README.md)

## Verifying the finite core

The [driver](replay.py) obtains a rational interval for $G$ from the 300-term moment recurrence of [ENC-0001](../../README.md). It rounds down and up in units of $2^{-240}$ after each power multiplication. These intervals enclose $G^e$ by positivity. For each candidate, adding the signed intervals and then taking absolute value gives a fine enclosure of $|Q(G)|$.

Two separately implemented exact searches use different grids and enumerate the core differently. The [phase search](phase.md) chooses complete coefficients at increasing exponents. It obtains its input by an independent Euler finite-difference calculation. Its key test writes every remaining signed tail as $\pm G^e h$ and keeps only prefixes whose allowed magnitude can be rescaled to the interval for an admissible $h$. There are outward integer bounds on every division. The method can keep surplus prefixes, including when too few digits remain to test them.

The [direct search](search.cpp) uses units, starting with $+1$ at exponent zero. Its integer center $p_e$ satisfies $p_e\le 2^{112}G^e\le p_e+1$. If $|Q(G)|\le T$, its sum of signed centers lies within $E=\lfloor2^{112}T\rfloor+L$ of zero. For prefix sum $v$ with $r$ units left and next exponent at least $e$, it discards the prefix only if $|v|>E+rp_e$. A sorted map of signed pair sums exhausts the last two units, respecting equal-exponent signs. For three remaining units a table of absolute three-term sums is built with the first sign positive, since reversing all signs preserves the magnitude. The key records an integer bucket and the largest possible first exponent among its hash collisions. Before discarding a prefix, the search tests every bucket intersecting $[\max(0,|v|-E),|v|+E]$. The two bit tests can only report surplus occupied buckets, and the maximum-exponent table can only increase the allowed range. A retained prefix is still evaluated by exact integer addition. The sum of centers of any valid unit sequence has absolute value at most $15\cdot 2^{112}$, within signed 128-bit arithmetic.

The driver sorts the fine enclosures of every retained candidate whose interval meets $[0,T]$. It checks that the smallest has positive lower endpoint, has upper endpoint at most $T$, and lies strictly below every other candidate enclosure. Candidates outside the degree core and all discarded polynomials are above $T$ by the preceding arguments. This proves the stated global minimum and its uniqueness up to sign and removal of powers of $X$. Each new lower endpoint supplies $b$ for the next length.

The order of sparse coefficients in the saved certificate is ascending exponent, with positive leading sign. A change of sign for display reverses the signed interval. All winning polynomials are primitive; the search includes nonprimitive polynomials as well. Candidate intervals use inclusive endpoints and a common integer denominator specified in the certificate. No inference in the induction assumes transcendence or irrationality of $G$.

## What a general proof would need

The infimum defining $m_L$ is attained, for every $L$ and every real input $0<x<1$ in place of $G$. Take a sequence approaching the infimum. Pass to a subsequence with fixed length and signs of its ordered coefficient units. Successively pass to subsequences on which each exponent is constant or tends to infinity. The surviving finite exponents form a nonempty initial block because the first unit is at exponent zero. Its constant coefficient stays positive and units at the same finite exponent have the same sign. The discarded powers tend to zero, so the surviving integer polynomial attains the infimum. In particular, $m_L=0$ is equivalent to an actual relation of length at most $L$.

Consequently $G$ is transcendental exactly when $m_L>0$ for every positive integer $L$. The finite induction here only propagates from one verified length to the next after a new complete core search. It has no proved lower bound for the minima on all future cores. The same algorithm on an algebraic input can encounter zero, as its rational controls demonstrate.
