# A cubic recurrence for Catalan’s constant at two places

**Proved here, rung none.** One recurrence over $\mathbb Q(\sqrt3)$ gives exponentially convergent approximations to both $G/2\pm\sqrt3\pi^2/32$ for Catalan's constant $G=L(2,\chi_{-4})$. Both ratios have the same dyadic limit. **Obstructed at M2.** After eliminating any fixed rational slope and fully reducing the resulting fraction, the primitive form grows exponentially outside a sparse set.

[Theorems and rates](proof.md) · [Three-cusp descent](descent.md) · [Dyadic precision](dyadic.md) · [Prime congruences](cartier.md) · [Reduced denominators](density.md)

For every fixed rational $r$, project $u+v\sqrt3$ to $u+rv$. The reduced ratios $p_n/q_n$ approximate $G/2+r\pi^2/32$ with exact exponential rate $3.950873\ldots$. For every $\epsilon>0$,
$$
 \log q_n \ge (4.168584\ldots-\epsilon)n
$$
with $O_{r,\epsilon}(X^{2/3})$ exceptions up to $X$. For $r=0$ the lower rate is $4.668584\ldots$.

**Decision.** [The earlier recurrence analysis](../PER-proposal-alephnan-20261125-calegari-real/README.md) rules out exponential real convergence for fixed shifts of Calegari's recurrence. Here two Landen transforms permit a different recurrence with exponential real convergence. The obstruction survives arbitrary content at each fixed slope. Any direct successful subsequence must be sparse. The first open question is whether the exceptional indices can actually yield small primitive forms. Neither irrationality at a new slope nor transcendence follows.

**Author replay.** From this directory run

~~~sh
python3 -B replay.py --check | diff -u output.txt -
~~~

The script checks the rational identities symbolically over $\mathbb Q(\sqrt3,i)$, all prime blocks through degree $\ell^2-1$ at twelve primes, exact dyadic valuations through index 256 and [three primitive controls](witnesses.json). These are finite controls. The extension to unbounded indices uses the proofs above.

Rafael Guevara directed the investigation. OpenAI Codex performed the derivation and advisory checks. Request scoped incorporation of the [claims](knowledge.json). [Assignment, source checks and limits](scope.md)
