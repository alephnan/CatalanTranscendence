# Can a fixed $G$-function interpolate rational translates of Catalan's constant?

For every nonconstant convergent $H\in\mathbb Q\{t\}$, only finitely many positive integers $n$ admit an odd positive integer $b$ such that

$$
H(1/n)=T(b),\qquad T(b)=\sum_{k\ge0}\frac{(-1)^k}{(b+2k)^2}.
$$

The cutoff is arbitrary, even on a sparse subsequence. Each such $T(b)$ is a signed rational translate of the actual $G=L(2,\chi_{-4})$. A single transcendental rational-coefficient $G$-function attaining infinitely many of these values would have excluded every finite algebraic degree for $G$ by Chudnovsky specialization. The finite-intersection theorem obstructs that proposal.

| Proven scope, submitted for review | Argument |
| --- | --- |
| Arbitrary integer cutoffs against reciprocal integers | The naturally centered squared cutoff has a rational Laurent expansion with an integer value. Its polynomial part must agree exactly at sufficiently late hypothetical matches. The divergent Euler series prevents this. For a fixed germ vanishing at zero with positive leading term, an explicit exponent gives a uniform power-law lower bound on every error. [Proof and a sharp example](arithmetic.md) |
| Arbitrary bounded-degree algebraic arguments approaching zero | The height of an argument matching an integer cutoff must eventually exceed every fixed power of its inverse magnitude. The argument applies to any one-index full divergent expansion with coefficients in a fixed number field. For reduced positive rational $a/q\to0$, there are only finitely many matches with $q\ge a^{1+\epsilon}$ for each $\epsilon>0$. [Auxiliary-polynomial proof](heights.md) |
| Finite families of periodic tails, arbitrary rational combinations and finite derivatives | The matrix of discrete residues at each shift orbit and pole order gives the exact transcendence degree over all formal series of Gevrey order strictly below one. Every eliminated variable is an explicit rational combination of the others and the cutoff. Every remaining rational expression depending on a tail has exact Gevrey order one. [Statement and proof](profiles.md) |
| Tails at distinct polynomial growth rates | With one common convergent coordinate at each degree, the smallest surviving degree $d$ gives exact Gevrey order $1/d$. This includes several actual samples $T(n^{d_i})\in\mathbb Q(G)$ simultaneously for odd $n$. [Change of variable and scales](scales.md) |
| P-recursive samples and algebraic equations with P-recursive coefficients | A nonrational convergent Puiseux germ matches a scalar order-$d$ sequence at most $d$ times in each sufficiently late window of any fixed length. For transcendental $G$-functions the same bound holds for polynomial equations in the sample whose coefficient sequences have common recurrence-state dimension $d$, excluding identically zero specialized equations. Full Puiseux asymptotics with at least one nonzero coefficient expansion exclude every infinite matching subsequence. [Proof by continuation and shift independence](sampling.md) |

No algebraic degree for $G$ is excluded by these functional and sampling statements.

### Record, dependencies and prior work

