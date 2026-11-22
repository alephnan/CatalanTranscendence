# Which algebraic numbers can be roots of the Catalan determinants?

**Result proposed for review.** A fixed algebraic number can be a root of Litsey v7's prime-index determinant at only finitely many indices. This settles the nonvanishing step proposed in the project's earlier determinant handoff, simultaneously for every fixed algebraic degree. A second theorem identifies a limitation. At **every real quadratic irrational** there are primitive irreducible polynomials satisfying the same degree, divisibility and small-value bounds. A quadratic exclusion for $G$ still needs additional information about the actual moment determinants. [Proof for the Catalan determinants](proof.md) · [Quadratic construction](quadratic-control.md)

## Claim and scope

The target is the unshifted real $G=L(2,\chi_{-4})$. Use Litsey's integer polynomial $Q_p$ of (3.5), at prime index $p$ with parameters $(58,9,3,5,3)$.

* **Proved here from the cited reduction.** For every sufficiently large $p$, each primitive positive-leading factor $F=f_0+\cdots+f_d X^d$ in $\mathbb Z[X]$ satisfies $p\nmid f_0$ and $p^{2j}\mid f_j$ for every $1\le j\le d$. A fixed degree-$d$ minimal polynomial can therefore occur only at covered primes with $p^{2d}\mid f_d$. The explicit local check includes $p=997$.
* **Proved here from the cited estimates.** The actual degrees $m_p=\deg Q_p$ satisfy $\liminf_p m_p/p\ge0.19787314\ldots$, with the exact lower bound in (4). For every sufficiently large $p$, one primitive irreducible factor has a nonzero small value at $G$ and a complex root within $B_p^{-1}\exp(-54.68745p^2/m_p)$ of $G$, where $B_p$ is the squared product of primes in $[p,2p]$. Its degree and height may vary. [Proof, §§2–3](proof.md)
* **Obstructed.** For every fixed real quadratic irrational $\xi$ and every sufficiently large prime $p$, the [quadratic construction](quadratic-control.md) produces a primitive, irreducible polynomial of degree exactly $53p$ satisfying Litsey's four scalar hypotheses with target $\xi$, even with the small-value estimate on a complex disk and a unit constant at every prime in $[p,2p]$. This rules out an inference from those hypotheses to exclusion of degree two. The arithmetic nature of $G$ beyond the cited irrationality work remains **open**.

## Selection and dependencies

