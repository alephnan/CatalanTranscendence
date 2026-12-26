import OAI.NumberTheory.Transcendence.Curves.Cover.Different
import OAI.NumberTheory.Transcendence.Curves.RCost.SplitMap
import OAI.NumberTheory.Transcendence.Curves.Taylor.Change
import OAI.NumberTheory.Transcendence.Curves.Taylor.Growth
import OAI.NumberTheory.Transcendence.Curves.Taylor.RationalGrowth
import OAI.NumberTheory.Transcendence.Curves.Taylor.Transfer
import OAI.NumberTheory.Transcendence.Curves.Taylor.WindowKit

/-!
# Qualitative transfer from an arbitrary frame

Only the slopes need to be uniform in the cover. Once the cover is fixed,
choose any frame. The finitely many initial jets of its kernel and its dual
have finite joint height, which we can absorb into the intercept.

The dual basis construction and the estimates adapt OpenAI's
Curves/Taylor/TransferProof.lean at 0a7d702ba75db81ba09de7600adeefcd637588c1
(Apache-2.0, see OPENAI-LICENSE.txt).
-/

noncomputable section

namespace FixedLoop.CoverTransfer

open OAI.NumberTheory.Transcendence Curves Cover Arith Real PowerSeries
open scoped Classical

variable {k : Type} [Field k] {L : Line k} {A : Cover L}
variable (F : A.Frame (Fin A.deg)) {ρ : k →+* qbar}

/-- Pair the frame with the basis dual to it under the trace. -/
private def dual : A.Transfer where
  u b i := if b then A.traceDual F.toBasis i else F i
  dual ι _ hx b i j := by
    cases b
    · exact (A.isSplitting hx).coord F.toBasis i j
    · simpa [mul_comm, eq_comm] using (A.isSplitting hx).coord F.toBasis j i

private def column (b : Bool) (q : A.Pt ρ) : A.map ρ :=
  ∑ i, q ((dual F).u (!b) i) • A.change ρ ((dual F).u b i)

private theorem series_eq (b : Bool) (q : A.Pt ρ) (p : (A.map ρ).Pt (.id qbar)) :
    (A.map ρ).taylor p (column F b q) =
      (dual F).series b ((A.change ρ).pt (.id _) p) q := by
  simp [column, Transfer.series, taylor_smul, smul_eq_C_mul, mul_comm]

private abbrev degree (M : Line qbar) := M.d.natDegree + 1

/-- Clearing the poles puts both families of columns in the same filtered space. -/
private theorem membership [CharZero k] (b : Bool) (q : A.Pt ρ) :
    (L.map ρ).d ^ b.toNat • column F b q ∈ (A.map ρ).W (degree (L.map ρ)) := by
  let u := A.change ρ
  rw [column, Finset.smul_sum]
  refine Submodule.sum_mem _ fun i _ => ?_
  rw [smul_comm]
  refine Submodule.smul_mem _ _ ?_
  cases b
  · simp only [Bool.toNat_false, pow_zero, one_smul]
    change u (F i) ∈ _
    rw [← u.frame_apply]
    refine (A.map ρ).W_mono ?_ ((u.frame F).mem_W i)
    have := (u.frame F).wt_le i
    unfold degree
    omega
  · have h := (u.frame F).d_traceDual_W i
    rw [u.frame_toBasis, u.traceDual, u.basis_apply] at h
    rw [Bool.toNat_true, pow_one]
    exact (A.map ρ).W_mono (by unfold degree; omega) h

/-- Collect just the initial Taylor coefficients at the chosen fiber. -/
private def jets (ρ : k →+* qbar) (a : k) :
    Bool × A.Fiber ρ (ρ a) × (A.map ρ).Fiber (.id qbar) (ρ a) ×
      Fin (degree (L.map ρ) + 1) → qbar :=
  fun i => (A.map ρ).jets (ρ a) _ ((L.map ρ).d ^ i.1.toNat • column F i.1 i.2.1.val) i.2.2

private theorem spectralBound [CharZero k] {v : Emb qbar} {a : k} {l t : ℝ}
    (window : (A.map ρ).Window (ρ a) v l)
    (bound : ∀ i, v.abv (jets F ρ a i) ≤ exp t)
    (b : Bool) (q : A.Fiber ρ (ρ a)) :
    (A.map ρ).spectral v.hom ((L.map ρ).d ^ b.toNat • column F b q.val) ≤
      exp ((degree (L.map ρ) + 1) * l + t) := by
  rw [exp_add]
  exact window.bound (membership F b q.val) (exp_nonneg _) (fun i => bound ⟨b, q, i⟩)

