# What Zudilin's recurrence can detect about a polynomial relation at G

For each nonconstant integer polynomial $P$, Zudilin's rational approximants to Catalan's constant define a series whose radius of convergence detects whether $P(G)=0$. This contribution computes the radius formula, the leading term at its boundary and the exact odd denominators. In degree two, a fourth power of every sufficiently large odd prime survives in a coefficient denominator even after any fixed linear combination of shifts with rational functions of the index that leaves a nonzero tail.

| Result | Mathematical scope |
| --- | --- |
| **Proved here** · Analytic signature | For $d=\deg P\ge1$, the radius of $\sum u_n^dP(v_n/u_n)z^n$ is $\lambda^{2m-d}$, where $m$ is the order of vanishing at $G$ and $\lambda=((1+\sqrt5)/2)^5$. The leading constant and the radial logarithmic asymptotic are explicit for every $m$. [Analytic proof](asymptotics.md) |
| **Conditional** · Quadratic relation | If a primitive irreducible quadratic $P$ vanishes at $G$, the coefficients of the series are asymptotic to $-P'(G)(-1)^n/(8\sqrt5\,n^2)$. The radius is one. If $P(G)\ne0$, the radius is $\lambda^{-2}$. The associated generating function is transcendental over $\mathbb C(z)$ in both cases. [Equation (4)](asymptotics.md) |
| **Proved here** · Exact odd denominator | Let $c_d$ be the leading coefficient of $P\in\mathbb Z[X]$ and $D_m=\operatorname{lcm}(1,\ldots,m)$. The least common odd denominator through index $N$ equals $(D_{2N-1})_{\rm odd}^{2d}/(c_d)_{\rm odd}$ for all sufficiently large $N$. For monic $P$ the equality holds from the start, with $D_m=1$ for $m\le0$. [Prime-power proof](denominators.md) |
| **Proved here** · All finite combinations of shifts | Either the combination annihilates every termwise product of degree $d$ eventually, or there is a fixed offset $j$ at which the reduced denominator contains precisely $p^{2dk}$ as its $p$-part, at $n=(p^k+1)/2+j$, for every sufficiently large odd prime $p$ and every $k\ge1$. Each $P$ of exact degree $d$ yields a sequence of minimal homogeneous recurrence order $d+1$ over $\mathbb Q(n)$. [Dichotomy and minimal-order proof](shifts.md) |

**Implication for $G$.** Transcendence is equivalent to obtaining the smallest radius $\lambda^{-d}$ for every nonconstant $P\in\mathbb Z[X]$. Establishing a larger radius for one explicit such $P$ would prove algebraicity. **Obstructed.** For the nonzero tails in the table, the coefficient condition of Calegari–Dimitrov–Tang Theorem 2.8.4 fails already at an index below $p$. This holds even if a hypothetical relation makes the real coefficients decay. **Open.** Which radius occurs for every irreducible quadratic remains undecided.

## Assignment and dependencies

**Assignment.** Determine the surviving analytic term when a polynomial relation at $G=L(2,\chi_{-4})$ cancels the dominant solution of Zudilin's recurrence. Decide whether the resulting rational-coefficient series meets the denominator hypothesis of a proposed arithmetic holonomy theorem. The first checks are the orientation of the adjacent determinant and the denominator at the first odd prime power. The stopping condition is an analytic proof and a decision on the denominator test for this family, or the first estimate that cannot be proved. The budget is 60 minutes with the final 15 minutes reserved for verification and handoff. [Research assignment](../../../../docs/research-paths/apery.md)

**Record.** Provisional result PER-proposal-alephnan-20261123-apery-square, analytic identities and periods track, 2026-11-23 UTC. Rafael Guevara (@alephnan) commissioned the work. OpenAI Codex is the sole research worker for this directory. Exact model variant and reasoning effort are not exposed. The base is `1a56330fa1f44f05b289503839e18aba702e3cc3`. The authoring session is responsible for the checks. Mathematical admission is pending.

The assignment comes from PR #16, `287874ce502522ee9b302b99e3be261ba2d4981a`. Its signed adjacent determinant and its two initial rational fixtures are rederived here. At the canonical base there were no open PRs. The three open issues concern a prime-index determinant, triangle periods and a Padé system for the beta series. The inspected submissions through #18 use different approximation sequences. The project registry, the review ledger and shared code require no edits for this proposal. [PR #16](https://github.com/alephnan/CatalanTranscendence/pull/16) · [Track](../../README.md)

