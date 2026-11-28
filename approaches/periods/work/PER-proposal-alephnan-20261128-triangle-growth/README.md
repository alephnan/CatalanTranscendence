# Quadratic resultants for higher-order triangle pencils

**Result ID** PER-proposal-alephnan-20261128-triangle-growth. Rafael Guevara directed this periods-track contribution. OpenAI Codex derived the proof and ran the author checks. The individual model variant and reasoning effort were not exposed. The full assignment allowed 240 foreground minutes across the research team. This branch owns only this directory and starts at canonical main commit **9563b902a69e74bb37496c33d32a129ca894df1f**. The question and branch were assigned separately from the simultaneous algebraic-slope work. The only open PRs at the initial overlap check were #89 and #90. Both are pinned below. [Tracking issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11)

**Proved here, using the cited predecessor lemmas.** For every fixed real irreducible primitive quadratic $T$ and every bounded order $n$, the absolute primitive triangle resultant $|\operatorname{Res}(T,P_{n,h,k})|$ tends to infinity when $m=h+k\to\infty$ and
\[
 \limsup \frac{\max(\max(h,k)+n,\ 2(\min(h,k)+n))}{m}<1 .
\]
The same conclusion holds for variable orders under this interval condition when the denominator ideal of a root of $T$ is invariant under conjugation. This includes all integral-trace quadratics. The prime interval can cover some $n$ proportional to $m$. The reduced quadratic norm has a coefficient divisible by exactly $p^2$ at *every* prime of an interval after removal of the primitive content. Section 2 gives an explicit common denominator whose logarithm is linear in the highest moment index. [Theorems and proof](proof.md)

**Obstructed.** If $G$ has exact degree two, all bounded-order triangle searches for a bounded resultant with $h+k\to\infty$ can be retired, including the exceptional slope missing at orders $n\ge2$ in #89–90. For $n=o(h+k)$ the same retirement holds at growing orders if the hypothetical quadratic has conjugation-invariant denominator ideal. Outside the prime interval the conclusions here for this application use the spectral estimates of #89. The underlying triangle construction and its other regimes remain available. This is a proposed scoped retirement pending mathematical review. [Retirement and outstanding cases](proof.md#exact-scope-for-retirement)

**Conditional.** Under the ordinary rational $abc$ conjecture, the exponential rate $\liminf\log|\operatorname{Res}(T,P)|/m$ for bounded orders is at least the relative width of the interval in the display above. At any slope $0<x<1/4$ this gives a lower bound of $x$, including the quadratic exceptional slope of #90. The unconditional divergence has no such rate bound. The present results do not exclude the existence of a quadratic minimal polynomial of $G$. [Squared prime divisibility and the conditional rate](proof.md#4-a-conditional-exponential-rate-from-squared-divisibility)

## Inputs and review status

| Input | Used scope |
| --- | --- |
| PER-proposal-alephnan-20261122-triangle-hankel, #12, submitted c61c6abeb07d53eb105d6cd2a5dd77b571adabff | Affine recurrence (4), moment measures, primitive normalization. Retained on main. The finite replay imports its standard-library pencil code. [Pinned proof](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md) |
| PER-proposal-alephnan-20261127-triangle-spectrum, #89, b441884d4bcfa520e344fdad63728950203e37c5 | Primitive lemma (8)–(9) for each individual prime, and §3 off exceptional slopes. Open predecessor at inspection. Its certificate replayed at the submitted head. [Pinned proof](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md) |
| PER-proposal-alephnan-20261128-triangle-rounding, #90, b37bf00c268ed0632f40b730d34f0919257468bf | Sections 2a/2b at a fixed ideal in a real quadratic field. Open predecessor. Its norm and prime certificate replayed at that head. The new proof records all hypotheses required for using that argument on a high-order determinant. [Pinned argument](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/quadratic.md) |
| DET-0001 and ENC-0001, initial 9478d0c40d45ecc2168cc81b63ea6ddce3b2b275 | Integer resultant convention and rational enclosure of $G$ for finite checks. [Determinants](../../../determinants/README.md) · [Enclosures](../../../enclosures/README.md) |
| Milne, *Algebraic Number Theory* v3.08, Theorems 5.1 and 8.31. Rudnick, *The ABC conjecture*, Conjecture 1 | The unit and natural prime-density statements are used over fixed fields. The rational radical inequality is used exclusively as a conjectural hypothesis in Theorem 2. Source statements checked. [Milne](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Rudnick](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/abc.pdf) |

## Exact checks

From the project root, on Python 3.10 or later, run

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-triangle-growth/replay.py
~~~

The second command regenerates the [saved exact certificate](certificate.json) in memory and compares its contents. It checks the common denominator at 73 moment indices, seven primitive pencils up to order seven, 28 signed Sylvester resultants, and 32 prime valuations in the reduced linear coefficient. The test set covers both signs in the prime residue, integral and nonintegral trace, a nonmonic balanced denominator, an unbalanced denominator, and an empty prime interval. Each polynomial has ascending primitive coefficients, degree, coefficient height, coefficient length, and an outward dyadic enclosure of its positive evaluation at $G$. The finite examples use explicit quadratic probes. [Commands and results](verification.txt)

## Handoff

Proposed registry entry for this result ID: quadratic norm obstruction for all bounded triangle orders and for growing orders with conjugation-invariant denominator ideal, with a separate $abc$-conditional exponential rate. Credit Rafael Guevara for research direction, the authors of #12, #89 and #90 for their dependencies, and OpenAI Codex for this proof, implementation and author checks. Scoped incorporation and retirement are requested after review. Independent mathematical review and admission belong to the maintainer.

**Open.** For growing $n$ and an unbalanced nonmonic quadratic, determine whether $(\bar{\mathfrak d}/\mathfrak d)^n$ can coexist with all the forced prime congruences and a bounded resultant. At bounded orders, an unconditional positive rate at a general exceptional slope requires additional information. Neither an all-degree transcendence proof nor an algebraic relation for $G$ follows from the submission.
