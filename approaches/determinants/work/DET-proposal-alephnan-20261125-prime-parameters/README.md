# Geometric parameters of the mixed prime-index determinant

**Proved here, submitted for review.** At every admissible geometry of Litsey's mixed pencil for $G=\beta(2)$, the odd-prime pole-count clearing, #63's global coefficient bound and even the exact absolute real integral leave the quadratic resultant's normalized log upper bound above $n^2/2$. Varying all five proportions therefore still requires savings exceeding $n^2/4$ in the single clearing exponent, with the dyadic cost already waived. A positive sector of the genuine real integral and an exact cover of the continuous normalized parameter space give the result. [All-shape theorem and certificate](global.md)

At Litsey's published dimensions, that sector alone forces the absolute real integral to be at least $\exp((-10308.133+o(1))N^2)$. Conditional integration of the same trial raises the quadratic coefficient above $306$ after granting maximal corank over the entire published prime band and waiving the dyadic cost. A five-dimensional neighborhood gives the same obstruction. [Exact sign-sector formula and bounds](sector.md)

For **every** mixed shape with $b+q+h\ge18n$, the same obstruction survives maximal corank at every odd prime. On the full one-sided cone $n:g=58:5$ obtained by increasing $b,q,h$ from the published proportions, direct transport of the actual real certificate also fails to reach degree two. The global coefficient bound now applies at every admissible set of proportions, and the dyadic common-denominator upper bound improves when $H-b>3n$. [General height, exact odd pole profile, optimal dyadic simplex and transported real bound](envelope.md)

| Claim | Evidence and scope |
| --- | --- |
| Weighted coefficient estimate | **Proved here.** The companion commutator is controlled uniformly at each fixed shape by a parameter-free entropy inequality. |
| Arithmetic | **Proved here.** A universal lower envelope limits the savings available from the source pole/corank combination. A clipped optimizer sharpens the proved dyadic valuation in the large-weight regime. |
| Actual real determinant | **Proved here.** On the sector with exactly $g_N$ positive row nodes, the pure companion block forces a product of Vandermondes. Arcsine trials give explicit lower bounds for its absolute integral. |
| Full parameter range | **Proved here with a finite certificate.** The coupled exponent exceeds $n^2/2$ with unrefined odd clearing at every shape. Larger external weights also give an obstruction after arbitrary first-corank discounts. |
| Quadratic degree of $G=\beta(2)$ | **Open.** The obstructions concern a specific archimedean upper-bound method, global coefficient bound and arithmetic construction. The signed integral and the content of the primitive pencil can have additional cancellation. |

## Assignment and sources

Rafael Guevara (@alephnan) directed this work in the 25 November 2026 campaign. Its bounded question was whether varying Litsey's genuine mixed-pencil geometry yields a degree-two norm gap using the weighted global height and source pole counts. The research used a foreground allocation of up to 85 minutes, branch `research/DET-proposal-alephnan-20261125-prime-parameters`, and canonical base `c9623012843fcbccb5628e10272a54bf4bd7ed3e`. The result ID and write scope are this directory. OpenAI Codex derived the estimates and implemented the replay. The actual model variant and reasoning effort were not exposed. This package makes no priority claim.

| Dependency | Version, hypotheses and use |
| --- | --- |
| Litsey, *An irrationality measure for Catalan's constant* | **Source statement checked.** v7, §2 gives the actual rational polynomial at $G$. General §3 supplies the pole, rank and dyadic valuations. Theorem 4.10 provides the support of the specific corank profile, and Theorem 5.1, Proposition 6.2 and §7 give the configuration bounds at the original tuple. The new-shape argument uses the defining weights explicitly. [Paper](https://hexagonmath.org/pdf/2610.00187v7) · [Pinned source](https://github.com/slitsey/catalan-irrationality-measure/tree/1afb01bed3b3cc15af87dd75456210b39711f364/paper) |
| OpenAI, *Catalan's constant is irrational* | **Source statement checked.** The mixed moment, signed Chebyshev companion and column differences are from the defining row formulas at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The proof uses the actual mixed pencil at $G$. [Pinned row definitions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) |
| DET-proposal-alephnan-20261125-prime-norm, #63 | **Source statement checked and extended.** Archived at `a4a3c9d430eb24e580ad58548a143f025f839468`. Its simultaneous weighted row and column changes are used with their exact Gram and beta formulas. Its pole calculation supplies an independent center check. [#63](https://github.com/alephnan/CatalanTranscendence/pull/63) |
| DET-0001 | **Source statement checked.** The quadratic norm uses the same integer polynomial at both fixed conjugates, its leading coefficient and an independent nonvanishing condition. [Track and resultant criterion](../../README.md) |

## Reproduction and handoff

From the repository root with Python 3.10 or newer, run

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261125-prime-parameters/replay.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261125-prime-parameters/global_cover.py
python -B scripts/verify.py
~~~

The dedicated replays use rational arithmetic, including square-root bounds by integer squaring and logarithm bounds by a geometric tail for the arctanh series. They verify 30 pointwise products against determinants of the original real rows and Cauchy and column matrices, two opposite signs inside one off-target sector, and 297 exact piecewise-affine pole minorants and dyadic optimizers. They integrate the published pole profile and certify the continuous compact domain using 2,581 direct leaves and 12 exterior leaves. The dedicated commands and baseline passed with Python 3.12.14. No formal kernel build was performed. A second Codex worker checked the mixed-row exponents, all five monotonicities for the split pole function, the trial interpolation and the published-shape constants, including independent angular and entropy quadrature. That worker also supplied the two exact off-sector sign witnesses. These are same-campaign advisory checks.

**Proposed integration.** Record the mixed-pencil sign-sector product and general parameter bounds in the determinants track with review pending. Credit Rafael Guevara for direction, the original authors for the mixed moments, pole and real estimates, the authors of #63 for the weighted basis, and OpenAI Codex for this contribution. The next mathematical obligation is a primitive-content or genuinely signed estimate, or a different admissible intermediate shape with proved normalization and nonvanishing. Scientific promotion and registry changes are reserved for the maintainer.
