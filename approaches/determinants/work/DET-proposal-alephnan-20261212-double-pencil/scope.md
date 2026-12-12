# Scope and provenance

Rafael Guevara assigned a best effort on the transcendence of Catalan's constant, with parallel research and scoped pull requests. OpenAI Codex (GPT-6, effort not exposed) reserved `DET-proposal-alephnan-20261212-double-pencil` on canonical main `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Same-family author checks are advisory. The review queue remains with other reviewers and the maintainer for the receipt in #123.

## 12 December 2026, 01:15–02:15 UTC

Test the analytic feasibility of a determinant with two column blocks for $G-\kappa\pi^2/16$, first $\kappa=\pm4/3$. The comparison is to #128 (eight rational shifts), #138 (one moment block), and the separate unequal-endpoint manuscript. The new contact columns can be viewed as a second observation of the coefficient of $G$. First check $D>\Lambda$ for raw determinant decay $D$ and log clearing $\Lambda$, after normalizing in monomial rows. For $(n,b,q,g,h,r,k)=(40,6,0,6,3,6,0)N$, the raw $-\log|\det|/n^2$ at $N=2,3,4$ is about 2.14820, 2.16639, 2.17547. Linear extrapolation in $1/N$ gives 2.20279 and 2.20270 against a projected cost 2.20023. These are pilot estimates, not asymptotic inequalities. The aim is to find or rule out a limiting curve for this test and check the degree and rank conditions. Even establishing both shifts would leave M2 open. Use Python 3.10+ standard library and keep exploratory files local.

The preceding local companion-projector round used `DET-proposal-alephnan-20261212-companion-projector` on a separate checkout of the same revision. A change in endpoint factors lost decay. Retaining a first group of contact columns suggested the present doubled determinant. The larger matrix admits a five-component regular system. A numerical spectral-curve calculation did not yield a uniform estimate. Instead we use the energy of weighted flags. For the selected nonzero split $k=N$ the same pilot at $N=1,2,3$ gave raw decays $2.08969046,2.14267628,2.16033234$. The two adjacent extrapolations were $2.19566210,2.19564446$ against a projected $2.18817321$. The proof certifies more conservative constants directly. Its finite data can be checked without extrapolation, a spectral limit or an optimizer.

## Predecessors and credit

* [DET-20261211.quarter-shift, #128 §1][quarter] at `642e75800e66d5113d6feaed6f725a02ac68cafb` gives eight slopes with a moving progression of poles. We adapt its [finite controls][finite]. The twelfth is outside that table.
* [DET-20261211.pencil-corank, #134][rank] at `c2e73f106b83c8d69d59efed4c7d51b232339f20` and [DET-20261211.mixed-measure, #138][equal] at `a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1` give the four-component rank method. [DET-20261212.split-measure, #143][split] at `bf47867f7d1c5a27619ccf979d7375ac71213bed` uses different endpoint orders. All four papers are unreviewed here. No result in them is required as a premise.
* OpenAI [§§2–3][openai] at `adc7f1241b42e322a6451854ab7e4b4c146bf78a` and Sean Litsey [v7, §3][v7] at `1afb01bed3b3cc15af87dd75456210b39711f364` supply the moment pencil and local arithmetic precedents. Litsey [G239, Proposition 2.1 and §3][g239] at `e0600b0eb920c02237c14515057b77f2638423e8` supplies the rational-input argument and the use of first digits. Here the nonzero minor can be selected at every input and every scale. All needed arguments are given, including the changes for two groups of columns.
* **Source statement checked.** [A. V. Sutherland, Oberwolfach 2015, slide 3][pnt] states the prime number theorem with log weights in reduced residue classes. We use only $q=4$, $a=1,3$ and $\varphi(4)=2$. No distribution estimate with varying modulus is needed.
* The authorship and checks used OpenAI Codex (GPT-6, effort not exposed), with parallel same-family work on rank and arithmetic and an advisory reading of the analytic argument. The disk extension and final constants were checked by the author. Independent review, formal verification and literature priority are unclaimed. Request review for incorporation of `DET-20261212.twelfths` and its three supporting records. Rafael owns the decision.

## Reproduction and boundaries

The [review at head `1c1ba49`](https://github.com/alephnan/CatalanTranscendence/pull/144#issuecomment-7643560975) requested the block metric comparison, trace computation and perturbation bounds. Their revised forms are (E11a)–(E11b), (E13a)–(E14) and (E16) in [energy.md](energy.md). A second referee reading of that file remains pending.

Run the commands in [README.md](README.md) with assertions enabled. The original control used Python 3.14.7 and the review revision used Python 3.12.16, with the standard library in each case. The joint replay checks the rational upper bound on arithmetic cost, flag incidence over $\mathbb Q(i)$, boundary and terminal conditions, the quadratic energy sum and the exponent comparison.

The [arithmetic check](arithmetic_checks.py) tests both signs at $N=1,2,3$. At $x=0$ it checks two prime digits on 46 full matrices and 552 minors, including dispersed deletions and deletions at the opposite edges for each $1\le e\le6$. The scaled $4xW_j$ term vanishes modulo $p^2$ for every integer $x$. To exercise that term directly, the checker also evaluates rational determinants by fraction-free elimination at $x=-2,3$ for $N=1$. Four full determinants and eight deleted minors are nonzero and give 120 comparisons of their exact valuations with (A1). These are finite tests of the general-$N$ argument. The [chart check](chart_checks.py) compares 36 bordered identities for $e=0,1,6$ using both shifts, zero and nonzero perturbations, and formal values of $G$ and $\pi^2/4$ in two finite fields.

Run `python3 -B finite.py --details` for all six exact records. The integer coefficients are in ascending powers, with positive leading entry and gcd one. The height is the maximum coefficient modulus, and `length` is the sum of moduli. The signed multiplier refers to the reduced determinant with moment columns first. Endpoints in `value_numerators` (at $X_\kappa$) and `at_G_numerators` (at $G$) are signed hexadecimal integers over the common denominator $2^{7n^2+200}$. The [summaries](finite.txt) end with SHA-256 digests of the compact sorted-key JSON records excluding the newline. The log columns are displays, with no floating-point tests in the proof of the bound.

For verification of these intervals, expand $1/(1+x^2)$ in powers of $(1-x^2)/2$ in the integral for $G$ in [the moment calculation](digits.md). For $C_j=\int_0^1(1-x^2)^j\,dx$ and $D_j=\int_0^1(-\log x)(1-x^2)^j\,dx$, integration by parts gives $C_0=D_0=1$ and
$$
 (2j+1)C_j=2jC_{j-1},\qquad (2j+1)D_j=2jD_{j-1}+C_j.
$$
Thus $G=\sum_{j\ge0}D_j/2^{j+1}$ and the tail from index $m$ is at most $2^{-m}$. The arctangent intervals use the alternating remainder and the identity in [§6 of the trial calculation](surface.md). Outward rounding and interval Horner evaluation enclose both values. None contains zero.

At the repository root the baseline is `python3 -B scripts/verify.py` and the changed-package check is `python3 -B scripts/knowledge.py check --base fe3b5abcf1024f6a8de7fff023a392ad07505226 --pins`. Bind results and the submitted head in the PR.

[quarter]: https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/proof.md
[finite]: https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/finite.py
[rank]: https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
[equal]: https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/rank.md
[split]: https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/digits.md
[openai]: https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections
[v7]: https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex
[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[pnt]: https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3
