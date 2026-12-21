# Direct separation at the Catalan series

## Separation and quantifiers

The existing [power-residue route](../PER-proposal-alephnan-20261212-power-residues/proof.md) has an exact threshold. For a fixed integer polynomial $P$ the error must satisfy $E\|P\|_1<1$, the degree must reach $\deg P$, and the modulus must not divide the leading coefficient. There is no new approximating family. The following proof gives the threshold with the actual row error, without a growth-rate substitution.

Fix $x,b,E\in\mathbb R$, $d,q\in\mathbb N$ and $a_i=q k_i+[i=d]$ for integers $k_i$. Suppose $|a_i-b x^i|\le E$ through index $d$, including zero. For $P=\sum_{i=0}^t p_i X^i$ with $t\le d$, put $s=d-t$. The integer
$$
 z=\sum_{i=0}^t p_i a_{s+i}=q\sum_{i=0}^t p_i k_{s+i}+p_t
$$
cannot vanish if $q\nmid p_t$. Subtracting $b x^s P(x)$ from $z$ and bounding each summand proves
$$
 1\le |b x^s P(x)|+E\sum_{i=0}^t|p_i|.
$$

[PowerResidues.separation](Residues.lean) makes the shift explicit. `exclude_zero` gives the finite implication. `modulus_control` proves that $x=1/2$, $d=1$, $q=b=2$, $a=(2,1)$ and $E=0$ admit the relation $2X-1$. Here the leading coefficient is zero modulo two.

For every $D,Q\in\mathbb N$ and $E>0$, ask for **one** row with $d\ge D$ and $q>Q$ at that accuracy. Given a hypothetical nonzero integer relation, choose $D$ equal to its degree, $Q$ equal to the absolute leading coefficient and $E$ small enough for the strict threshold. This contradicts the relation. Mathlib's fraction-field theorem clears a rational relation. `catalan_of_rows` applies the implication to

```lean
Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
```

Its parameter `UnboundedRows` is open in this arithmetic construction. We do not invoke an existing transcendence proof to satisfy it. The formal proof covers the forward obstruction. It does not use or establish the converse of #177, its lattice estimates, the WZ recurrence or any rate of attainment. Even unbounded degree-two rows, with arbitrarily large moduli and arbitrarily small errors together, would exclude only relations through degree two by this application.

## The finite check

Use the vectors $a$ from the [thirteen controls](../PER-proposal-alephnan-20261212-power-residues/controls.md) in #177 at `f205c69000e9ea5cd27875541df472432097297a`, with $b=a_0$, $q=h+1$. Those controls compare with rational WZ endpoints $R_N$. The [new computation](replay.py) tests the **same integers** at two independent rational bounds for $G$. It does not use the value of $R_N$, the basis or its reduction quality.

Use [ENC-0001](../../../enclosures/README.md) with shift zero. Its two recurrences give $J_0=1$, $J_j/J_{j-1}=2j/(2j+1)$ and $I_j/J_j=\sum_{r=0}^j 1/(2r+1)$. With $m=1536$ and $S=\sum_{j<m} I_j/2^{j+1}$ take
$$
 L=S+I_m/2^{m+1},\qquad U=S+I_m/2^m .
$$
The positive remainder in the integral for the original alternating series gives $0<L<G<U<1$. The code uses exact rational operations. At both $y=L,U$ it verifies the congruences and $|a_i-b y^i|\le\epsilon/2$ through $d$, using $\epsilon=(h+1)^3F_h$ from [the original normalization](../PER-proposal-alephnan-20261212-power-residues/lattice.md). It also finds the largest integer $k$ with both endpoint errors at most $2^{-k}$ for every coordinate. These are separate upper bounds. The [table](output.txt) records $k$ for each vector.

Since $L^i\le G^i\le U^i$, the corresponding affine error remains between its endpoint values even when $b<0$. This is `row_of_endpoints`. In particular the actual row with $d=10$, $q=11$, $b<0$ meets $E=2^{-76}$ and the row with $d=2$, $q=65$ meets $E=2^{-472}$. These finite inputs exercise the formal inequality. They do not constitute a new polynomial search or an all-height degree exclusion. Changing the last entry by one must fail its residue. Changing it by $q$ keeps the residue and must fail accuracy.

## Comparison with current routes

I used [NEXT.md](../../../../NEXT.md), the [claim index](../../../../docs/knowledge/README.md), [review ledger](../../../../docs/reviews/INDEX.md) and [December 12 intake](../../../../docs/reviews/2026-12-12-open-prs.md). This is an assessment of which hypotheses a proof for $G$ still needs. It does not promote the manuscripts or depend on their unreviewed conclusions.

