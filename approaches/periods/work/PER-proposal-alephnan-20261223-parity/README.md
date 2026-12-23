# PER-20261223.parity · Mixed labels at a prescribed cutoff

**Proved here, rung none.** At the diagonal cutoff for Catalan's constant $G=L(2,\chi_{-4})$, either a fixed polynomial eventually governs every short chain or, for arbitrarily large $n$ with $L=n$, one pair mixes all but at most two eligible binary labels and has an odd leading Hankel determinant of order $\lfloor n/2\rfloor+1$.

**What changes.** PER-20261212.power-residues, [equation (17)](../PER-proposal-alephnan-20261212-power-residues/parity.md) at `f205c69000e9ea5cd27875541df472432097297a`, counts residue rows in a union over cutoffs. Here $h=n$, $q=n+1$, $N=2n^2$ are fixed at each size. We count actual integer chains with a cap on each adjacent error. For $D=\operatorname{den}(R_N)>2B$ the fixed branch has exactly $2^t$ eventual chain patterns at $L=n$, where $t$ is the minimal degree. In the other branch a separate longer window reaches $d=2n/3-O(1)$ without a label prescription.

[Definitions, rate check and Theorem 1](proof.md) · [First occurrence of a factor and Theorem 2](comparison.md). Unbounded label indices would meet #193's `UnboundedRows` by rational column rounding. The prescribed $d=n$ of #177 is stronger at a single size.

**Challenge.** Four chain patterns follow for all sufficiently large $n$ and $n\le L\le2n$, conditional on Litsey v7, Theorem 1.1. The span of the two endpoint vectors shows why four alone cannot force mixing. Neither dichotomy uses this input. The first open step is any unbounded lower bound on actual chain pattern counts at $L=n$ along $D>2B$. The fixed branch remains possible in this argument.

**Finite certificate.** One pair per size mixes every eligible label at $n=8,17,34$. [Replay](replay.py) · [Output](output.txt) · [Assignment, checks and sources](scope.md) · [Claim records](knowledge.json).

Rafael Guevara assigned this work. OpenAI Codex prepared and self-checked the package. Request scoped incorporation after review. No unbounded attainment, degree exclusion or status change is claimed.
