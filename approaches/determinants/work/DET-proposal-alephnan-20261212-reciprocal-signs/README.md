# Dyadic constraints on the split Catalan pencil

**Proved here** for the split mixed moments of Catalan's constant $G=L(2,\chi_{-4})$, integral column and row pairs have complementary dyadic divisibility, targeting M3 with attained rung **none**.

**Statement.** At $(n,b,q,g,h)=(58,9,3,5,3)N$, take integral $u,v$ with $Bu+Av=0$ and an integral row pair $(b',a')$ in the rational row space of $[B\ A]$. Let $\theta$ be the dyadic sum in [the theorem](proof.md). For every sufficiently large integer $N$ and every slot $j$,
$$
  \nu_2(v_j-\theta u_j)\ge127N/4-j-O(\log N),\qquad
  \nu_2 a'_j\ge j-127N/4-O(\log N).
$$
These estimates distinguish the actual row space from the [quadratic comparison](proof.md) in §4. The dyadic valuation of the common rational gcd of full minors is $-(14009/8)N^2+O(N\log N)$, with the same leading term after sublinear deletions.

**Decision.** [The prior arithmetic bound](scope.md) gave the one-sided cost. This prime cannot supply a further leading saving in that joint normalization. Use the [column bounds](gap.md), [dual estimate](dual.md) and [companion alternatives](companion.md) to test simultaneous short families. Under trace cancellation, for real errors $e^{-\delta N}$ and support $i-j\ge d$, §2 increases the permitted matrix log norm by $(d-127N/4)_+\log2$. For two column pairs §3 gives an explicit modular nonvanishing test when the candidate quadratic misses $\theta$.

**Open.** Construct short trace-cancelled pairs violating (10) at unbounded indices for each unmatched quadratic, and settle the matched case separately. No degree exclusion follows.

**Evidence and handoff.** On CPython 3.14.7 run `python3 -B replay.py` for [exact arithmetic controls](output.txt) on matrices at $N=1,2,3$ and harmonic pivots through $128$. No formal build. The [scope and predecessor record](scope.md) covers the assignment from Rafael Guevara, OpenAI Codex GPT-6 authorship, base `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b` and advisory checks. No unreviewed result is assumed. Request scoped incorporation of [DET-20261212.dyadic-profiles](knowledge.json).
