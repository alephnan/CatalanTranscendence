# PER-proposal-alephnan-20261128-triangle-rounding

## Scope and dependencies

Follow-up to [PR #89](https://github.com/alephnan/CatalanTranscendence/pull/89), submitted head `b441884d4bcfa520e344fdad63728950203e37c5`, `spectrum.md` (2), (6) and `primitive.md` (10), §3. Those claims are inherited, not independently accepted here; #89 was still open. [PR #12](https://github.com/alephnan/CatalanTranscendence/pull/12) at `c61c6abeb07d53eb105d6cd2a5dd77b571adabff`, proof (4), supplies the exact affine moments for a numerical cross-check. Refs #11. Canonical main at inspection was `9563b902a69e74bb37496c33d32a129ca894df1f`. The repository's GitHub issue/PR searches found #89 as the only open PR and no separate exceptional-slope contribution; this is not a literature novelty claim or a check of unpublished work. The proposed isolated write scope is `approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/`. Rafael Guevara directed the question; ChatGPT (GPT-6.2; effort not exposed) derived the proof and performed author checks. The repository's default 60-minute foreground budget applies; stopping rule is a rigorous rounding reduction and precise obstruction or gap.

**Proved here:** arbitrary fixed-order beta expansions, first two inverse corrections and their signs, a polynomial lower bound for every rational slope, and the exact moving-target criterion. **Conditional on #89 and algebraicity:** the consequences for the primitive resultant below. **Open:** exponential cancellation at the particular irrational slope of a hypothetical smaller real quadratic conjugate. No proof of irrationality, algebraicity or transcendence of G is claimed.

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

All are positive, so delta1<0 throughout the interval. The rational identities were checked by symbolic cancellation and independent rational jets; positivity is an exact integer certificate.

## 3. Consequences for integer rounding

Write dist(t,Z) for the distance to the nearest integer. In a bounded strip containing H_m +/- 2 the derivative bound gives two-sided estimates c/m <= |partial_h lambda| <= C/m. Strict monotonicity shows the integer minimizer of |lambda-F(x)| is one of floor(H_m), ceil(H_m) (the nearest integer is not necessarily the exact minimizer because the function is nonlinear). Therefore, uniformly on K for large m,

    c dist(H_m(x),Z)/m <= min_(0<=h<=m, integer) |lambda(m,h)-F(x)|
                        <= C dist(H_m(x),Z)/m.

Any exponentially small error requires h in that bounded strip (outside it monotonicity gives an error at least c/m). It follows that for every rational x there exists c_x>0 such that every integer h has error at least c_x/m^2 for all sufficiently large m: the fractional parts of mx+delta0 form a finite set. Nonzero residues give distance bounded away from zero; zero residues give distance |delta1|/m+O(m^-2), with delta1 never zero. Ordinary rounding of mx already fails to cancel C1 when delta0<-1/2.

If x is irrational, exponentially good indices have natural density zero by equidistribution of mx+delta0 modulo one, since the O(1/m) displacement tends to zero. In fact successive such indices must have gaps tending to infinity: bounded gaps would give a fixed positive integer q0 repeated infinitely often and force q0*x to be an integer by subtraction. Neither fact rules out an infinite sparse sequence.

For any fixed gamma>0, the set of x for which there are infinitely many integer pairs (m,h) with error < exp(-gamma*m) has Hausdorff dimension zero: on K, F' is bounded away from zero and each m has at most m+1 intervals of length O_K(exp(-gamma*m)); the sum of the s-th powers of these diameters converges for every s>0. Exhaust (0,1/4) by compact intervals. Conversely this set is a dense G_delta: for each lower cutoff on m the union of the open error intervals is dense, since the exact roots in x, F^{-1}(lambda(m,h)), approach any interior x by taking h/m->x (from the expansion). The Baire theorem applies. Taking the countable intersection over positive integer gamma even permits arbitrarily fast exponential rates along subsequences for some irrational slopes. This is not a construction at the specified algebraic-conjugate slope. It demonstrates why a uniform exclusion over all real slopes is false, despite the dimension-zero exceptional set.

## 4. Primitive normalization and remaining gap

Assume G has fixed degree d>=2, primitive minimal polynomial T with positive leading coefficient c, and smaller real conjugate alpha. Set x=x_alpha from #89, so F(x)=G-alpha. The actual n=1 polynomial is P=A(X-r_m), where r_m=G-lambda(m,h) is rational, A is its reduced denominator, and P has integer coefficients with content one. At h/m->x, r_m->alpha and #89 (10) gives liminf log(A)/m>=2x. Since the other conjugate distances stay bounded above and below by positive constants,

    |Res(T,P)| = (C_alpha+o(1)) A^d |lambda-F(x)|,
    C_alpha = c product_(beta!=alpha) |beta-alpha| > 0.

A bounded resultant thus requires dist(H_m,Z)=O(m A^(-d)); a rate tending to zero on the log/m scale requires limsup log(dist(H_m,Z))/m <= -2dx. The latter bound is only necessary, not sufficient, since the actual height may grow faster. The rational-slope theorem rules out bounded or zero-rate resultants at every rational exceptional slope, and gives liminf log|Res|/m>=2dx there.

For d>=3 there is a separate conditional obstruction from Roth's theorem (K. F. Roth, Rational approximations to algebraic numbers, Mathematika 2 (1955), 1-20, 168; see also Bugeaud, Extensions of the Cugiani-Mahler theorem, Theorem 1.1). For every epsilon>0 an algebraic irrational alpha admits |alpha-r_m| >= C(alpha,epsilon) A^(-2-epsilon). Choose epsilon<d-2; then liminf log|Res|/m >= 2x(d-2-epsilon), and letting epsilon decrease gives >=2x(d-2)>0. This uses the true reduced denominator, not an upper estimate. For d=2, the elementary quadratic norm bound is of order A^-2 and the resultant identity is precisely at the critical exponent; it does not improve to exponential divergence. No assertion that all irrational slopes fail is warranted.

First remaining obligation: for a hypothetical quadratic conjugate alpha, establish whether the actual distance dist(H_m(x_alpha),Z) can be O(m/A^2) infinitely often (or, more finely, obtain the exact constant for a proposed resultant contradiction). A lower bound exp(-o(m)) would exclude the exceptional slope in this regime; a sufficiently small upper bound retaining A, nonvanishing, and constants could support a contradiction under algebraicity. A fixed-order expansion alone cannot resolve exponentially small values, and ordinary inhomogeneous equidistribution supplies no bound for this particular slope. A precise next step is an arithmetic bound on this moving target, possibly exploiting the exact rational root from #12 and the prime valuation conditions in #89 rather than truncating at a fixed order. No claim extends to n>1.

## 5. Checks and integration

Run `python -B replay.py` from this directory. On CPython 3.13.5 this passed 294 exact beta moment comparisons (orders 0–8), fixed-order coefficient identities through the second order, 49 rational derivative and inverse-correction comparisons, and the 13 positive integer coefficients. `replay.txt` records the output. Optional author checks used SymPy 1.14.0 to cancel both rational-function identities and mpmath at 70 digits with exact rational affine moments from #12 to check second-order convergence at 18 (x,delta,m) triples; they are exploratory numerical checks, not enclosures of P(G) or independent proof review. `optional_checks.txt` records these results; the optional script is separate from the standard-library replay. No new polynomial certificate is asserted. Repository baseline `python -B scripts/verify.py` and #89's package replay were not run: the local container cannot resolve github.com and no private repository checkout is mounted. The GitHub connector allowed reading and overlap searches. Do not mark ready or claim baseline success until those runs are available. No changes to shared code or registry are proposed directly; proposed registry entry is the order-one exceptional-slope expansion, rational-slope obstruction and moving-target criterion, crediting the #89 and #12 predecessors. Maintainer retains all acceptance/merge decisions.
