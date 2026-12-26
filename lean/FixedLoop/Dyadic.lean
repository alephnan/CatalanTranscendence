import Catalan.Comparison

/-!
# One orbit at the prime 2

The matrix argument needs one dyadic matrix with an odd Kummer entry.
A single embedding must preserve rational polynomial relations along
all its powers. The condition itself mentions no Galois group.
-/

namespace FixedLoop

open CatalanProof CatalanProof.Slot Matrix OAI.NumberTheory.Transcendence

/-- The precise arithmetic input to `over_pi_of_orbit`. -/
def HasDyadicOrbit (P : Matrix Slot Slot ℂ) : Prop :=
  ∃ (A : Matrix Slot Slot ℤ_[2]) (e : ℤ_[2] →+* ℂ),
    LogBlock (A - 1) ∧ ¬ (2 : ℤ_[2]) ∣ (A - 1) loop base ∧
    ∀ n : ℕ, Relations P (P * e.mapMatrix (A ^ n))

/-- Karthigeyan's sign change gives the odd entry. OpenAI's qualitative
transfer moves each relation along the powers of that one automorphism. -/
theorem HasDyadicOrbit.of_comparison {K : IntermediateField ℚ ℂ} [NumberField K]
    (d : LoopD.DQual) (F : ComparisonData K) : HasDyadicOrbit F.V.P.val := by
  obtain ⟨s, hs, hflip⟩ := exists_cyclotomic_sign
  have hk := (galRes_mem_GK K).mpr (F.overRoots s hs)
  let g : GK K := ⟨galRes s, hk⟩
  obtain ⟨bl, km⟩ := F.gm s hs hk
  obtain ⟨e⟩ := dyadic_embedding
  refine ⟨atTwo F.V g, e, bl, not_even_of_flip km (hflip halfLogRoot halfLogRoot_sq), ?_⟩
  intro n f hf
  have ht := d.rat F.V F.ready F.continuous f hf dyadicPrime e (g ^ n)
  rw [map_pow, map_pow, Units.val_mul, Units.val_pow_eq_pow_val] at ht
  rw [map_pow]
  exact ht

end FixedLoop
