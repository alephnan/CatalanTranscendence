import upstream.WithOpenAI

/- The explicit real series proved by Aravind Karthigeyan at
   875dbf5d0a8af928acdc4b7a1ef16be962d6f356, using openai/math at
   0a7d702ba75db81ba09de7600adeefcd637588c1. -/

theorem CatalanFromPeriods.catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  CatalanProof.transcendental_odd_square_sum

#print axioms CatalanFromPeriods.catalan_transcendental
