# Which degree and height combinations are excluded at Catalan’s constant?

For every nonzero $P\in\mathbb Z[X]$ of degree at most 64 and height $H(P)\le 2^{79}$, the certificate proves $P(G)\ne0$. The quadratic bound is $2^{4094}>10^{1232}$. If the reciprocal $1/G$ is a Salem number, its degree is **at least 130**. At the opposite extreme, explicit height-one polynomials of every degree $n\ge128$ have real roots on both sides of $G$ at distances comparable to $G^n$. These two results quantify which candidates exact enclosures can separate. [Proof and all quantifiers](proof.md)

**Finite certificate.** Each ordinary row gives the stronger bound $|P(G)|>H/S$ for every nonzero integer polynomial of the indicated degree or less and height at most $H$. This includes both signs and nonprimitive polynomials. The last row uses the centered Laurent basis of an even-degree reciprocal polynomial of degree $2e$; there $|P(G)|>G^eH/S$.

| Polynomial family | Degree at most | $\log_2 H$ | $\log_2 S$ | Exact integer basis change |
| --- | ---: | ---: | ---: | --- |
| Ordinary | 2 | 4094 | 12288 | [Degree 2](degree-02.json) |
| Ordinary | 4 | 1635 | 8192 | [Degree 4](degree-04.json) |
| Ordinary | 8 | 565 | 5120 | [Degree 8](degree-08.json) |
| Ordinary | 16 | 237 | 4096 | [Degree 16](degree-16.json) |
| Ordinary | 32 | 119 | 4096 | [Degree 32](degree-32.json) |
| Ordinary | 48 | 98 | 5120 | [Degree 48](degree-48.json) |
| Ordinary | 64 | 79 | 5632 | [Degree 64](degree-64.json) |
| Even reciprocal | 128 | 134 | 9216 | [64 reciprocal pairs](reciprocal-64.json) |

**Consequences.** A hypothetical primitive quadratic minimal polynomial $a(X-G)(X-G')$ with $a>0$ would have $a\max(1,|G'|)>2^{4093}$. A reciprocal minimal polynomial of degree at most 128 would have Mahler measure greater than 909. The reciprocal Salem hypothesis would instead give measure $1/G<2$. Ordinary algebraicity at larger coefficient heights remains **open**. These certificates do not exclude any whole algebraic degree.

**Proved here.** The signed height-one construction gives monic $P_n^\pm$ with $2G^n<|P_n^\pm(G)|<2800G^n$ and $\|P_n^\pm\|_1\le n+1$ for every $n\ge128$. Hence all their coefficient-norm scores decay exponentially for each fixed target degree. The same construction works at algebraic inputs in $(1/2,1)$; the increasing degree incurs a conjugate factor that can already offset that decay. The six finite examples give both signs with exact coefficients and enclosures. In each record the coefficients are $-1$ at 0, $+1$ at the listed ascending exponents, and zero elsewhere. [Two-sided construction](proof.md) · [Exact witness records](frontier.jsonl)

## Arbitrary exponents with two, three or four terms

A second set of bounds applies over every degree. Divide by the lowest monomial so the constant coefficient is a nonzero integer. Its size is unrestricted. With one positive-degree term of coefficient magnitude at most $2^{4096}$, the normalized absolute value is at least $2^{-4110}$. At this height the unique minimizing binomial up to sign has exponent 1877. In particular, if any positive integer power of $G$ is rational, its reduced denominator exceeds $2^{4096}$. With two positive-degree terms of coefficient magnitude at most $2^{64}$, the lower bound is $2^{-164}$. With three such terms of magnitude at most $2^{12}$ the lower bound is $2^{-79}$. [Sparse proof](sparse-powers.md) · [Exact witnesses and counts](sparse-output.txt)