| Dependency | What was checked and used |
| --- | --- |
| Zudilin, arXiv:math/0201024v3, (2)–(4), (8), Theorem 1, Lemma 5 and §3 | **Source statement checked** for this conductor-four recurrence and the limiting ratio. Theorem 3's printed (6) has a factor-of-two discrepancy at $n=0$. The beta integral and hypergeometric prefactors are matched for every $n$ in the [analytic proof](asymptotics.md). [Version record](https://arxiv.org/abs/math/0201024v3) · [Journal text](https://doi.org/10.37236/1707) |
| Zudilin, arXiv:math/0210423v1, §1, Theorem 1 (3) | **Source statement checked.** At all odd primes, $u_n$ is integral and $D_{2n-1}^2v_n$ is integral. The exact odd denominators follow here from the adjacent determinant. [Version record](https://arxiv.org/abs/math/0210423v1) |
| Yadav, March 2026, §§3.2–3.3 | **Source statement checked.** The corrected integral scale and the leading asymptotic for $r_n$ were both previously recorded. The present proof rederives those inputs. [Version 1](https://rxiverse.org/pdf/2603.0043v1.pdf) |
| Calegari–Dimitrov–Tang, arXiv:2408.15403v2, Theorem 2.8.4 | **Source statement checked** for the necessary condition $D_nD_{\lfloor n/2\rfloor}a_n\in\mathbb Z$ and the analytic continuation hypotheses. The denominator failure is established before any such continuation would have to be verified. [Paper](https://arxiv.org/pdf/2408.15403) |
| ENC-0001 at `1a56330fa1f44f05b289503839e18aba702e3cc3` | The $k=0$ rational enclosure is used only in the finite checks. Its geometric-remainder proof is in the [enclosure track](../../../enclosures/README.md). The analytic and prime-power theorems do not need a numerical approximation to $G$. |

## Reproduce and challenge the result

The 16 baseline tests passed, the saved 3,617-case certificate matched, and all five research-path checks passed. Run the following from the repository root with standard-library Python. The replay regenerates the [exact certificate](certificate.json) and compares the complete text. Add `--emit` to print it. The authoring session used CPython 3.12.2 and Git 2.46.0.windows.1.

~~~sh
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
python -B approaches/periods/work/PER-proposal-alephnan-20261123-apery-square/replay.py
~~~

| Adversarial check | Evidence |
| --- | --- |
| Signed asymptotic and integral scale | Six odd/even samples through $n=96$ use a 1,024-moment rational enclosure. Later adjacent approximants separately enclose each mixed product to the same printed precision. A positive beta-series tail estimate checks the corrected factor at $n=0,\ldots,4$ and separates the printed factor at all five indices. A real-coefficient test polynomial with known root $G$ checks the sign in the conditional formula. A separate rational model with quadratic limit realizes the predicted unit radius exactly, with all 65 tested terms equal to the derived expression. |
| Denominators in lowest terms | The replay computes 256 adjacent determinants and all 106 odd prime powers through 499. It compares 1,271 prefix denominators for five primitive positive-leading polynomials of degrees one through four. The nonmonic example has leading coefficient $243$, so the threshold on exceptional primes matters. Each fixture records the ascending coefficients, degree, height, $\ell^1$ norm and a rational enclosure of its value at $G$. |
| Cancellations and minimal order | The two-shift example in the proof cancels two leading residues and fails at the third. The replay verifies 659 half-index residues and 303 filtered residues, and records singular finite-field steps explicitly. It also checks an actual annihilator at 254 integer and 18 half-integer indices and checks 15 binary Vandermonde determinants through degree five. |
| Limits of the checks | All infinite-index assertions use the proofs. No integer polynomial vanishing at $G$ was assumed in the computations. Independent mathematical review is pending. |

## First remaining arithmetic test

An unequal-index quadratic expression escapes the finite-shift theorem. For $P(X)=a+bX+cX^2$ take $m=\lfloor n/2\rfloor$ and consider
$$
 a u_nu_m+\tfrac b2(u_nv_m+v_nu_m)+c v_nv_m .
$$
At $n=(p+1)/2$ for odd primes $p\ge5$, the shorter pair is $p$-integral and $\nu_p(v_n)=-2$. The expression is therefore $p$-integral at that index exactly when
$$
 b u_m+2c v_m\equiv0\pmod{p^2}.
$$
Determining whether a fixed rational ratio $b/c$ can meet these congruences at every sufficiently large prime is a first falsifiable test for that construction. Other indices and the real singularities would still need control. No conclusion about the unequal-index construction is used above.

**Integration and credit.** The proposed PER registry entry covers the signed quadratic asymptotic, the all-degree radius test, exact odd prefix denominators, minimal recurrence order and the finite-shift obstruction. Requested admission is validated incorporation of those named claims after maintainer review. Credit the source authors listed above and the PR #16 assignment. The six owned files are this claim review, the three linked proof notes, [replay.py](replay.py) and the exact certificate.
