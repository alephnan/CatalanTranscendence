# One bulk prime strip obstructs every asymptotically diagonal slope

This is the shortest route to the all-diagonal result. It uses the two-digit congruence in [the prime-block lemma, (1)–(2)](block-strips.md), not a rank or density conjecture.

## Exact valuation on the whole strip

Let $n\ge1$, $h,k\ge0$ be integers, $d=h+k$. For every prime $p>131$ satisfying
$$
 \frac{2(\max(h,k)+n)}{3}<p<\min(h,k)
 \tag{1}
$$
the positive-leading primitive triangle polynomial $P=AM$ satisfies
$$
 v_p(A)=2n,\qquad
 \overline{p^{2n}M(Y/p^2)}=(Y-\epsilon\,131/210)^n,\quad \epsilon=(-1)^{(p-1)/2}.
 \tag{2}
$$
The strict inequalities imply $p<h,k<3p/2$, $h+n,k+n<3p/2$, $2p<d$ and $d+2n-2<3p$. In particular $p>n$. In the beta product for $B_n(h,k)$ the two half-factorials of the mass each have valuation one; $d!$ has exactly two. All shifted numerator factors and denominator factors are units (respectively between consecutive relevant odd multiples of $p$ after doubling, and strictly between $2p$ and $3p$). Thus $v_p(B_n)=0$.

Put $N=(p-1)/2$, $e=k+N-p$; then $0\le e<p$. For the raw scaled series the digit law through $q=2$ and the binomial weight give
$$
 (1-x)^k\sum_m(p^2a_m+b_mY)x^m
 \equiv (1-x)^e (1-x^p)\sum_{q=0}^2(\epsilon a_q+b_qY)x^{qp}
 \pmod{(p,x^{3p})}.
$$
A weighted entry at index $m=h+i+j$ is $(-1)^k$ times the coefficient of $x^{m+k}$. Every such degree is in $[2p,3p)$, so **only the digit-two block contributes**; a coefficient outside that block's support is simply zero. Therefore each entry modulo $p$ is a scalar multiple of
$$
 \epsilon(a_2-a_1)+(b_2-b_1)Y
 =\epsilon\,131/1680-Y/8 .
$$
The determinant of the slope matrix is a unit. Consequently dividing by that leading coefficient gives exactly the monic power in (2). Its constant coefficient is a unit; $p>131$ avoids the exceptional residue zero. Before reduction all coefficients of $p^{2n}M(Y/p^2)$ are $p$-integral. Thus the constant coefficient of $M$ costs exactly $2n$ powers of $p$, and no other coefficient costs more. This establishes (2) **after** taking primitive content. Unlike the case near $16n$ at slope eight, no row division is needed here.

**Finite boundary audit.** The exclusion of $p=131$ matters: at $n=17,h=k=136,p=131$, the same entry identity makes every scaled constant divisible by $p$ and the leading determinant is a unit. Divide the constants by one more $p$ with the slope unchanged, i.e. use the entries for $p^nM(Y/p)$. From the original moments their constant and leading determinants are $88,108\bmod131$, so the monic constant is $93\bmod131$. Therefore $v_{131}(A)=17$, not $34$. This single prime has no asymptotic effect. [Exact replay](block_replay.py)

## All finite diagonal slopes

If $h/n,k/n\to a>2$, (1) has prime logarithm mass $((a-2)/3+o(1))n$ by the ordinary prime number theorem. Hence it adds $2(a-2)/3$ to the lower rate of $\log A/n^2$, or $4(a-2)/3$ to that of the score. It is disjoint from $p>4(d+n)$ and from all strips in [the repeated-boundary argument](block-strips.md): for $j=1$ their limiting lower endpoint is $a+1/2>a$; for $j\ge2$ their upper endpoint is at most $(a+1)/2<2(a+1)/3$. At $a\le2$ use only the zero extra bound, so the new term is $4(a-2)_+/3$ for all finite slopes.

There is no need for a slope-by-slope numerical chart for positivity. Write $L=\log4$ and $D=\log(16/9)$. Replacing the expectation in [the real comparison (2)](proof.md) by $(3/4)^{nk}$, the exact beta product yields, when $k\ge1$,
$$
 \log M(G)\ge-n(n-1+h)L-n\log2
 +n\log\frac{n}{2\mathrm e(h+2n)}
 +nk\log\left[\frac34\left(1+\frac{2(h+n-1/2)}{k+n-1}\right)\right].
 \tag{3}
$$
In fact $B_n(h,1)/B_n(h,0)=(1/2)_n/(h+n)_n\ge[n/(2\mathrm e(h+2n))]^n$ using $n!\ge(n/\mathrm e)^n$. For $B_n(h,0)/B_n(h,k)$, apply Jensen to the convex function $x\mapsto\log(1+(h+n-1/2)/x)$ at the mean $(k+n-1)/2$ of the $nk$ denominators $t+i+1/2$. For $k=0$ omit the last term. At finite diagonal slopes, (3) gives $\liminf n^{-2}\log M(G)\ge-(1+a)L+a\log(9/4)$. The old prime band alone gives $\liminf n^{-2}\log A\ge2$. Thus
$$
 \liminf n^{-2}\log(P(G)\|P\|_1)\ \ge\
 4-L-aD+\tfrac43(a-2)_+\ \ge\ 4-L-2D>1.4629.                \tag{4}
$$
The minimum is at $a=2$: $D>0$ and $4/3-D>0$. This coarser proof needs neither the Jacobi curvature gain nor the narrow anti-diagonal strips; they sharpen the numerical bound at eight.

## Unbounded and nonconvergent slopes

If $h/n\to\infty$ and $k/h\to1$, the strip in (1) has endpoints $(2/3+o(1))h$ and $(1+o(1))h$. Fixed proportional interior intervals and the PNT give $\liminf \log A/(nh)\ge2/3$ from (2) alone. In (3), the one-step error divided by $nh$ is $O(\log(2+h/n)/h)=o(1)$, the first term tends to $-L$ on this scale, and the last term contributes $\log(9/4)+o(1)$. Therefore
$$
 \liminf\frac{\log(P(G)\|P\|_1)}{nh}\ \ge\ \frac43-D>0.7579 . \tag{5}
$$
No uniform large-prime estimate from the finite-slope regime is used in (5).

For a possibly nonconvergent sequence with $h-k=o(n)$, take a subsequence approaching the lower limit of the $n^{-2}$ score, then a further subsequence on which $h/n$ tends to a point of $[0,\infty]$. A finite limit gives the same slope for $k/n$ and (4) applies. At an infinite limit $k/h\to1$, so the normalized score there tends to $+\infty$ by (5). This proves the uniform bound (4), with its rightmost constant, for **all** such sequences, without a cutoff on $h/n$. It does not claim to handle all unbalanced weights.