The reciprocal $1/G$ also lies below $10/9$ by ENC-0001. Siegel's least Pisot number, the real root greater than one of $X^3-X-1$, exceeds $5/4$. Thus $1/G$ cannot be a Pisot number in any degree. If $1/G$ were a nonreciprocal algebraic integer, Smyth's measure bound would force the product of the moduli of its other conjugates outside the unit circle to exceed $(5/4)G>9/8$. These are applications of known theorems. [Smyth, Mahler measure of algebraic numbers, inequality (15)](https://www.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf)

## Reproduction and checks

Run from the project root with Python 3.10 or later and the standard library.

~~~sh
python -B scripts/verify.py
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261124-lattice-height/replay.py
~~~

The second command rebuilds the outward moment and power intervals, certifies every rounding, checks the unimodular determinants and all exact Gram lower bounds, and reproduces all six signed examples. It also confirms the original 3,617 sign exclusions by direct interval sums. Negative controls reject ambiguous rounding, a nonunimodular basis and a singular basis. Replacing $G$ by the algebraic control $(\sqrt5-1)/2$ defeats the exclusion as required by the exact relation $X^2+X-1=0$. These are author self-checks. [Saved run](output.txt) · [Verifier](replay.py) · [Exact arithmetic](lattice.py) · [Height-one witness generator](frontier.py)

The optional flag `--witness` prints the first basis row of each matrix as an ordinary primitive polynomial with positive leading coefficient, including its ascending coefficients, degree, height, length, directed dyadic interval and whether it contains zero. The proof of the boxes uses all orthogonalized rows.

The [basis finder](generate.py) regenerates an integer certificate from degree and scale in the table. From this package directory, for example, `python -B generate.py 2 12288 quadratic-rebuilt.json` regenerates the quadratic matrix; `python -B generate.py 64 9216 centered-rebuilt.json --reciprocal` regenerates the centered one. Choose a fresh output path. The floating-point heuristic can select different unimodular matrices on different Python builds. It validates each result by exact arithmetic before writing; the stored matrices require no floating-point computations to check.

The unrestricted sparse check requires a C++17 compiler and GMP development headers. It regenerates both input enclosures, compiles in a temporary directory, checks planted zero and nonzero examples, and compares its exact transcript with the recorded one. Run from the repository root.

~~~sh
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261124-lattice-height/sparse_replay.py
~~~

## Claim review and integration

- **Record.** ENC-proposal-alephnan-20261124-lattice-height, 24 November 2026 UTC. Rafael Guevara directed this coordinated research session with a 400-minute overall budget. An OpenAI Codex worker derived the bounds, wrote the code and performed the author checks. Actual runtime variant and effort were not exposed. The complete write scope is this package, on a separate branch from verified base `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The stopping point was an exact height profile beyond the roadmap target and an explicit obstruction to unbounded-degree inference. The local replay used CPython 3.12.14 and Git 2.56.1.
- **Dependencies.** ENC-0001 at the base, its Euler moment/remainder proof for $k=0$, gives the rigorous input. ENC-0002 gives the height-ten overlap. The project’s #16 research card supplies the ordinary lattice embedding and its small control. DET-0001 supplies the resultant inequality for the increasing-degree comparison. None of the open determinant PRs or speculative identities is a premise. [ENC-0001 and ENC-0002](../../README.md) · [Lattice card](../../../../docs/research-paths/lattice.md) · [DET-0001](../../../determinants/README.md)
- **Credit and scope.** The method uses the classical orthogonalized-lattice lower bound. Integer-relation searches and coefficient-height questions for Catalan's constant predate this project; no priority is claimed. Credit the project’s original enclosure work and #4/#16 for the bounded-height proposal. Proposed registry entry: seven verified ordinary degree-height boxes, a reciprocal height/Mahler-measure exclusion and an all-index height-one test of the growing-degree criterion. Scope requested for mathematical review and validated incorporation. No shared code or registry file changes. [LLL, Section 1](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf) · [Ferguson, Bailey and Arno, Theorem 1](https://www.ams.org/mcom/1999-68-225/S0025-5718-99-00995-3/S0025-5718-99-00995-3.pdf)
- **Next obligation.** At fixed $d$ the shortest graph-lattice length tends to infinity with dyadic precision exactly when no nonzero polynomial of degree at most $d$ vanishes at $G$. One needs arithmetic input forcing that divergence for every $d$, or an exact polynomial identity. Section 3.1 also gives a one-degree alternative using the ordinary polynomial approximation exponent: Schmidt forces exactly the maximal graph growth exponent at any degree below that of a real algebraic input. A rigorously submaximal lower exponent together with unbounded graph minima at just one degree would prove transcendence. The determinant of the Gram matrix gives an explicit ceiling for every finite-scale certificate. [Limiting criterion and precision ceiling](proof.md)
