# Catalan triangle moments lose their small values under integer normalization

Form an $n$ by $n$ Hankel matrix of positive period moments. At Catalan's constant
$G$ its monic polynomial has value $4^{-n^2+o(n^2)}$ in the unweighted
case. To make the polynomial primitive over $\mathbb Z$, one must multiply
by an integer containing $\exp(2n^2+o(n^2))$ from a single interval of
primes. Since $2>\log4$, the primitive value tends to infinity on every
subsequence. This closes one route to constructing small integer
polynomials for a resultant proof of transcendence. [Proof](proof.md)

## Claim for review

The period is $\int_\Delta t^m\,dx\,dy/(1-x^2-y^2)$, with
$\Delta=\{x,y\ge0,\ x+y\le1\}$ and $t=(2xy)^2$. Its rational affine form
in $G=L(2,\chi_{-4})$ defines the polynomial variable $X$. Here
$\chi_{-4}$ takes $1,-1$ on the odd residue classes $1,3\bmod4$, and
vanishes on the even integers. Weight the Hankel moments by
$t^h(1-t)^k$ and let $P_{n,h,k}$ be the primitive, positive-leading
integer determinant of the $n$ by $n$ matrix. Put $A=[X^n]P_{n,h,k}$.

| Status | Finding |
| --- | --- |
| **Proved here** | For every $n\ge1$ and all integers $h,k\ge0$, the degree is exactly $n$ and $P_{n,h,k}(G)>0$. For every prime $p>\max(7,4(n+h+k))$, the exponent of $p$ in $A$ is exactly $\max(0,2n-1+h+k-\lceil p/4\rceil)$. |
| **Obstructed** | With $h+k=O(n)$, those primes alone give $\liminf n^{-2}\log A\ge2$. For each fixed target degree $s\ge1$, the coefficient-norm score $P(G)\|P\|_1^{s-1}$ grows at least as $\exp(cn^2)$ for some $c>0$ whenever $\limsup h/n<2s/\log4-1$. This includes all sublinear shifts and all bounded endpoint weights. |
| **Proved here** | If also $k=o(n)$, the monic value obeys $\log(P(G)/A)=-(1+h/n)n^2\log4+o(n^2)$, and $\log(\|P\|_1/A)=o(n^2)$. This isolates the precise leading-coefficient rate an alternative shift must beat. |
| **Open** | The arithmetic degree of $G$, the full growth of $A$ outside the prime interval and the performance of larger shifts. At $h=2n,k=0$ a second prime interval has the exact finite-field test (10). Its asymptotic density remains open. |

At $n=2,h=k=0$, for example, the primitive polynomial is
$-875+393X+630X^2$. Its value at $G$ lies in $[1774721,1774722]/2^{17}$.
At size 12 in the same family the monic value is below $2^{-280}$ and
the primitive value is above $2^{979}$. Both statements follow from
rational intervals. [Exact certificate](certificate.json)

## Inputs and authorship

