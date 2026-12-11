# Exact evidence and handoff

**Record.** 8 December 2026 UTC. Rafael Guevara directed the research. The coordinator wrote the local package in its assigned determinants directory on an isolated clone. Ten read-only Codex research assignments ran in batches, with a platform limit of six simultaneous readers plus the coordinator. Their tasks were resultant controls, the Schmidt source, the upper-band squared Cauchy kernel, adjacent residue blocks, global prime costs, the full contact matrix, a red-team Wronskian check, independent exact arithmetic, a red-team lower-digit check and an independent combined budget check. They shared project context and belong to the same model family. None participated in the archived authoring sessions. Checks of this new work are advisory, including the direct rational versus modular arithmetic comparisons. The effective runtime variant and effort were not exposed.

**Versions and overlap.** The authenticated GitHub connector and the private Git remote agreed on canonical `main` at `c649041dd2d6aa77df1a6449609fa6e38ba6243d`. The assigned directory was absent. The review ledger identifies the original DET-0001 snapshot and its outstanding review. The most recent dated log is 26 November. Open issue #13 covers the beta-series route. Issues #9 and #11 concern different determinant families. The #38, #95 and #102 package directories on this base match their submitted heads file for file. Their archival merges supply provenance. [Review ledger](../../../../docs/reviews/INDEX.md) · [Latest dated log](../../../../log/2026-11-26.md) · [Issue #13](https://github.com/alephnan/CatalanTranscendence/issues/13)

| Submission | Pinned revision and overlap |
| --- | --- |
| #38 | `af6d32c31100d385f2724ba8c069b1099d35a5d0` gives the shifted kernel line and nonvanishing. These are explicit inputs when using the all-index real criterion. |
| #95 | `8f99afcdfd32b2a2a2ed98eee70ab4a94c006bc8`, archived at `570775b34fc49c1c09b3d5012ceef2772014ecfd`. Same shifted family, primitive normalization and real rate. |
| #102 | `ac867b67a4b908d31844d56b048a3b2171fc8230`, archived at `3ad1028207066799d66828f3e374d759a926f190`. Same family, global coefficient filtration and ray \(n=p-1\). Its stronger moving cutoff is archival. The local package proves the fixed-proportion outside estimate required for its global budget. |
| #109 | Open at `516ded2a60d23b6ac859a529455732b6f25d0ed1`. Same family, different interval \(3n/2+1\le p\le2n-1\). We replayed this revision in a separate detached worktree. Its upper interval and sublinear tail are provisional comparisons. [CI](https://github.com/alephnan/CatalanTranscendence/actions/runs/46203827575) |
| #96 | Open at `b11839ddb2275fd3b51fc6406d08d671f2c5905c`. Triangle-period exceptional slopes concern a different pencil. [CI](https://github.com/alephnan/CatalanTranscendence/actions/runs/46270929050) |
| #111 | Open at `c095b1617370de77dd7043efd45dafc7e4fac95a`. Roadmap and archival status, no additional proof input. [CI](https://github.com/alephnan/CatalanTranscendence/actions/runs/47992147981) |

The three open-head Verify runs reported success. The local band proof uses the Taylor series directly. It takes no mathematical conclusion from an open PR. The original #29 fraction-free solver at `125a2f65cc9db68292b84eedeb8113553c2d0183` is used by the #102 computational replay. Its returned tuples are also checked through the contact equations. ENC-0001's implementation on the canonical base supplies the interval comparison. An independent binomial integration checks the same rational endpoints below.

## Finite certificates

For nine complete rational systems the [short replay](replay.py) makes the full triple jointly primitive, specializes it, and divides the three values by their actual positive gcd. For the tenth system the [large replay](large_replay.py) recovers the full rational kernel by modular lifting with an invertible square minor. It checks exact equality in all 140 high Taylor equations before using the solution. The other 71 equations determine \(A\) coefficient by coefficient. Fixed combinations used for rational reconstruction can affect its timing. Exact substitution and joint normalization validate the result.

The two certificates include ascending primitive coefficients, actual degree, coefficient-maximum height, \(\ell^1\) norm, positive leading sign, and outward signed dyadic enclosures. The \(n=70\) integers are encoded losslessly in signed hexadecimal. A triple \([l,u,e]\) denotes \([l\,2^e,u\,2^e]\). The rate column below uses the midpoint of that interval for display. The replay checks use exact rationals. [Nine complete specializations](certificate.json) · [Full index 70 certificate](n70.json)

