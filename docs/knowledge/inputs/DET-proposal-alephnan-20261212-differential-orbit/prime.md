# The residual operator on both spaces

This is the simultaneous reduction of [the shift proof, §§2–3][shift] at 13ae1b61a474d070f05f02c0ae4c8377368e9f2a (unreviewed), reproduced for [the differential rank estimate](rank.md). It gives a set of primes of natural density at least $53^{-3}$ among primes with the following properties at $N=p$.

* The matrix $p^2 B$ is invertible over $\mathbb Z_p$, and $R=-(p^2 B)^{-1}A$ is integral of rank $53p$ over both $\mathbb Q_p$ and $\mathbb F_p$.
* The reduction of $R$ is diagonalizable over an algebraic closure, with at most $160$ distinct eigenvalues. The nonzero ones have degree $53$ over $\mathbb F_p$. The same holds for the transpose. For any extension of degree at most $52$ the residue field cannot contain a nonzero eigenvalue.

## 1. Three smaller matrices

Work first modulo $p>312$, writing $d=(p-1)/2$, $\epsilon=(-1)^d$ and $E=(1-t^2)^d$ as in [the arithmetic proof, §3](arithmetic.md). In this section $t$ is the row variable. The split row pairs have the form
$$
 P=t^{22p}(1-t^p)^3 U,\qquad
 D=t^{22p}(1-t^p)^3 V,\qquad \deg U,\deg V<53p.
$$
Extract the residue classes
$$
 tEU=\sum_{l=0}^{p-1} t^l W_l(t^p),\qquad
 V=\sum_{l=0}^{p-1} t^l Z_l(t^p).
$$
Then $(W_l,Z_l)$ belongs to the $59$-dimensional space
$$
 \mathcal H=\{(W,Z):\deg W\le53,\ \deg Z\le52,\
 Z\equiv W/\sqrt{1-y^2}\pmod{y^{48}}\}.
$$
This follows from the contact after multiplication by $E\sqrt{1-t^2}=\sqrt{1-t^{2p}}$. Conversely such a list comes from a split row exactly when $tE$ divides the first sum. Indeed division gives $\deg U<53p$ and the contact and support then follow, including the vanishing of $V(0)$.

For $e=0,1,-1$ let $b_e(W,Z)=W(e)$. The divisibility is equivalent to the following conditions on the $p$-vectors $(b_e(W_l,Z_l))_l$. Denote the subspaces they prescribe by $C_e$.

* For $e=0$, component $l=0$ vanishes.
* For $e=1,-1$, the polynomial with these $p$ coefficients is divisible by $(t-e)^d$. In fact $t^p-e=(t-e)^p$.

Their ordinary annihilators $L_e=C_e^\perp$ form a direct sum of the entire column space $\mathbb F_p^p$. To see this, the three tests together on a scalar polynomial of degree $<p$ are its value at zero and its Taylor coefficients of orders $<d$ at $1,-1$. Their common kernel is zero by the degree of $tE$. Thus the dimensions of $L_0,L_1,L_{-1}$ are $1,d,d$ and they span directly. Choose a basis of fine column vectors adapted to this splitting, and the dual basis of fine row vectors. A row basis vector dual to an $L_e$ vector is in $C_f$ for every $f\ne e$. Consequently in this row basis the constraint on each coarse pair is precisely $b_e=0$, independently for every basis vector dual to $L_e$. This last assertion also follows by testing the $p$-vector of values against each basis vector of $L_e$ in turn.

For a rational array $T$ put
$$
 F_j(T;i)=\sum_{a,b=0}^3(-1)^{a+b}\binom3a\binom3b T(i+a,9+j+b).
$$
Let $T_A(i,j)=4c_{i-j}$, where $c_a=0$ unless $a$ is nonnegative and even. On the space $\mathcal H$ over $\mathbb Q$ define two maps with $58$ output columns, $0\le j<58$, by
$$
 \begin{aligned}
 \mathcal B_j&=\sum_i W_i F_j(M^0;21+i)
       -\tfrac32\sum_i Z_i F_j(Z^0;22+i),\\
 \mathcal A_j&=\sum_i W_i F_j(T_A;21+i),
 \end{aligned}\tag{S3}
$$
where $W_i,Z_i$ now denote coefficients of one pair. Formulas (P5)–(P6) apply to the coefficients of $y^{22}(1-y)^3 W$ and $y^{22}(1-y)^3 Z$. Its shift by one in the first term gives the index $21$. The column filter at order $3p$ acts as $(1-s^p)^3$ modulo $p$. Thus reordering by fine index $l$ gives these same maps for each $l$, with a factor $\epsilon$ on $\mathcal A$. By the preceding dual bases, $p^2 B$ and $A$ reduce, by **the same** left and right changes, to the simultaneous direct sum of
$$
                 B_e=\mathcal B|_{\ker b_e},\qquad
                 \epsilon A_e=\epsilon\mathcal A|_{\ker b_e}
 \tag{S4}
