# How closely the signed determinant's zeros approach Catalan's constant

**Proved here, rung none.** For the signed Löwner determinant
$\Delta_n$ associated with Catalan's constant $G$, the nearest
zero lies below $G$ for all sufficiently large $n$ divisible
by four, at distance $\exp(-(4.320601428\ldots+o(1))n)$.

**Statement and predecessor.** [Theorems 1 and 2](proof.md)
treat the rational polynomial in (3). It has degree $n$
and only real zeros. For each fixed $k$, the nearest $k$ are
eventually simple, all below $G$ and all at that same exponential
scale. [Theorem 4](distribution.md) gives a positive limiting
proportion within $e^{-sn}$ for every $s$ sufficiently close
to the threshold from below. The signed determinant at $G$
has eventual sign $(-1)^{n/4}$. Its decay and log coefficient
length attain the upper estimates (R1) in
[#163](https://github.com/alephnan/CatalanTranscendence/pull/163),
`367daea6635e5a5f8a515489177fc821bbc53aeb`, unreviewed.
All real and complex estimates are proved independently.

**Decision.** For relative stability use (7) with a decay
exponent greater than $4.320601428\ldots$. Further exponential improvements to either
bound in (R1) require a different construction.
[Corollary 3](application.md), **conditional** only on the
odd-prime bound (22) from #163, excludes simultaneous errors
$H^{-107}$ at $G$ and $H^{-188.2}$ at the dyadic Ramanujan
sum for nonzero integer polynomials of degree at most two and
sufficiently large height $H$. The degree of $G$ remains
open. Independent verification of the odd-prime estimate
is the next arithmetic check.

**Challenge and replay.** The signs of individual Cauchy terms
vary. The [swap proof](minors.md) shows that configurations
missing a sign-changing site have exponentially small relative
weight. [Controls](controls.md) certify both closest zeros
at six sizes and check the separate matrix identities.
Using Python 3.14.7, standard library, run

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B identities.py | diff -u identities.txt -
~~~

**Handoff.** Rafael Guevara assigned research toward transcendence.
OpenAI Codex (GPT-6, effort not exposed) wrote and self-checked
this [scope](scope.md) against
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
Both replays, the project verifier and the changed-package
check with historical pins passed. The author checks and a
same-family reading of the proof drafts are advisory. Request scoped
incorporation of the [indexed claims](knowledge.json).
