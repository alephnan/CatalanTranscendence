# DET-proposal-alephnan-20261124-pencil-roots · Degree 53 in the local factors of the Catalan pencil

**Proved here, pending mathematical review.** For a set of prime indices of natural density at least $1/148877$ among primes, every root of Litsey's actual Catalan determinant has global degree divisible by 53. This holds simultaneously for all candidate algebraic arguments at the chosen indices, with no height cutoff. The proof obtains a factorization over $\mathbb F_p$ of the entire scaled degree-$53p$ determinant into three fixed base polynomials, finds simultaneous 53-cycles in their Galois group, and determines the exact index-prime valuation of the primitive resultant against every test polynomial of degree at most 52. At degree 53 there are primitive tests with arbitrarily large excess valuation. [Theorem and proof](proof.md)

**Implication for $G=\beta(2)$.** The project can now impose this factor-degree restriction while retaining the analytic small values of $P_p(G)$ and the earlier nearby-root construction. The degree restriction is on the auxiliary roots, which vary with $p$. For a fixed hypothetical minimal polynomial of $G$ of degree at most 52, the exact formula gives valuation zero at all sufficiently large selected indices. Bounding the values of $P_p$ at the other complex conjugates of $G$ remains necessary for the proposed contradiction. Transcendence, algebraicity and exclusion of exact degree two remain open.

## Record and dependencies

Rafael Guevara (@alephnan) directed the 24 November 2026 campaign, with a 400-minute overall budget. OpenAI Codex derived the result and ran the author checks. Runtime model variant and reasoning effort were not exposed to the authoring worker. The bounded assignment was the prime-index root and norm problem, starting from the question of whether the full pencil controls a hypothetical conjugate. The stopping point for this package is a uniform root theorem, an exact resultant formula and its sharp loss at the next degree. Base main was `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. Branch `research/DET-proposal-alephnan-20261124-pencil-roots` owns only this directory under the determinants track. The broader coordination issue is [#9](https://github.com/alephnan/CatalanTranscendence/issues/9).

| Input | Scope used and verification |
| --- | --- |
| OpenAI, September 2026 manuscript, pinned at `adc7f1241b42e322a6451854ab7e4b4c146bf78a` | Palindromic-basis and extracted-row identities, before contraction with moments. Source inspected. The proof adapts the contraction for the full slope. [Source](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/nonvanishing.tex) |
| Litsey v7, (2.1)–(2.4), Lemma 2.1, Lemma 3.2, proof of Proposition 3.6, (3.5), Theorem 5.1 and §8(d) | Actual parameters, moment digit identity, constant-term Frobenius decomposition, degree upper bound and analytic application. Source statements checked. [Versioned paper](https://hexagonmath.org/pdf/2610.00187v7) |
| DET-proposal-alephnan-20261122-prime-factors, PR #10, `072958a1225ea8d1ced55e30cb7cb2d3ae1c063f` | §2 rational base reconstruction reused in the verifier. §3 near-root inequality cited only for the approximation corollary. Prior degree/nonvanishing scope is recorded separately. [Predecessor proof](../DET-proposal-alephnan-20261122-prime-factors/proof.md) |
| DET-proposal-alephnan-20261124-off-index-content, PR #25, `d89f626f069a622891c4a55d9d7edffe873fa603` | §1 digit reflection supplies the sign $(-1)^{(p-1)/2}$ when a slope is kept. Re-derived in this proof. [Predecessor proof](../DET-proposal-alephnan-20261124-off-index-content/proof.md) |
| DET-proposal-alephnan-20261123-conjugate-minors, PR #17, `6c66caf16f1586aa0cc2f39444b4c2717f05b5e0` | Earlier exact degree and valuation $-2$ of roots for sufficiently large index primes. Our fixed-block identity independently recovers these conclusions away from its own finite exceptional set. [Predecessor proof](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md) |
| PR #28 at `c76ab3d591f58605b89852f1bb109bc0f009c227` and #31 at `8cc0c9f2d2b947b2f32ebc8a65ab0d7ed2729b31` | Overlap check. The former analyzes a separate off-index prime and the latter the signed top two Taylor orders. Neither is a theorem input here. [Local off-index certificate](../DET-proposal-alephnan-20261124-six-cell-graded-content/finite.md) · [Signed Taylor PR](https://github.com/alephnan/CatalanTranscendence/pull/31) |
| Stevenhagen and Lenstra, *Chebotarëv and his density theorem*, 1996 | Frobenius cycle/decomposition types and natural density for a conjugacy class in a finite Galois extension. Applied to the actual compositum with no assumption of linearly disjoint splitting fields. [Source](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf) |

## Replay and adversarial checks

From the project root, CPython 3.12.14 on Linux with standard library only:

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261124-pencil-roots/replay.py
~~~

The baseline reproduces 16 tests and the 3,617-case finite certificate. The package replay uses fresh modular determinants and Newton interpolation, tests the Frobenius divisibility congruence in the polynomial ring, and exhausts the field for roots at each witness prime. An exploratory Hessenberg characteristic-polynomial computation gave the same three normalized arrays. The saved output records 17,298 and 24,642 entrywise checks of both pencil coefficients at the smaller designs, including the successor boundary, opposite sign twists, and singular and nonsingular specializations. The positivity and witness heights required for a real polynomial small-value argument play no role in these finite-field identities. [Exact certificate](certificate.json) · [Replay source](replay.py)

These are author checks. The three witness primes certify individual fixed polynomials. The proof of simultaneous irreducibility uses Sylow subgroups and the density theorem. The finite checks did not search for a prime realizing the simultaneous Frobenius class, and the proof does not give an effective first index. No Lean build or human review was performed by the authoring worker.

## Integration and open question

Request scoped mathematical validation. Proposed registry entry: full scaled prime-index factorization, simultaneous residue degree 53 on a positive-density set, and the sharp low-degree resultant valuation. Credit Rafael for the assignment, OpenAI for the mixed moments and palindromic extraction, Sean Litsey for the design and source bounds, and the authors of PRs #10, #17 and #25 for their predecessor work. The changes add only the proof, claim review, replay and exact output in this directory.

A next falsifiable question is whether the three residue polynomials constrain a growing signed Taylor block at the quadratic conjugate. Compare the reversed coefficients of (2) against the corresponding shifted determinant coefficients, keeping their index-prime valuations before taking a complex absolute value. Without control of the remaining orders and the primitive content, this by itself would still leave the full signed bound open.
