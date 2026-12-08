# A prime-cube test for the actual Hermite–Padé specialization gcd

**PER-proposal-alephnan-20261128-specialization-gcd.** The shifted quadratic Hermite–Padé approximation to \(G=L(2,\chi_{-4})\) has a positive gcd \(d_n\) after evaluating its three jointly primitive coefficient polynomials at one. PR #102 shows that a successful quadratic-height subsequence needs cubed prime divisors of this gcd covering at least \(24.2\%\) of the available logarithmic prime mass. This contribution tests those cubes on the whole interval \(3n/2+1\le p\le2n-1\).

| Evidence | Conclusion |
| --- | --- |
| **Proved here** | Put \(s=n-(p-1)/2\). Every prime \(p>5\) in this interval with \(p^3\mid d_n\) divides an explicit positive integer \(D_s\) depending only on \(s\). It is the gcd of maximal minors of a squared-Cauchy matrix with two evaluation rows. This necessity includes primes where the original projected matrix drops rank. [Theorem 1 and its complete block reduction](band.md) |
| **Proved here** | \(D_s\le (2s)^s((6s)!)^{4s}\). Consequently \(v_p(d_n)\le2\) unconditionally in a growing endpoint window \(1\le s\le(\log(n+2))^{1/3}\) for all sufficiently large \(n\). At \(s=1\), \(D_1=1\), and #102 previously treated \(s=0\). [Nonvanishing and growth](band.md) |
| **Proved here** | If the \((2s-1)\times 2s\) matrix (1) has full row rank modulo \(p\), a correction in these same \(2s\) free coordinates gives an exact equivalence for \(p^3\mid d_n\). It recovers the three scaled evaluations modulo \(p^3\), up to one unit. [Proposition 2, (9)–(11)](lift.md) |
| **Finite certificate** | At \(n=323,p=587\), both coefficients of the primitive null polynomial's remainder modulo \(T^2+1\) vanish in \(\mathbb F_{587}\), and \(p\mid D_{30}\). Equivalently, both roots in \(\mathbb F_{587^2}\) are zeros. The next digit gives \(v_{587}(d_{323})=1\). Thus \(p\mid D_s\) alone does not imply a cube in the specialization gcd. [Exact reduction](lift.md) · [Output](output.txt) |
| **Open** | How much logarithmic mass can the primes passing the cube test accumulate at a single \(n\)? The endpoint estimate has mass \(o(n)\). No unconditional proportional-window bound for all the cube losses and no bound below the required primitive height threshold follow here. |

In particular, with \(p_s=2(n-s)+1\), Theorem 1 bounds the contribution from cubes in the interval by
\[
 \sum_{\substack{3n/2+1\le p\le2n-1\\p\ {\rm prime},\ p^3\mid d_n}}\log p
 \ \le\sum_{\substack{1\le s\le n/4\\p_s\ {\rm prime},\ p_s\mid D_s}}\log p_s
\]
for all sufficiently large \(n\). This reduces the candidate primes to a sequence of integer tests independent of the large contact triple. The full two-adic part and primes in other intervals do not enter this inequality. The actual degree and transcendence of \(G\) remain open in this result.

## Inputs, scope and verification

| Dependency | Input and status |
| --- | --- |
| PER-proposal-alephnan-20261128-hermite-height, PR #102, revision ac867b67a4b908d31844d56b048a3b2171fc8230 | Theorem 1 gives the joint divisibilities \(p^2\mid B,\ p^4\mid C\) prior to specialization. Its finite upper-band hypotheses are verified in the proof. Theorem 2, (15) supplies the conditional \(24.2\%\) target and Theorem 3 supplies the \(s=0\) boundary. The proof blob in the submitted GitHub revision matched the checked local proof. This predecessor is a research submission. [Divisibility](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/prime-filtration.md) · [Specialization](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/specialization.md) |
| PER-proposal-alephnan-20261124-hermite-normality, PR #38, revision af6d32c31100d385f2724ba8c069b1099d35a5d0 | The kernel theorem gives the rational line of shifted triples and nonvanishing of the associated approximation to \(G\) under the degree, contact and constant-term constraints. The local test uses the jointly primitive generator of this line. [Kernel theorem](../PER-proposal-alephnan-20261124-hermite-normality/kernels.md) |
| PER-proposal-alephnan-20261124-pade-large-prime-content, PR #29, revision 125a2f65cc9db68292b84eedeb8113553c2d0183; ENC-0001 at the canonical base | The dedicated replay reuses the exact beta-series coefficients, fraction-free linear solver, binary logarithm and shared polynomial enclosure. No arithmetic estimate for the older diagonal family is imported. [Solver](../PER-proposal-alephnan-20261124-pade-large-prime-content/replay.py) · [Enclosure](../../../enclosures/README.md) |

From the repository root run

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261128-specialization-gcd/replay.py --check
python -B scripts/verify.py
~~~

The dedicated replay compares 84 scaled specialized entries modulo \(p^3\) against independently solved original contact equations in 28 qualifying index–prime pairs at \(4\le n\le22\). The [finite records](controls.json) give the ascending primitive coefficients, positive leading sign, degree, maximum coefficient height, coefficient \(\ell^1\) norm, full specialization gcd, and signed enclosure \([a2^e,b2^e]\) for \(P_n(G)\) at 384 terms for all 18 distinct indices tested. The free-coordinate index is zero based in the order \(U_0,\ldots,U_{s-1},J_0,\ldots,J_{s-1}\). The \(n=323\) certificate uses just local congruences, the rank and the indicated rational null polynomial. The emitted outputs matched both frozen files after normalization of line endings. The repository baseline passed all 16 tests, reproduced the 3,617 certified nonzero evaluations and resolved 1,677 local Markdown links.

## Assignment and claim review

Rafael Guevara (@alephnan) assigned this 30–40 minute follow-up within his coordinated 240-minute campaign on November 28, 2026. The question was whether evaluating at one can erase the forced prime powers of #102 on a proportional prime interval. A uniform necessary cube test, including a real failure of its converse, is the stopping condition achieved here. The work uses the dedicated branch named for this ID and the single directory containing this note. The canonical base was 9563b902a69e74bb37496c33d32a129ca894df1f. OpenAI Codex derived the projected system and digit correction and wrote the replay. Runtime model variant and effort were not exposed. The code uses standard-library CPython 3.12.2 and Git 2.46.0.

An advisory cross-read by another worker in the same campaign checked the carrier and endpoint signs, maximal-minor argument, growth bound and third-digit correction. That worker independently used the original signed variable to recover all three residue classes at \(p=587\), and directly eliminated the full contact matrices modulo \(p^5\) at six additional index–prime pairs. No formal build or human mathematical approval is claimed.

**Proposed integration.** Record the all-index cube obstruction, the regular-prime equivalence and the finite \(p=587\) control in the periods track. Retain the shifted family as open. The next mathematical obligation is a uniform estimate for the weighted primes \(p_s\mid D_s\), with (11) available for refining the candidate loss at every regular prime. Credit Rafael for research direction and the #29, #38 and #102 contributors for the input systems. No shared-code or registry edit belongs to this submission. Requested admission is archival intake pending scoped mathematical review.
