# PER-proposal-alephnan-20261128-triangle-rounding

## Scope and dependencies

Rafael Guevara directed this order-one follow-up to PR #89. Sections 1–3 give the supplied ChatGPT analytic argument (GPT-6.2, effort unexposed). They use the density and root limit in #89, equations (2) and (6), at `b441884d4bcfa520e344fdad63728950203e37c5`. The primitive denominator estimates use equations (9)–(10) of the same revision. The affine moments come from #12, equations (4)–(5), at `c61c6abeb07d53eb105d6cd2a5dd77b571adabff`. [PR #89](https://github.com/alephnan/CatalanTranscendence/pull/89) · [PR #12](https://github.com/alephnan/CatalanTranscendence/pull/12) · [Assignment, dependencies and credit](README.md#assignment-and-dependencies)

**Proved here.** The beta expectation has an expansion to every fixed order. The first two inverse corrections are negative, and at each rational slope $x\in(0,1/4)$ the expectation error is at least $c_x/m^2$ for every integer shift and all sufficiently large $m$. The companion arithmetic proof rules out bounded resultants for each fixed real quadratic irrational target and each limiting slope in $(0,1/4)$. Section 4 gives its conditional application to a conjugate of $G$ and identifies the remaining rate question. [Arithmetic proof](quadratic.md)

## 1. Uniform expansion

Fix a compact interval K inside (0,1/4). Set m=h+k and x in K, h=mx+delta, where delta is real and bounded; use beta parameters a=h+1/2, b_beta=k+1/2. Let F be the density in #89, extended by zero on [1/4,1], and lambda(m,h)=E[F(T)]. Define u=delta+1/2-x, q=x(1-x), b=1-2x, and mu_j=E[(T-x)^j]. Integration by parts of t^a(1-t)^b_beta (t-x)^j gives the exact identity

    (m+1+j) mu_(j+1) = (u+j b) mu_j + j q mu_(j-1),
    mu_0=1, mu_1=u/(m+1).

It holds for real h in [0,m], since both beta parameters are positive. For j=0 omit the last term. Induction yields mu_j=O(m^(-ceil(j/2))) uniformly on K and bounded delta. More precisely each moment is rational in z=1/m and regular at z=0; multiply the right side by z/(1+(j+1)z) and truncate formal power series to get coefficients of any fixed order.

To justify Taylor expansion despite the endpoints, choose a fixed radius around K contained in (0,1/4). For x in K and bounded delta, the weight t^h(1-t)^k has an exponentially small maximum off the x-neighborhood relative to its maximum near h/m, by the strict concavity of x log t+(1-x) log(1-t). A smaller fixed interval near x bounds the beta normalizer below at a rate with smaller gap. Integrating the remaining factor against the finite arcsine and triangle measures proves exponential smallness of both the tail probability and E[|F|; tail]. The same argument works for products with log(t/(1-t)) because this function and its product with F are integrable against the arcsine measure; the bounds in #89 establish F=O(1+|log t|). Taylor expand locally through degree 2N+1. The remainder is bounded by a constant times mu_(2N+2), and the term of degree 2N+1 is O(m^(-N-1)) by the signed recurrence. Thus for each fixed N,

    lambda(m,mx+delta)-F(x) = sum_(i=1)^N C_i(x,delta)/m^i + O(m^(-N-1)).

The constants are uniform for x in K and bounded delta. The coefficient C_i is the coefficient of z^i in sum_(j=1)^(2i) F^(j)(x) mu_j(z)/j!. In particular, writing derivatives at x,

    C1 = u F' + q F''/2,
    C2 = -u F' + (u^2+b u-2q)F''/2
         + q(3u+2b)F'''/6 + q^2 F''''/8.

For completeness C3=sum_(j=1)^6 p_j F^(j)/j!, where the ascending list of p_j is

    u,
    -3 b u+4q-3u^2,
    2b^2 u-10bq+3bu^2-13qu+u^3,
    2q(3b^2+7bu-9q+3u^2),
    5q^2(4b+3u),
    15q^3.

This is a fixed-order asymptotic expansion, not a claim that its infinite series converges or that truncation at a growing order gives exponential precision.

## 2. The exact real rounding target

