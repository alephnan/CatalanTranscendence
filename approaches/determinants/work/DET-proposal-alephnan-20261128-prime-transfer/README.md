# How many roots of the prime-index determinant approach Catalan's constant?

**Result ID** DET-proposal-alephnan-20261128-prime-transfer. This package studies Sean Litsey's actual unshifted determinant at prime indices for $G=L(2,\chi_{-4})$. Its question is how much growth remains in the leading coefficient **after primitive normalization**, and what its roots can tell us about a hypothetical second conjugate. Rafael Guevara directed this 28 November 2026 investigation under [issue #9](https://github.com/alephnan/CatalanTranscendence/issues/9). OpenAI Codex carried out the research and implementation. The runtime variant and effort were not exposed.

## Results for mathematical review

Let $P_p\in\mathbb Z[X]$ be the positive-leading primitive polynomial at index $p$, of degree $53p$ for all sufficiently large primes. Put $q_p=\operatorname{lc}P_p$.

| Status | Result |
| --- | --- |
| **Proved here from the listed inputs** | For all sufficiently large primes there are more than $22p$ complex roots within $e^{-p/10}$ of $G$, more than $15p$ within $e^{-50p}$ and more than $4.66p$ within $e^{-100p}$, counted with multiplicity. On a positive-density set of primes a single irreducible factor has at least 23 distinct complex conjugates in the first disk. |
| **Proved here from the listed inputs** | $\liminf p^{-2}\log q_p>573.29$, and the corresponding lower bound for the primitive Mahler measure exceeds $1245.30$. For Litsey's specific clearing $\lambda_p$ and the full integer content $C_p$, $\liminf p^{-2}\log(\lambda_p/C_p)>888.89$. |
| **Conditional on the exact degree of $G$** | If the degree is two, $\liminf p^{-2}\log q_p>2452.24$. The analogous necessary bounds are $1225.70$ in degree three and $612.42$ in degree four. A strict shortfall on an infinite subsequence would exclude that degree. The lower bound already proved on $q_p$ obstructs using the conservative uniform threshold (7) at degrees five and higher. The measured version of (7) includes additional information. |
| **Finite certificate** | The complete original $58\times58$ and $116\times116$ matrices at $N=1,2$ give primitive polynomials of degrees 53 and 106. All 106 roots at the first prime index are within $2^{-40}$ of $G$, exactly 49 are within $2^{-400}$ and exactly seven are within $2^{-700}$. At these two indices $N^{-2}\log q_N$ is approximately $6651.145$ and $6849.040$, respectively. These values give finite controls for studying the asymptotic estimate. |
| **Open** | Determine the lower limiting exponent of $q_p$ or bound the full signed value at the actual second quadratic conjugate on the same indices. No algebraic degree of $G$ is newly excluded by this package. |

The earlier nearby-root argument located a root at each large prime. The new proof counts roots by averaging the logarithm over the entire small interval around $G$. Its second step applies discriminants and pairwise resultants to the distinct irreducible factors with their true multiplicities. The index-prime reduction bounds how much multiplicity can occur at one root. The resulting leading coefficient and the algebraicity test use the same primitive normalization. [Proof, inequalities (2), (3) and (7)](proof.md)

## Inputs and scope

| Input and revision | Hypotheses and evidence |
| --- | --- |
| Sean Litsey, *An Irrationality Measure for Catalan's Constant*, 2610.00187v7, 8 November 2026 | **Source statement checked.** Theorem 5.1 is uniform on a real interval for the **rational** determinant. Section 8, p. 52, gives $D=6447.4755\ldots$ and $\rho=278.376313578$. Section 3 and (3.5) specify the integer normalization. The proof here uses the weaker explicit $D=6447.47$. [Versioned paper, p. 52](https://hexagonmath.org/pdf/2610.00187v7#page=52) |
| DET-proposal-alephnan-20261123-conjugate-minors, PR #17 at 6c66caf16f1586aa0cc2f39444b4c2717f05b5e0 | **Predecessor statement checked.** Sections 1–3 supply the monomial slope block, lower harmonic rows, scalar and eventual nonzero leading coefficient. The new lower bound keeps separate row denominators for the harmonic number and its divided difference. [Top coefficient](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md) |
| DET-proposal-alephnan-20261124-pencil-roots, PR #34 at e186affaca4462be83d31efeb6f12c6568803697 | **Predecessor statement checked.** Sections 1–2 give the full index-prime reduction of $p^{116p}\Delta_p(Y/p^2)$ and its three irreducible, pairwise nonproportional degree-53 factors in characteristic zero. This controls characteristic-zero multiplicities at every sufficiently large prime. Section 3 supplies the positive-density degree consequence. [Local factorization](../DET-proposal-alephnan-20261124-pencil-roots/proof.md) |
| DET-proposal-alephnan-20261125-prime-norm, PR #63 at a4a3c9d430eb24e580ad58548a143f025f839468 | **Predecessor statement checked.** Equation (1) in the weighted height proof gives the upper rate $911.785862$ for the coefficient length of the rational determinant at the fixed shape. This bound is used on the same polynomial as Theorem 5.1. [Weighted coefficient bound](../DET-proposal-alephnan-20261125-prime-norm/weighted-height.md) |
| DET-0001, ENC-0001 at the canonical base 9563b902a69e74bb37496c33d32a129ca894df1f | **Inherited project proofs.** Integer resultant formula with the leading coefficient of the minimal polynomial, and an outward real enclosure of $G$. The proof of (2) uses the elementary prime number theorem in the form $\log\operatorname{lcm}(1,\ldots,k)\sim k$. [Resultant](../../README.md) · [Enclosure](../../../enclosures/README.md) |
| DET-proposal-signed-conjugate-followup, PR #31 at 8cc0c9f2d2b947b2f32ebc8a65ab0d7ed2729b31, and DET-proposal-alephnan-20261122-conjugate, archived original tree c3730ba4e0a8cc436827fc85b977ac95c40c32d9 | The former reconstructs full **Litsey** moment matrices. The latter supplies the general modular determinant engine, integer Hadamard bound, and outward evaluation arithmetic. The September 48-row design and its separate coefficient archive are predecessors for algorithms. The finite polynomials in the present package use Litsey's 58-row design throughout. [Litsey rational rows](../DET-proposal-signed-conjugate-followup/pencil.py) · [Archived arithmetic](../DET-proposal-alephnan-20261122-conjugate/README.md) |

