# Joint trace nonvanishing in the split Catalan matrix

Rafael Guevara assigned the parallel best effort, and the coordinating agent assigned this bounded research round. Fresh canonical main `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`, branch `research/DET-proposal-alephnan-20261212-trace-product`. UTC 07:59–08:59 on 2026-12-12, last fifteen minutes reserved for checks. OpenAI Codex GPT-6, effort not exposed, sole writer of this directory. Local only. Priority reviews await independent readers. Open proposals through #169 checked. Other workers address the signed shift grid with zero negative labels.

**Decision sought.** For a fixed hypothetical $G^2-rG+\sigma=0$ with $r,\sigma\in\mathbb Q$ and $\sigma\ne0$, construct an unbounded trace product contradicting the bounded degree criterion, or prove that all vanishing products force a rank exceeding the available bound. Baselines are the unreviewed real and dual volumes in #151, prime-index differential independence in #152, odd and dyadic projections in #164 and DET-20261212.stable-graph at `07bf3a0df7cd13e8e7e6860fca3ecda2214bab9a`. The latter's implications use shift through $125$, tail zeros and shortness. With its explicit additional divisibility assumptions (S5), the common dimension of concatenated $U,V$ is at most nine over all labels and five through label $\lfloor N/10\rfloor$. For sublinear prefixes the nonvanishing test needs $S_J=V_J=0$ and $Q_J\ne0$ at log norm $167.66N$ with $r\ne\theta$. A first test is whether the many product relations on these reduced axes force an impossible rank on the actual matrix. Stop locally if one only recovers existing conditional criteria.

## Selection, comparison and provenance

The assignment reached a different rank restriction. The exact $S_J=V_J=0$ idea stated at the outset is blocked in the suggested range even without $F(G)=0$, by the calculation at the end of [proof §1](proof.md). The retained test allows $V_J\ne0$. It turns the nonlinear height constraint on a conjugate pair into a fourth short quadratic relation where the direct count proves three.

All repository comparisons below are unreviewed for this use. No prior claim is a premise. In particular, we do not establish the existence of any arrays violating the asserted necessary conditions. The [theorem](proof.md) takes the size and divisibility conditions (3) as explicit hypotheses.