| Route examined before the experiment | Bearing on the choice |
| --- | --- |
| Fixed formulas in shifted tails | The project has already derived positive exponential growth of the normalized score for each fixed formula. Growing determinant size escapes that obstruction. [Fixed-shift proposal at the base](../DET-proposal-alephnan-20261122-fixed-shifts/proof.md) |
| Certified polynomial searches | The previous all-degree certificate covers coefficient length at most nine. Its handoff specifically asks whether prime-index determinant nonvanishing extends to algebraic arguments and what happens at the other conjugate. [Length proposal and handoff](../../../enclosures/work/ENC-proposal-alephnan-20261122-length/next-steps.md) |
| Periods and rational linear forms | PER-0001 and the published period theorem give an affine equivalent of $G$. The explicit rational approximants in Eskandari v1 concern degree one. The growing determinant already supplies integer polynomials small in a whole interval about $G$. [Eskandari–Murty–Nemoto v1, Theorem 1.1.1 and example](https://arxiv.org/html/2510.20648v1#S1.SS1) · [Eskandari v1, Theorem 1.1](https://arxiv.org/abs/2609.26354v1) |

The dependency revision for all local inputs is `8c27496c9a814ae7ef0563a40dc22dae7f0e60f4`. DET-0001 gives the integer resultant bound for the conjugates of a fixed algebraic number. ENC-0001 supplies $1/2<G<1$ for the illustrative interval. Both have inherited project status **proved here**. The fixed-shift and length proposals above motivated the question. Their computations and the irrationality of $G$ are unnecessary for the new proofs. [DET-0001](../../README.md) · [ENC-0001](../../../enclosures/README.md)

**Source statement checked.** Litsey, *An Irrationality Measure for Catalan’s Constant*, Hexagon 2610.00187v7, Lemmas 2.1 and 3.5, Propositions 3.4 and 3.6 including the matrix reduction in its proof, and Theorem 5.1 as normalized in §8(d). The theorem's interval is real. The replay implements the moment recurrences of OpenAI, *Catalan’s constant is irrational*, §2 and Proposition 2.1, revision `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, with Litsey's parameters and successor row. The source comparison and the exact finite computation have different scopes. No Lean build, axiom audit or comparator run was performed in this contribution. [Litsey v7](https://hexagonmath.org/pdf/2610.00187v7) · [Pinned primary moment formulas](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex)

A separate literature search on 22 November 2026 combined “Catalan”, “Litsey”, “algebraic arguments”, “quadratic conjugates”, “irreducible auxiliary polynomials” and “prime-index nonvanishing”. The closest statements located were the rational nonvanishing in v7 and this project's proposed extension. The claim of a new contribution is relative to the project. Historical priority for the combined results is unverified.

## Exact checks

Run from the project root with Python 3.10 or later.

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/replay.py
python -B scripts/verify.py
~~~

**Finite certificate.** The replay recomputes all $59\times58$ rational base entries and checks the moment boundaries against their explicit finite sums. Fraction-free elimination gives the three rational determinants. Separate modular elimination checks each at three primes. In order $0,+1,-1$, their residues are $(32,235,637)$ modulo 997, $(176,451,1000)$ modulo 1009 and $(829,934,428)$ modulo 1013. The full reduced fractions and the input denominator are saved. The reconstruction checks the finite premise of the source's local argument. [Base computation](base_matrices.py) · [Exact certificate](certificate.json)

The algebraic control uses $\xi=\sqrt2-1$ and $p=5$. Its degree-265 polynomial is primitive and Eisenstein at 3. The replay checks the whole coefficient grading after primitive normalization, a rational upper bound on the whole disk, and the signed resultant $(-15610174)^{265}$ by reduction in $\mathbb Z[X]/(X^2+2X-1)$. At $G$, the endpoints in the certificate are both positive. The coefficient vector, height, length and endpoints have exact compact encodings. The optional `--expand` flag prints all of them in signed hexadecimal. [Replay](replay.py) · [Control proof and exact input](quadratic-control.md)

**Adversarial checks.** For $h(Y)=Y-49$, the primitive representative of $h(1225X)$ is $25X-1$. Its root lies exactly at $5$-adic valuation $-2$. Dividing out the content removes the factor $7^2$ from the leading coefficient. This checks the order of operations in the root estimate. The integer scalar in Litsey's $Q_p$ can also destroy the unit constant at the index prime. The quadratic control tests the possibility that proving irreducibility or exact linear degree would suffice to cross the conjugate bound.

## Record and next obligation

Provisional ID `DET-proposal-alephnan-20261122-prime-factors`, 22 November 2026 UTC. Rafael Guevara (@alephnan) directed the research. OpenAI Codex derived the arguments, wrote the replay and performed the checks. The model variant and reasoning effort are **not exposed**. The local environment used Python 3.14.7 and Git 2.55.0. The authoring session performed the self-checks. Independent mathematical review is pending.

The selected question was whether a fixed algebraic argument can make the growing determinants vanish infinitely often. The stopping condition was a proof or counterexample, including a test of what primitive factors preserve. The foreground budget was 60 minutes with a 15-minute verification allowance. The solo research branch `research/DET-proposal-alephnan-20261122-prime-factors` uses this directory as its entire write scope. Canonical main matched the base at the start and on refresh. The initial GitHub checks returned zero open issues and zero open PRs. The result uses the provisional-ID procedure.

The baseline passed all 16 tests and exactly reproduced the saved 3,617-case scan with zero unresolved cases. The package replay matched its certificate. A separate direct power sum verified both endpoints from the 266 expanded coefficients of the control. All checks used the Python standard library.

**First open obligation.** For a hypothetical quadratic $G$ with rational trace $r$, bound the actual Catalan determinant at $r-G$. A strict saving below $54.68745$ in $\liminf_p p^{-2}\log|P_p(r-G)|$ for every candidate trace would contradict the integer resultant. Here $P_p$ is the primitive representative, and equation (6) also gives the exact role of the content if one works with $Q_p$. The source supplies decay in an exponentially shrinking interval around $G$. [Conjugate bound and normalization](proof.md)

**Integration proposal.** Request scoped validation of the factor restriction, the degree and root bounds, and the quadratic obstruction. Credit the determinant construction to OpenAI, its quantitative inputs to Sean Litsey, and the project question to Rafael's DET-0001 and the earlier handoff. Record these consequences and the new quadratic construction as a Codex-assisted contribution under Rafael's direction after maintainer review.
