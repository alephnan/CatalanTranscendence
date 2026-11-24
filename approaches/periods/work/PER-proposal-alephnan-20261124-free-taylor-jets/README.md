# PER-proposal-alephnan-20261124-free-taylor-jets · Derivatives forced by one Catalan Taylor zero

Fix $T>0$. For each sufficiently large fixed $s$ there are nonzero endpoint polynomials $W(X)=P(0,X)$ from the original **single** Taylor condition of PR #46, with integral coefficients, $\deg_y P\le n$, $\deg_XP\le s$ and $H(P)\le e^n$, at every sufficiently large $n$. For the explicit parameters below, *every* qualifying form satisfies
$$
 |\partial_y^i\partial_X^aP(0,G)|\le e^{-Tn}\quad
 \text{for }i+a\le k,\qquad
 k\sim\frac{\sqrt s}{2t(\log s)^{3/2}},\quad
 t=\frac{T+2+\log4}{\log(3+\sqrt8)}.
$$
Set $\lambda=\tfrac12\sqrt{s/H_s}$ and prescribe order $\lfloor\lambda n\rfloor$ at $u=0$ for $P(u-1,f(u))$, where $H_s$ is the harmonic sum and $f(u)=F(u/(2-u))$ with $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$. Then $f(1)=G=L(2,\chi_{-4})$. The first odd-prime pole of $f$ forces further exact Taylor zeros of the partial $X$-derivatives, without imposing extra linear equations. At a hypothetical algebraic $G$ of fixed degree $d$, taking $T=d$ forces $A^{k+1}\mid W$ for its minimal polynomial $A$. There is ample degree for those factors; this package gives no new degree exclusion.

| Evidence | Result |
| --- | --- |
| Proved here | A Pascal minor at each odd prime yields the integral valuation (1) and the simultaneous, bidirectional Taylor-order propagation rule (2). Higher-index matching can refund denominator powers of lower derivatives even below the current Taylor row. [Prime weights](arithmetic.md) |
| Proved here | Explicit single-condition parameters give the mixed-partial theorem above, improving the $s^{1/8}$ power of the grouped-winding argument for the same setting. A comparison sequence also bounds the attainable growth **within rule (2)** at this parameter scale. [Endpoint theorem and comparison proof](multiplicity.md) |
| Proved here | In both matched degree-65/76 tests of PR #50, every sufficiently large-index admissible nonzero form has coefficient rank at least 16. More generally, in any representation over $\mathbb Q(y)$ by at most 15 profiles of $X$-degree at most $s$, one profile has $y$-degree at least $\epsilon_s n$. This allows the profiles to vary with $n$ and have unrestricted heights. [Wronskian and prime proof](profiles.md) |
| Proved here | A different product obstruction uses just the zeroth equation. At each sufficiently large index in either matched family, some irreducible bivariate factor has initial multiplicity at least three, and its individual contact order and $y$-degree grow at least linearly in $n$. [Factor theorem and explicit degree bound](factor-profiles.md) |
| Finite exact checks of asymptotic inequalities | At the specific degree-65/76 parameters, the propagation rule forces positive linear contact at the **Taylor origin** through derivatives 40 and 42, respectively. These contact rates are individually recorded; the larger derivative counts do not imply that many small endpoint derivatives. [Exact rational output](output.txt) |

For the degree-65 proposal, the second derivative is matched through an order of at least $\lfloor51882n/120000\rfloor$ and the fortieth through $\lfloor84n/120000\rfloor$. At degree 76 the corresponding numerators are $47501$ for the second and $23$ for the forty-second. These particular orders are too small for the conformal estimate to force additional zeros at $G$. The rank and factor results identify families that cannot supply an unbounded squarefree endpoint sequence. The existence of such a sequence and the algebraic nature of $G$ remain open.

## Exact checks

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/factor_profiles.py --check
python -B scripts/verify.py
~~~

