# PER-proposal-alephnan-20261212-cubic-transfer

## Assignment and scope

Rafael Guevara requested progress toward transcendence. The
coordinator assigned a bounded M2 investigation of the cubic
slope lattice, then explicitly requested a self-contained
proof of the Fricke alternative and its arithmetic. The
original reservation began at 05:22 UTC on 12 December 2026.
The coordinator extended the session to 07:00 UTC, reserving
the last fifteen minutes for checks. The sole writer is
OpenAI Codex, GPT-6, effort not exposed.

The fresh checkout started at canonical
`8f3d44aee4be3954c7ebd805303549c01ff2ee64`. Before writing
the Fricke proofs it fast-forwarded to canonical
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
The five priority reviews still need the maintainer's independent
review handoff. None is a mathematical input here.
The initial open PR check covered #138, #143–144 and #147–155.
The refresh also checked #156–158. The Jacobi paths in
#155, #156 and #158 use different integral kernels. The
mixed determinant pencils and the quadratic tests in the
other open work do not make this change of variable or use
this lattice.

The first experiment kept the cubic coefficients of #142,
allowed a small direction error and weighted it inside
a rank-four lattice. Under hypothetical rationality the
short solutions still admit a three-dimensional kernel.
Counting direction errors in that kernel did not give
nonvanishing. This motivated a change of both the real
interval and the arithmetic. The input test was a positive
margin after charging all large primes and proving the
leading integer is nonzero. The first Fricke filter
$z^{18}(1-6z)^2$ met it with quotient $26.84$ in the
[rate comparison](proof.md). Adding the common quadratic
factor gives a quotient below $25.881$ and also makes
the original two-row determinant decay exponentially.
This is the scope of the submission. The reservation name
records the starting test.

## Sources and credit

These are predecessors and method comparisons. Their proofs
are treated as unreviewed for this use. All required
mathematical steps are derived in this package.

