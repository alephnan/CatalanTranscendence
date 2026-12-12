# PER-proposal-alephnan-20261211-uniformization · Algebraic coordinates for the reflected Legendre equation

**Obstructed.** For the reflected germs attached to Catalan's constant $G=L(2,\chi_{-4})$, algebraic changes of parameter cannot supply a contradiction in the basic complex CDT rank test. The attained rung is **none**.

**Statement and predecessor.** Let $f_q$ be [#99, equation (3)](../PER-proposal-alephnan-20261128-reflected-legendre/construction.md), with $a,b\in\mathbb Q^\times$, $q\in\mathbb Q$. This includes the hypothetical $q=a\pi^2/16+bG/2$. For any nonconstant algebraic Puiseux substitution $Z(x)\to0$, take a transcendental rational Taylor row algebraic over $\mathbb C(x,f_q(Z),(f_q(Z))')$. Under the denominator and template hypotheses of [CDT v1 Theorem 2.1](https://arxiv.org/html/2510.04156v1#S2.SS1), $Z$ has integral coefficients. With $r=\operatorname{ord}Z$, its row costs at least $2/r$ and the logarithmic conformal size is below $1.828810/r$, or $0.783189/r$ if $a^2\ne b^2$. [Theorem, rates and deletion inequality](proof.md)

**Decision.** [#114](../PER-proposal-alephnan-20261208-holonomy-audit/bridge.md) tested a fixed pair and #99 covered a larger solution field in the fixed coordinate. Here [monodromy](rigidity.md) and [finite places](finite.md) handle algebraic changes, including multivalued inverses. Such rows cannot improve the basic rank test even with arbitrary retained auxiliaries. A row combining inequivalent pullbacks outside any one such field would need a separate test.

**Challenge and limits.** The exchange $w\leftrightarrow v$ can survive when $a=\pm b$. An advisory challenge caught a missing real term at the negative diagonal. The corrected (14) uses the two translations along one path and checks all eight continuation matrices modulo four. [Exact checks](output.txt) include a nonunimodular comparison, a singular implicit branch with an exceptional prime, and reduced prefix denominators. The checks are author tests. No mathematical admission or formal verification is claimed.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261211-uniformization/replay.py --check
~~~

**Provenance.** Rafael Guevara directed this work. OpenAI Codex (GPT-6, effort not exposed) wrote and self-checked this directory using CPython 3.14.7 and its standard library. Base `fe3b5abcf1024f6a8de7fff023a392ad07505226` pins the credited predecessors in [the proof](proof.md#scope-sources-and-assignment). Their inputs are rederived. Requested incorporation covers [two scoped claims](knowledge.json).
