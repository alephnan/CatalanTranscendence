# Odd-prime support and trace tests for the split Catalan pencil

**Proved here**, targeting M3 with attained rung **none**, the split moment matrix of Catalan's constant $G=L(2,\chi_{-4})$ has the following exact odd-prime restriction on all integral column pairs.

At $(58,9,3,5,3)N$ take $Bu+Av=0$. For $81N+3<2p<140N$, a given zero-based slot $u_j$ can be nonzero modulo the prime $p$ exactly when
$$
                    \max(0,69N-p)\le j<p-12N.
$$
The [lifting argument](lift.md) gives the full projected space and the two pole multiplicities, using [two digits](digits.md) and [a differential zero estimate](odd.md) over $\mathbb F_p$. The closest [predecessor](scope.md), DET-20261212.dyadic-profiles §3 at `aa0b353d7f9f5b1370e12a18a0a7f242baaeaea9`, used only the dyadic bound for its trace test. Its results are unreviewed and the inputs used here are rederived.

**Decision.** For fixed rational $r,\sigma$ with $\sigma\ne0$, suppose $F(G)=G^2-rG+\sigma=0$. Use two pairs with $\|v-Gu\|_\infty\le e^{-N/16}$ and their first $m+1$ slots, $m=o(N)$. For the trace, norm and product coefficients in [the theorem](proof.md), an integer $J$ with $S_J=V_J=0$ must give $Q_J=0$ up to $|J|_1\le e^{101.1N}$ eventually. With $S_J=0$ and $D_m^2\mid V_J$ the bound $e^{79.1N}$ forces $T_J=0$ and, if $F(\theta)\ne0$, the stronger dyadic test (6). The [dyadic input](gap.md) and [fixed exceptions](eta.md) are proved locally.

Under $\|v\|_\infty\le e^{418N}$ the small common relations restrict concatenated prefixes to dimension at most nine. See the [symmetric products](tensors.md), [all-label bounds](weighted.md) and [single common denominator](heights.md) for subexponential total length.

**Open.** Produce a nonzero $Q_J$ in the exact test at unbounded indices for every proposed quadratic, or exploit the congruence test with its extra hypotheses. No quadratic is excluded here.

**Reproduce.** Run `python3 -B replay.py | diff -u output.txt -` here with the Python 3.10+ standard library. The [output](output.txt) gives finite checks and three rate controls. The [assignment and source record](scope.md) covers Rafael Guevara's assignment, OpenAI Codex GPT-6 authorship, base `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b` and advisory checks. Request scoped incorporation of [DET-20261212.prefix-trace](knowledge.json).
