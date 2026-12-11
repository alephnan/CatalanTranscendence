# Actual gcd units in shifted Hermite–Padé endpoints

**Proved here, rung none.** For the shifted Hermite–Padé family at Catalan's constant \(G=L(2,\chi_{-4})\), all but \(O_A(X/(\log X)^A)\) indices in \([X,2X)\) have an irreducible quadratic endpoint over \(\mathbb Q\), for every fixed \(A\ge1\).

For \(n=p-k\), \(p>47\) prime and \(p\ge6k+1\), a nonzero integer \(D_k\) certifies the primitive endpoint valuations \((0,2,4)\) whenever \(p\nmid D_k\). The determinant depends on the offset alone. Its size bounds the logarithmic weight of omitted pairs with \(1\le k\le H\) by \((8+o(1))H^3\) across a block of indices. At \(H=\lfloor\sqrt X/8\rfloor\), at least \((1/2-o(1))X\) indices have certified actual gcd-unit mass at least \((3/4-o(1))H\), including inert-prime mass at least \((1/4-o(1))H\). [Proof, quantifiers and prime-distribution input](proof.md)

**Decision.** #102 and #115 give individual prime rays. #109 detects possible cubes near \(2n\). #116 identifies fifth- and sixth-power losses. The offset test now rules out a positive-density family of linear or reducible witnesses for the sharper height criterion. At full projected rank a matrix of order \(2k-1\) detects whether the actual gcd valuation is zero, one or at least two. It resolves all five first-digit flags among 94,668 finite pairs, each at valuation one. The surviving powers in this short interval contribute \(o(n)\) to the available logarithmic height bound. Meeting the all-degree cutoff \(2.021066022494\ldots\) still requires information on a proportional scale or on an exceptional subsequence. [Layer accounting, pins and finite rate checks](budget.md)

**Replay.** From the repository root run

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261211-hp-low-valuation/replay.py --check
python -B scripts/verify.py
python -B scripts/knowledge.py check --base 911a02b79f7af729b75ed60541571262508b1b17 --pins
~~~

**Handoff.** Rafael Guevara assigned this question. OpenAI Codex wrote the package and ran the author checks on Linux with CPython 3.12.16. Effective runtime variant and reasoning effort were not exposed. Base 911a02b79f7af729b75ed60541571262508b1b17, result ID DET-proposal-alephnan-20261211-hp-low-valuation. Requested decision is scoped incorporation of the [two arithmetic claims](knowledge.json), pending human review. [Exact replay output](output.txt)