| Input | Provenance and verification scope |
| --- | --- |
| PER-0001 | Period track at the base commit below. The triangle identity and the first two scaled moment examples agree with Eskandari, Murty and Nemoto, arXiv:2510.20648v3, §1.2, Theorem 1.1.1 with simple pole and quarter-turn invariant numerator, and Example 8.3.2. **Source statement checked.** Section 1 of the proof derives the moments directly. [Track](../../README.md) · [Primary paper](https://arxiv.org/abs/2510.20648v3) |
| ENC-0001 | At the same base, offset zero in the positive geometric remainder proves the rational enclosure for $G$. The replay uses the shared module at Git blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. Baseline and package calls use the unmodified evaluator. [Proof](../../../enclosures/README.md) · [Implementation](../../../../shared/catalan.py) |
| DET-0001 | The integer resultant bound at the same base applies to a hypothetical algebraic $G$ of exact degree $s$ and a polynomial of degree $n$ nonzero at $G$. The comparison retains the $C_T^{-n}$ factor for growing degrees. [Project criterion](../../../determinants/README.md) |
| Prime number theorem | Theorem 6 in Tao's notes of 12 February 2021 and the ensuing form $\vartheta(x)=x+o(x)$. **Source statement checked.** This input enters only when summing the exact prime exponents. The beta determinant and polynomial norm estimates have proofs in this package. [Theorem and deduction](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) |

On 22 November 2026 Rafael Guevara (@alephnan) directed this research task.
One OpenAI Codex session devised the argument, wrote the software and performed
the self-checks. Exact runtime model variant and effort were not exposed.
The provisional result is `PER-proposal-alephnan-20261122-triangle-hankel`.
The starting canonical main was `8c27496c9a814ae7ef0563a40dc22dae7f0e60f4`.
The handoff base is `b0a28361326a78ae8ecac10f5ba6eb902737740c`,
which adds the two disjoint determinant packages from PRs #8 and #10.
The inherited mathematical inputs above have identical Git blobs at both bases.
The branch is `research/PER-proposal-alephnan-20261122-triangle-hankel`.
The six files in this directory are the full write scope. Independent
mathematical review and stable-ID assignment are pending. [Research task #11](https://github.com/alephnan/CatalanTranscendence/issues/11)

## Replay and adversarial checks

From the repository root, with Python 3.10 or newer and its standard library,
run these commands. The recorded runs used CPython 3.12.2 and Git
2.46.0.windows.1 on Windows.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/replay.py
~~~

**Finite certificate.** The replay covers $n=1,\ldots,12$ without a weight
and $n=1,\ldots,8$ for each of $(h,k)=(1,2),(0,n),(2n,0)$. Each of the
36 records includes every coefficient in ascending order, degree, height,
$\ell^1$ norm, leading coefficient, prime exponents and rational intervals
for both the primitive and monic values. Large integers are stored as
decimal strings to preserve every digit in JSON readers. The two integers
in each value interval are multiplied by its common power of two.
All 36 polynomial evaluations exclude zero.
[Polynomial construction](pencil.py) · [Verifier](replay.py) · [Certificate](certificate.json)

- Coefficients come from exact interpolation at $0,\ldots,n$ with fraction-free
  determinants. A separate rational elimination checks each result at
  $-2/3$ and $1/2$. The beta determinant in the leading coefficient is also
  compared to its closed product.
- The first two moments match the published coefficients. For ten moments,
  $1\le m\le10$, a separate check expands $1/(1-R)$ through $R^{31}$
  and integrates the monomials to enclose the original integral. The
  positive remainder is at most $\int_\Delta S^{2m-1}R^{32}\,dx\,dy$
  because $1-R\ge S$. This tests the original integral, including the
  factor of four in $t$.
- For each polynomial the verifier reads the prime valuations **from its
  primitive leading coefficient** and checks every prime above the theorem's
  cutoff through $8n+4(h+k)+9$. All 252 checks matched, including 106
  positive exponents and 146 zeros. It also checks 112 exact endpoint-weight
  ratios, both rational bounds obtained from (9), and positive leading sign
  and content one. The $G$ enclosure uses 1,056 moments rounded outward at
  1,024 binary places before interval Horner evaluation.
- For $h=2n,k=0$ the replay computes all 799 reduced determinants at
  $8n<p\le12n$ through $n=48$. Of these, 768 were nonzero. There are
  27 singular endpoints and four other singular cases. Integer Bareiss
  determinants verify all four extra zeros and one nonzero case. All 33
  comparisons available through $n=8$ agree with the full primitive
  polynomials. This finite table records residues, including zeros.

The repository baseline passed all 16 tests and exactly reproduced the
3,617-case enclosure certificate. All 177 local Markdown links resolved.
The asymptotic statements rest on the proof. The computations are
author-session checks. Independent review remains open.

## Integration and next obligation

The proposed periods registry entry covers the first-pole valuation (1),
the monic decay rate (3) and the resulting obstruction (2), with attribution
to the source of the triangle periods. The submission requests scoped
validation after maintainer review.

**Conditional.** The next undecided quadratic test in the integral-slope family is
$h=2n,k=0$. Proving $\liminf n^{-2}\log A_{n,2n,0}<3\log2$ would exclude
exact degree two. Conversely, a lower limit above $(3\log2-2)/4$ for
the share of prime logarithms passing (10) would obstruct this shift.
The four extra singular cases give concrete tests for a density argument.
[Route comparison, literature check and next experiments](routes.md)
