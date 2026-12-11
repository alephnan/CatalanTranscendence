# DET-proposal-alephnan-20261211-stride

**Conditional** on R, A and K, the irrationality exponent of Catalan’s constant $G=L(2,\chi_{-4})$ is at most $11173157891/46950704<237.977$ (target M1, rung attained none).

The [theorem and rate check](proof.md) concern all rational approximants with sufficiently large positive denominators. They use primitive integer polynomials of degree at most $1687N/32$ for $128\mid N$. The normalized gap after the cost of enlarging the disk is $58.68838$. No claim is made about higher degrees.

[Sean Litsey’s G239, §§2–8 and Remark 1.2](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) states a stride-four result and reports a stride-32 computation. The [stride-four proposal](https://github.com/alephnan/CatalanTranscendence/pull/129) gives a conditional $238.45$. Here the five integers are $(7424,1118,405,676,490)$. We use a family of large minors, separate alternation in two variables, and an explicit cost for both point counts. Researchers can now check this design without computing new nonvanishing seeds.

**Dependencies and challenge.** [Proof §§2–3](proof.md) pin R to the unreviewed rank theorem in #134 and state the common-arc hypothesis K. The [arithmetic note](arithmetic.md) gives the precise column and corank inputs A, including the first-digit rank needed for arbitrary deletions. We checked external source statements. Their use here is unreviewed. No formal build was run. The [finite certificate](curve.md) verifies the curve, including the period signs, labels through both nodes and all pairs of inner-arc boxes. The first review task is to check R for these minors, then A and K at this scaling.

**Replay** from the root with Python 3.10+ and assertions enabled, standard library only.

```sh
python3 -B approaches/determinants/work/DET-proposal-alephnan-20261211-stride/replay.py
python3 -B scripts/verify.py
python3 -B scripts/knowledge.py check --base origin/main --pins
```

See the [saved output](output.txt) and [claims](knowledge.json). Author checks used Python 3.14.7. All proof inequalities use exact arithmetic and outward enclosures. The control samples use floating-point displays.

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the package in the determinants track from `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Credit to OpenAI and Sean Litsey for the construction. Request scoped incorporation of the curve certificate and conditional theorem after review. Same-family checks are advisory.
