# DET-20261211.mixed-measure-conditional · Mixed moments and an explicit arc

**Conditional, target M1, attained rung none.** For Catalan's constant $G=L(2,\chi_{-4})$, the bound $\mu(G)\le11173157891/46952040<237.97$ follows if the common determinant and kernel estimates (2) in [the proof](proof.md) hold for every fixed $\sigma>0$ on $\pi/4\le\arg\alpha\le3\pi/4$, $|\beta|\le e^{-\sigma N}$.

Under this hypothesis, for every real $\mu$ above the fraction, $|G-a/d|>d^{-\mu}$ for all integers $a$ and all sufficiently large positive integers $d$. The proof is ineffective. No quadratic exclusion, linear independence with $\pi^2$ or transcendence follows.

[Sean Litsey's G239, Theorem 1.1 and Remark 1.2](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex) gives a stride-four bound and reports a stride-32 calculation. [The stride-128 proposal, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/a0f72203e4a8281e163a7b84456b37c3e979a5d2/approaches/determinants/work/DET-proposal-alephnan-20261211-stride/proof.md) required three hypotheses. This package gives the rank and arithmetic arguments and uses a conformal map for the column estimate. The resulting gap is $58.69005$.

**Guide to review.** Start with the [theorem, rate and integer contradiction](proof.md). The same deletions must work in all three arguments.

1. The [rank argument](rank.md) permits up to two deleted rows and columns at every complex input. Check the degree count when the third component vanishes.
2. The [arithmetic argument](arithmetic.md) combines [moment reductions](digits.md) with a [filtered kernel count](corank.md) for every allowed minor.
3. The [analytic proof](rh.md) on the [certified curve](curve.md) requires one arc for every scale and offset. Challenge the [compactness argument](compact.md), especially the [local coordinates](local.md) at the two ends of the slit.

For each offset and parity separately, at most one exceptional parameter survives. Reflection preserves this same set. The proposed proof therefore confines the exceptions to $\{-1,1\}$. The signed telescope stops at the first common valid scale. The [submission history](scope.md) preserves the earlier claim `DET-20261211.mixed-measure` as superseded.

**Reproduce** from this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py
python3 -B checks.py
python3 -B ratios.py
~~~

The [ratio checks](ratios.py) enumerate all 27,918 prefixes and test the signed identities on finite sums. Independent review of the passage from the marked disks to one arc and the uniform determinant bound remains open.

[Saved output](output.txt) · [Scope and checks](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the proof and code based on work of OpenAI and Sean Litsey. All author and same-family checks are advisory. No Lean build or priority claim. The active submission concerns the conditional implication.
