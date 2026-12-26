# Analytic identities and periods

For the maintained proof, start with the [module guide](../../lean/README.md), [main deduction](../../lean/FixedLoop/Core.lean) and [verification instructions](../../verification/README.md). The dated packages below document earlier revisions.

This track uses exact identities and periods to study Catalan's constant $G$. It owns `approaches/periods/`. The original reduction PER-0001 identifies a single integral generating the same field. The proof below uses two paths and a fixed period.

## PER-20261225 · A period proof of transcendence

[PER-20261225.fixed-loop](work/PER-proposal-alephnan-20261225-fixed-loop/README.md) proves in Lean that Catalan's constant is transcendental over $\overline{\mathbb Q}(\pi)$. The [joint theorem](../../lean/CatalanTranscendence.lean) proves algebraic independence of $\pi,G$ and linear independence of $1,\pi^2,G$. The [proof](../../docs/proof/Catalan-transcendence.pdf) uses a logarithm and an iterated integral on two punctured lines. It does not require the earlier integral reduction below.

[PR 192](work/PER-proposal-alephnan-20261221-closed-series/README.md) checks the rational result of Aravind Karthigeyan. The [PR 190 conditional reduction](work/PER-proposal-alephnan-20261216-polylog-velocity/README.md) now has its weight-two hypothesis as a separate corollary. [Detailed review and limits](../../docs/reviews/2026-12-25-catalan.md)

## PER-20261226 · Sharp approximation

[PER-20261226.irrationality-exponent](work/PER-proposal-alephnan-20261226-approximation/README.md) proves $\mu(G-c\pi^2)=2$ for every rational $c$. [PER-20261226.polynomial-minima](../../docs/approximation.md) gives the least size of integer polynomials at $G$ and at $(\pi,G)$ for each fixed degree, up to a height factor $H^{o(1)}$. This application also needs the curve-period subspace theorem.

## PER-0001 · A period equivalent to the original question

**Source statement checked, algebraic reduction derived here.** Let $\Delta=\{(x,y)\in\mathbb R^2\mid x,y\ge0,\ x+y\le1\}$ and put

$$I=\int_{\Delta}\frac{x^2y^2}{1-x^2-y^2}\,dx\,dy.$$

Eskandari, Murty and Nemoto give $I=-5/48+G/8$ after Theorem 1.1.1. Their theorem takes an integer $t\ge0$ and a rational polynomial $F$ invariant under $(x,y)\mapsto(-y,x)$ and divisible by $x^{2\lceil t/2\rceil}y^{2\lceil t/2\rceil}$. Under those hypotheses the integral of $F/(1-x^2-y^2)^{t+1}$ over $\Delta$ converges to an element of $\mathbb Q+\mathbb QG$. Here $F=x^2y^2$ and $t=0$. The explicit coefficients come from their displayed example. [Primary text, theorem and example](https://arxiv.org/html/2510.20648v1#S1.SS1)

Since $G=8I+5/6$, one has $\mathbb Q(G)=\mathbb Q(I)$. In particular, a proof that $I$ is transcendental would prove the same for $G$. In the other direction, an exact nonzero $Q\in\mathbb Z[X]$ of degree $m$ with $Q(I)=0$ gives the nonzero integer polynomial $48^mQ((6X-5)/48)$ vanishing at $G$. The affine identity itself is compatible with both possibilities.

**Next analytic step.** Expand $(1-x^2-y^2)^{-1}$ geometrically on the interior of $\Delta$. The terms are nonnegative, so monotone convergence and $\int_{\Delta}x^ry^s\,dx\,dy=r!s!/(r+s+2)!$ give

$$I=\sum_{n\ge0}\sum_{j=0}^{n}\binom nj
\frac{(2j+2)!(2n-2j+2)!}{(2n+6)!}.$$

Try to derive the published affine identity directly from this sum or another integral substitution. Record where a proposed special-value theorem applies, including its independence hypotheses and the coefficient field. An algebraicity claim needs an exact vanishing identity. An assumption such as a period conjecture stays attached to each consequence that uses it. The identity above is the starting point for this track's investigation.
