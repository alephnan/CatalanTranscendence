# The doubled shift is obstructed for Catalan triangle determinants

For the triangle-period Hankel polynomial of order $n$, the first undecided
integer shift in [issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11)
was $h=2n$, with $k=0$. To exclude exact algebraic degree two by the
coefficient-norm resultant test, its primitive leading coefficient would
need to grow slower than $\exp((3\log2)n^2)$ along a subsequence with
a strict exponential margin. This package proves it is at least
$\exp((11/5-o(1))n^2)$ instead. The corresponding norm score grows on
**every** subsequence. No conclusion about the algebraic degree of $G$
itself follows. [Proof](proof.md)

## Claim for review

Take the simple-pole moments of Eskandari, Murty and Nemoto on
$\Delta=\{x,y\ge0:x+y\le1\}$ with $t=(2xy)^2$.
For $G=L(2,\chi_{-4})$ let $L_m(X)=a_m+b_mX$ be the same affine forms
as in [the predecessor pencil](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md):
$L_m(G)=\int_\Delta t^m\,dx\,dy/(1-x^2-y^2)$.
Form the order-$n$ Hankel determinant of $L_{h+i+j}(X)$ for
$0\le i,j<n$ and normalize to its positive-leading primitive polynomial
$P\in\mathbb Z[X]$. Write $A=[X^n]P$ and $M=P/A$.

| Evidence | Claim |
| --- | --- |
| **Proved here** | For all integers $n\le h\le3n$, $n\ge1$, and each prime $p\ge7$ with $h+n<p<\min(2h,4n)$, put $\tau=\min(p-h-n+1,n+1-\lceil p/4\rceil)$. Then $p^{2\tau}\mid A$. This is a bound on the primitive determinant, not on a common denominator of its entries. |
| **Proved here** | When $h/n\to\alpha\in[1,3]$ in that range, this disjoint prime interval adds $g(\alpha)n^2+o(n^2)$ in **guaranteed** log denominators to the predecessor's $2n^2+o(n^2)$ interval. The piecewise quadratic $g$ is explicit in (5); $g(2)=1/5$. This does not identify the full denominator-growth rate. |
| **Obstructed** | At $h=2n,k=0$, $\liminf n^{-2}\log(P(G)\lVert P\rVert_1)\ge22/5-3\log4>0$. More generally for $k=0$, every nonnegative integer shift sequence with $\limsup h/n<2.1126055698\ldots$ has a positive lower quadratic-score rate; the exact critical value is defined in §3. |
| **Finite certificate** | Positive rational intervals for twelve primitive evaluations, direct whole-pencil reductions in 186 modular cases, 43 prime-dependent plateaux and 49 rational-slope integral checks. [Exact data](certificate.json) |
| **Open** | The old finite-field rank-density question, the true denominator rate, the critical boundary and larger shifts, and the algebraic degree of $G$. The terminal residue test in §4 is a separate, falsifiable path to a stronger obstruction. |

**Why the extra primes count.** At the doubled shift, the earlier full-rank
test looked at $8n<p\le12n$. We use $3n<p<4n$ instead. At each such
prime the normalized moment $p^2a_m/b_m$ takes one **nonzero** residue
through a whole interval in $m$. Once the leading Gram determinant's
$p$-valuation is removed, that interval forces a nonzero root of a scaled
pencil over $\mathbb F_p$ with a known multiplicity. Thus a coefficient
of the monic rational determinant must have a large denominator, even
if the whole reduced determinant at zero is singular. The proof neither
treats the 768/799 old full-rank observations as a density nor needs them.
At finite size the inequality may be strict: $n=2,h=4,p=7$ forces
$v_7(A)\ge2$ and the primitive polynomial actually has $v_7(A)=4$.

## Inputs and provenance

