# Simultaneous separation for growing coefficient height

**Corollary (proved here).** Let $H$ be the maximum absolute
coefficient of a nonzero $F\in\mathbb Z[X]$ of degree at most two.
For all sufficiently large $H$, uniformly in $F$,
$$
               \max\{|F(G)|,|F(\eta)|_2\}>H^{-190}.                 \tag{15}
$$
This concerns the two values simultaneously. It gives no such
lower bound for a quadratic evaluated only at $G$.

**Rate check.** Use the [determinants in (1)–(5)](proof.md).
Put $M=D-U+(119/24)\log2-2\Lambda$ and
$W=5\log2-\Lambda-U$. For $n=4a$ the estimates there give
$$
 \begin{aligned}
 d_n^2\exp((U-D)n^2)|P_n(\eta)|_2
     &\le \exp((-M+o(1))n^2),\\
 \|P_n\|_1\,|P_n(\eta)|_2
     &\le \exp((-W+o(1))n^2).
 \end{aligned}
$$
Indeed $|P_n(\eta)|_2=2^{-\nu(d_n)-5n^2+o(n^2)}$ and
$\log d_n\le \nu(d_n)\log2+(\Lambda+o(1))n^2$.
Only the first line needs the upper bound on $\nu(d_n)$.

Write $L=\log H$. For an irreducible quadratic choose
$n=4\lceil99L/16\rceil$. Then $n/L\to99/4$. We use
$$
 M>0.04042625>4/99,\qquad
 190\cdot4/99>15/2,\qquad 189\cdot4/99>11\log2 .
$$
The first comparison covers the moving resultant cost
$n\log(2H)$. The others allow the [two stability bounds (16)](stability.md)
at nearby roots. All strict comparisons are [checked with
rational intervals](replay.py).

## 1. Dyadic rational approximations

We first record the companion bound
$$
       \mu_2(\eta)\le\frac{11\log2}{W}<6.609.                         \tag{18}
$$
Here $\mu_2$ is the supremum of $s$ for which
$|\eta-b/c|_2<H^{-s}$ for infinitely many reduced $b/c$,
$H=\max(|b|,|c|)$, $c>0$. For any $s>11\log2/W$ choose
$\kappa$ strictly between $1/W$ and $s/(11\log2)$.
Use $n=4\lceil\kappa L/4\rceil$. Such an approximation
at large $H$ gives $|P_n(b/c)|_2=|P_n(\eta)|_2>0$ by (16),
since $sL/n\to s/\kappa>11\log2$.
The nonzero integer $c^nP_n(b/c)$ gives
$$
 1\le H^n\|P_n\|_1\,|P_n(\eta)|_2
     \le \exp((1/\kappa-W+o(1))n^2),
$$
an impossibility. This proves (18).

## 2. Quadratic approximation

Suppose (15) fails along an unbounded sequence of heights.
For irreducible quadratics write $A$ for the leading
coefficient and $d$ for the nonzero discriminant. Its ordinary
absolute value is at most $5H^2$ and at least one, so
$|d|_2\ge1/(5H^2)$. In either algebraic closure the distance
between the two roots, times the local absolute value of $A$,
equals the local absolute value of $\sqrt d$. By the triangle
inequality at least one distance from the target to a root is
at least half the root separation at the real place, or the
whole separation at two. Thus the nearer roots $\alpha,\beta$
at the real and dyadic places satisfy
$$
             |\alpha-G|\le 2H^{-190},\qquad
             |\beta-\eta|_2\le \sqrt5 H^{-189}.
$$
By (16) and the strict comparisons above,
$$
 |P_n(\alpha)|\le d_n\exp((-D+o(1))n^2),\qquad
 |P_n(\beta)|_2=|P_n(\eta)|_2>0 .
$$
The resultant with $F$ is therefore nonzero by irreducibility.
For the other real-place root $\alpha^*$,
$|A|\max(1,|\alpha^*|)\le2H$ by the elementary root bound.
At two,
$|A|_2\max(1,|\beta^*|_2)\le1$ for the other root. Both follow
by comparing the leading term with the sum of the lower terms
when the root has absolute value above one. Hence
$$
 \begin{split}
 1&\le |\operatorname{Res}(F,P_n)|\,|\operatorname{Res}(F,P_n)|_2\\
  &\le(2H)^n\,\|P_n\|_1\,d_n\exp((-D+o(1))n^2)|P_n(\eta)|_2\\
  &\le \exp((4/99-M+o(1))n^2).
 \end{split}
$$
This is impossible.

For a linear or reducible quadratic $F$, factoring at two
and using $|A|_2\ge1/H$ gives a rational root $b/c$ with
$|\eta-b/c|_2\le H^{-189/2}$, allowing also a double root.
The reduced rational height is at most $H$ by the rational
root test after removing any power of $X$. This contradicts
(18) if the root heights are unbounded and irrationality of
$\eta$ if they are bounded. A nonzero constant cannot fail
(15). This proves the corollary.
