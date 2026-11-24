# PER-proposal-alephnan-20261123-mahler-pullbacks · A Mahler obstruction for the inverse tangent integral

The inverse tangent integral $T(w)=\sum_{n\ge0}(-1)^n w^{2n+1}/(2n+1)^2$
gives $T(1)=G=L(2,\chi_{-4})$. Changing variables produces a rational
Taylor series $F(z)=T(z/(1-z))$ with $F(1/2)=G$ inside its disk of
convergence. Can a rational change of variable also supply the functional
equation that Mahler's method would need?

**Proved here.** For every nonconstant $R\in\mathbb C(z)$ regular at zero
with $R(0)=0$ and every finite set of distinct positive integers $m$, the
functions $T(R(z^m))$ are algebraically independent over $\mathbb C(z)$,
even after adjoining any finite collection of logarithms of nonzero rational
functions. For each integer $k\ge2$, taking $m=1,k,k^2,\ldots$ rules out
polynomial Mahler equations of every finite order and degree for $T(R(z))$.
This is an **obstructed** family of functional equations. The arithmetic
classification of the numerical value $G$ remains open.
[Proof and hypotheses](proof.md)

## Argument and checks

Analytic continuation around a pair of loops translates each function by a
constant while fixing the coefficients of a proposed relation. The orders
of the zeros and poles of $(1+iR(z^m))/(1-iR(z^m))$ give a matrix of
these translations. The distinct leading Taylor orders at zero force full
column rank, even when many branch points coincide. A polynomial relation
would vanish on every integer combination of independent translations.

**Finite certificate.** The replay compares 160 coefficients of $F$ by two
exact formulas. At $1/2$ the resulting rational interval contains the
96-term ENC-0001 enclosure. A second example has ramification index three at
shared zeros and poles. Exact cyclotomic division for $m=1,2,3,4,6,12$
gives a translation minor with determinant $80\,621\,568$ after dividing
each entry by $2\pi^2 i$. Repeating an exponent would give identical
columns, illustrating why the hypothesis of distinct powers matters.
The paperfolding coefficient check covers $1\le n\le256$. The weighted sum
through 256 with absolute tail bound $1/256$ encloses $4G/3$ as measured
by ENC-0001.
[Exact output](certificate.txt) · [Replay implementation](replay.py)

Run from the repository root with Python 3.10 or later and the standard library.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261123-mahler-pullbacks/replay.py
python -B scripts/verify.py
~~~

## Dependencies and credit

| Input | Scope and verification |
| --- | --- |
| ENC-0001 at the base commit below | Strict rational bounds for the alternating odd-square sum at offset zero, proved in the track notes. Used only for the 96-term comparison. [Enclosure and hypotheses](../../../enclosures/README.md) |
| PER-proposal-alephnan-20261122-beta-grh at `b8664d3a6538f02d2f7ee5cb27e242d9cd367cbc` | Project context. Its special-value discussion identifies $G$ in $\operatorname{Li}_2(i)$. The present proof starts with the defining series. [Earlier analysis](../PER-proposal-alephnan-20261122-beta-grh/research.md) |
| Bell, Coons and Rowland, arXiv:1210.2070v2, eq. (2) and Thm. 1 (Bézivin) | **Source statement checked** for the ordinary linear case of a D-finite complex power series. Hain, arXiv:alg-geom/9202022v2, Prop. 2.2, gives the classical monodromy comparison. Section 1 derives the powered translations directly. [Bell, Coons and Rowland](https://arxiv.org/pdf/1210.2070v2) · [Hain](https://arxiv.org/pdf/alg-geom/9202022v2) |
| Sebbar (2014), Lem. 7.2 and Thm. 7.3, and Mendès France–van der Poorten (1981), Thm. 2 | **Source statements checked** for the regular paperfolding signs indexed from one, their base-two equation, and their generating function at algebraic $0<\lvert\alpha\rvert<1$. Section 3 derives the moment identity by absolute convergence. [Sebbar](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B52/pdf/B52_006.pdf) · [Mendès France and van der Poorten](https://doi.org/10.1017/S0004972700007486) |

## First remaining obligation

The regular paperfolding generating function $U$ does satisfy a Mahler equation,
and $U(1/2)$ is transcendental. Its logarithmic moment is $4G/3$. Section 3
also proves that dividing its coefficients by $n^2$ destroys every polynomial
Mahler equation for the resulting function, in every integer base $k\ge2$.
The corollary covers arbitrary distinct positive powers over the same
logarithmic coefficient fields.

**Open.** An exact identity expressing the moment as $A+B U(1/2)$ for
$A,B\in\mathbb Q$, $B\ne0$, would transfer transcendence to $G$. Every finite
rational affine formula on the dyadic orbit of $1/2$ reduces to this test
when the point-value coefficients sum to a nonzero number. A proposed pair
can first be checked against the rational tail bounds in section 3. The
existence of such a pair is unresolved. [Moment and point-value argument](proof.md#3-what-survives-in-the-paperfolding-representation)

## Contribution record

Rafael Guevara (@alephnan) directed the contribution. OpenAI Codex (GPT-6
family) developed the argument, implementation and authoring-session
self-check on 2026-11-23 UTC. Exact runtime model variant and effort were
not exposed. The base is `a59b9c57f13ff8989510f88c367e0181a1ec88d5`.
Branch `research/PER-proposal-alephnan-20261123-mahler-pullbacks` owns this
directory. The initial overlap check covered canonical main, local worktrees,
open issues #9, #11 and #13, and open PRs. The budget was 60 minutes with
the final 15 reserved for verification and handoff. The stopping condition
was a functional equation, an obstruction for the family, or a precise gap.
[Contribution and submitted revision](https://github.com/alephnan/CatalanTranscendence/pull/22)

The two commands above passed locally with Python 3.14.7 on Linux. The baseline
ran 16 tests, reproduced the 3,617-case ENC-0002 output and checked local
Markdown links. The package replay matched the saved output exactly.
Git 2.55.0 was used for the submission.

**Proposed registry entry and admission.** Record the rational pullback
obstruction and the paperfolding corollary under this provisional ID in the
periods track. Requested admission is archival intake. Independent
mathematical review, stable-ID assignment and any promotion belong to the
maintainer. Credit Rafael for direction, the cited authors for their
results and Codex for the proof and replay in this package.
