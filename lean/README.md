# Review the proof one file at a time

Start with [the main deduction](FixedLoop/Core.lean) and compare it with [the exact statements](../verification/Specification.lean). The eleven main theorems, the [finite-sum theorem](../verification/finite/Specification.lean) and the [six approximation theorems](../verification/approximation/Specification.lean) use the namespace `CatalanTranscendence`. Look under `FixedLoop`, `Lindemann` and `WeightTwo` for supporting lemmas and `BetaTwo` for the Dirichlet examples.

The scoped notation `G` expands to the sum in [Series.lean](FixedLoop/Series.lean). Inside Karthigeyan’s construction, `CatalanProof.G` uses a real denominator. `catalan_eq_real_denominators` identifies the two by casting the natural number $2j+1$.

To find the proof and the independently written statement side by side, search by theorem name from the repository root.

```sh
git grep -n '^theorem catalan_transcendental ' -- lean verification
```

## Which branch to review

The arrows point from a result to the files that use it. This diagram shows the main deductions. The tables below include the supporting lemmas.

```mermaid
flowchart LR
  P["Periods"] --> C["Core"]
  R["Readiness and Rigidity"] --> C
  C --> J["CatalanTranscendence"]
  Y["Lindemann"] --> J
  C --> W["WeightTwo"]
  C --> A["Approximation.OneVariable"]
  E["Exponent"] --> A
  L["Membership and Laws"] --> A
  A --> B["Approximation"]
  J --> B
```

## The main argument

