# DET-proposal-alephnan-20261212-real-edge

Rafael Guevara (@alephnan) requested research toward
transcendence. The coordinator assigned the signed determinant
in [#163](https://github.com/alephnan/CatalanTranscendence/pull/163),
`367daea6635e5a5f8a515489177fc821bbc53aeb`.
One writer, OpenAI Codex (GPT-6, effort not exposed), owns only
this package on `research/DET-proposal-alephnan-20261212-real-edge`.
The canonical base is `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
The December 12, 2026 UTC budget was 07:06–08:06, with the
last fifteen minutes reserved for checks. Verification and handoff
started early. Standard library only. The coordinator handles submission.

The five priority reviews still require independent readers.
The closest claim is the real upper bound (R1) and the stability
disk (16) of #163, unreviewed. The positive even pencil's
[real roots](../DET-proposal-alephnan-20261124-two-place-pencil/real-roots.md)
at the base, also unreviewed, use sign regularity at every
order in a different basis. Here the Cauchy expansion has
both signs, even at the physical value. Open #138, #143–144,
#147, #151–152 and #154–162 plus #164 do not address this signed
determinant's real zeros. The concurrent dyadic analysis
also addresses leading coefficients and all-size simplicity. Neither is imported here.
This work determines actual exponential rates and a positive
limiting fraction of zeros near $G$. For background on
saturation on finite node sets see Baik, Kriecherbauer, McLaughlin and Miller,
[math/0212149](https://arxiv.org/abs/math/0212149). No theorem
about such ensembles is imported. Priority is not claimed.

The decision is whether reality, sign and a larger zero-free
disk can be used in simultaneous approximation tests. Stop
if the limiting free region overlaps the sign changes or if
a noncommon term dominates the common diagonal. Otherwise
prove the real result independently. Keep the quantitative
two-place application explicitly conditional on the stated
odd-prime bound. The archimedean coefficient estimate
is independently proved here.

## Inputs to (22)

**Source statement checked.** For each positive $n=4a$, the
[recurrence and determinant (2)–(3)](proof.md) agree with
[#163, (3)–(4)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/proof.md)
at `367daea6635e5a5f8a515489177fc821bbc53aeb`. The initial
values and ordered node sets coincide. Reversing both differences
in an off-diagonal entry leaves its quotient unchanged. Both
normalizations give the primitive integer polynomial with positive
leading coefficient, so $f_n=\epsilon_n d_n$ in the notation of
#163 and $\nu_p(f_n)=v_p(d_n)$ at every odd prime.

**Conditional.** The second line of [(22)](application.md) assumes
only `DET-20261212.shared-quadratic`,
[odd.md (8)–(14)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/odd.md)
(blob `78f4a88f8a0fbb6a5dd45a14ec01fca0cacf85a8`). The bound is
$$
 \limsup_{4\mid n,\ n\to\infty} n^{-2}\sum_{p>2}\nu_p(f_n)\log p
 \le \frac{197}{96}+\frac58\log 2.
$$
The odd part of the multiplier enters twice for an irreducible
quadratic and once in the rational-root test. Theorem 2 supplies
the first line of (22). Theorem 1, (4) and (7), controls the
nearer complex root in §3. The dyadic estimates (24)–(26) are
derived locally. Independent review of the odd-prime bound remains
open. Corollary 3 excludes no algebraic degree of $G$ alone.