/-- Control all coefficients through order m at the chosen finite set of fibers. -/
private theorem heightBound [CharZero k] {a : k} {Z : Finset qbar} {l : Emb qbar → ℝ}
    {H : ℝ} (cost : Emb.Budget l H)
    (wa : ∀ v, (A.map ρ).Window (ρ a) v (l v))
    (w : ∀ x ∈ Z, (L.map ρ).d.eval x ≠ 0 → ∀ v, (A.map ρ).Window x v (l v))
    (m : ℕ) :
    affineHeight ((dual F).coeffs ρ a Z m) ≤
      (2 * degree (L.map ρ) + 3 + m) * H + affineHeight (jets F ρ a) := by
  have fin := Set.finite_range (jets F ρ a)
  refine ((cost.mul (by positivity : 0 ≤ 2 * (degree (L.map ρ) : ℝ) + 3 + m)).add
    (Emb.budget_logsAff fin)).aff ?_
  rintro v ⟨⟨x, p⟩, q, b, i⟩
  obtain ⟨p, rfl⟩ := ((A.change ρ).fiber (.id _) x.val).surjective p
  have ord := ((A.map ρ).eval_isUnit p.val).ne_zero
  rw [p.property] at ord
  change v.abv (coeff _ ((dual F).series b ((A.change ρ).pt _ p.val) q.val)) ≤ _
  rw [← series_eq]
  refine ((w _ x.property ord v).clearing (membership F b q.val) p i).trans ?_
  refine (mul_le_mul_of_nonneg_left (spectralBound F (wa v)
    (v.abv_le_exp_logsAff fin) b q) (exp_nonneg _)).trans ?_
  rw [← exp_add, exp_le_exp, ← add_assoc, ← add_mul]
  refine add_le_add (mul_le_mul_of_nonneg_right ?_ (cost.nonneg v)) le_rfl
  have hi : (i.val : ℝ) ≤ m := by exact_mod_cast Nat.le_of_lt_succ i.isLt
  cases b <;> simp <;> linarith

private def leadingCost [CharZero k] (L : Line k) : ℝ :=
  let x := L.d.leadingCoeff⁻¹
  (minpoly ℚ x).natDegree * height x

/-- The complex estimate combines spectral growth with the cost of the poles. -/
private theorem archBound [NumberField k] {a : k} {l : Emb qbar → ℝ} {C : ℝ}
    (wa : ∀ v, (A.map ρ).Window (ρ a) v (l v))
    (loss : ∀ v, v.base = none → l v ≤ C)
    (ι : k →+* ℂ) (b : Bool) (p : A.Pt ι) (q : A.Fiber ι (ι a))
    {R : ℝ} (hR : 0 ≤ R) (hp : ‖A.z p‖ ≤ exp R)
    (hd : ∀ z ∈ L.poles ι, exp (-R) ≤ ‖A.z p - z‖) :
    ‖(dual F).K b p q.val‖ ≤
      exp (leadingCost L + (degree (L.map ρ) + 1) * C +
        jointDegree (jets F ρ a) * affineHeight (jets F ρ a) +
        (degree (L.map ρ) + (L.d.natDegree : ℝ)) * R) := by
  have den : (‖L.d.eval₂ ι (A.z p)‖ ^ b.toNat)⁻¹ ≤
      exp (leadingCost L + L.d.natDegree * R) := by
    cases b
    · simp only [Bool.toNat_false, pow_zero, inv_one]
      have h : 0 ≤ leadingCost L := mul_nonneg (Nat.cast_nonneg _) (height_nonneg _)
      exact one_le_exp (add_nonneg h (by positivity))
    · rw [Bool.toNat_true, pow_one, exp_add, exp_nat_mul]
      refine (L.inv_norm_eval_d_le ι (exp_pos R) _
        (by simpa [dist_eq_norm, exp_neg] using hd)).trans ?_
      rw [← norm_inv, ← map_inv₀]
      exact mul_le_mul_of_nonneg_right (norm_map_le ..) (by positivity)
  have ne := norm_ne_zero_iff.mpr (A.eval_isUnit p).ne_zero
  rw [← inv_mul_cancel_left₀ (pow_ne_zero b.toNat ne) ‖(dual F).K b p q.val‖]
  obtain ⟨σ, rfl⟩ := Emb.exists_comp_eq ρ ι
  obtain ⟨q, rfl⟩ := (A.mapFiber (ι := ρ) (x := ρ a) σ).surjective q
  obtain ⟨p, rfl⟩ := ((A.change ρ).pt σ).surjective p
  have eq : (dual F).K b ((A.change ρ).pt σ p) (A.mapFiber σ q).val =
      p (column F b q.val) := by
    simp [Transfer.K, column, Sol.map_smul, mul_comm]
  refine (mul_le_mul_of_nonneg_right den (by positivity)).trans ?_
  rw [eq, Change.z_pt, ← (A.change ρ).line.eval₂_d, ← norm_pow_poly_smul]
  let v : Emb qbar := ⟨none, σ⟩
  have y := ((A.map ρ).spectralBounds_complex σ).growth (membership F b q.val) p
  rw [Change.z_pt] at hp
  have fin := Set.finite_range (jets F ρ a)
  have z := y.trans (mul_le_mul (spectralBound F (wa v) (v.abv_le_affineHeight fin) b q)
    (pow_le_pow_left₀ (by positivity) (max_le (one_le_exp hR) hp) _) (by positivity)
    (exp_nonneg _))
  refine (mul_le_mul_of_nonneg_left z (exp_nonneg _)).trans ?_
  rw [← exp_nat_mul, ← exp_add, ← exp_add, exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (loss v rfl)
    (show 0 ≤ (degree (L.map ρ) : ℝ) + 1 by positivity)]