* **Resultants and enclosures.** [DET-0001](../../../determinants/README.md) gives a positive lower bound on $|P(G)|\|P\|_1^{t-1}$ at fixed auxiliary degree if $G$ has degree $t$ and $P(G)\ne0$. To contradict it, one needs nonvanishing and scores approaching zero for each target degree, or a separate payment for growing auxiliary degree. DET-0002 blocks the stated diagonal modification already at $t=2$. ENC-0001 and DET-0001 received cross-family reviews in #123, with Rafael’s admission pending. The [lattice certificates](../../../enclosures/work/ENC-proposal-alephnan-20261124-lattice-height/README.md) have finite height caps even at degree two. These arguments use integration, integer arithmetic and elimination, without a polylogarithm comparison.
* **Power residues.** The diagonal Markov–Wilf–Zeilberger construction in [#177](../PER-proposal-alephnan-20261212-power-residues/endpoints.md) begins with the actual alternating series. It is the all-degree arithmetic route tested here. Its direct modular pairing bypasses conjugate estimates and has the exact unbounded requirement above. The archived input passed advisory checks. No unbounded sequence follows from that review.
* **Determinant manuscripts.** The proposed M1 bounds in #182, #184 and [#187](../../../determinants/work/DET-proposal-alephnan-20261212-laurent-poles/m1/proof.md) concern rational approximation. The last gives the proposed upper bound $64125792/695983$ on the irrationality exponent. [#185](../../../determinants/work/DET-proposal-alephnan-20261212-all-slopes/proof.md) and [#187's uniform estimate](../../../determinants/work/DET-proposal-alephnan-20261212-laurent-poles/m2/proof.md) target M2, linear independence of $1,\pi^2,G$. Their displayed determinant inputs use moments, local clearing and volume estimates. #185’s fixed-slope proof separately imports the M0 result at slope zero. I have not audited every dependency of that released result. Even full M2 would allow an algebraic irrational $G$.
* **Trace and two-place tests.** The December 12 review records #178–181 and #183 as partial trace, support and nonvanishing estimates. They still need a common pairing for the actual quadratic candidate with size, trace, nonzero evaluation and simultaneous errors. [#188](../../../determinants/work/DET-proposal-alephnan-20261212-hankel-charts/proof.md) proposes the dyadic exponent $1.995$ at ordinary error at most one for a joint estimate on $G$ and a second, 2-adic value. This does not exclude all quadratics. These are arithmetic tests in the scopes cited, with no claim of independent validation of the entire manuscripts.
* **Period formulas.** The affine [PER-0001 identity](../../README.md) transfers the question to an integral, leaving that integral's transcendence unresolved. The [single-outer construction](../PER-proposal-alephnan-20261212-single-outer/proof.md) uses dilogarithm identities directly. So do the #190 velocity approach and [Karthigeyan’s series proof](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Series.lean) used in #192. The latter explicitly proves the difference of the dilogarithm at $i,-i$ equals $2iG$. The new arithmetic proof imports none of them.

### Bounded check of #185

The [unfiltered calculation](../../../determinants/work/DET-proposal-alephnan-20261212-all-slopes/raw.md) works on the full matrix before deletions. Its two residue intervals have equal length $9N$ and their starting points differ by $65N$. For $p>10N$ their difference takes the values $1,-1$ exactly $m$ times each, with $m$ the smaller of $9N,p-9N$ and the circular separation of the starts. The three positive-part sums in (U2) are consequently $p+m,2m,m$. Annihilating all unfiltered columns annihilates every filtered difference.

For the allowed deletion of $e\le6$ first-component rows and $e$ moment columns, [the clearing argument (A2)](../../../determinants/work/DET-proposal-alephnan-20261212-all-slopes/arithmetic.md) loses at most $e$ in each saving. The loss $2(n-e)-(c-e)_+-(\nu-e)_+$ is at most $2n-c-\nu$. Every contact column survives, so [the physical substitution and coefficient extraction in §6](../../../determinants/work/DET-proposal-alephnan-20261212-all-slopes/matrix.md) use the same deletion pattern. The rate script reproduced the $0.00036344$ plain margin. This checks compatibility of the index sets and the numerical calculation. The all-index rank, prime reductions and four-point volume estimate still need independent review.

## Reproduction

From the repository root, with Python 3.10+ and its standard library, run

```sh
set -eo pipefail
source_pkg=approaches/periods/work/PER-proposal-alephnan-20261212-power-residues
pkg=approaches/periods/work/PER-proposal-alephnan-20261221-residue-separation
python3 -B "$source_pkg/replay.py" --details | python3 -B "$source_pkg/verify_witness.py"
python3 -B "$source_pkg/replay.py" --details | python3 -B "$pkg/replay.py" --check
(cd approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes && python3 -B replay.py | diff -u output.txt -)
```

For Lean use the official Lean 4.34.1 Linux toolchain and the Mathlib checkout at [d13f23b723b8a846827a245b89c10fc7d3f11612](https://github.com/leanprover-community/mathlib4/commit/d13f23b723b8a846827a245b89c10fc7d3f11612) with its locked dependencies. In a prepared environment with Lean’s binaries on PATH and only the Mathlib and dependency library directories on LEAN_PATH, use

```sh
out=$(mktemp -d)
lean -j2 -s65536 -R "$pkg" -o "$out/Residues.olean" "$pkg/Residues.lean"
LEAN_PATH="$out:$LEAN_PATH" leanchecker -v Residues
```

The [receipt](receipt.txt) gives the actual environment and outputs. Lean checked the implication and finite inequality. The interval arithmetic was executed separately in Python. No claim is made of a kernel check of the Python data, a full Mathlib replay for this module or a closed arithmetic proof of transcendence.
