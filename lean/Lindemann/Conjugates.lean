import Mathlib.FieldTheory.Galois.Infinite
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Algebra.GCDMonoid.IntegrallyClosed

/-!
# Expand a vanishing product over the conjugates

For an algebraic number a with exp a = -1, the product of 1 + exp z over
its conjugates is zero. Index the expansion by subsets, so repeated
exponents retain their multiplicities. The empty subset contributes 1.
-/

namespace Lindemann

open Polynomial Complex

/-- Group the expansion by the subsets with vanishing and nonvanishing sums.
The sum of the values of any integer polynomial on the second group is Galois invariant. -/
theorem conjugate_sums (K : IntermediateField ℚ ℂ) [IsGalois ℚ K] (a : K)
    (ha : exp (a : ℂ) = -1) :
    ∃ (s : Finset (Finset K)) (x : Finset K → K) (m : ℕ), 0 < m ∧
      (∀ i ∈ s, x i ≠ 0) ∧ (∑ i ∈ s, exp (x i : ℂ)) = -(m : ℂ) ∧
      ∀ (g : ℤ[X]) (σ : Gal(K/ℚ)), σ (∑ i ∈ s, aeval (x i) g) = ∑ i ∈ s, aeval (x i) g := by
  classical
  let A := ((minpoly ℚ a).aroots K).toFinset
  let x (t : Finset K) := ∑ z ∈ t, z
  let s := A.powerset.filter fun t => x t ≠ 0
  let Z := A.powerset.filter fun t => x t = 0
  have hmem : a ∈ A := Multiset.mem_toFinset.mpr
    (mem_aroots.mpr ⟨minpoly.ne_zero (Algebra.IsIntegral.isIntegral a), minpoly.aeval ℚ a⟩)
  refine ⟨s, x, Z.card, Finset.card_pos.mpr ⟨∅, by simp [Z, x]⟩,
    fun t ht => (Finset.mem_filter.mp ht).2, ?_, ?_⟩
  · have hz : ∑ t ∈ Z, exp (x t : ℂ) = (Z.card : ℂ) := by
      rw [Finset.sum_congr rfl (g := fun _ => (1 : ℂ)) (fun t ht => by
        rw [(Finset.mem_filter.mp ht).2]; simp)]
      simp
    rw [eq_neg_iff_add_eq_zero, add_comm, ← hz]
    change (∑ t ∈ A.powerset with x t = 0, exp (x t : ℂ)) +
      (∑ t ∈ A.powerset with ¬x t = 0, exp (x t : ℂ)) = 0
    rw [Finset.sum_filter_add_sum_filter_not]
    change ∑ t ∈ A.powerset, exp (K.val (∑ z ∈ t, z)) = 0
    simp only [map_sum, Complex.exp_sum, ← Finset.prod_one_add]
    apply Finset.prod_eq_zero hmem
    change 1 + exp (a : ℂ) = 0
    rw [ha, add_neg_cancel]
  · intro g σ
    let e := σ.toEquiv
    have hA : A.map e.toEmbedding = A := by
      refine Finset.eq_of_subset_of_card_le ?_ (Finset.card_map ..).ge
      intro z hz
      obtain ⟨w, hw, rfl⟩ := Finset.mem_map.mp hz
      obtain ⟨hne, hw⟩ := mem_aroots.mp (Multiset.mem_toFinset.mp hw)
      refine Multiset.mem_toFinset.mpr (mem_aroots.mpr ⟨hne, ?_⟩)
      change aeval (σ w) _ = 0
      rw [aeval_algHom_apply, hw, map_zero]
    have hx (t : Finset K) : x (e.finsetCongr t) = σ (x t) := by
      simp [x, Equiv.finsetCongr_apply, e]
    rw [map_sum]
    refine Finset.sum_equiv e.finsetCongr (fun t => ?_) (fun t _ => ?_)
    · simp only [s, Finset.mem_filter, Finset.mem_powerset, hx, ne_eq,
        map_eq_zero_iff σ σ.injective]
      rw [Equiv.finsetCongr_apply, ← Finset.map_subset_map (f := e.toEmbedding) (s₁ := t), hA]
    · rw [hx]
      exact (aeval_algHom_apply (σ.toAlgHom.restrictScalars ℤ) _ g).symm

/-- For any integer polynomial of degree d, the d-th power of a common
denominator for the points clears its Galois-invariant sum of values. -/
theorem clear_denominators {ι : Type} (K : IntermediateField ℚ ℂ) [IsGalois ℚ K]
    (s : Finset ι) (x : ι → K)
    (fixed : ∀ (g : ℤ[X]) (σ : Gal(K/ℚ)),
      σ (∑ i ∈ s, aeval (x i) g) = ∑ i ∈ s, aeval (x i) g) :
    ∃ b : ℤ, b ≠ 0 ∧ ∀ g : ℤ[X], ∃ k : ℤ,
      (b : ℂ) ^ g.natDegree * (∑ i ∈ s, aeval (x i : ℂ) g) = k := by
  classical
  have : Algebra.IsAlgebraic ℤ K := IsFractionRing.comap_isAlgebraic_iff.mpr
    (inferInstance : Algebra.IsAlgebraic ℚ K)
  obtain ⟨b, hb, hint⟩ := Algebra.IsAlgebraic.exists_integral_multiples ℤ (s.image x)
  refine ⟨b, hb, fun g => ?_⟩
  let t := (b : K) ^ g.natDegree * ∑ i ∈ s, aeval (x i) g
  have ht : IsIntegral ℤ t := by
    unfold t
    rw [Finset.mul_sum]
    apply IsIntegral.sum
    intro i hi
    have h := hint _ (Finset.mem_image_of_mem x hi)
    rw [← Int.cast_pow, ← zsmul_eq_mul, ← scaleRoots_aeval_smul]
    exact IsIntegral.of_mem_of_fg _ h.fg_adjoin_singleton _ (aeval_mem_adjoin_singleton _ _)
  obtain ⟨q, hq⟩ := (InfiniteGalois.mem_range_algebraMap_iff_fixed (k := ℚ) t).mpr
    fun σ => by unfold t; rw [map_mul, map_pow, map_intCast, fixed]
  rw [← hq] at ht
  obtain ⟨k, hk⟩ := IsIntegrallyClosed.isIntegral_iff.mp (isIntegral_algebraMap_iff.mp ht)
  have he : t = (k : K) := by rw [← hq, ← hk, ← IsScalarTower.algebraMap_apply]; simp
  let f := K.val.restrictScalars ℤ
  refine ⟨k, ?_⟩
  change (b : ℂ) ^ g.natDegree * (∑ i ∈ s, aeval (f (x i)) g) = k
  simpa only [t, map_mul, map_pow, map_intCast, map_sum, aeval_algHom_apply] using congrArg f he

end Lindemann
