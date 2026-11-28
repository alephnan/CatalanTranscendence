# A prime divisor must grow in the triangle resultants in every fixed degree

**PER-proposal-alephnan-20261128-conjugate-units.** Fix a primitive irreducible integer polynomial $T$ of any degree $d\ge2$. In the prime interval (8) of #89, the largest prime divisor of the actual resultant of $T$ and a bounded-order triangle pencil tends to infinity as the total shift grows, provided that interval has positive limiting relative width. This applies to nonmonic polynomials and nonreal conjugates. If $T$ were the minimal polynomial of $G=L(2,\chi_{-4})$, then the *absolute size* of the resultant tends to infinity along every sequence of shifts of bounded order, including all possible exceptional directions. [Statement and proof](resultants.md)

| Scope | Status and implication |
| --- | --- |
| Fixed number field, fixed finite set of primes, logarithmic height $O(m)$ | **Proved here.** An $S$-unit congruent to 1 above every rational prime of a fixed proportional interval must eventually equal 1. Chebotarev is used only for fixed fields. A prime-order count using Brun–Titchmarsh handles arbitrarily slowly growing common divisibility of the exponents. [Proof](units.md) |
| Triangle determinants of arbitrary bounded order, every fixed irreducible degree at least two | **Obstructed.** A uniformly bounded integer resultant is impossible at every actual-conjugate slope under the algebraicity hypothesis. In the positive-width prime interval, no fixed finite prime set can contain the support of an infinite sequence of resultants, regardless of their size. This retires that search throughout finite degrees in the stated family. |
| Distinct primes in the resultant | **Conditional.** The fixed-field $abc$ conjecture in the splitting field of $T$ implies $\liminf m^{-1}\log\operatorname{rad}|\operatorname{Res}(T,P)|\ge1-\limsup L/m$ on the same positive-width interval. [Theorem 3](resultants.md#a-conditional-bound-on-the-radical) |
| Finite arithmetic | **Finite certificate.** Four primitive weighted pencils, with exact coefficients, heights, lengths and positive rational enclosures at $G$, have 25 nonmonic or monic field norms in degrees two through six. Every norm matches a Sylvester determinant. The 350 ordered conjugate quotients are checked modulo $p^3$. Twelve finite cubic-unit reductions illustrate both order divisibilities and nonzero numerator norms. [Certificate](certificate.json) |
| First remaining obligation | **Open.** Obtain an unconditional lower rate for the radical when its prime support grows, or a separate estimate for the signed conjugate products of a moving-order family. No algebraic degree of $G$ is excluded by growth of these integer norms. |

## Dependencies and review

| Input | Hypotheses and use |
| --- | --- |
| #12, PER-proposal-alephnan-20261122-triangle-hankel, as archived at the canonical base below | **Source statement checked.** Positive moment pencil at nonnegative integer shifts. The replay imports its verified raw evaluator and primitive normalization. [Definition](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md) |
| [#89, b441884d4bcfa520e344fdad63728950203e37c5](https://github.com/alephnan/CatalanTranscendence/pull/89), primitive Lemma (8)–(9) and §3 | **Source statement checked.** Forced coefficients throughout the given interval, and actual-conjugate control away from exceptional directions for $n=o(m)$. |
| [#90, b37bf00c268ed0632f40b730d34f0919257468bf](https://github.com/alephnan/CatalanTranscendence/pull/90), quadratic §2; [#93, 1b39a47843a64d5423d5b90a446bda2eaa508560](https://github.com/alephnan/CatalanTranscendence/pull/93), (3)–(5) | **Source statement checked.** The fixed binary-level method and its bounded-order quadratic extension motivate the new argument. Equation (5) of #93 gives the input height bound. The exponent and residue argument here takes place in an arbitrary fixed field and permits unbounded norms on fixed prime support. |
| [Milne, v3.08](https://www.jmilne.org/math/CourseNotes/ANT.pdf), Theorems 5.11 and 8.31; [Maynard, Theorem 1.1](https://ora.ox.ac.uk/objects/uuid%3Af34a2af4-c36d-4f9b-bad7-016a7a989203/files/m22685a8edf2e5142a452f7a8fd0f6ea3) | **Source statements checked.** Finite generation of $S$-units, fixed-field Chebotarev and the uniform Brun–Titchmarsh inequality in its square-root-modulus range. The only conjectural input occurs in Theorem 3. |

Research and claim review requested by Rafael Guevara (@alephnan), within the November 28 campaign's 240-minute ceiling. OpenAI Codex derived the $S$-unit argument, the resultant application and replay. The coordinated quadratic worker checked the three divisor ranges and the role of the linear height bound. The base is 9563b902a69e74bb37496c33d32a129ca894df1f and the branch uses this result ID. Runtime variant and effort were not exposed. The submission requests review of the stated results, with no literature-priority claim or change in admission of predecessor work.

## Replay

Run both commands from the project root using Python 3.10 or later.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-conjugate-units/replay.py
~~~

The second command recomputes all records and compares the saved text. Each test field polynomial is Eisenstein at 2 and splits at a designated odd prime, so that lifting its simple roots checks the distinct conjugates in the proof. The examples include the two orderings of the unequal shifts and leading coefficients one and three. Each primitive polynomial is compared at three other rational points with a direct determinant. Finite reductions check identities only. The asymptotic results use the proofs above.

**Proposed integration.** Record the all-degree bounded-order obstruction in the periods track, with Theorem 3 labeled conditional and the growth rate of the radical left open. Keep the moment construction and provenance available to other uses.

On Windows with CPython 3.12.2, the baseline passed 16 unit tests, reproduced the 3,617-polynomial certificate and resolved 1,668 local links. The dedicated replay printed 4 primitive pencils, 25 signed field norms, 350 lifted conjugate quotients and 12 cubic unit orders.
