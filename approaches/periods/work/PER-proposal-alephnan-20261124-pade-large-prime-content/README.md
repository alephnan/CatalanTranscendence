# How large is the good-prime part of the quadratic Padé leading coefficient?

For the quadratic type-I approximants to $1,F,F^2$ at $z=0$ evaluated at $z=1$, let $R_n$ be the part of the **primitive** positive leading coefficient supported on $p>6n+3$. These primes do not divide any input Taylor denominator. We prove
$$ \log R_n\le (21-12\log2+o(1))n^2 $$
on the indices where the leading border is nonzero. In an exact test through $n=24$, **every good-prime factor of that border survives specialization**. At $n=24$, $R_n$ has 9,056 bits. The same monic polynomial has real remainder between $2^{-213}$ and $2^{-212}$ in absolute value. This is much too large at this index, but the finite data do not rule out a subsequence.

| Evidence | Result and scope |
|---|---|
| **Proved here** | A mixed-moment determinant bound and a forced $2$-adic divisor of size $2^{6n^2-O(n\log n)}$ give an explicit finite upper bound for $R_n$, not for the entire primitive height. The proof uses the primitive gcd inequality, not equality of a single raw minor with $c_n$. [Bounds (1) and (2)](border-bound.md) |
| **Proved here** | At a good prime where the square border has corank one, two projections and the border valuation determine the exact primitive leading valuation, including partial and complete cancellation. [Local test](local-test.md) |
| **Proved here** | An adjacent two-block determinant of shifted tails is, up to its leading factor, exactly the same primitive quadratic as a polynomial in $X$. At $X=G$ it provides a matched real numerator and a valid, but too weak, coupled upper estimate. [Identity and real remainder](real-border.md) |
| **Finite certificate** | For $1\le n\le24$, the leading border is nonzero, the Padé order is exactly $3n+2$, and the normalized real signs are resolved. Exact comparison after gcd removal proves the rectangular Padé matrix has full residue rank at **every** $p>6n+3$ at each of these indices; this conclusion has no prime-search cutoff. The auxiliary local-pivot replay is limited to 21 hits through $10,000$. |
| **Open** | No all-index lower bound on $R_n$, no comparable lower bound on the adjacent real determinant ratio, and no subsequence on which the full primitive resultant score tends to zero. No exclusion of exact degree two, no transcendence or algebraicity result, and no general squarefreeness claim. |

## The arithmetic and real values in the same normalization

Let $P_n=a_n+b_nX+c_nX^2$ be primitive, $c_n>0$, $\rho_n=P_n(G)/c_n$, and $S_n=\|P_n\|_1|P_n(G)|$. Then $S_n\ge R_n^2|\rho_n|$. A successful subsequence for the degree-two criterion needs nonzero evaluations and in particular $|\rho_n|=o(R_n^{-2})$. The integer columns below are **floors** of base-two logarithms, not decimal estimates: an entry $e$ means the magnitude is in $[2^e,2^{e+1})$. Bits means $1+\lfloor\log_2\rfloor$.

| $n$ | bits in $c_n$ | bits in $R_n$ | $\lfloor\log_2\lvert\rho_n\rvert\rfloor$ | $\lfloor\log_2(R_n^2\lvert\rho_n\rvert)\rfloor$ | $\lfloor\log_2 S_n\rfloor$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 26 | 20 | −17 | 22 | 37 |
| 2 | 84 | 70 | −26 | 113 | 144 |
| 3 | 170 | 144 | −35 | 252 | 308 |
| 4 | 290 | 261 | −43 | 479 | 540 |
| 5 | 430 | 384 | −52 | 716 | 813 |
| 6 | 615 | 560 | −60 | 1059 | 1174 |
| 8 | 1076 | 1005 | −71 | 1939 | 2090 |
| 12 | 2377 | 2265 | −113 | 4416 | 4642 |
| 16 | 4158 | 3996 | −149 | 7843 | 8167 |
| 20 | 6501 | 6299 | −183 | 12414 | 12822 |
| 24 | 9312 | 9056 | −213 | 17899 | 18420 |

All 24 records, no omitted indices: [1–8](certificate-01-08.jsonl), [9–16](certificate-09-16.jsonl), [17–24](certificate-17-24.jsonl). Each JSON line records the exact ascending primitive coefficients, degree, height, $\ell^1$ norm, exact $R_n$, and the ratio of the border's good part to $R_n$. A sign and the exponent `value_abs_floor_log2` give a signed rational interval for $P_n(G)$: for a negative sign it lies in $(-2^{e+1},-2^e]$. The other floor fields give absolute monic, rough-only score and full-score intervals. The border sizes refer to the reduced rational determinant; its actual $2$-adic valuation and the proved floor are recorded separately. At $n=24$ they are 3,236 and 2,969. The rough part is measured **after** specializing and removing common content; no factorization of the thousands-of-bits integers was used or assumed.

