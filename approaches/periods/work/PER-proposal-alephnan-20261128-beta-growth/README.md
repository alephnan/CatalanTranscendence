# Catalan’s constant from prime factors of consecutive reduced denominators

**PER-proposal-alephnan-20261128-beta-growth.** The common factors cancelled in two consecutive rational approximants recover the real value \(G=L(2,\chi_{-4})\). The identity holds along the full sequence of positive integers.

Start with \(r_0=0\) and define rational numbers by
\[
 f_n=\frac{(-1)^n 16^n (n!)^2(2n)!}{(1\cdot3\cdots(4n+1))^2},\qquad
 r_{n+1}=r_n+f_n\,\frac{40n^2+56n+19}{2(4n+3)^2}.
\]
These are the vertical Wilf–Zeilberger endpoints \(r_n=R(n,0)\). For \(n\ge1\) take the reduced positive denominator \(q_n\) of \(r_n\), and form the integers
\[
 B_n=\binom{2n}{n},\qquad L_n=\operatorname{lcm}(1,\ldots,4n+1),\qquad
 S_n=B_nL_n^2/q_n,\qquad H_n=\gcd(S_n,S_{n+1}),\qquad M_n=B_n^3H_n^2.
\]

**Proved here.** With the natural logarithm and ordinary prime valuation,
\[
 G=\lim_{n\to\infty}\frac{1}{8n^2}\sum_{p\mid M_n}p\,v_p(M_n)\log p.
\]
The proof identifies which proportional-size primes divide the actual common surplus \(H_n\). When one endpoint has extra cancellation at a carry prime, the exact difference of the two endpoints forces its neighbor to realize the full denominator exponent. The resulting limiting prime distribution has moments giving all the values \(L(s,\chi_{-4})\) at positive integers \(s\). The case \(s=1\) gives \(\lim(B_nH_n^2)^{1/n}=e^\pi\). For fixed \(s\) the normalized errors in these formulas are \(O_s(\exp(-c\sqrt{\log n}))\) for some absolute \(c>0\). [All-index proof and quantitative estimate](adjacent.md)

**Separate result.** When \(S_n\) alone replaces the gcd, the normalized expression for each integer \(s\ge2\) has the same lower limit. For any fixed tolerance there are at most \(O_{s,\delta}(\log(2X))\) exceptions up to \(X\), and a weighted average over each block \(N<n\le2N\) converges. The all-index gcd proof works independently of this frequency result. [Single-endpoint proof](proof.md)

**Transcendence remains open.** The positive integers \(\prod_{p\mid M_n}p^{p v_p(M_n)}\), taken to the power \(1/(8n^2)\), tend to \(e^G\). A proof that this growth base is algebraic would exclude algebraicity of the nonzero number \(G\) by Hermite–Lindemann. The first remaining obligation on that route is to find an independent arithmetic constraint on the limit. The prime number theorem already predicts the same value from explicit intervals of primes. The new conclusion here concerns the actual cancellations in reduced rational denominators. [Waldschmidt, Theorem 2.1](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf)

## Inputs and checks

| Dependency | Proposition used and verification |
| --- | --- |
| ENC-proposal-alephnan-20261128-alternative, PR #100, revision 243887a4031df7d0dea1a76b7fabd21483e197cb | Verified the signed vertical increment at \(k=0\), the integral denominator clearing for \(n\ge1\), and the no-carry congruence including its size and nonzero-residue conditions. This is a research submission. [Endpoint formulas](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md) · [Clearing](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md) · [Congruence](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md) |
| ENC-proposal-alephnan-20261128-carry-cancellation, PR #108, revision 5d033f395d29b8af61931069b24f7f431194e273 | The single-endpoint extension uses the proved \(O_\eta(\log(2X))\) frequency bound at the specific ray \(k=0\). The transfer to weighted prime sums is shown here. This is a research submission. [Frequency proof](https://github.com/alephnan/CatalanTranscendence/blob/5d033f395d29b8af61931069b24f7f431194e273/approaches/enclosures/work/ENC-proposal-alephnan-20261128-carry-cancellation/proof.md) |
| Ordinary prime number theorem and an unconditional error estimate | Applied to the weighted prime sums after verifying their support and endpoint exceptions. [NIST DLMF 25.16.3](https://dlmf.nist.gov/25.16.E3) · [Johnston–Yang, Corollary 1.2 and Table 1](https://arxiv.org/pdf/2204.01980#page=2) |

Run both commands at the repository root with Python 3.10 or later.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261128-beta-growth/replay.py
python -B scripts/verify.py
~~~

**Finite certificate.** The replay computes reduced endpoints by rational recurrence, compares ten of them with an independently programmed partial-fraction formula, checks 992 eligible prime cells and checks seven finite moment integrals. The 13 sampled indices extend to \(n=512\). At that index the normalized adjacent expression for \(s=2\) lies in \([0.885722,0.885723]\). The logarithms are enclosed by rational intervals. A separate reader tested the adjacent prime rule in 47,443 eligible cells through \(n=400\) and checked the dyadic exponents in all 400 rows. [Script](replay.py) · [Saved certificate](certificate.json)

## Assignment and integration

Rafael Guevara (@alephnan) directed the November 28, 2026 campaign with a 240-minute ceiling. The bounded question for this directory was whether the prime distribution of the WZ denominators can realize the real Catalan period through an ordinary limit. OpenAI Codex derived the formulas and prepared the proofs and replay. A second Codex reader independently checked the adjacent proof and additional prime cells. The runtime model variant and effort were not exposed. The local versions were Python 3.12.2 and Git 2.46.0.windows.1.

The entire write scope is this directory on the dedicated branch named for the result, based on 9563b902a69e74bb37496c33d32a129ca894df1f. The proposed entry for the periods track is the full-sequence adjacent identity and its quantified error, with the lower-limit and block identities recorded separately. Credit the authors of the two pinned WZ inputs for the original endpoint and frequency theorems. The proofs and finite certificates are submitted for Rafael’s mathematical review.

The complete repository verification on the contribution passed all 16 tests, reproduced the 3,617 certified nonzero evaluations, and resolved 1,669 local Markdown links. The second reader also audited the cutoff and weighted prime number theorem argument in the quantitative estimate.
