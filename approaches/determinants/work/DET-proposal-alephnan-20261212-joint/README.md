# DET-20261212.split-measure · Unequal endpoint orders

**Conditional, target M1.** The proposed bound $\mu(G)\le22101261341/98363888<224.69$ for Catalan's constant $G=L(2,\chi_{-4})$ follows if the common-arc estimate (2) and the four endpoint block bounds hold uniformly as specified in [proof.md](proof.md) and [jets.md, §5](jets.md).

Under these hypotheses, for each real $\mu$ above that fraction, every integer $a$ and all sufficiently large positive integers $d$ satisfy $|G-a/d|>d^{-\mu}$. The bound is ineffective. The attained rung is none. The review requested changes. Admission remains pending. [Review of #143](https://github.com/alephnan/CatalanTranscendence/pull/143#issuecomment-7642529649)

The [equal-order proposal, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/proof.md) proposed $237.97$. Here the two polynomials in a moment row vanish to orders $h+\kappa,h-\kappa$, with $(h,\kappa)=(490,74)N/128$. The shift reduces the degree and increases divisibility. The [endpoint analysis](jets.md) gives the factors for the growing block of Taylor coefficients. Substitution in the rate formula gives net decay $61.47743$ per $N^2$.

**Guide to review.**

1. Start with the [theorem and rate](proof.md). Check the sign in (J1) and the basis determinant (J2) in [the endpoint proof](jets.md). The [response to the slit question](jets.md#two-inverse-rows) removes the inverse jump with a logarithm. Check the extension through the endpoint in (J6a)–(J6d), all orders in (J8), and the four entries in §5 on the same parameter set.
2. Check that the [rank argument](rank.md) selects minors covered by both the [arithmetic proof](arithmetic.md) and the [disk estimate](proof.md). The new endpoint orders change the [dyadic valuation](digits.md) and the [filtered corank count](corank.md).
3. The [base analytic estimate](rh.md) uses the [certified curve](curve.md), [compactness argument](compact.md) and [local charts](local.md). The five shared expansions come from [the pinned #138 repair](https://github.com/alephnan/CatalanTranscendence/tree/8772562ce4976bd368f418873991554e4ed9d910/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional). Result K awaits a second referee pass on those estimates. The endpoint cost also needs review at growing $\kappa$.

**Reproduce** in this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py
python3 -B checks.py
python3 -B border.py
python3 -B kernel.py
python3 -B slit.py
~~~

[Output](output.txt) · [Provenance and checks](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the proof and code using work of OpenAI and Sean Litsey. Author and same-family checks are advisory. No Lean build or priority claim. The conditional implication and finite certificate are available for review.