## Replay and adversarial checks

Run from the repository root; only Python 3.10+ standard library is used.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-pade-large-prime-content/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261124-pade-large-prime-content/verify.py
~~~

The [primary replay](replay.py) uses exact row-cleared fraction-free elimination, checks all original residual equations and exact order, compares the first six primitive triples **and all six complete residual integers** against the predecessor, removes the full specialized gcd, and verifies every displayed factor in the quantitative bound by integer or rational comparisons. It evaluates those very same polynomials with ENC-0001 at 384 terms. Without `--check` it prints the exact JSON lines in index order.

The [second author check](verify.py) solves the full system in the other coordinate $w=z/(1+z)$ at two primes, for 48 projective comparisons. It checks the matched-border polynomial at three rational arguments exactly through $n=6$ and modulo $2^{31}-1$ through $n=24$. It integrates the finite geometric expansion directly at 416 terms and checks the rational endpoint/vertex ranges for all 24 scores, independently of the interval recurrence. It also tests the local criterion over prime powers from an alternative convolution formula and exercises seven intentional cancellations on synthetic inputs. The baseline run passed 16 tests, reproduced all 3,617 cases and resolved 361 local Markdown links. These are different calculations by the same contributor, **not** independent review or exhaustive factorization.

## Claim review, dependencies and integration

- **Result and record:** `PER-proposal-alephnan-20261124-pade-large-prime-content`, periods track, 2026-11-24 UTC. Rafael Guevara (@alephnan) assigned the question and authorized private PR submission. OpenAI GPT-6.2 Astra, MAX effort, derived the arguments and ran the author checks. One 60-minute foreground budget including verification; no additional agents, dependencies or Lean toolchain. CPython 3.12.14; Git 2.56.1.
- **Reservation and scope:** one assigned branch and this directory only. [Issue #13](https://github.com/alephnan/CatalanTranscendence/issues/13) supplies the specific open question and checkpoints; the PR carries the reviewed/submitted head, with final admission reserved to Rafael. Canonical base `4d098710eb107a6babc9617a61cfbdb7520c1297`. Open issues/PRs and the registry were checked. #23 treats poles in individual mixed-product Taylor coefficients; #24 concerns Euler-product cutoffs; neither is this specialization.
- **Predecessor source checked:** `PER-proposal-alephnan-20261122-beta-grh`, [PR #14](https://github.com/alephnan/CatalanTranscendence/pull/14), head `197485b204f1210b8e10878d62db4da1871cd3d7`, merged as `b8664d3a6538f02d2f7ee5cb27e242d9cd367cbc`. Its nine package files are unchanged at the present base. Its [change of variable](../PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md), [bordered valuation formula](../PER-proposal-alephnan-20261122-beta-grh/prime-factors.md), [six full residuals](../PER-proposal-alephnan-20261122-beta-grh/prime-factors.txt) and [polynomial records](../PER-proposal-alephnan-20261122-beta-grh/certificate.txt) are the inputs used. The near-pole rank scan, period conjecture and GRH discussion are not hypotheses. Merged source is not promoted here to independently validated mathematics.
- **Other dependencies:** [ENC-0001](../../../enclosures/README.md) at the base, offset 0, supplies the strict rational enclosure for $G$. [DET-0001](../../../determinants/README.md) there supplies the nonzero, bounded-degree resultant test for hypothetical **exact degree two**. These are inherited project results with the review limits in the [ledger](../../../../docs/reviews/INDEX.md). The unconditional PNT in [DLMF 25.16.3](https://dlmf.nist.gov/25.16.E3) is used only for the asymptotic constant; the explicit finite bound requires no prime-distribution theorem.
- **First remaining obligation:** estimate the ratio of the paired mixed determinants in [the handoff](real-border.md) sharply enough on the same indices as the **primitive** good part. To obstruct this normal-index family, lower bounds for both quantities must keep $R_n^2|\rho_n|$ away from zero eventually. To achieve the resultant target, prove nonzero evaluations and an upper bound on the **full** $S_n$ tending to zero on a subsequence. The estimates here do neither.
- **Proposed registry/credit:** “Good-prime upper bound and matched real-border identity for the quadratic beta-series Padé family; complete good-part cancellation test through index 24.” Request validation only of the displayed theorems and finite data, not acceptance of the open conclusions. Credit the #14 construction and baseline enclosure/resultant. No shared-code consumers or updates are requested. Stable ID, independent review, registry, credit and merge decisions remain with the maintainer.