/-- Qualitative kernels need only a uniform slope for each punctured line. -/
theorem transfer [WindowKit] : HasTransferQual := by
  intro k _ _ L ρ a ha Z
  have ha' : L.d.eval₂ ρ (ρ a) ≠ 0 := by simpa using ha
  obtain ⟨C, hC, w⟩ := WindowKit.family (L.map ρ) (insert (ρ a) Z)
  let D : ℝ := degree (L.map ρ)
  obtain ⟨c, hc⟩ := exists_nat_ge (max C (D + L.d.natDegree))
  obtain ⟨cb, db⟩ := max_le_iff.mp hc
  refine ⟨c, by exact_mod_cast hC.trans cb, ?_⟩
  intro A T hs hT
  let x := (A.deg : ℝ) + T.deg + 2
  have x1 : 1 ≤ x := by unfold x; linarith
  have budget := (hs.map ρ).budget (hT.map ρ)
  rw [(T.change ρ).deg] at budget
  obtain ⟨l, cost, loss, win⟩ := w T.deg
  have cost' := cost.mono (mul_le_mul_of_nonneg_left (show log (T.deg + 2) ≤ log x by
    apply log_le_log (by positivity); unfold x; linarith) (zero_le_one.trans hC))
  have wa := win (ρ a) (Finset.mem_insert_self ..)
    ((Polynomial.eval_map _ _).trans_ne ha') budget
  -- The cover-dependent intercept is unrestricted in HasTransfer False.
  let seed := jets A.frame ρ a
  let h := (2 * D + 3) * (C * log x) + affineHeight seed
  let g := leadingCost L + (D + 1) * C + jointDegree seed * affineHeight seed
  refine ⟨max 1 (max h g), le_max_left .., False.elim, dual A.frame, ?_, ?_⟩
  · intro m
    refine (heightBound A.frame cost' wa (Z := Z)
      (fun y hy hz => win y (Finset.mem_insert_of_mem hy) hz budget) m).trans ?_
    rw [add_mul, add_right_comm]
    refine add_le_add ((le_max_left h g).trans (le_max_right ..)) ?_
    rw [← mul_assoc, mul_comm _ C]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right cb (Nat.cast_nonneg _))
      (log_nonneg x1)
  · intro ι b p q R hR hp hd
    exact (archBound A.frame wa loss ι b p q hR hp hd).trans (exp_le_exp.mpr
      (add_le_add ((le_max_right h g).trans (le_max_right ..)) (mul_le_mul_of_nonneg_right db hR)))

end FixedLoop.CoverTransfer
