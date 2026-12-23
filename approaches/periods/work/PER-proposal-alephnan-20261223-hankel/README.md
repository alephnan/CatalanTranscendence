# PER-20261223.hankel · Rank from one rounded power vector

**Conditional on Litsey v7, Theorem 1.1, rung none**, one rounded vector for Catalan's constant $G=L(2,\chi_{-4})$ has every adjacent order-two Hankel determinant nonzero at each sufficiently large cutoff, for each $n\le L\le2n$.

**Proved here, rung none.** Independently of that input, [Theorem B](rank.md) gives either eventual stabilization of every admissible vector by a single minimal polynomial, or arbitrarily late intervals of full row rank over $\mathbb Q$ at three growing orders. At $L=2n$ the latter reaches $d=\lfloor\sqrt{n\log n}/4\rfloor$. The two shorter windows give proportional orders. The intervals need not coincide.

[The rate check and Theorem A](proof.md) define the scalar bounds, length and precision. The [prescribed test](../PER-proposal-alephnan-20261212-power-residues/proof.md) in PER-20261212.power-residues, (22) at `f205c69000e9ea5cd27875541df472432097297a`, uses $h=d=n$, $q=n+1$, $N=2n^2$. We retain the cutoff and construct a row at the achieved degree by rounding in independent columns. This works at composite modulus even for nonunit determinant. Unbounded such degrees would meet #193's `UnboundedRows`.

**Challenge and decision.** A quadratic trace in Theorem A has all adjacent minors nonzero and rank two. The next arithmetic task is to rule out the common recurrence at the actual WZ endpoints. Theorem B gives no choice of branch. Neither proof yields unbounded rows or decides an algebraic degree of $G$.

**Finite certificate.** [Replay](replay.py) checks 61 contiguous minors at $n=8,9,10$, with $L=n$. [Output](output.txt) · [Sources, assignment, review limits and commands](scope.md) · [Claim records](knowledge.json).

Rafael Guevara assigned this work. OpenAI Codex prepared this directory and performed self-checks. Request scoped incorporation of the rank results and transfer after review. No admission or status change is proposed.
