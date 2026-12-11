# PER-proposal-alephnan-20261211-algebraic-coordinate · Adelic Catalan coordinates

**Obstructed.** If the real Catalan constant $G=L(2,\chi_{-4})$ has any algebraic degree $d\ge2$, the basic adelic holonomy rank test on its Legendre column cannot contradict that hypothesis after any algebraic change of parameter. The attained rung is **none**.

**Statement and predecessor.** Put $K=\mathbb Q(G/2)$ and $Y=Y_0(\theta)$ with the twisted solution and any positive-order algebraic Puiseux substitution in [the theorem](proof.md#rate-check-and-theorem). For every admissible tuple of $m$ independent $K$-Taylor rows algebraic over $\mathbb C(x,Y,Y')$, the boundary numerator satisfies $I\ge m(L-\tau_m)$. This settles the Möbius question in [#105](../PER-proposal-alephnan-20261128-adelic-descent/README.md), archived at `15ac9daee610a5ebb100173bee887e9a59292f70`. That work handled the original conic parameter, ramified scalings and its even quotient.

**Challenge.** Even if a dyadic embedding sends $G/2$ to the exact local cancellation value, [parameter recovery](parameter.md), [local estimates](local.md) and [three prime blocks](arithmetic.md) bound every row of degree above two. The hardest case is a matched quadratic field. There a [determinant estimate](determinant.md) counts two algebraic square roots at different dyadic radii. Its lower bounds [close the comparison](proof.md#closing-the-rank-inequality) for the remaining rows.

**Decision.** Retire algebraic changes of parameter alone for this test. A row mixing inequivalent pullbacks or a stronger approximation test needs another argument. No algebraic degree is excluded and the matching question is open.

**Checks and provenance.** [Exact controls](output.txt) include singular implicit branches and 12 tower determinants. Author checks use CPython 3.14.7 and the standard library. No formal build or independent mathematical review is claimed.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261211-algebraic-coordinate/replay.py --check
~~~

Rafael Guevara directed this work. OpenAI Codex (GPT-6, effort not exposed) wrote and checked this directory. [Sources and assignment](proof.md#scope-and-provenance) pin the predecessors at `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Their inputs are rederived. Requested incorporation covers [the tower estimate and the obstruction](knowledge.json).
