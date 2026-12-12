# DET-proposal-alephnan-20261212-trigamma · Two-pole Löwner minors

**Proved here, target M2, rung none.** For differences of rational trigamma values, including $8G+5\pi^2/6$, the [rate theorem](proof.md) classifies exactly which two-pole Löwner minors pass the primitive integer test.

**Statement and predecessor.** Fix $0<a<b\le1$ rational. Use (1) for $T(a)-T(b)$ with independent nonnegative integer shifts $o(n)$ and any independent omissions leaving square size $n-o(n)$. All physical minors are nonzero. Their decay is $\tfrac92\log2$ on the $n^2$ scale. The primitive cost is the explicit mean (2). It is strictly smaller precisely for denominator pairs $\{1,h\}$ with $2\le h\le5$ and $\{2,3\}$. Sean Litsey's [moving poles, v1, Theorem 1.3(i)](https://hexagonmath.org/pdf/2612.00901v1) already gives stronger conclusions at $G\pm5\pi^2/48$. His constructions and [#128](https://github.com/alephnan/CatalanTranscendence/pull/128) use other shapes. See §1 for revisions and scope.

**Decision changed.** The primitive gap is negative for $G$ and for $G\pm\pi^2/16$ in this entire family. Stop varying sublinear omissions or nonnegative sublinear shifts to reach these targets. A different class, for example a third pole, needs its own real decay and primitive cost.

**Dependencies and evidence.** The [energy computation](energy.md) and [arithmetic proof](arithmetic.md) import no repository theorem. The classical prime number theorem in fixed progressions is cited in the latter's §4. Run `python3 -B replay.py` here to reproduce [finite.txt](finite.txt) or add `--details` for exact primitive records. Python 3.14.7, standard library, about four seconds.

Both replay modes ran. All 15 detailed records matched the saved hashes. At repository root `python3 -B scripts/verify.py` and `python3 -B scripts/knowledge.py check --base origin/main --pins` passed against the base below.

**Challenge and limit.** All three finite margins at $1/4,1/2$ are positive while their limit is negative. Self-checks covered those cases, independent omissions, interpolation, singular endpoints and large prime blocks. A second same-family agent read the proofs in draft. Both checks are advisory. No independent review or new M2 line is claimed.

**Provenance and handoff.** Rafael Guevara (@alephnan) requested research toward transcendence. Codex (GPT-6, effort not exposed) wrote this package only, based on `fe3b5abcf1024f6a8de7fff023a392ad07505226`. Request scoped incorporation of the [indexed claims](knowledge.json).
