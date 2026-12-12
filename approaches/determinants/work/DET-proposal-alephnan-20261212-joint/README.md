# DET-20261212.split-measure · Unequal endpoint orders

**Proved here, M1.** This manuscript gives $\mu(G)\le22101261341/98363888<224.69$ for Catalan's constant $G=L(2,\chi_{-4})$, subject to independent review.

For every real $\mu$ above that fraction, every integer $a$ and all sufficiently large positive integers $d$ satisfy $|G-a/d|>d^{-\mu}$. This bound is ineffective. Linear independence with $\pi^2$, exclusion of degree two and transcendence remain open.

The [equal-order proposal, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/proof.md) gave $237.97$. Here the two polynomials in a moment row vanish to orders $h+\kappa,h-\kappa$, with $(h,\kappa)=(490,74)N/128$. The shift reduces the degree and increases divisibility. The new [endpoint estimate](jets.md) controls the growing block of Taylor coefficients needed for the transfer. The net decay after coefficient clearing is $61.47743$ per $N^2$.

**Guide to review.**

1. Start with the [theorem and rate](proof.md). Check the sign in (J1), the basis determinant (J2) and the uniform slit estimate (J7) in [the endpoint proof](jets.md).
2. Check that the [rank argument](rank.md) selects minors covered by both the [arithmetic proof](arithmetic.md) and the [disk estimate](proof.md). The new endpoint orders change the [dyadic valuation](digits.md) and the [filtered corank count](corank.md).
3. The [base analytic estimate](rh.md) uses the [certified curve](curve.md), [compactness argument](compact.md) and [local charts](local.md). These arguments are included for direct review. No unreviewed proposal is assumed.

**Reproduce** in this directory with standard-library Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py
python3 -B checks.py
python3 -B border.py
python3 -B kernel.py
~~~

[Output](output.txt) · [Provenance and checks](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed the proof and code using work of OpenAI and Sean Litsey. Author and same-family checks are advisory. No Lean build or priority claim. Request scoped incorporation of this bound after independent review.
