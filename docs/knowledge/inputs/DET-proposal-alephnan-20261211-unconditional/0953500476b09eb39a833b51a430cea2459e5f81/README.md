# DET-20261211.mixed-measure · An exponent below 237.97

**Proved here, M1.** This manuscript gives $\mu(G)\le11173157891/46952040<237.97$ for Catalan's constant $G=L(2,\chi_{-4})$, subject to independent review.

For every real $\mu$ above the fraction, $|G-a/d|>d^{-\mu}$ for all integers $a$ and all sufficiently large positive integers $d$. The proof is ineffective. No quadratic exclusion, linear independence with $\pi^2$ or transcendence follows.

[Sean Litsey's G239, Theorem 1.1 and Remark 1.2](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) gives a stride-four bound and reports a stride-32 calculation. [The stride-128 proposal, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/a0f72203e4a8281e163a7b84456b37c3e979a5d2/approaches/determinants/work/DET-proposal-alephnan-20261211-stride/proof.md) required three hypotheses. This package proves all three and improves the column estimate by a conformal map. The resulting gap is $58.69005$.

**Guide to review.** Start with the [theorem, rate and integer contradiction](proof.md). The same deletions must work in all three arguments.

1. The [rank argument](rank.md) permits up to two deleted rows and columns at every complex input. Check the degree count when the third component vanishes.
2. The [arithmetic argument](arithmetic.md) combines [moment reductions](digits.md) with a [filtered kernel count](corank.md) for every allowed minor.
3. The [analytic proof](rh.md) on the [certified curve](curve.md) requires one arc for every scale and offset. Challenge the [compactness argument](compact.md), especially the [local coordinates](local.md) at the two ends of the slit.

These details let reviewers audit the exponent directly. No unreviewed proposal is used as an assumption. The earlier results and sources are credited in the notes.

**Reproduce** from this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py
python3 -B checks.py
python3 -B ratios.py
~~~

The [ratio checks](ratios.py) enumerate all 27,918 prefixes and test the signed identities on finite sums. Independent review of the passage from the marked disks to one arc and the uniform determinant bound remains open.

[Saved output](output.txt) · [Scope and checks](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the proof and code based on work of OpenAI and Sean Litsey. All author and same-family checks are advisory. No Lean build or priority claim. Request scoped incorporation of the bound after independent review.