- **Assignment.** PER-proposal-alephnan-20261125-tail-interpolation, periods track, 2026-11-25 UTC. Rafael Guevara (@alephnan) directed the project. OpenAI Codex agents supplied the initial convergent-germ obstruction, the strengthened proofs, the literature check and the finite replay. Exact backend and reasoning-effort identifiers were not exposed. Base commit **5bdc0efbb852d3d81a47e25972f5e19c8a44a577**. The existing assignment reserves this one directory on its matching research branch, with a 100-minute foreground cap. The submitted head and upstream overlap check are recorded in the PR.
- **Repository comparison.** At that base, ENC-0001 provides integral enclosures for shifted tails. DET-proposal-alephnan-20261122-fixed-shifts, §3, already gives the centered Laplace integral, a full rational expansion, formal transcendence over $\mathbb Q(z)$ and applications to fixed finite shifts. Its height theorem is unnecessary for the proofs here. The present package rederives its analytic starting point and treats arbitrary integer reindexing, heights of independently sampled arguments, larger coefficient fields and more general sequences. [ENC-0001](../../../enclosures/README.md) · [Fixed shifts at the pinned base](../../../determinants/work/DET-proposal-alephnan-20261122-fixed-shifts/proof.md)
- **Source statements checked.** Calegari–Dimitrov–Tang, Theorem 15.1.3, states Chudnovsky's specialization theorem for rational-coefficient $G$-functions linearly independent over $\mathbb Q(t)$ at all sufficiently large reciprocal integers. This paper's main scalar theorem concerns $\chi_{-3}$. We invoke only the specialization statement and its varying-numerator discussion in Remark 15.1.5. [Author manuscript, §15.1](https://math.uchicago.edu/~fcale/papers/L2chi.pdf#page=190)
- **Analytic and difference-algebraic priority.** Hu–Kim, Theorem 3.1, gives the alternating Hurwitz zeta expansion at infinity, including the uncentered Catalan tail on substituting $s=2$, $q=b/2$ and multiplying by $1/4$. Chen–Singer, Proposition 2.3, gives the discrete-residue characterization of rational summability. Hardouin–Singer, Corollary 3.2, connects differential dependence of actual meromorphic solutions of additive shift equations to rational coboundaries over a periodic-function base. Our formal field consists of subunit-Gevrey Laurent series and the proof given here establishes the needed field statement directly. These credits do not constitute a claim of publication priority. [Hu–Kim, arXiv:2103.15528v6](https://arxiv.org/pdf/2103.15528v6#page=7) · [Chen–Singer, 2014](https://singer.math.ncsu.edu/papers/JofA%20article.pdf) · [Hardouin–Singer](https://arxiv.org/pdf/0801.1493#page=9)
- **Regular singularity.** The André–Chudnovsky–Katz theorem gives global regular singularity for the minimal operator of a Siegel $G$-function over $\overline{\mathbb Q}$. Only that consequence is imported in the holonomic-sampling proof. [André, 2000, pp. 718–719](https://annals.math.princeton.edu/2000/151-2/p05) · [Lepetit, Theorem 5, explicit formulation](https://arxiv.org/pdf/2109.10239v1#page=5)

### Reproduction and self-check

From the repository root, using the Python standard library:

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261125-tail-interpolation/replay.py --check
python -B scripts/verify.py
~~~

The [exact replay](replay.py) and its [recorded output](output.txt) verify the two Laplace normalizations and the alternating shift through order 32, a sharp separation exponent, three small-cutoff enclosures, and the integer inequalities covering the remaining odd cutoffs for $H(t)=t/2$. They also check eight periodic profiles, all 243 specified ternary combinations, an exponential-polynomial rank, three explicit auxiliary polynomials and 44 arbitrary offset patterns in a recurrence. These are finite checks on the proof and examples. The infinite claims rest on the arguments linked above. CPython 3.12.14 and Git 2.56.1 were used. The baseline passed 16 tests, reproduced the 3,617-case certificate and resolved 1,158 local Markdown links. The checks are author-side. Independent mathematical review is pending.

**Verdict and next obligation.** The scalar question remains open. One surviving Chudnovsky route uses varying rational arguments satisfying the published stretched-exponential smallness condition while $\log(q/a)=o(\log q)$. The scale $\log(q/a)\asymp(\log q)^{2/3}$ lies in this intersection. The next falsifiable step is an exact specialization identity there, or an effective order-of-vanishing and coefficient bound strong enough for auxiliary degrees increasing with $q$. [Precise height gap](heights.md)

**Proposed integration.** Record the arbitrary-cutoff finiteness and sharp example, the bounded-degree height obstruction, the discrete-residue classification with distinct growth scales and the holonomic sampling bound under the provisional PER ID. Requested admission is scoped incorporation after independent proof review. Shared primitives and the registry remain with the maintainer.
