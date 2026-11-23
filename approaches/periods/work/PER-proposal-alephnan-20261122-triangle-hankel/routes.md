# Route selection and follow-up

**Question chosen on 22 November 2026.** For the Catalan triangle periods with coordinate $t=(2xy)^2$, does a growing Hankel determinant stay small at $G$ after primitive integer normalization? Include power weights $t^h(1-t)^k$. A usable resultant construction needs nonvanishing, decay and control at every hypothetical conjugate.

| Route considered before computing | Reason for its priority | First test or stopping rule |
| --- | --- | --- |
| Triangle-period Hankel polynomials (selected) | The positive integral gives nonvanishing at every size. Rotation makes the moments rational affine forms in the same unshifted value of $G$. Both the analytic decay and unavoidable denominator factors can be examined exactly. | Derive the first moment and check the first prime pole in the rational recurrence. Stop at a proved obstruction for the named family or a verified quantitative threshold with its first missing bound. |
| Litsey's prime-index mixed-moment determinant | The published shrinking interval makes this a direct route to testing exact degree two. Private PR #10 already supplies a proposed nonvanishing argument and an example showing the scalar estimates are compatible with a quadratic target. | For a fixed rational candidate trace $r$, use the actual pencil to bound its value at $r-G$ including primitive content. A bound for the original small interval alone leaves this obligation open. [Litsey v7, §§3, 5, 8](https://hexagonmath.org/pdf/2610.00187v7) · [PR #10](https://github.com/alephnan/CatalanTranscendence/pull/10) |
| Growing Hankel polynomials from finitely many rational radii | PR #8 has sharp root rates and an explicit height target. Its spectral perturbation has fixed rank. The present triangle pencil has rank equal to its matrix size. | Work on the primitive leading coefficient for radii 1 and 1/4. Test which modular rank losses survive division by content before summing any prime contributions. [PR #8](https://github.com/alephnan/CatalanTranscendence/pull/8) |
| Certified bounded-length relations | The merged length-nine certificate excludes relations at every degree within its length budget. The next exhaustive shell has a finite core and would give an unconditional exclusion. | After removing a power of the variable, check length ten through degree 441 with certified enclosures, including all unresolved endpoints. A proof uniform in length would be needed for transcendence. [PR #4](https://github.com/alephnan/CatalanTranscendence/pull/4) |

**Scope and budget.** One writer on a feature branch, one provisional periods result, 60 minutes including final verification. No registry or shared-code edits. Remote main and open work were checked before selection. The task and PR bodies were compared by their hypotheses. On this date the open research PRs were #8 and #10 and the open task issue was #9. PR #7 treats a fixed rational expression in shifted Catalan tails. The triangle integral and its rational affine form are due to Eskandari, Murty and Nemoto. [PR #7](https://github.com/alephnan/CatalanTranscendence/pull/7) · [EMN, arXiv:2510.20648v3](https://arxiv.org/abs/2510.20648v3)

## What the literature establishes

Eskandari, Murty and Nemoto give the triangle periods and an algorithm for
their two rational coefficients. Theorem 8.3.1 and Remark 8.3.4 discuss
bounds for common denominators in the simple-pole case. The contribution
here is the exact valuation **after taking the determinant and removing
content**, combined with the all-size growth comparison. Our moment
examples are also in their paper. [arXiv:2510.20648v3, §§1 and 8](https://arxiv.org/abs/2510.20648v3)

Zudilin's *A determinantal approach to irrationality*, Proposition 2 and
§6, already applies Hankel determinants and interval-capacity estimates
to periods. His Catalan example uses a different measure and the function
$x(1-x)y(1-y)/(1-xy)$ on $[0,1]^2$. The generic construction and the idea
that large denominators can defeat it are prior work. Searches for Catalan
triangle periods together with primitive Hankel valuations, prime
denominators and arcsine moments found no earlier formula (1) for the
pencil in this package. This is a bounded priority check.
[Zudilin, Proposition 2 and §6](https://pure.mpg.de/pubman/item/item_3118128_2/component/file_3118129/Zudilin_A%2Bdeterminantal%2Bapproach_oa_2017.pdf)

The repository comparison used canonical main at
`8c27496c9a814ae7ef0563a40dc22dae7f0e60f4`, the finite-radii submission
at `5feb7ac2248e816ab8f7efe513c8616062a5c4f4` and the prime-index
submission at `072958a1225ea8d1ced55e30cb7cb2d3ae1c063f`. Those
submissions informed the route selection. Before handoff, both merged:
PR #8 at `91928167acf2015ebe5378f8d20af5703413f748` and PR #10 at
`b0a28361326a78ae8ecac10f5ba6eb902737740c`. The incoming changes
added only the two determinant packages. The proof here is independent
of their claims.

## Recommended next experiments

1. **Test the missing primes at $h=2n,k=0$.** This is the first nonnegative
   integer slope $h/n$ outside the quadratic obstruction. By (3), the
   threshold for an exponential contradiction is
   $\liminf \log A_{n,2n,0}/n^2<3\log2$. The proven interval of primes
   contributes $2$ in the limit, leaving $3\log2-2\approx0.07944$.
   At $n=8$ the full leading coefficient has 1,516 bits, the forced
   prime product has 168 bits, and its exact integer quotient has 1,349
   bits. Section 6 gives an exact test for $v_p(A)=n$ in $8n<p\le12n$.
   Establish a lower limit above $(3\log2-2)/4$ for the logarithm-weighted
   share of nonsingular matrices there to close the candidate. The
   799 cases through size 48 include four singularities away from
   $p=12n-1$, at $(n,p)=(15,151),(17,191),(21,241),(42,401)$.
   Any proposed uniform rank argument must account for these. In the
   opposite direction, a strict upper rate below $3\log2-2$ for **all**
   remaining factors together along a subsequence would establish the
   quadratic exclusion. The equality case needs finer estimates.
   [Proof, (3), (10) and (11)](proof.md) · [Finite data](certificate.json)
2. **Prioritize the actual conjugate in the prime-index construction.**
   Under exact degree two the second root is $r-G$ for a rational trace
   $r$. The estimate in §4 of PR #10 identifies both the content and the
   decay margin. Start with one actual mixed-moment pencil and compare
   the determinant at $r-G$ with a bound on its absolute minors. A proof
   for all candidate traces must retain their quantifiers and control a
   sequence of primes for each trace. The positive Gram and simple-pole
   arguments above use a different measure. [Pinned prime-index proof](https://github.com/alephnan/CatalanTranscendence/blob/072958a1225ea8d1ced55e30cb7cb2d3ae1c063f/approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/proof.md)
3. **Use a changed period when the simple-pole family is exhausted.**
   EMN's higher-pole example uses $x^4y^4/(1-R)^3$. Derive its moment
   recurrence and locate the first bad index at a large prime before
   forming larger matrices. Compare primitive heights at equal size and
   calculate the coefficient-of-$G$ Gram rank. A common-denominator
   upper bound alone leaves cancellations unresolved. Eskandari's later
   rational approximants also give a point of comparison for size and
   denominators. [EMN, Theorem 1.1.1 and examples](https://arxiv.org/abs/2510.20648v3) · [Eskandari, arXiv:2609.26354v1](https://arxiv.org/abs/2609.26354v1)