The first replay checks all 2,035 displayed-size Pascal unit minors at two primes, 36 individual weights attaining the bound, and 4,198 concrete valuations of Taylor coefficients for integer polynomials in the actual Catalan germ. These include 280 nonzero coefficients with $\ell=(p-1)/2\le r$ and a matched-row gain. The local fixtures need no global height or asymptotic assumption. The rate calculations use 427 and 447 strictly verified rational updates, respectively. To enclose binary entropy from above they use cross-entropies at rational probabilities. The difference is nonnegative by concavity of the logarithm, or by maximizing $H(x)+x\log q+(1-x)\log(1-q)$ at $x=q$. Rational upper logarithms are obtained from a convergent inverse-hyperbolic-tangent series with a geometric tail. A second grid calculation partitions the first occupied row into 50 bins and checks 1,300 projected rank inequalities. The [factor replay](factor_profiles.py) checks 35 sharp single-prime instances, six finite contact-rank tests and both positive contact fractions. [Factor output](factor-profiles-output.txt)

**Adversarial checks and limits.** In the local identity each derivative row is scaled in the same monomial weight. Padding the smaller coefficient polynomials to the last row's degree is necessary when a known higher derivative has a negative formal row at an earlier coefficient. The archimedean comparison is made in the required $y$-basis, and the rank argument bounds the first nonzero translated row using the *original* form's height. The fixed-slot limit is first $n\to\infty$ at fixed $s$ and then $s\to\infty$. No formal proof build or independent human proof review was performed.

## Assignment, dependencies and credit

Rafael Guevara directed the 400-minute coordinated research assignment. A follow-up of up to 75 minutes was assigned to test unbounded squarefree endpoint constructions, with a concrete prime or rank obstruction as the fallback. OpenAI Codex contributors produced the local valuation, multiplicity, rank and factor arguments and ran the author checks. An additional contributor independently derived the discrete orthogonal projection used in the rank bound and checked its uniformity. The coordinated session contributed the single-condition asymptotic choice and the polynomial-in-one-weight observation. Exact runtime variants and effort were not exposed to the contributors. The private branch is based on the tree of canonical main at `bc8efb97054729a8cc12e35b772c11209c856e93`. The PR records the submitted head. The dedicated tests and baseline ran with standard-library CPython 3.12.14 on Linux.

- [PR #46](https://github.com/alephnan/CatalanTranscendence/pull/46), head `1a9d79e75ff466367fc2e6b30490efa346dba136`, supplies the single-condition existence theorem, real coefficient bounds, dyadic integrality estimate and functional transcendence of the germ. We use their stated hypotheses with explicit parameters. No handoff assumes algebraicity or transcendence of the special value.
- [PR #50](https://github.com/alephnan/CatalanTranscendence/pull/50), head `5ea4151ab11796324948e60a2570ac002dc86ffe`, supplies the exact two parameter triples, conformal endpoint estimate and prior one-condition comparison. Its confluent weight blocks motivate (1); the present proof gives coefficientwise valuations for arbitrary known derivative orders, including those above the targeted index. Both predecessor packages are project research submissions subject to maintainer review.
- The prime sums use the classical prime number theorem in its Chebyshev form. [NIST DLMF, §27.2](https://dlmf.nist.gov/27.2)

**Next obligation and proposed integration.** The degree-65/76 criterion still requires unbounded nonzero endpoints avoiding a squared irreducible quadratic. A construction now has to accommodate both the rank lower bound and a genuinely growing irreducible factor with a singular initial fiber. A feasible arithmetic test is to compute the image of the short matched lattice modulo a fixed prime *at the endpoint*, including its saturation and coefficient height, to distinguish endpoint divisibility from the initial-fiber restrictions. Requested admission is scoped mathematical validation after maintainer review. Preserve the predecessor credit and record the single-condition derivative theorem and two uniform profile obstructions under this provisional ID. Only this result directory is owned; no shared history, claim promotion or merge is requested.