These archived research statements are inputs pending their applicable scientific review. This submission does not promote them. The product of discriminants and pairwise resultants is an elementary height method. Logarithmic energy in questions about algebraic conjugates has a broader literature, including Pritsker's *Distribution of algebraic numbers*. The application and constants here concern this particular Catalan pencil. [Pritsker](https://arxiv.org/abs/1307.5734)

The branch begins at 9563b902a69e74bb37496c33d32a129ca894df1f, the canonical main verified by the campaign coordinator. At the overlap check, the two open PRs #89 and #90 concerned triangle periods. The only write scope is this directory. The campaign budget is 240 minutes, including verification. The stopping condition for this question was an all-prime bound on root concentration and primitive height, checked on complete matrices, or a precise obstruction.

## Finite records and reproduction

The records store every integer coefficient in ascending powers as signed hexadecimal, the signed rational multiplier from $\Delta_N$ to $P_N$, both exact coefficient norms, the number of CRT primes and the reconstruction bound. The certificate includes an outward rational interval for the signed $P_N(G)$. The historical index $N=1$ checks the base construction, and $p=2$ is a finite prime-index check. Neither is assumed to exceed any threshold in the asymptotic proof. [Base coefficients](polynomial-1.json.gz) · [First prime coefficients](polynomial-2.json.gz) · [Exact certificate](certificate.json)

Run the ordinary checks from the repository root with Python 3.10 or later. The verification here used Windows, CPython 3.12.2 and Git 2.46.0.windows.1.

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261128-prime-transfer/replay.py
~~~

The baseline passed 16 tests, reproduced all 3,617 finite exclusions and resolved 1,678 local Markdown links. The dedicated replay checks the constants with outward rational logarithm bounds, three controls for ordered pair multiplicities, content one, positive sign, exact norms, squarefreeness via reduction, and 12 modular determinants from three rational arguments at each of two fields and two indices. Rouché's theorem counts roots by a single strictly dominant Taylor monomial on each of two circles bracketing the requested circle about $G$. The counts do not rely on floating-point root finding. The enclosure of $G$ can be evaluated at a different precision from the rational Taylor center.

The full reconstruction also ran for both indices. It uses the existing C++17 modular engine. From the root, a compiler providing C++17 can build it with the command below; use the resulting executable path with the Python checker. Windows used MSVC 19.41 and its corresponding compiler options. The CRT stops after its composite modulus exceeds twice the product of integer upper bounds for the Euclidean row norms, which is a coefficient bound by Hadamard and Cauchy's formula. Both signed primitive vectors and both rational multipliers were checked with the commands below.

~~~sh
c++ -O2 -std=c++17 approaches/determinants/work/DET-proposal-alephnan-20261122-conjugate/modular_pencil.cpp -o modular_pencil
python -B approaches/determinants/work/DET-proposal-alephnan-20261128-prime-transfer/rebuild.py --engine ./modular_pencil --index 1
python -B approaches/determinants/work/DET-proposal-alephnan-20261128-prime-transfer/rebuild.py --engine ./modular_pencil --index 2
~~~

## Integration and credit

Requested admission is scoped mathematical validation after review. A proposed registry entry is the all-prime concentration estimate and lower bound on the primitive leading coefficient for the actual Litsey pencil, with the conditional thresholds in degrees two through four. Credit Rafael Guevara for direction, Sean Litsey and OpenAI for the determinant and real estimate, the cited project predecessors for the specific local and height inputs, and OpenAI Codex for these proofs and checks. No formal proof build was performed. The coordinator's adversarial reading and the author's replays belong to the same campaign. A useful independent review is to derive (5) and (6) directly for repeated nonmonic factors and recheck that the absolute and primitive height normalizations agree in (7).