* [#136, Theorem 1 and the single-row obstruction](../PER-proposal-alephnan-20261211-cartier-periods/proof.md)
  at `a38f7bc114c34ff737df2a8ff383087991f3bfc2` gives
  the cubic construction over $\mathbb Q(\sqrt3)$. The
  order-two involution used here leads to a different
  recurrence over $\mathbb Q(\sqrt2)$.
* [#140, Theorems 1–2](../PER-proposal-alephnan-20261211-cubic-hankel/proof.md)
  at `ba3eab4c7f69aca8c9745ae77ac24087e14af234` proves
  a common multiplier modulo $p^2$ in the cubic recurrence,
  with adjacent exact-match volume favorable at four slopes.
  This package instead uses Vandermonde sums and Cartier
  extraction before the Fricke diagonal. For (1) the
  adjacent exact-match volume fails at every slope.
* [#142, equations (3)–(6), the all-slope theorem and (13)](../PER-proposal-alephnan-20261212-filtered-cubic/proof.md)
  at `fd059ce44a659a3534cee72f44313c5d7bedd99c` introduces
  polynomial filtering, the crossing-prime estimate and the
  short-input test for the cubic pair. Its design has opposite
  signs for the two densities. Here both are positive, the
  rational direction can deviate from the specified slope,
  and the first comparison in (L6)–(L7) is needed to exclude
  zero leading coefficient. The numerical benchmark uses its
  polynomial and formal volume parameters only. The exact
  basis reduction and the enclosures in `short.py` and
  `replay.py` follow the method in that package's replay.
* [#41, ``1–2](../PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)
  at `807c9d57414326227e802b10f270d56f04133f1c` and
  [#140, dyadic test](../PER-proposal-alephnan-20261211-cubic-hankel/dyadic.md)
  at its revision above identify the dyadic normalization.
  We give the calculation for (1) directly in (L1)–(L3)
  and repeat the short irrationality proof for the optional
  valuation test.
* [#141, positive moments](../PER-proposal-alephnan-20261212-binomial/proof.md)
  at `e87fe2e337e49df6e6afc38a485e8b84cf44becc` uses
  trigonometric densities on two intervals for rational
  slopes. Its Hankel determinant criterion is distinct from (7).

**Source statement checked.**
[Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2,
equation (1.12)](https://arxiv.org/pdf/1802.00085#page=5)
bounds the difference between the prime log sum in a reduced
residue class and $x/\varphi(q)$ by $O_q(x/\log x)$ for fixed
$q\ge3$. Only $q=4$, $a=1,3$ are used. No priority claim or
external computation is asserted.

## Author replay

Run from this directory with Python 3.10 or later, standard
library only. The development interpreter was Python 3.14.7.

```sh
python3 -B replay.py | diff -u output.txt -
```

The replay compares `witnesses.json` exactly. Passing `--write`
regenerates that file instead. The controls have the following
scope.

* `rates.py` brackets the critical points, reciprocal endpoints
  and logarithms by rational inequalities. The cubic line
  substitutes the polynomial and numerical parameters of
  #142 into (4). It does not run a cubic proof.
* `arithmetic.py` checks (M2)–(M4) by the diagonal through
  index 60 and computes (1), its Wronskian, odd denominator
  and dyadic estimates through index 960. The test of (L2)
  uses the first 962 terms of the dyadic sum. For every odd
  prime through 31 and every pair of offsets $0\le l,j<p$,
  it checks both congruences (6), including the derivative
  from (5), a total of 3354 positions.
* `short.py` uses integer Bézout transformations to impose
  the output conditions and optionally the direction kernel.
  For approximate matching the last coordinate uses the
  multiplier $\operatorname{den}(r)\,2^{\lceil n\tau/\log2\rceil}$
  in place of $e^{n\tau}$. This fixed-factor rounding gives
  an integral lattice for the listed cases. The code verifies
  the exact volume identity and the Gram–Schmidt data.
  It takes the first vector for exact matching, and for
  approximate matching searches combinations with coefficients
  in $[-j,j]$ for $j=1,2,4$, stopping at the first radius
  with a witness to the sign test. The witness is the shortest
  among those passing at that radius.
* The `volume` column is log covolume for the measured lattice.
  The `gs` and `basis` columns take the minimum Gram–Schmidt
  length and maximum basis length. The `input` column uses
  the full measured length. The `height`, `length` and
  `value` columns are for the primitive positive-leading
  polynomial in the rate check. The `signed` column takes the
  maximum absolute real error of the raw input at the two signs.
  All these logs are divided by $n$. The last column gives
  the unscaled valuation of the raw integer $t$.
  Log diagnostics in the finite tables use floating point.

To enclose $G$, expand
$1/(1+x^2)=\sum_{j\ge0}(1-x^2)^j/2^{j+1}$ in its integral
against $-\log x$ on $[0,1]$. The integrals of the numerators
are
$$
 \int_0^1 (1-x^2)^j(-\log x)\,dx
   =\left(\prod_{i=1}^j \frac{2i}{2i+1}\right)
      \sum_{i=0}^j\frac1{2i+1},
$$
by differentiating the beta integral
$\int_0^1 x^a(1-x^2)^j dx=
\prod_{i=1}^j(2i)/\prod_{i=0}^j(a+1+2i)$ at zero.
Each integral is at most one, so the tail after 2400 terms
is at most $2^{-2400}$. For $\pi$, the replay uses
$\pi=16\arctan(1/5)-4\arctan(1/239)$ by the tangent addition
formula, with 600 and 601 terms in the alternating expansions.
Integer square root supplies the endpoints for $\sqrt2$.
After using $s^2=2$, the errors are affine separately in each
of the three enclosed variables $g,\gamma,\sqrt2$.
Taking all corners therefore suffices.
Primitive polynomial evaluations are rounded outward to a
grid of step $2^{-360}$. Each record also gives the value
interval at $G$ itself for clarity about the variable.

The controls are author checks on finite inputs. They provide
no certificate of nonvanishing along an unbounded sequence.
