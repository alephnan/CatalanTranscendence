# DET-20261212.split-measure-conditional · Unequal endpoint orders

**Conditional, target M1, attained rung none.** The proposed bound $\mu(G)\le22101261341/98363888<224.69$ for Catalan's constant $G=L(2,\chi_{-4})$ follows if the common-arc estimate (2) and the four endpoint block bounds hold uniformly as specified in [proof.md](proof.md) and [jets.md, §5](jets.md).

Under these hypotheses, for each real $\mu$ above that fraction, every integer $a$ and all sufficiently large positive integers $d$ satisfy $|G-a/d|>d^{-\mu}$. The bound is ineffective. The [second review of #143](https://github.com/alephnan/CatalanTranscendence/pull/143#issuecomment-7645419386) deferred the unconditional claim.

The [equal-order proposal, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/proof.md) proposed $237.97$. Here the two polynomials in a moment row vanish to orders $h+\kappa,h-\kappa$, with $(h,\kappa)=(490,74)N/128$. The shift reduces the degree and increases divisibility. The [endpoint analysis](jets.md) gives the factors for the growing block of Taylor coefficients. Substitution in the rate formula gives net decay $61.47743$ per $N^2$.

**Guide to review.**

1. Start with the [theorem and rate](proof.md). Check (J1)–(J4) and the two triangular matrices in [the transfer](jets.md). Under the shared matrix hypothesis, [the two deformed contours](jets.md#estimates-up-to-and-along-either-face) give the same coefficients and a uniform remainder on both slit faces. Check (J6a)–(J8a) and the four blocks of (J9) on the same arc and disk. This reduction is indexed as `DET-20261212.slit-reduction`.
2. Check that the [rank argument](rank.md) selects minors covered by both the [arithmetic proof](arithmetic.md) and the [disk estimate](proof.md). The new endpoint orders change the [dyadic valuation](digits.md) and the [filtered corank count](corank.md).
3. The [base analytic estimate](rh.md) uses the [certified curve](curve.md), [compactness argument](compact.md) and [local charts](local.md). At [#138 revision 0953500](https://github.com/alephnan/CatalanTranscendence/commit/0953500476b09eb39a833b51a430cea2459e5f81) the shared files matched our previous head. The [new reflection argument](compact.md#reflection-fixes-the-offset-and-parity) proposes $\pi/4\le\arg\alpha\le3\pi/4$ for all 27,918 prefixes. The [fixed disk](uniform.md) gives the two logarithmic thresholds and explains why only the terminal empty prefix needs the growing block. Independent review is pending.

**Reproduce** in this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py
python3 -B checks.py
python3 -B ratios.py
python3 -B border.py
python3 -B kernel.py
python3 -B slit.py
python3 -B uniform.py
~~~

[Output](output.txt) · [Provenance and checks](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the proof and code using work of OpenAI and Sean Litsey. Author and same-family checks are advisory. No Lean build or priority claim. The conditional implication and finite certificate are available for review.
