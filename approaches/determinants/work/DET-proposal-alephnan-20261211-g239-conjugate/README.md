# G239 at a fixed algebraic input

**Conditional on Litsey's pinned G239 pencil and decay theorems**, the primitive determinant for $G=L(2,\chi_{-4})$ has coefficient-height exponent above $1325.46063$ at $N=4p$, while three constants certify nonvanishing at every fixed algebraic input for all sufficiently large primes. The attained rung is **none**.

**Rate and decision.** The paper gives the integer determinant a guaranteed decay exponent $58.600231$ at $G$. The growing-degree resultant costs $(211/4)N\log a$ for a fixed quadratic leading coefficient $a$. To reach the sufficient conjugate budget by coefficient length alone requires original content of exponent above $1266.86040$. The signed value at the second conjugate remains open. [Rate check and proof](proof.md)

**Proved here.** For any fixed real quadratic number, primitive integer polynomials can realize every coefficient of the G239 determinant's reduction at the moving prime. They can have limiting decay $58.600232$ at one conjugate and growth $6500$ at the other, with the source's raw disk and clearing budgets. This extends the v7 quadratic control to prescribed polynomials and independently chosen rates. Rafael's determinant track can stop trying to obtain the signed estimate from those data alone. Reopen with an estimate on the actual moment determinant at the specified conjugate, or a proved bound on the content strong enough for (1). [Construction](quadratic-control.md) · [Closest v7 control](../DET-proposal-alephnan-20261122-prime-factors/quadratic-control.md)

**Finite certificate.** The $232$-row reconstruction gives constants $399,742,491$ modulo $1429$ for signs $0,+,-$. The replay checks three primes, the squarefree degree-633 product, exact rate cutoffs and the full quadratic substitutions. The replay uses Python's standard library and was checked on Linux with Python 3.12.16. Run from the repository root.

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261211-g239-conjugate/replay.py
python -B scripts/verify.py
python -B scripts/knowledge.py check --base 911a02b79f7af729b75ed60541571262508b1b17 --pins
~~~

**Provenance.** Rafael Guevara assigned the question. OpenAI Codex (GPT-6, effort not exposed) produced this author self-check. Sean Litsey supplied G239. PRs #10, #17 and #94 supplied the cited v7 predecessors. The external declarations were read at commit `e0600b0eb920c02237c14515057b77f2638423e8`. Lean build, axiom and comparator evidence comes from the upstream project. The base is `911a02b79f7af729b75ed60541571262508b1b17`. Scoped incorporation of the three [claim records](knowledge.json) is requested.
