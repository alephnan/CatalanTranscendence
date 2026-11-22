# Can Dirichlet GRH help prove Catalan's constant transcendental?

**Yes to a special-value research branch.** The numerical Grothendieck period conjecture for a specific two-dimensional motive would imply algebraic independence of $\pi$ and $G=L(2,\chi_{-4})$. The covered Dirichlet GRH input gives an error estimate for rational Euler products. Their reduced denominators grow too fast for that estimate to exclude a single new algebraic degree. [Derivations and source audit](research.md)

| Evidence | Result for the unshifted real $G$ |
| --- | --- |
| **Proved here from the functional equation** | $\beta'(-1)=2G/\pi$, so $G$ and $\beta'(-1)$ cannot both be algebraic. |
| **Obstructed for the full sequence of prime cutoffs** | For the ordinary finite Euler products $a_p/q_p$ and every fixed $d>0$, the actual scaled error $q_p^d\lvert G-a_p/q_p\rvert$ has infinite limsup. Exceptional subsequences remain possible. |
| **Proved here from source statements** | Irrationality and the rational period matrix (6.3) imply that the Catalan motive over $\mathbb Q$ is nonsplit and its motivic Galois group has dimension two. |
| **Conditional** | The numerical period conjecture for this motive is equivalent to $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\pi,G)=2$. The specialization to actual complex numbers is open. |
| **Finite certificate** | The six tested degree-two Padé polynomials have rigorously nonzero values. At index 1 the score is at least $2^{37}$, and at index 6 it is at least $2^{1174}$. [Equation, table and remaining obligation](quadratic-pilot.md) |
| **Proved here** | Full row rank of the scaled Padé system modulo an eligible prime prevents a common factor at specialization. Three bordered determinants recover the valuations of the primitive coefficients. [Prime-factor criterion](prime-factors.md) |
| **Finite certificate** | All 197 pairs with $1\le n\le24$ and $3n+2<p\le6n+3$ have full row rank modulo $p$. Four pairs contribute to the primitive leading coefficient. The 591 bordered determinants reproduce every pair. [Prime-factor data](prime-factors.txt) |

## First open obligation

The target is $\mathbb Q$-linear independence of $1,G,G^2$. The next arithmetic question is how quickly the part of the primitive leading coefficient supported on primes $p>6n+3$ grows. At $n=6$ that part already has 560 bits, out of 615 bits for the leading coefficient. At such primes the Taylor coefficients are integral. Equation (2) of the new proof reduces the question to three explicit determinants and their common divisors. A real remainder bound for the same primitive normalization is still needed to exclude degree two or obstruct this family. [Proof and handoff](prime-factors.md) · [Open task #13](https://github.com/alephnan/CatalanTranscendence/issues/13)

## Reproduce

From the checkout root with Python 3.10 or later, run

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/replay.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/prime_factors.py --check
python -B approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/verify_prime_factors.py
~~~

For the original six-quadratic replay, omit `--check` to print the [exact certificate](certificate.txt). The replay reduces Euler products at all 94 odd primes through 499 and cross-checks the two-adic valuation and consecutive jumps. For $1\le n\le6$ it solves the rational Padé equations in both variables, checks the order and nullity, and tests 17 index–prime pairs. Interval Horner arithmetic certifies the values. A second check evaluates the quadratics at endpoints and any enclosed vertex using a finer 96-term interval. These checks concern the finite outputs. The infinite statements have proofs in the linked notes. For a single case, run `python -B prime_factors.py --pair 3 17` from this directory. Its line gives the primitive exponents $(0,0,1)$ for the constant, linear and leading coefficients. The full certificate also gives the primitive residues up to a common nonzero scalar.

## Research record and review

- **Scope.** Provisional ID `PER-proposal-alephnan-20261122-beta-grh`. The submission branch is `research/PER-proposal-alephnan-20261122-beta-grh`. All nine package files are in this directory. Rafael Guevara (@alephnan) requested this investigation. OpenAI Codex prepared the derivations, code and author self-check. The exact model variant and reasoning effort were not exposed. Mathematical admission is pending maintainer review.
- **Coordination.** The starting canonical main was `b0a28361326a78ae8ecac10f5ba6eb902737740c`. Issue #9 and PR #10 address Litsey's prime-index determinant. Issue #11 and PR #12 concern growing Hankel matrices on triangle periods. Our Euler products, motivic dimension calculation and type-I beta-series approximants have different hypotheses and outputs. An earlier project note explicitly suggested studying three periods on a product. This work follows that suggestion. [Prior recommendation at `8ccf1a953243cdf67297e4e575fcfc02934c3d4d`](https://github.com/alephnan/CatalanTranscendence/blob/8ccf1a953243cdf67297e4e575fcfc02934c3d4d/approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/next-steps.md) · [Issue 9](https://github.com/alephnan/CatalanTranscendence/issues/9) · [Issue 11](https://github.com/alephnan/CatalanTranscendence/issues/11) · [PR 12](https://github.com/alephnan/CatalanTranscendence/pull/12)
- **Dependencies.** At the base above, [ENC-0001](../../../enclosures/README.md) gives the rational enclosures at offset zero, and [DET-0001](../../../determinants/README.md) gives the fixed-degree resultant bound. The initial [PER-0001](../../README.md) identifies a rational affine integral for $G$. The dimension calculation uses the external paper's v3 matrix directly. The pinned irrationality proof declaration was inspected. The GRH and irrationality formal-check records are source evidence. This investigation ran its Python checks and used no local Lean replay.
- **Budget and checks.** The investigation on 22 November 2026 had a 60-minute cap. The first tests were the reflected functional equation and the power of two in a reduced Euler product. The first finite calculation stopped at $n=6$. The authorized continuation tested the complete large-prime window through $n=24$ with a separate 60-minute cap. The records were produced with Python 3.12.2 and Git 2.46.0.windows.1. All 16 baseline tests passed and the 3,617-case certificate matched. The contribution replay matched its saved certificate. A separate integer-minor calculation reproduced all six primitive triples in the same authoring session. A second implementation using the original rational system reproduced all 197 prime-local records by 591 determinant calculations modulo $p^2$.
- **Integration proposal.** Add a periods-track entry for the conditional equivalence, the Euler-product obstruction and the primitive-coefficient criterion with its two finite certificates. Credit the original motive and irrationality work as named in the [research note](research.md). The calculations and scoped conclusions are available for review. Priority in the mathematical literature is unverified.