* The [prefix-trace manuscript](../DET-proposal-alephnan-20261212-prefix-trace/proof.md), DET-20261212.prefix-trace, archived at `7a846049abc4ad4f4d36fe8134addea77c2362ca`, (3)–(6), gives particular hypotheses on coordinates from the mixed-moment pencil of size $58N$. Its [symmetric argument](../DET-proposal-alephnan-20261212-prefix-trace/tensors.md) gives (T1) at log radius $79.1N$, with codimension at most eleven, and the implication (T2) under a quadratic equation. The [height calculation](../DET-proposal-alephnan-20261212-prefix-trace/heights.md) concerns the first wedge. We use the ordinary monomial coefficients. For symmetric matrices their off-diagonal entries contribute twice to the monomials and to the entrywise norm. Conversely an integral form may be doubled to use integral symmetric matrices. This costs a factor two in the norm, so any fixed strict slack in the radius suffices when converting conventions.
* The [simultaneous prime-divisor manuscript](../DET-proposal-alephnan-20261212-stable-graph/relations.md), DET-20261212.stable-graph, #170, §§1,3–4, motivates the constants in (3). For sublinear prefixes the proposed odd product there has log rate $\gamma+5+28.5$ with $\gamma=86811680099425273/3071425569111900$ and the dyadic rate is $31.75\log 2$. The intended comparison is with integral pairs preserving the stipulated shifts, using only permitted labels, with real error at most $\exp(-N/16)$, second-vector size at most $\exp(418N)$, and the additional profile (S5). The test applies to any construction realizing (3). The direct counting argument at this normalization gives codimension at most seven at log radius $143.8N$. The fourth relation under the real quadratic hypothesis lowers this to six, even at $r=2\theta$. Section 5 of the nonzero coefficient proof also checks that arbitrary irrational real targets admit four slots avoiding the common linear relations under the arithmetic hypotheses, without the matrix equations.
* The [short-orbits manuscript](https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md), DET-20261212.short-orbits, #152, §1, motivates using many pairs together. Its independent tests concern the full opposite vector space, and the new codimension bound concerns products of retained coordinates.
* **Source statement checked.** For the height convention we use [Sutherland, MIT 18.785, Fall 2016, Lecture 10, Theorem 10.7 and Remark 10.8, pages 2–3](https://math.mit.edu/classes/18.785/2016fa/LectureNotes10.pdf#page=2) for the unique extension of the $p$-adic absolute value of $\mathbb Q_p$ to its algebraic closure. The product formula used here follows by taking the rational norm as in proof §2. No external quantitative height or geometry-of-numbers bound is assumed.

## Replay and challenges

With Python 3.10+ and standard library only, from here run

```sh
python3 -B replay.py | diff -u output.txt -
```

The rate checks use rational intervals for $\log x=2\sum_{j\ge0}t^{2j+1}/(2j+1)$ with $t=(x-1)/(x+1)$ and a geometric upper bound on the tail. Only the printed decimal approximations use floating point. The column headed `nonzero` gives $7b_0-2B+d+e$ for the finite model rates with $b_0=107.45$. The column headed `real` gives $7b_2-836-d$ with $b_2=128.26$ for the argument without a quadratic hypothesis. The final columns apply primitive scaling to the resulting form for the decay and height rates in nonzero §4.

For (14) the script also tests 169 integral input pairs using the symmetric tensor norm with weight two on off-diagonal monomials. In this norm the squared volume of the three columns equals twice the cube of the input squared area, consistent with the bounded factor in the ordinary monomial norm.

For the upper and lower bounds on the shortest linear relation the script uses $p+q\sqrt2=(1+\sqrt2)^j$ and the preceding power as a unimodular input pair. It takes the first $q$ reaching the dyadically rounded scale in (19) and a similarly rounded input cap. With $\theta=1/2$ and the model odd divisor it reduces a two-dimensional lattice basis by integer subtraction and verifies the coefficient bounds of (19), the local divisibilities, independence and the displayed relation of norm $k+1$ at $N=2,5,9$. The input real errors are bounded by $2/q$ from the two Pell norms. At each of these three sizes the script also evaluates the explicit form
$$
       P(z)=\operatorname{Norm}_{\mathbb Q(\sqrt2)/\mathbb Q}
       \big((v_2-\sqrt 2 u_2) z_1-(v_1-\sqrt2 u_1)(z_3-f z_2)\big)
$$
for $(u_i,v_i)=J w_i$. It verifies log norm below $107.45N$, $S=0$ at $r=0$, $Q>0$, $D_N^2\mid W$ and $W=-2Q$. This controls precisely the distinction between the coefficient and the value at the real target.

The determinant of twice the symmetric matrix in [secant §1](secant.md) is verified on a five-point grid in each variable by the degree-four bound. The lower shear is checked on three points in each coordinate and seven shear parameters, sufficient for degrees two and six respectively. Reversal gives the other shear by symmetry.

For a direct check of the local secant estimate, take $250$ integral nonsingular matrices $T$ at each of $3,5,7,11,13$ using the seeded samples in the script. They include nonunit determinants and parameter pairs $(1,a),(1,c)$ with $c-a$ a power of that prime. Let $d_T=\det T$, and let $Z_0$ be the norm of the three-row minors of the equations $q(\operatorname{adj}(T)z)$. Replacing $T$ by $d_T^{-1/4}T$ in the local argument replaces the unnormalized ratio $R_*$ by $|d_T|^{-1/2}R_*$ and gives $Z=|d_T|^{-9/2}Z_0$. Thus the inequality to test is $R_* |d_T|^{22}\le Z_0^5$, checked exactly by valuations. These samples check the algebra at odd primes only.

An example for [elimination §4](elimination.md) uses the four-dimensional affine quotient with $X(X-t)=Y(Y-1)=0$ and multiplication by $tX-2Y+\epsilon$. The fifteen-row determinant equals up to sign
$$
                   \epsilon(\epsilon-2)(\epsilon+t^2)(\epsilon+t^2-2).
$$
It is checked on eleven values of $t$ and five of $\epsilon$, sufficient since at most ten columns contain $t$ and four contain $\epsilon$. The persistent zero and the extra zero at $t^2=2$ test the case where taking the constant term alone fails. These checks do not certify the elimination argument or establish nonvanishing of the error in any unbounded family.

The checkout was advanced by fast-forward to canonical `e6a0a3242e03910742a0dd3df1ef028d42a89873` before verification. Proposal #170 and the newly archived comparisons were checked for scope. The odd volumes in #169 concern a different matrix on the nonnegative labels. Its pairing divisor does not enter the four-coordinate calculation. The author-team checks are self-checks using CPython 3.14.7. Independent mathematical review and Rafael Guevara's decision remain open. No claim of historical priority is made.