- **Triangle family:** Eskandari, Murty and Nemoto,
  [arXiv:2510.20648v3, Theorem 1.1.1, §1.2 and Example 8.3.2](https://arxiv.org/html/2510.20648v3).
  **Source statement checked.** Their pole parameter is zero (one denominator
  power) and $t^m$ is invariant under $(x,y)\mapsto(-y,x)$; the theorem
  asserts membership in $\mathbb Q+\mathbb QG$. The two first scaled examples
  and the mass identity agree with the predecessor. The present
  nonzero-multiplicity argument is not attributed to that theorem.
- [PER-0001](../../README.md), [ENC-0001](../../../enclosures/README.md)
  and [DET-0001](../../../determinants/README.md) at canonical base
  `4d098710eb107a6babc9617a61cfbdb7520c1297`: respectively the
  period context, the offset-zero enclosure of $G$, and the resultant
  inequality including $C_T^{-n}$ for an assumed fixed degree. These
  are inherited records, not new independent validations.
- [PR #12](https://github.com/alephnan/CatalanTranscendence/pull/12),
  `PER-proposal-alephnan-20261122-triangle-hankel`, submitted at
  `c61c6abeb07d53eb105d6cd2a5dd77b571adabff` and merged at
  `6211732caab5ab87dea57a0afbd450fef3231581`. In its
  [proof](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md),
  (4) fixes the rational moments, (5) gives the beta Gram product, (1)/(6)
  give the distinct large-prime contribution and (3) gives the comparison
  for the *same* $P(G)$ and $\|P\|_1$ at $h=O(n),k=0$.
  The local proof blob is `402bfe69ce73072d4a7cbe080be1f41b12ab199f`;
  the [pencil](../PER-proposal-alephnan-20261122-triangle-hankel/pencil.py)
  used unchanged is `c6cbdd3ce0edb466cbd54472c242b66b6e2b3464`.
  Its [certificate](../PER-proposal-alephnan-20261122-triangle-hankel/certificate.json)
  was replayed here; the prior proposal has not been promoted by this PR.
- [Prime number theorem, von Mangoldt form (Thm. 6) and deduction for prime logarithms](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/):
  only the ordinary, unconditional $\vartheta(x)=x+o(x)$ is used, not
  a short-interval theorem, primes in progressions, RH or GRH.
  **Source statement checked.** The elementary factorial and Wilson
  computations are included in the proof.
- The [enclosure implementation](../../../../shared/catalan.py) is base
  blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. A targeted search for
  the triangle period combined with primitive $p$-adic Hankel denominators
  did not identify this band; Hankel papers on the *Catalan numbers* study
  a different sequence. No broad literature-priority claim is made.

## Reproduce and challenge the result

Run from the repository root with Python 3.10+ and its standard library:

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/replay.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-triangle-linear-shifts/replay.py
~~~

The [new replay](replay.py) first compares the independent factorial increment
(2) with **199** original rational-recurrence differences. It checks the
initial zero residues and the constant nonzero plateau for each of the
43 primes $7\le p\le199$. For every size $1\le n\le12$ it enumerates
all $n\le h\le3n$, and adds four shifts each at $n=16,20,24$.
Among the resulting 180 size/shift pairs, the band has 186 prime instances.
For each, it calculates the actual beta Gram valuation, evaluates the
**entire** scaled matrix by pivoted modular elimination at $n+1$ points,
interpolates the reduced polynomial, and divides at the claimed nonzero
root. This checks the block argument without using its predicted
factorization to construct the answer. Cases include an empty lower
block, both active branches of $\tau$, and both signs of $\chi_{-4}(p)$.

The twelve full primitive records at $h=2n,\ 1\le n\le7$ and
$(n,h)=(5,7),(5,9),(6,13),(7,16),(8,17)$ include ascending coefficients,
positive leading coefficient, degree, height, $\ell^1$ norm, and outward
dyadic intervals for $P(G)$, $M(G)$ and their stated quadratic test
as applicable. Each interval labeled `quadratic_score` is for
$P(G)\|P\|_1$, not $M(G)\|P\|_1$. Signed integral numerators multiply
the common power of two specified by `exponent`. All twelve strict
positivity checks pass using 800 exact enclosure terms rounded outward
at 768 bits before interval Horner evaluation. Primitive content one
and the beta leading coefficient are checked. All 36 off-grid evaluations
($-3/2,1/3,7/5$) match original determinants by permutation expansion
through size four and field elimination thereafter; all 13 available
primitive prime exponents and whole reduction polynomials pass. Forty-nine
exact rational-slope integrals check (5); the positive series for $\log4$
certifies $2.1126055698<\alpha_*<2.1126055699$ and the quoted rate (6).

The predecessor separately reproduces its 36 primitive polynomials,
252 large-prime checks, and all 799 tests for its *different* prime band.
Its 31 singular cases were retained. The baseline passes its 16 tests,
replays the 3,617-case signed enclosure certificate with zero unresolved
and checks local documentation links. These are **author-session**
checks on Linux, CPython 3.12.14, Git 2.56.1; no formal proof, independent
review or CI run is inferred from them.

## Assignment, admission and next obligation

On 2026-11-24 Rafael Guevara (@alephnan) authorized this bounded continuation
of #11. An OpenAI GPT-6.2 Astra agent at Max effort derived and self-checked
the argument and wrote the replay. Provisional ID:
`PER-proposal-alephnan-20261124-triangle-linear-shifts`. The assigned
scope is solely this directory; the branch is `research/` followed by
the provisional ID. The budget was 60 foreground minutes including review.
The first falsifiable check was whether a nonzero reduced factor survived
full primitive normalization. The stopping condition was a quantified
same-family obstruction or a precisely isolated unresolved bound.
Canonical main and open issues/PRs were checked before work; #13's
beta-series test and #25's Litsey pencil are distinct. The result uses
neither. No existing proof, registry, result ID or shared evaluator is modified.

**Requested admission:** scoped mathematical review for validated incorporation;
no self-approval. Proposed registry entry: “A second-pole band forces
$\liminf n^{-2}\log A\ge11/5$ at $h=2n$, excluding the doubled-shift
triangle pencil from the quadratic norm criterion.” Credit the original
period authors, the predecessor's primitive normalization and its analytic
comparison. Final review, stable-ID assignment, credit and integration
stay with the maintainer.

**Next step:** derive or refute $p^2a_p/b_p\equiv-5\chi_{-4}(p)/6\bmod p$
for primes $p\ge7$. All 43 recorded cases match; the first missing
implication is a proof controlling the additional poles after
$\lfloor3p/4\rfloor$. A nonzero terminal residue would add the lower-right
multiplicity, as §4 proves conditionally. Without a different witness or
sharper conjugate information, neither this local target nor (6) would
exclude degree two for $G$.
