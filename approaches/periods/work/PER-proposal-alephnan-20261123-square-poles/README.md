# How far can a series for Catalan’s constant squared postpone a fourth prime factor?

For each fixed integer $K\ge1$ we construct an explicit rational-coefficient series $V_K$ whose value at $-1$ is $G^2$. For every sufficiently large prime $p$, no reduced coefficient denominator before index $(K+1)p-1$ contains more than two factors of $p$. At that index it contains exactly four. The size of the window can be chosen in advance.

There is a sharp limit to this method. For the finite family defined in [section 3](denominators.md), some denominator has four copies of $p$ by index $O(p)$ for every sufficiently large prime $p$. This survives any single nonconstant algebraic substitution at zero over $\mathbb Q$. Even three lcm factors of fixed linear size cannot clear the coefficients. Four suffice outside finitely many primes. This rules out a proposed way to apply an arithmetic holonomy theorem to a quadratic relation at $G=L(2,\chi_{-4})$. The existence of such a relation remains open.

| Question | Conclusion | Evidence |
| --- | --- | --- |
| Can the two degree-at-most-two multipliers from the research assignment cancel fourth powers through $3p+2$ while preserving $G^2$? | The optimum reaches $3p-2$. Its unique pair is $W=-2x/9$, $Z=22x^2/9$. The next scaled residue is $1504/675$. | **Proved here**, [section 1](denominators.md) |
| Can a different correction improve the window? | Grouping pairs of odd denominators by their gcd gives $V_K$. For instance, $V_3$ has valuation at least $-2$ through $4p-2$ and its next scaled residue is $548/11025$. | **Proved here**, [section 2](denominators.md) |
| Can one fixed combination meet the global lcm requirement? | Polynomial multiples of $1,F,F^2,A^4,A^3A(x^3)$ and finitely many $D(x^h)$ always fail when the $F^2$ multiplier is nonzero. The same lcm obstruction holds for rational-function multipliers defining a Taylor series. | **Obstructed**, [section 3](denominators.md) |
| Could an algebraic change of variable repair the polynomial family? | The first coefficient of valuation below $-3$ moves from index $N$ to exactly $eN$ at every good prime, where $e$ is the order of the substitution at zero. | **Proved here**, [proof and quantifiers](changes-of-variable.md) |

## Record and inputs

**PER-proposal-alephnan-20261123-square-poles** · Periods track · November 23, 2026. Rafael Guevara (@alephnan) commissioned this contribution. OpenAI Codex derived the proofs, wrote the replay and performed the same-session adversarial review. Exact model and reasoning effort were not exposed. Submission base `1a56330fa1f44f05b289503839e18aba702e3cc3`. The branch is `research/PER-proposal-alephnan-20261123-square-poles`. The result owns only this directory. The advisory PR review identifies the full reviewed revision.

The assigned 60-minute scope was to settle the square-series denominator window, with the final quarter reserved for verification and submission. The first falsifiable check was the original pair at $p=7,13,17$. The stopping condition was a proved limit on this correction mechanism or a construction achieving the required window. The proofs answer both questions for their stated families.

- The research assignment and original seed appeared in `INFRA-proposal-alephnan-20261122-research-paths`, merged as `9205478aeaee8724322e694ef473d11fd30aabc0`. Its three seed checks were replayed. The assignment supplies the definitions of $F,A,D$ and the endpoint constraint. [Research card](../../../../docs/research-paths/beta-square.md) · [Seed code](../../../../docs/research-paths/check_seeds.py)
- `PER-proposal-alephnan-20261122-beta-grh` at `197485b204f1210b8e10878d62db4da1871cd3d7` studies specialized Padé minors for the original germ. Its bounds and any claims about irrationality are unnecessary here. [PR #14](https://github.com/alephnan/CatalanTranscendence/pull/14) · [Related issue #13](https://github.com/alephnan/CatalanTranscendence/issues/13)
- The endpoint evaluations use the arctangent series and $\zeta(4)=\pi^4/90$. **Source statements checked**, DLMF equations 4.24.3 and 25.6.1, accessed November 23, 2026. [Arctangent](https://dlmf.nist.gov/4.24.E3) · [Zeta](https://dlmf.nist.gov/25.6.E1)
- Calegari, Dimitrov and Tang, arXiv:2408.15403v2, Theorem 2.8.4, assumes $L_n L_{\lfloor n/2\rfloor}a_n\in\mathbb Z$ at every index together with specified complex continuation conditions. **Source statement checked**. Our obstruction concerns that coefficient hypothesis. All local denominator proofs are given in this package. [Primary theorem](https://arxiv.org/pdf/2408.15403v2#page=25)

## Reproduction and review

From the repository root, with Python 3.10 or newer and its standard library, run

~~~sh
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
python -B approaches/periods/work/PER-proposal-alephnan-20261123-square-poles/replay.py --check
~~~

The package replay constructs rational Taylor coefficients from the original convolutions. It compares all seven residue columns throughout each finite window, checks the stronger congruence modulo $p^2$ at the boundaries for $K=1,\ldots,6$, and tests the general coefficient formula on 108 mixed examples. For a genuinely algebraic substitution of order two it computes the composed coefficients by multiplying integer power series. The first index of valuation $-4$ doubles at the two tested primes. All checks were run with Python 3.12.2 and Git 2.46.0.windows.1 on Windows. [Exact output](certificate.txt) · [Replay code](replay.py)

**Adversarial checks.** The endpoint and local cancellation prescribe different values of $z_2$. The direct convolution at $p=47$ also shows why the generic discrepancy cannot predict failure at every prime. Another exception occurs at $(K,p)=(4,29)$, since $c_5=116/3969$. At $(3,137)$ the valuation at the boundary is exactly $-3$. The proof of the family-wide obstruction separates the cancellation of the leading logarithms from the remaining logarithm of $3$, handles a polynomial multiplier with arbitrary shift, and accounts for the initial zero coefficients of a ramified substitution. The universal conclusions follow from these proofs. The finite computations are consistency checks. Formal verification and independent mathematical review remain open.

**Next obligation.** Determine whether the mixed product $F(x)F(x^3)$ supplies a genuinely different fourth-order coefficient sequence that can cancel the old one while preserving $G^2$. Its two factors have different arguments, so it is outside the proved family of compositions. Start with the dyadic-index test in [section 3](denominators.md). Any surviving construction still needs lower-denominator control and the analytic hypotheses of the intended theorem.

**Integration and credit.** Requested admission is validated incorporation of these scoped results after maintainer review. Proposed registry entry — optimal correction in the degree-two multiplier family, arbitrary finite delay by gcd grouping, and an obstruction under algebraic substitution for the stated finite family. Credit Rafael Guevara and the AI assistance described above, and retain the seed attribution to PR #16. The shared code, registry, ledger and dated log require no changes in this PR.
