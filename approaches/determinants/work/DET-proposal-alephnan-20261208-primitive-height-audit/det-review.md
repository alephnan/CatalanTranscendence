# DET-0001 advisory review

**Outcome.** Validated to the stated scope. DET-0001 is correct for each fixed target algebraic degree, including the warning about growing auxiliary degrees. This is a same-family advisory review of the proof. Rafael Guevara retains the admission decision. No degree of Catalan's constant \(G=L(2,\chi_{-4})\) is excluded by the criterion alone.

**Record.** 8 December 2026 UTC. Rafael directed the original ChatGPT/Codex-assisted work and commissioned this review. The coordinator and separate resultant-control reader had no role in that authoring session. Both are OpenAI Codex reviewers. The exact runtime variant and effort were not exposed. The original ledger records archival provenance and a baseline reproduction. [Review ledger](../../../../docs/reviews/INDEX.md)

**Revision.** Source and review base `c649041dd2d6aa77df1a6449609fa6e38ba6243d` on canonical `main`. The mathematical argument is also present in the original snapshot `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. This receipt covers the DET-0001 paragraphs of the track README. DET-0002 and other downstream proofs have their own obligations. [Pinned text](https://github.com/alephnan/CatalanTranscendence/blob/c649041dd2d6aa77df1a6449609fa6e38ba6243d/approaches/determinants/README.md)

## Proof and quantifiers

Let the hypothetical algebraic number \(\alpha=\alpha_1\) have exact degree \(t\ge1\). Its primitive irreducible polynomial is \(Q=a\prod_{j=1}^t(X-\alpha_j)\), with \(a>0\). Take an integer polynomial \(P\ne0\) of **actual** degree \(m\), including \(m=0\), and \(h=\sum |p_i|\). A common root of \(P,Q\) forces \(Q\mid P\) over \(\mathbb Q\) by irreducibility. Thus \(P(\alpha)\ne0\) makes the integer Sylvester determinant nonzero. Its product formula and the triangle inequality give
\[
1\le a^m|P(\alpha)|\prod_{j=2}^t|P(\alpha_j)|,\qquad
|P(\alpha)|h^{t-1}\ge C_Q^{-m},\quad
C_Q=a\prod_{j=2}^t\max(1,|\alpha_j|).
\]
The empty product is one. Reducible \(P\), repeated factors, signs and missing leading coefficients are allowed. Taking primitive content out of \(P\) divides the score by the \(t\)-th power of that content. The evaluation used in the score must have the same scaling. [Parrilo, lecture 6, resultant product and Sylvester determinant, §1](https://ocw.mit.edu/courses/6-972-algebraic-techniques-and-semidefinite-optimization-spring-2006/46bf636ecc6195991e396703bfe1a1ae_lecture_06.pdf)

For each target \(t\) one may choose its own family and finite \(D_t\). Infinitely many witnesses with \(m\le D_t\), nonzero evaluation and score tending to zero contradict the fixed positive lower bound \(C_Q^{-D_t}\). Transcendence would require covering every \(t\). For unbounded \(m\), this norm bound excludes a fixed candidate \(Q\) as soon as a nonzero witness satisfies \(\log|P(\alpha)|+(t-1)\log h + m\log C_Q<0\). Thus an unbounded \(\limsup[-\log(|P(G)|h^{t-1})/m]\) along positive degrees is one sufficient way to beat every fixed \(C_Q\) at this target degree. Both the other conjugates and \(a\) come from the fixed hypothetical minimal polynomial.

## Assumption controls

| Cost or hypothesis | Exact example |
| --- | --- |
| Leading coefficient | \(Q=2X-1,\ \alpha=1/2,\ P_m=X^m\). The score is \(2^{-m}\), and \(2^m\) restores resultant one. |
| Other conjugates | \(Q=X^2-3X+1\). Its smaller root \(\alpha=(3-\sqrt5)/2\) has conjugate \(1/\alpha\). For \(P_m=X^m\) the score is \(\alpha^m\), and the conjugate restores resultant one. |
| Nonvanishing | At the same quadratic root the distinct primitive positive-leading cubics \((kX+1)Q\) have score zero. |
| Fixed-degree height | With \(\alpha=(\sqrt5-1)/2\) and Fibonacci numbers \(F_0=0,F_1=1\), \(P_k=F_{k+1}X-F_k\) has \(|P_k(\alpha)|=\alpha^{k+1}\) by the recurrence. Its norm is \(F_{k+2}\), and its quadratic score tends to \((1+\sqrt5)/(2\sqrt5)>0\). |
| Reducibility and constants | For \(Q=2X-1\), the reducible auxiliaries \((2X-1)(X+1)\) and \((X-2)(X+1)\) have resultants \(0,-9\). For the monic quadratic above, \(\operatorname{Res}(Q,-3)=9\). |

**Evidence checked.** The package replay constructs 99 exact Sylvester determinants. The separate reader checked the first 98 controls with its own implementation. A source check covered the resultant identity. Integer arithmetic and the all-index derivations above have different scopes. [Replay](replay.py) · [Exact certificate](certificate.json)

**Remaining obligation and integration.** An application to \(G\) needs nonvanishing and a qualifying subsequence. This is the first advisory receipt in this package for the pinned DET-0001 argument. The coordinator made no changes to the review ledger. Maintainer decision pending.