Each path below is a Lake module. Replace `/` by `.` and omit `.lean`. For example, `lake build FixedLoop.Periods` checks the matrix argument and its dependencies. The first three rows need only Mathlib. Prepare the [pinned sources](../verification/README.md#development-with-lake) for the rest.

| File | Check this step |
| --- | --- |
| [FixedLoop/Series.lean](FixedLoop/Series.lean) | `catalan_hasSum` follows by absolute convergence of the odd terms of the $p=2$ series. |
| [FixedLoop/Transfer.lean](FixedLoop/Transfer.lean) | `transcendental_of_fixed_coordinate` lifts coefficients over $R[t]$ and applies finiteness of the roots in an integral domain. Check that only the moving values need to be distinct. |
| [FixedLoop/Coefficients.lean](FixedLoop/Coefficients.lean) | `unscale` passes from $4iG$ over $\mathbb Q[2\pi i]$ to $G$ over $\overline{\mathbb Q}(\pi)$. Check that the argument allows algebraic $\pi$. |
| [FixedLoop/Dyadic.lean](FixedLoop/Dyadic.lean) | `HasDyadicOrbit` asks for one matrix with an odd entry and one embedding valid along all its powers. Check how `of_comparison` constructs these witnesses. |
| [FixedLoop/Periods.lean](FixedLoop/Periods.lean) | `over_pi_of_orbit` uses Karthigeyan’s rows and Kummer displacement. Check the order of matrix multiplication, the fixed loop column and the odd factor in the step. |
| [FixedLoop/CoverTransfer.lean](FixedLoop/CoverTransfer.lean) | `transfer` bounds Taylor coefficients and complex growth on a fixed cover. Check that the slope is chosen before the cover, and the intercept afterwards. |
| [FixedLoop/Readiness.lean](FixedLoop/Readiness.lean) | The scoped instances supply the geometric assumptions for the logarithm and path blocks. Check the fiber cardinality and qualitative covering hypotheses. |
| [FixedLoop/Rigidity.lean](FixedLoop/Rigidity.lean) | `qualitativeTransfer` assembles OpenAI’s arithmetic input. Its rational case transports a vanishing polynomial along the orbit. |
| [FixedLoop/Core.lean](FixedLoop/Core.lean) | `catalan_transcendental_over_qbar_pi` supplies the two comparison blocks over $\mathbb Q(i)$. The rational, integer polynomial and shift statements follow here. |

## Transcendence of π and joint independence

The first three files use Mathlib alone. Run `lake build Lindemann` or read the [argument with the estimates spelled out](../docs/lindemann.md).

| File | Check this step |
| --- | --- |
| [Lindemann/Conjugates.lean](Lindemann/Conjugates.lean) | `conjugate_sums` preserves multiplicities by indexing subsets. `clear_denominators` proves the scaled polynomial sum is a rational algebraic integer. |
| [Lindemann/Estimate.lean](Lindemann/Estimate.lean) | `exp_sum_ne_neg_nat` uses Mathlib’s exponential approximation. Check divisibility at a large prime and the factorial bound on the error. |
| [Lindemann.lean](Lindemann.lean) | `transcendental_of_exp_eq_neg_one` applies to $\pi i$ and yields `pi_transcendental`. |
| [CatalanTranscendence.lean](CatalanTranscendence.lean) | Combine `pi_transcendental` with the coefficient-field result. Deduce both algebraic independence statements and linear independence of $1,\pi^2,G$. |

## Applications

| File | What is independent of the main proof |
| --- | --- |
| [WeightTwo/Derivation.lean](WeightTwo/Derivation.lean) | Mathlib alone. `exists_derivation` prescribes the derivative of one transcendental element over a field of constants. |
| [WeightTwo/Dilogarithm.lean](WeightTwo/Dilogarithm.lean) | Mathlib and the series. The even and odd parts give $\mathrm{Li}_2(\pm i)=-\pi^2/48\pm iG$. |
| [WeightTwo.lean](WeightTwo.lean) | `weight_two_at_i` uses the core result directly. The proof of transcendence of $\pi$ is unnecessary. |
| [Approximation/Membership.lean](Approximation/Membership.lean) | `catalan_mem_periodField` uses the signed path integral independently of the transcendence proof. |
| [Approximation/Exponent.lean](Approximation/Exponent.lean) | Mathlib alone. `exponent_eq_add_one` converts approximation of multiples into approximation by fractions. Check positive denominators and strict inequalities before the change of exponent. |
| [Approximation/Paths.lean](Approximation/Paths.lean) | `generators` descends a single pointed cover and uses the comparison rows of its loop frame. Check the change of field and the base point. |
| [Approximation/Laws.lean](Approximation/Laws.lean) | `realSubspace` and `periodLists` assemble the list estimates over the real period field from OpenAI’s subspace argument. |
| [Approximation/OneVariable.lean](Approximation/OneVariable.lean) | The first five [statements](../verification/approximation/Specification.lean) use the real list estimates. Check the rank of the powers of $G$ and the specialization to one coordinate for each shift. |
| [Approximation.lean](Approximation.lean) | The polynomial bound on the pair also uses algebraic independence. Count the monomials of total degree at most $d$. |

## Alternate formulations and examples

- [Examples/FiniteSums.lean](Examples/FiniteSums.lean) proves the [elementary formulation](../verification/finite/Specification.lean). Check the constant case and the highest coefficient.
- [Examples/BetaTwo.lean](Examples/BetaTwo.lean) splits the beta series into even and odd terms. [Examples/Character.lean](Examples/Character.lean) identifies the primitive odd quadratic character. Both use Mathlib and the series alone. Import [Examples.Dirichlet](Examples/Dirichlet.lean) to get the four transcendence corollaries.
- [Examples/NearFraction.lean](Examples/NearFraction.lean) bounds the error of $109/119$ using finite sums and Mathlib. This numerical example is outside the approximation proof.

## Checking a change

To see the exact external declarations behind one theorem, [trace its dependencies](../verification/README.md#trace-a-single-theorem). For changes, run the affected module first, then `lake build WeightTwo Approximation Examples` for downstream uses. See the [proof guide](../docs/fixed-loop.md) for the mathematics and the [replay guide](../verification/README.md) for a check of the statements, proof dependencies and axioms. The [pinned revisions](../verification/upstream/pins.json) and [source credits](../THIRD_PARTY.md) identify the external results.
