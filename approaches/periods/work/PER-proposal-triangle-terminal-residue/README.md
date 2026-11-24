# The terminal residue and the quadratic obstruction for triangle shifts

The terminal congruence left open by [PR #27](https://github.com/alephnan/CatalanTranscendence/pull/27)
holds for **every prime $p\ge7$**. Using it, two disjoint prime strips survive
primitive normalization and rule out the simple-pole triangle Hankel pencil
for the coefficient-norm quadratic test whenever
$\limsup k/n\le1$. This includes **all** power shifts $t^h$, even when $h/n$
is unbounded, and a range of linear endpoint weights $(1-t)^k$. No algebraic
degree of Catalan's constant is excluded. [Refs #11](https://github.com/alephnan/CatalanTranscendence/issues/11)

## Claims for review

With $G=L(2,\chi_{-4})$ and $t=(2xy)^2$, take the rational affine forms
$L_m(X)=a_m+b_mX$ for the simple-pole triangle moments on
$\{x,y\ge0:x+y\le1\}$ of Eskandari, Murty and Nemoto.
Let $P=P_{n,h,k}$ be the positive-leading primitive form over $\mathbb Z$
of the order-$n$ Hankel determinant with the weight $t^h(1-t)^k$.
Its degree is $n$, it is positive at $G$, and $A=[X^n]P>0$.

| Evidence | Result |
| --- | --- |
| **Proved here, every prime** | For $p\ge7$, $p^2a_p/b_p\equiv-5\chi_{-4}(p)/6\bmod p$. The finite hypergeometric sum at the terminal index is evaluated using a rational logarithmic derivative. [Proof](residue.md) |
| **Proved here, primitive arithmetic** | For every $n\ge1$, $h,k\ge0$ and prime $p\ge7$ with $h+k+n<p<2h$, define $r,s,\tau$ as in [equation (3)](proof.md). After making the scaled determinant monic, its reduction contains $(Y-\chi_{-4}(p))^\tau(Y-5\chi_{-4}(p)/6)^s$. Consequently $p^{2(s+\tau)}\mid A$, with exact exponent $2n$ when $\tau=n$. |
| **Obstructed, all power shifts and linear endpoint weights** | For every nonnegative integer sequence $h_n,k_n$ with $\limsup k_n/n\le1$, $\liminf n^{-2}\log(P(G)\lVert P\rVert_1)\ge3/1000$. If $k_n=o(n)$ the lower limit is at least $6-3\log4-3(\log4)^2/8>1.12$. No size restriction on $h_n$ is necessary. [Proof](proof.md) |
| **Finite certificate** | Agreement of three residue computations, whole scaled determinants, direct checks on full primitive coefficients, strict rational enclosures at $G$, and exact rational checks on the rate formula. [Replay](replay.py) · [Exact output](certificate.json) |
| **Open** | The remaining range of weights, the value at a particular hypothetical conjugate, and the arithmetic degree of $G$. A negative value of the **lower bound** is not a witness. |

At the predecessor's particular slope $h=2n,\ k=0$, the terminal strip
contributes $6/5$ to the normalized log denominator, in addition to the
earlier large-prime rate of $2$. This gives a lower quadratic-score rate
$32/5-3\log4>2.24$. Larger power shifts require a different part of the new
argument: the terminal strip continues past $4n$, and a separate strip
forces the original plateau across further rows without a terminal block.
Nearly balanced large exponents remain outside the result.

## Inputs, scope, and attribution

- **PER-0001**, [period track](../../README.md) at the canonical base below.
  Eskandari, Murty and Nemoto,
  [arXiv:2510.20648v3, Theorem 1.1.1, §1.2 and Example 8.3.2](https://arxiv.org/html/2510.20648v3).
  **Source statement checked.** Their pole parameter is zero, so the
  denominator is raised to the first power. The numerator $t^m$ is
  invariant under $(x,y)\mapsto(-y,x)$, so the theorem applies over
  $\mathbb Q$ and gives membership in $\mathbb Q+\mathbb QG$.
- [PR #12](https://github.com/alephnan/CatalanTranscendence/pull/12),
  `PER-proposal-alephnan-20261122-triangle-hankel`, submitted at
  `c61c6abeb07d53eb105d6cd2a5dd77b571adabff` and merged at
  `6211732caab5ab87dea57a0afbd450fef3231581`.
  Its [proof](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
  (blob `402bfe69ce73072d4a7cbe080be1f41b12ab199f`) supplies the moment
  recurrence (4), beta product and ratios (5), the large-prime valuation
  (1) and rate (6), and the Gram comparisons (8) and (9).
  The exact [pencil](../PER-proposal-alephnan-20261122-triangle-hankel/pencil.py)
  is reused unchanged at blob `c6cbdd3ce0edb466cbd54472c242b66b6e2b3464`.
- [PR #27](https://github.com/alephnan/CatalanTranscendence/pull/27),
  `PER-proposal-alephnan-20261124-triangle-linear-shifts`, submitted at
  `2296795cfa94222ca9c157830f5070a4ad5c2e9b` and merged at
  `9d03e411784152eaad22b475a4159298ceeda451`.
  Its [proof](../PER-proposal-alephnan-20261124-triangle-linear-shifts/proof.md)
  (blob `62b304e595b0034d041d097f5f6130125d1c3748`) supplies the
  normalized recurrence (2), the first plateau (3), and the conditional
  terminal block in §4. Its finite observations through $199$ are not
  an input to the all-prime proof here.
- **ENC-0001** and **DET-0001** at the canonical base:
  [offset-zero exact enclosure](../../../enclosures/README.md) and
  [integer resultant criterion](../../../determinants/README.md).
  The unchanged [enclosure implementation](../../../../shared/catalan.py)
  is blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`.
  The hypothetical minimal polynomial in the comparison has exact degree
  two, and positivity of $P(G)$ ensures its resultant is nonzero.
- [Prime number theorem, von Mangoldt form (Theorem 6)](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/).
  **Source statement checked.** Its ordinary form
  $\vartheta(x)=x+o(x)$ suffices. No RH, short-interval prime theorem,
  prime-progressions estimate, or asymptotic finite-field rank assumption is used.
  Wilson's theorem, Frobenius, and the formal-series reduction enter only the
  terminal congruence. Prior mathematical admissions are unchanged.

Rafael Guevara (@alephnan) authorized this triangle-only continuation on
2026-11-24. An OpenAI background research pass found the logarithmic
derivative for the terminal residue and independently derived a Jensen
extension of the weighted obstruction through $k/n\to7/8$.
An OpenAI GPT-6.2 Astra research worker at Max effort checked the residue
derivation, extended both strips to cover all power shifts and identified
the uniform superlinear bound. The same worker checked the Jensen comparison,
sharpened the endpoint to $k/n\to1$ via elementary convexity, and packaged
the proofs and reproducible checks. These are credited, partly independent
derivations within the same project, not independent approval of this PR.
No broader priority claim is made.

The provisional result is `PER-proposal-triangle-terminal-residue`.
Canonical base: `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The write scope is
this directory only, on branch `research/PER-proposal-triangle-terminal-residue`.
The foreground budget was 60 minutes including review. The first test checked
reflection and the scaled coefficient at the terminal index. The stopping
condition was an all-prime proof and a quantified same-family obstruction
for a genuine weighted range. Open issues/PRs and recently merged packages
were checked before work; the Litsey and Padé families in #9 and #13 are distinct
and are not dependencies.

## Exact reproduction and adversarial checks

Run from the repository root with Python 3.10+ and its standard library:

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/replay.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-triangle-linear-shifts/replay.py
python -B approaches/periods/work/PER-proposal-triangle-terminal-residue/replay.py
~~~

The [new replay](replay.py) compares stripped-factorial increments, the
reflected factorial sum and an independent Taylor recurrence for
$R/\sqrt Q$ for all 300 primes $7\le p\le1999$. It checks all
4,260 prime/index pairs $0\le m\le p$ through $p=199$ against the
unmodified rational affine recurrence. Replacing the proof's logarithmic
derivative with a first-order coefficient recurrence in this comparison
is a check, not an alternative all-prime proof.

Among $1\le n\le12$, $n\le h\le6n$ and
$k\in\{0,1,\lfloor n/2\rfloor,n,2n\}$ (plus the listed full cases), it
reconstructs **6,795** entire monic reductions by exact modular Gaussian
elimination and interpolation, using the original weighted entries. The
reconstruction does not impose the block factorization. Of these,
4,962 have positive $k$, 2,216 have a terminal block, 1,918 have one
above $4n$, and 660 have a full plateau. Both signs of $\chi_{-4}(p)$,
empty blocks, and both zero and positive plateau multiplicities are
included. Canonically ordered exact records are covered by replayed
SHA-256 digests rather than printing all of the large tables.

The [stored data](certificate.json) include twelve full primitive
polynomials with ascending coefficients, degree, height, $\ell^1$
norm and strict rational enclosures at $G$. Intervals use integer
mantissas multiplied by the displayed common power of two; those for
the score are for $P(G)\|P\|_1$. They use 1,100 exact enclosure terms
rounded outward at 1,024 binary places before interval Horner evaluation.
For each polynomial, three off-grid evaluations $-3/2,1/3,7/5$ checked
the expanded value against the original rational determinant by Gaussian
elimination distinct from the interpolation's fraction-free method.
All 22 available prime exponents and scaled coefficient comparisons
match. Each example also verifies the same-family exact lower bound (9),
with no unresolved sign. A separate rational calculation checks 4,053
area pairs, including 193 unweighted diagrams, and the strict logarithm
margins near the endpoint $k/n=1$.

The actual runs used Linux, CPython 3.12.14 and Git 2.56.1. The baseline
passed all 16 tests, exactly reproduced the 3,617-case enclosure reference,
and resolved all local Markdown links. Both predecessor certificates
matched. These are finite author-session checks and a proof in prose,
not a kernel-checked proof, independent approval, or degree exclusion.

## Integration and the first unresolved step

**Requested admission:** scoped mathematical review for validated
incorporation. Proposed registry entry: terminal congruence for all
$p\ge7$ in the EMN triangle pencil; same-pencil quadratic norm
obstruction for $\limsup k/n\le1$, without restricting $h/n$.
Credit the source authors, both prior triangle packages and the two
attributed AI derivations. No shared code or registry edits are proposed
in this branch. The maintainer controls admission, stable ID and merge.

For a remaining concrete family take $h=k=8n$. The present extra prime
strips are empty, and the guaranteed score rate from the simple bound is
$4-9\log4+8\log(9/4)<0$. The first falsifiable objective is a local
primitive-denominator bound in the different regime $p<h+k+n$ where
weighted differences cross the terminal raw index $p$. This bound would
still rule out witnesses rather than give an algebraic degree result.
A positive construction would need a favorable upper estimate on the
same primitive polynomial, or direct information at the specified
hypothetical conjugate.
