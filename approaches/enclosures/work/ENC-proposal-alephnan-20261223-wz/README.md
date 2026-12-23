# ENC-20261223.wz · Reduced denominators on the diagonal

**Proved here, rung none.** For the diagonal WZ endpoints $R_N$ approaching Catalan's constant $G=L(2,\chi_{-4})$, the reduced log denominator divided by $N$ lies within any fixed $\eta>0$ of $C_*=12.31351\ldots$ except at $O_\eta(\log(2X))$ indices $N\le X$.

The same count holds at $N=2n^2$ among $n\le X$. The [proof](proof.md) gives the rate check, a prime-length congruence modulo $p^2$, two residue ranges and a bound on simultaneous losses at nearby endpoints. PER-20261212.power-residues, [equations (5)–(7)](../../../periods/work/PER-proposal-alephnan-20261212-power-residues/endpoints.md) at `f205c69000e9ea5cd27875541df472432097297a`, evaluates the common denominator of an entire prefix of steps. The individual endpoint can lose prime powers. The two-row spacing test in #118 concerns a different ray.

**Obstructed.** At the prescribed cutoff the new rate implies uniqueness from a first signed digit outside logarithmically many exceptions. A [quadratic counterexample](model.md) preserves the dyadic differences, real tail inequalities, rate and two residue ranges with the original coarse right sides. No eligible label $k\ge2$ mixes eventually in that example. It loses the exact recurrence and the congruence with its own coarse right side. This distinguishes which prime information a proposed proof could still exploit.

**Next step.** Use the actual recurrence or the variable residues to control the next digit after rounding. Uniqueness alone cannot force it. No change to #193's hypotheses or any proof status is proposed.

[Exact controls](replay.py) · [Output](output.txt) · [Assignment, checks and sources](scope.md) · [Claim records](knowledge.json).

Rafael Guevara assigned this arithmetic investigation. OpenAI Codex prepared and self-checked this directory. Request scoped incorporation of the denominator result and the obstruction after review.