| \(n\) | Actual \(d_n\) | \(\log H_n/n\) | \(\log(|P_n(G)|/H_n)/n\), approx. | \(\exp(E'_{4,n})\) |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 2,816 | 95.873381 | −6.534140 | 1 |
| 12 | 2,048 | 127.752171 | −6.282149 | 1 |
| 13 | 4,096 | 139.229282 | −6.396370 | 1 |
| 16 | 360,448 | 170.278608 | −6.320226 | 11 |
| 20 | 28,835,840 | 215.503276 | −6.283184 | 55 |
| 21 | 8,860,467,200 | 227.200583 | −6.217038 | 4,225 |
| 22 | 2,097,152 | 238.193569 | −6.259245 | 1 |
| 25 | 10,150,215,680 | 269.346435 | −6.235463 | 605 |
| 27 | 9,730,785,280 | 290.878920 | −6.226979 | 5 |
| 70 | 8,875,097,508,743,139,473,489,920 | 767.331747 | −6.124761 | 15,035 |

At \(n=9,p=11\) and \(n=27,p=29\), a prime divides \(d_n\) once while the raw valuations \((1,3,5)\) give primitive valuations \((0,2,4)\). Both instantiate the lower-band theorem. On the upper part at \(n=70\), the prime valuations of \(d_{70}\) at \(97,101,103\) are \(1,0,0\). In full,
\[
 d_{70}=2^{69}\cdot5\cdot31\cdot97,\qquad
 1262703\,2^{76853}\le P_{70}(G)\le1262704\,2^{76853}.
\]
Its primitive \(\ell^1\) norm has 77,492 bits. A separate reader's direct \(211\times212\) rational elimination recovered the same whole gcd, three primitive coefficients and norm.

The dense local checks construct \(p^2f\) modulo \(p^5\), convolve to get its square, and eliminate \(A\) exactly from the first \(n+1\) rows. Each unit pivot is removed before dividing all residual rows by \(p\) to continue one digit deeper. At \(n=56,p=71\) the exponents after eliminating \(A\) have counts \(92,0,19,1\) at depths \(0,1,2,3\). The reduction normalized by \(c_{56}=1\) has scaled endpoint \((18,18,69)\bmod71\), so \(v_{71}(d_{56})=0\). No full \(d_{56}\) is inferred. At \(n=70,p=97\) the counts are \(114,0,26\). Normalizing the last upper \(U\) carrier to one gives \((3492,4412,1117)\bmod 97^2\). Thus the raw endpoint valuations are \((1,2,4)\), and the exact common raw minor valuation for the scaled contact map at 97 is 52. The actual endpoint gcd valuation is one. Through \(p=151\) the rank replay covers 585 lower and 184 upper pairs with the stated rank exceptions excluded. The general four-pole control reaches the Wronskian bound. The rank-deficient case at 71 occurs in this actual family.

For the real intervals, \(G=\int_0^1(-\log u)/(1+u^2)\,du\), by the alternating geometric sum or dominated convergence. Put \(y=u^2\). Divide \(2^m-(1-y)^m\) by \(1+y\) and integrate its coefficients against \(-\log u\), using \(\int_0^1u^{2j}(-\log u)\,du=(2j+1)^{-2}\). After division by \(2^m\), the remainder is the integral of \((1-y)^m/[2^m(1+y)]\). Replacing \(1/(1+y)\) by \(1/2\) and by \(1\) gives the two rational endpoints. The independent implementation agrees exactly with ENC-0001 at \(m=384\) and \(1050\).

## Reproduction

From the repository root, on Linux with CPython 3.12.14 and Git 2.56.1, the coordinator ran the following standard-library checks. All exited zero.

~~~sh
audit=approaches/determinants/work/DET-proposal-alephnan-20261208-primitive-height-audit
python -B "$audit/replay.py"
python -B "$audit/large_replay.py"
python -B scripts/verify.py
~~~

The short check covers 99 exact resultant controls, nine complete endpoint gcds, two dense local lifts, the ray determinant and 769 band pairs. The large check reproduces the tenth complete gcd and its signed interval. The repository verifier passed 16 tests, reproduced 3,617 saved exclusions and resolved 2,032 local Markdown targets.

The coordinator also ran the following input-package replays. #38 reproduced eight shifted kernels and 24 strict bounds. #95 reproduced its 14 finite specializations and seven common integer lifts. #102 reproduced 805 upper prime/index pairs, 614,918 lower residue blocks, 54 rays and seven complete specializations. On the pinned #109 worktree the parallel calculation reproduced 84 scaled evaluations, the rank-59 control and \(v_{587}(d_{323})=1\). These are finite reproductions of the reported computations.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261124-hermite-normality/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/replay.py
# In the separate checkout of 516ded2a60d23b6ac859a529455732b6f25d0ed1
python -B approaches/periods/work/PER-proposal-alephnan-20261128-specialization-gcd/replay.py
~~~

**Disposition.** Local task deliverable for Rafael. Any ledger, registry, admission or integration decision belongs to the maintainer. Historical priority and formal verification were outside this audit. The first unresolved obligation is a bound on the weighted high-valuation gcd primes along every relevant unbounded sequence, or a construction giving small primitive heights at unbounded actual indices.
