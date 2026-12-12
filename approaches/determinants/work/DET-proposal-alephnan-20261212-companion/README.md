# DET-proposal-alephnan-20261212-companion · Short pairs in a mixed-moment kernel

**Proved here**, a joint minor bound and a prime-index rank theorem apply to the mixed moments for Catalan's constant $G=L(2,\chi_{-4})$, targeting M3 with attained rung **none**.

**Statement.** Use the [split pencil](proof.md) $B+XA$ at $(n,b,q,g,h)=(58,9,3,5,3)N$. In Theorem A we bound the [rational gcd](arithmetic.md) of all maximal minors of $[B\ A]$, including two columns of one index. At every sufficiently large prime $N$, for fixed $r,s\in\mathbb Q$, the [second map](prime.md) $Bv+A(rv-su)$ is an isomorphism from the rational kernel of $Bu+Av=0$ onto $\mathbb Q^n$.

**Theorem B, conditional on the center estimate.** Under [Litsey v7, Theorem 5.1](https://hexagonmath.org/pdf/2610.00187v7#page=27), the error determinant on an integer kernel basis has log at most $-32.627N^2$ eventually. This controls the error without any bound on the size of the approximating coefficients.

**Theorem C, conditional on the column estimates.** With the stronger [prescribed-column hypotheses](cap.md), Theorem C supplies independent short pairs. If also $G$ is quadratic with trace $r$ and norm $s$, at least $N/10$ independent pairs have $\|u\|_2\le e^{(295.062-1/16)N}$, $\|v-Gu\|_2\le e^{-N/16}$ and zero second output on $\lfloor N/16\rfloor$ specified rows for all large $N$. The analytic source statements were checked. Their proofs have no independent review here.

**Decision.** Litsey v7 Proposition 3.4 and [the unequal endpoint proposal](https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/digits.md) concern scalar determinants. The joint bound lets an M3 test use a single physical determinant for the error volume. The prime theorem leaves dimension $58N-\lfloor N/16\rfloor$ after the extra equations. **Open**, bound the span under both size restrictions below $N/10$ along unbounded primes. No degree is excluded.

**Finite certificates.** On Python 3.14.7, `python3 -B replay.py --full` gives [three exact design sizes](output.txt), a residual line test and [four witnesses](vectors.json). Add `--details` for rational data. Run `python3 -B capcheck.py --full` for weighted volumes. Standard library only. See [§5](proof.md).

**Handoff.** Rafael Guevara's transcendence assignment, base `fd059ce44a659a3534cee72f44313c5d7bedd99c`. Two Codex GPT-6 agents, effort not exposed, wrote this package. The coordinating agent contributed the weighted proof and checker. All cross-checks are same-family and advisory. Request scoped incorporation of the [claims](knowledge.json).