For real h in [0,m], differentiating the integral and its normalizer gives partial_h lambda=Cov(F(T), L(T)), L(t)=log(t/(1-t)). Differentiation is valid by local integrability of endpoint logarithms for a,b_beta>0. The covariance is strictly negative: independent copies T,T' give twice the covariance as E[(F(T)-F(T'))(L(T)-L(T'))], nonpositive everywhere and strictly negative on a positive-measure set since F is strictly decreasing below 1/4 and L is strictly increasing. Locally Taylor expand F and L to first order, using mu_2=q/m+O(m^-2), mu_1=O(m^-1), absolute third moment O(m^-3/2) by Cauchy-Schwarz, and exponentially small log-weighted tails. This gives uniformly for bounded delta

    partial_h lambda(m,mx+delta) = F'(x)/m + O(m^-3/2).

Here L'(x)=1/q. Since F'<0 on K, first-order bracketing at delta=delta0 +/- 1 shows existence and uniqueness of a real root H_m(x) in [0,m] of lambda(m,H)=F(x), for all sufficiently large m. Its displacement from mx is bounded. Let

    delta0 = x-1/2 - q F''/(2F'),
    delta1 = -C2(x,delta0)/F'.

Substitute h=mx+delta0+delta1/m into the expansion through order two, then use the mean value theorem and derivative bound. This yields H_m=mx+delta0+delta1/m+O(m^-2). To get any fixed number of inverse corrections recursively, substitute a polynomial in 1/m for delta; the next unknown coefficient occurs with multiplier F' in the next C1 term, so is unique, and the derivative bound converts the next residual into an inverse-power error. For instance delta2=-(partial_delta C2(x,delta0)*delta1+C3(x,delta0))/F'.

Put r=sqrt(x), V=(1-r-2r^2)/(1-r), L0=(2-r)/(2r^2(1-r)), and D=(1/(2r))d/dr. Then F'=-(pi/4)L0/sqrt(V). Consequently R=F''/F'=D(L0)/L0-D(V)/(2V), R3=F'''/F'=D(R)+R^2, R4=F''''/F'=D(R3)+R R3. These identities give the explicit rational expressions

    delta0 = r(3r^3-4r^2+r-1)/(4(r-2)(2r-1)),
    delta1 = N(r)/(192r^2(r-2)^3(r-1)(r+1)(2r-1)^3),

where the ascending coefficients of N are

    64,-500,1392,-1126,-1346,3221,-2681,1481,-434,-513,761,-373,60.

The numerator of delta0 is negative and its denominator positive for 0<r<1/2. The denominator of delta1 is negative, and the polynomial 2^12(1+y)^12 N(y/(2(1+y))) has ascending coefficients

    262144,2121728,7462912,15029248,19411456,17648256,13108032,
    9472032,6502464,3477816,1229580,249318,21870.

All are positive, so delta1<0 throughout the interval. The positive coefficients give an exact integer certificate of the sign. Section 5 records the branch's symbolic cancellation and the original author's rational-jet checks.

## 3. Consequences for integer rounding

Write dist(t,Z) for the distance to the nearest integer. In a bounded strip containing H_m +/- 2 the derivative bound gives two-sided estimates c/m <= |partial_h lambda| <= C/m. Strict monotonicity shows the integer minimizer of |lambda-F(x)| is one of floor(H_m), ceil(H_m) (the nearest integer is not necessarily the exact minimizer because the function is nonlinear). Therefore, uniformly on K for large m,

    c dist(H_m(x),Z)/m <= min_(0<=h<=m, integer) |lambda(m,h)-F(x)|
                        <= C dist(H_m(x),Z)/m.

Any exponentially small error requires h in that bounded strip (outside it monotonicity gives an error at least c/m). It follows that for every rational x there exists c_x>0 such that every integer h has error at least c_x/m^2 for all sufficiently large m: the fractional parts of mx+delta0 form a finite set. Nonzero residues give distance bounded away from zero; zero residues give distance |delta1|/m+O(m^-2), with delta1 never zero. Ordinary rounding of mx already fails to cancel C1 when delta0<-1/2.

If x is irrational, exponentially good indices have natural density zero by equidistribution of mx+delta0 modulo one, since the O(1/m) displacement tends to zero. In fact successive such indices must have gaps tending to infinity: bounded gaps would give a fixed positive integer q0 repeated infinitely often and force q0*x to be an integer by subtraction. Neither fact rules out an infinite sparse sequence.

For any fixed gamma>0, the set of x for which there are infinitely many integer pairs (m,h) with error < exp(-gamma*m) has Hausdorff dimension zero: on K, F' is bounded away from zero and each m has at most m+1 intervals of length O_K(exp(-gamma*m)); the sum of the s-th powers of these diameters converges for every s>0. Exhaust (0,1/4) by compact intervals. Conversely this set is a dense G_delta: for each lower cutoff on m the union of the open error intervals is dense, since the exact roots in x, F^{-1}(lambda(m,h)), approach any interior x by taking h/m->x (from the expansion). The Baire theorem applies. Taking the countable intersection over positive integer gamma even permits arbitrarily fast exponential rates along subsequences for some irrational slopes. This is not a construction at the specified algebraic-conjugate slope. It demonstrates why a uniform exclusion over all real slopes is false, despite the dimension-zero exceptional set.

## 4. Primitive resultants at an exceptional slope

Assume $G$ has degree $d\ge2$ and primitive minimal polynomial $T$ with positive leading coefficient. Let $\alpha<G$ be a real conjugate and let $x=x_\alpha$ satisfy $F(x)=G-\alpha$. For the integer shift $h$ at $m=h+k$, write $P_{m,h}(X)=AX-B$ with $A=A_{m,h}>0$ and $\gcd(A,B)=1$. Its root is $B/A=G-\lambda(m,h)$. Along $m\to\infty$ with $h/m\to x$, #89 gives $B/A\to\alpha$ and $\liminf \log(A)/m\ge 2x$. The other roots of $T$ stay a positive distance from $B/A$, so

$$
R_{m,h}=|\operatorname{Res}(T,P_{m,h})|
       =A^d|T(B/A)|
       =\bigl(|T'(\alpha)|+o(1)\bigr)A^d|\lambda(m,h)-F(x)|.
$$

This identity and Section 3 show that bounded $R_{m,h}$ would require $\|H_m(x)\|_{\mathbb Z}=O(mA_{m,h}^{-d})$, where $\|t\|_{\mathbb Z}$ is the distance to the nearest integer. A subsequence with $\log R_{m,h}/m\to0$ would require $\limsup \log(\|H_m(x)\|_{\mathbb Z})/m\le-2dx$ along that subsequence. Sufficiency would also require control of the actual reduced denominator.

**Two positive rates under the algebraicity hypothesis.** At rational $x$, the lower bound of Section 3 gives $\liminf \log R_{m,h}/m\ge 2dx$. At any exceptional slope with $d\ge3$, Roth's theorem gives $|\alpha-B/A|\ge C_{\alpha,\varepsilon}A^{-2-\varepsilon}$ for each $\varepsilon>0$. Using $0<\varepsilon<d-2$ in the identity and letting $\varepsilon$ decrease gives $\liminf \log R_{m,h}/m\ge 2x(d-2)>0$. [Roth (1955), p. 2, Theorem](https://doi.org/10.1112/S0025579300000644)

**Proved here for quadratic targets.** For every fixed real quadratic irrational $\alpha$ and every sequence with $h/m\to x\in(0,1/4)$ and $m\to\infty$, the primitive pencil satisfies $A_{m,h}^2|\alpha-B/A_{m,h}|\to\infty$. This assertion uses the prime divisors of $A_{m,h}$ from #89 and the height bound derived from the affine moment recurrence in #12. It holds regardless of the arithmetic nature of $G$. [Fixed-level proof, (1)–(6)](quadratic.md)

**Conditional application to $G$.** If $G$ is quadratic with smaller conjugate $\alpha$, take any nearest integer $h_m$ to $H_m(x_\alpha)$ and write $P_{m,h_m}(X)=A_mX-B_m$. The two-sided derivative estimate in Section 3 gives $|\alpha-B_m/A_m|\asymp_{x_\alpha}\|H_m(x_\alpha)\|_{\mathbb Z}/m$ for that same rounding, including either choice in a tie. Hence (7) gives

$$
\frac{A_m^2}{m}\,\|H_m(x_\alpha)\|_{\mathbb Z}\longrightarrow\infty .
$$

For any fixed hypothetical degree $d\ge2$, (8) combines the exceptional-slope bounds with #89 away from those slopes to give $\min_{0\le h\le m}R_{m,h}\to\infty$ over integer shifts. Thus the order-one family cannot give a bounded resultant for such a $T$. [Applications (7)–(8)](quadratic.md#3-return-to-the-exact-rounding-target)

**Open.** At a hypothetical quadratic exceptional slope in general, can $R_{m,h}$ tend to infinity with $\log R_{m,h}=o(m)$ along some $h/m\to x_\alpha$? Ruling out every such subsequence would give a positive lower exponential rate uniform over shifts approaching this fixed $x_\alpha$. The proof fixes the signed integer level $s=A^2T(B/A)$ before choosing the unit orbit and counting splitting primes. A bound for varying $s$ is the missing step in that argument. The arithmetic nature of $G$ remains open.

## 5. Reproducing the checks

Run the commands in the [claim review](README.md#reproduce) from the repository root. The [verification record](verification.txt) gives the outputs and the two predecessor replay commands.

| File | What the run checks |
| --- | --- |
| [rounding_recheck.py](rounding_recheck.py) | 855 exact centered beta moments, 450 Taylor coefficients through order three, and all 13 positivity coefficients. |
| [arithmetic_replay.py](arithmetic_replay.py) | The saved certificate for 12 primitive pencils and their enclosures, 22 prime valuations and residues, 24 signed quadratic resultants, and the unit and nonunit examples. [Exact certificate](arithmetic_certificate.json) |
| [symbolic_recheck.py](symbolic_recheck.py) | SymPy 1.13.3 verifies three rational identities, including both inverse corrections. The 18 residuals computed with mpmath 1.3.0 are exploratory numerical checks. |
| [scripts/verify.py](../../../../scripts/verify.py) | The 16 repository tests, the saved 3,617-case ENC-0002 certificate, and local Markdown links. |

**Historical author checks (2026-11-28).** The supplied analytic note reports 294 moment comparisons and 49 derivative and inverse-correction comparisons on CPython 3.13.5. Those counts belong to the original author's run. Its original environment and file references are preserved in the [submitted note](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md#5-checks-and-integration). The branch replays above use separate implementations. The infinite-index conclusions come from the proofs in Sections 1–4 and in [quadratic.md](quadratic.md).
