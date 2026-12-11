# Centered heights in the prescribed Catalan endpoint class

**Proved here.** For Taylor-matched forms for the real Catalan constant \(G=L(2,\chi_{-4})\), the prescribed residue forces a larger centered height than an unrestricted nonzero endpoint on an explicit infinite sequence. This advances no algebraic-degree rung.

Let \(P\in\mathbb Z[y,X]\) have bidegree at most \((n,m)\), centered coefficient height \(H\), and contact at least \(M\) at \(u=0\) after \(y=u-1,\ X=f(u)=F(u/(2-u))\), where \(F(z)=\sum_{k\ge0}(-z)^k/(2k+1)^2\). Write \(W=P(0,X)\), \(R=M^2/n\). In sparse contact, \(M/\sqrt n\to\infty,\ M/n\to0\). The target is the **raw** congruence \(W\equiv1+X^{m/2}+X^m\bmod5\) at \(m=2\cdot3^{j-1}\).

- **Obstructed at low height.** Every matched form with \(m\le n\) and nonzero \(W(0)\) satisfies \(R\ll(1+\log H)^3\log^2(2n)\). Take \(s=3^k,\ n=s^8,\ M=s^6,\ m=2s^3\). At every sufficiently large \(k\), \(\log H\le s^{7/6}\) permits a nonzero endpoint and excludes the entire target coset. The proof compares minima in the actual integral Taylor kernel. [Rates and proof](height.md)
- **Support.** On \(n=m^4,\ M=m^3,\ R=m^2\), any proposed target lift of \(\log H=o(R)\) must occupy at least \((1-o(1))M\) centered positions in its \(X^m\) coefficient. All lower columns may be dense. A fixed fractional support deficit costs a positive fraction of \(R\) in log height. [Quantified proof](top-column.md)
- **Advisory reviews.** Three separate same-family readers checked High-power forms Theorem 1, Short lifts transfer and optimality, and the Endpoint characters all-index criterion. The Short lifts receipt identifies incorrect predecessor pins. [Receipt, dependencies and reflection](review.md) · [Exact checks](verification.md)

**Open.** Along unbounded indices, can the least centered height \(H_S\) in the target coset satisfy \(m+\log H_S=o(R)\) with \(m\to\infty\)? Such a sequence would exclude every fixed hypothetical minimal polynomial of \(G\). The current bounds leave room below the required scale.

Rafael Guevara directed this assignment. OpenAI Codex prepared this local proposal on canonical main c649041dd2d6aa77df1a6449609fa6e38ba6243d. Proposed registry scope is the two arithmetic obstructions and three advisory receipts.
