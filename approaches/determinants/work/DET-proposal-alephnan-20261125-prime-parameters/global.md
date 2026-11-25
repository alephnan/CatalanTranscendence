# A uniform obstruction over all admissible parameters

**Theorem 7, proved here with an exact finite cover.** For every $n,b,q,h>0$ and $0\le g<n/2$, let $F$ be the exact source odd-pole function, $W$ the globally weighted coefficient exponent (1), and $\mathcal I_N^{\rm abs}$ the absolute value integral for the actual real determinant as in (6). At every rational shape the following bound holds. The continuous rate inequality used in the proof holds for arbitrary real proportions.

$$
 2\int_0^H F(\theta)\,d\theta+W+
 \liminf_N N^{-2}\log\mathcal I_N^{\rm abs}\ >\ \tfrac12n^2.            \tag{11}
$$

Thus no choice of geometric parameters and no pointwise optimization of the real integral can produce a negative quadratic-norm exponent from the odd pole count and (1) alone. This is a statement about a specific upper estimate, with the entire dyadic cost already waived. A proof using that global height and absolute real integral must save more than $n^2/4$ per $N^2$ in the **single** clearing rate, compared with the odd-pole area, on any subsequence that gives a strict negative exponent. The savings can come from sufficiently strong valuations or from passing to the actual primitive polynomial. Signed real cancellation and a sharper conjugate bound are further possibilities. [Definitions of $F,W$](envelope.md) · [Quadratic normalization and sector bound](sector.md)

## Monotonicity of the pole area

Normalize $n=1$ by homogeneity and split the roles of $g$ by temporarily writing $H=L+g_H+h$ and $A=b+q+2g_A$, with $g_H,g_A\ge0$. The original parameters have $g_H=g_A=g$. With these definitions $F$ is nondecreasing pointwise in each of $b,q,h,g_H$ and nonincreasing in $g_A$.

First, in the second branch $T\le[1+q-\theta]_+$ and $S\le\min(\theta,1+q)$. Hence $R=1+q-T-S$ already lies in $[0,1+q]$ without the positive-part operation. Increasing $g_A$ can only increase the missing count on the first branch and $T$ on the second. In the latter branch both $1+R$ and $2R+T+E$ are nonincreasing. Increasing $H$ alone increases the subtracting maximum in the missing count, decreases $S$ and increases $E$. The two branches agree where $H=2\theta$. Indeed $u=\theta$, $S=0$, $[L-\theta]_+\le\theta$, and both values are $2-[T-q]_+$. At $\theta=H$ the second branch is zero. This handles all changes of branch and support, including increases in $h$ or $g_H$.

When $b$ increases, both $H$ and $L$ increase by the same amount. On the first branch $\max(b,H-2\theta)$ increases by exactly that amount, and the preceding minimum grows no faster. On the second branch

$$
 T=[\min(q+2g_A,\,1+q-\theta)]_+
$$

is independent of $b$. The term $S$ is nonincreasing because $\max(b,H-\theta)$ increases with slope one and $\min(\theta,L)$ grows no faster. The term $E$ is nondecreasing because $\min(b,H-\theta)$ increases with slope one and $[L-\theta]_+$ grows no faster.

When $q$ increases, the growth of $H$ can only help. With $H$ fixed on each linear piece, the first-branch minimum grows at slope at most one, offset by the outgoing $-q$. In the second branch with $\theta<L$, $S$ is constant, $0\le T'\le1$, $E'\ge-1$, and $R'=1-T'$, with derivatives in $q$. Thus $R'\ge0$ and $(2R+T+E)'\ge0$. With $\theta>L$ instead, $T=0$, $0\le S'\le1$, $E'=0$, and $R'=1-S'\ge0$. The inequalities extend to the switching points by continuity. Equivalently, first increase $H$, then increase $L,A,q$ to their new values while retaining $L\le H$. This proves all monotonicity assertions, including for the split $g$ variables.

## Certified cover on the normalized parameter space

For $b+q+h\ge20$, the analytic lower estimate at the end of [Corollary 6](sector.md) exceeds $-5.541+20(0.316)=0.779$, even at maximal corank everywhere. For $b+q+h<20$ it suffices to cover

$$
       (b,q,h,g)\in[0,20]^3\times[0,1/2].
$$

The interface includes zero weights and $g=1/2$ solely to bound the closure of the continuous elementary expressions. The finite proof uses the single set of rational arcsine intervals in (10). In each box its lower bounds come from the following three operations.

1. For the pole term take $b,q,h,g_H$ at their lower endpoints and $g_A$ at its upper endpoint. Compute the integral exactly. The implementation builds rational piecewise-affine graphs from additions, minima and maxima, inserting every affine crossing before integrating the resulting trapezoids.
2. For $W$ use the component monotonicities following (10). All entropy and Gram integrals are evaluated from the primitive $x^2(\log x/2-1/4)$ of $x\log x$. The logs and square roots are enclosed in rational intervals.
3. For (7) round each fixed constant down to a multiple of $2^{-32}$ after grouping the triangular contribution into the squared first and second Vandermonde terms. Each such coefficient multiplies a nonnegative monomial. Increasing $b,q$ decreases the resulting lower polynomial, so use their upper endpoints. For fixed $g$ this polynomial is affine in $h$. For either endpoint of $h$ it is quadratic in $g$ with the same quadratic coefficient $a$. In a $g$ interval $[r,s]$ a quadratic is bounded below by its smaller endpoint value minus $\max(a,0)(s-r)^2/4$; this follows from its linear interpolant. Use the smaller of the resulting four endpoint values before the correction.

The deterministic checker begins with this one box. It accepts a leaf if these exact bounds strictly exceed $1/2$, or if its minimum $b+q+h$ is already at least 20. Otherwise it bisects its longest side, with widths in $g$ multiplied by four for this choice. The two children share their common face and together cover their parent. There are exactly 2,592 bisections, 2,581 directly certified leaves and 12 analytically exterior leaves. The smallest directly certified value exceeds $0.500045$; the largest dyadic endpoint denominator is $2^8$. Each terminal comparison is rational. This proves (11) by the sign-sector inequality (8), and homogeneity restores arbitrary $n$. [Executable finite cover](global_cover.py) · [Rational logarithms, radicals and piecewise-affine operations](replay.py)