$$
with multiplicities $1,d,d$. Here each restriction is a matrix with its rows indexed by any basis of $\ker b_e$. To see explicitly why this is a simultaneous change, the maps in (S3) are identical on every fine index, so applying the dual fine changes to the two sides preserves their componentwise pairing.

## 2. The prime set and the operator

In coordinates $W_0,\ldots,W_{53}, Z_{48},\ldots,Z_{52}$ let
$$
 D_e(X)=\det[\,\mathcal B+X\mathcal A\ \ b_e\,].
$$
The appended evaluation column makes $D_e$ a nonzero scalar multiple of $\det(B_e+XA_e)$ in any fixed rational basis of the restriction. Its degree is at most $53$, since the slope part on the restriction depends only on the $53$-dimensional space of $W$ with $W(e)=0$.

**Finite certificate.** The [replay](replay.py) gives the following results, with all coefficients in [the output](output.txt) in ascending order in the stated finite fields.

| $e$ | witness $q$ | constant | degree-53 coefficient | field roots | $X^{q^{53}}\bmod D_e$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $0$ | $673$ | $622$ | $555$ | 0 | $X$ |
| $1$ | $577$ | $491$ | $297$ | 0 | $X$ |
| $-1$ | $421$ | $102$ | $96$ | 0 | $X$ |

The test uses interpolation at $0,\ldots,53$, with two extra values at $-1,101$. All denominators are units at the witness prime. The last column implies that every factor degree divides $53$ and all factors occur simply. The field-root test and the degree give irreducibility over the finite field and hence over $\mathbb Q$ by reduction. The witness primes are those of [the earlier Chebyshev-basis tests][roots] on main at 71afe5f6e59bfc298159a2cc0facf61cd9622521 (unreviewed). We reconstruct the determinants in the new coordinates.

Here is the simultaneous argument. On the three root sets the Galois group of the compositum of the splitting fields embeds into $S_{53}^3$, acting transitively in each component. Its Sylow $53$-subgroup projects onto a Sylow subgroup in each component because the projected index divides the original index. Each projected subgroup has order $53$ by transitivity and the valuation of $53!$. The three projection kernels do not cover the Sylow subgroup. An element outside their union acts by a full cycle in all three components and its centralizer has size at most $53^3$. By [Chebotarev, in Lenstra, §§2–3, Theorem 3.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3), the corresponding conjugacy class supplies the asserted density. Omit finitely many primes for denominators, leading and constant coefficients, discriminants, ramification and the bound $p>312$. All three reductions are then irreducible of degree $53$.

At every such prime $p^2 B$ is invertible over $\mathbb Z_p$. Define
$$
       R=-(p^2 B)^{-1} A .
$$
Modulo $p$, (S4) gives similarity to a sum of the matrices $R_e=-\epsilon B_e^{-1}A_e$. Indeed the row changes cancel and the common column change acts by conjugation. Each $R_e$ has rank $53$ by the slope upper bound and the exact determinant degree. Its characteristic polynomial is
$$
       X^5 H_e(X),\qquad H_e(X)=X^{53}D_e(\epsilon/X)/D_e(0).
$$
Thus zero is semisimple, by the equality of its geometric and algebraic multiplicities. The other factor is irreducible of degree $53$. In particular the full reduction $\bar R$ is annihilated by
$$
       F(X)=X\prod_{e=0,1,-1} H_e(X),\qquad \deg F=160.
 \tag{S5}
$$
It has rank $53p$ and its kernel meets its image only at zero. In characteristic zero the last $5p$ split rows are pure second rows, with $P=0$, so $A$ and hence $R$ have rank at most $53p$. The rank modulo $p$ supplies a $53p$-rowed unit minor, forcing equality upstairs.

Each degree-53 factor is separable, and each nonzero root occurs simply on that block. This gives diagonalizability also when some blocks share roots. Over any valuation ring above $p$ the same unit minor gives $53p$ unit pivots. The exact upper bound upstairs forces every residual entry after those pivots to be zero. Thus the image of $R$ or $R^t$ over that ring is a direct summand.

[roots]: https://github.com/alephnan/CatalanTranscendence/blob/71afe5f6e59bfc298159a2cc0facf61cd9622521/approaches/determinants/work/DET-proposal-alephnan-20261124-pencil-roots/proof.md
[shift]: https://github.com/alephnan/CatalanTranscendence/blob/13ae1b61a474d070f05f02c0ae4c8377368e9f2a/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/algebra.md
