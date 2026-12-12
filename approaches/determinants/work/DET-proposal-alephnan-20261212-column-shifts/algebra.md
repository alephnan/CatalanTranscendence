# An obstruction to matching column shifts by low-degree multipliers

Theorem 1 here is unconditional. The simultaneous Frobenius argument is from [the prime factorization proposal, §§1–3][roots] at `fd059ce44a659a3534cee72f44313c5d7bedd99c`, unreviewed for this use. The distinction needed here is an operator identity on the coefficient vectors. A factorization of the determinant alone would allow large Jordan blocks. We recover the three invariant blocks directly in the split basis and treat the zero eigenvalue, which the determinant in the spectral variable does not see.

## 1. The shift theorem

Use the matrices in [the main proof](proof.md) at $N=p$ prime. A vector of length $n$ denotes its coefficient polynomial of degree $<n$ in $z$. Let $S$ act by multiplication by $z$ when this fits in the length. Write $S^i w=(S^i u,S^i v)$ for $w=(u,v)$.

**Theorem 1 (proved here).** There is a set of prime indices of natural density at least $53^{-3}$ among the primes on which the following holds. Let $K$ be any number field of degree at most $52$, $0\le l<n$, and let $u,v\in K[z]$ have degrees $<n-l$, with $u\ne0$. Suppose
$$
             B S^i u+A S^i v=0\qquad(0\le i\le l).
             \tag{S1}
$$
Then $v\ne0$ and the $2(t+1)$ vectors
$$
 S^i u,\ S^i v\quad(0\le i\le t),\qquad t=\lfloor l/159\rfloor
 \tag{S2}
$$
are linearly independent over $K$. In particular no relation $a(z)u(z)+b(z)v(z)=0$ with $\max(\deg a,\deg b)\le t$ is possible except $a=b=0$. This rules out matching the first coordinates of $w$ and $(v,rv-su)$ by nonzero multipliers in that degree range. The exclusion $u=0$ is necessary. With $l=0$, any nonzero $v\in\ker A$ gives the counterexample $(0,v)$, and $A$ has only $53N$ potentially nonzero rows.

**Corollary (all powers).** Under the same hypotheses, for each integer $m\ge1$ all $(t+1)(m+1)$ polynomials
$$
       z^i u(z)^j v(z)^{m-j}\qquad(0\le i\le t,\ 0\le j\le m)
       \tag{S2a}
$$
are linearly independent over $K$.

Write $u=f_0 Z_0$, $v=g_0 Z_0$ with $f_0,g_0$ coprime. By (S2), at least one of $f_0,g_0$ has degree greater than $t$, since $g_0 u=f_0 v$. In any dependence combine the multipliers for a fixed $j$ into a polynomial $a_j$ of degree at most $t$. Cancel the common $Z_0^m$ and remove the powers of $f_0$ and $g_0$ up to the first and after the last nonzero term, respectively. A single term cannot vanish. For two or more terms, reduction modulo $f_0$ forces $f_0$ to divide the first nonzero $a_j$ by coprimality. Likewise $g_0$ divides the last. This contradicts the degree bound. The assertion is for each starting pair separately and does not impose a height bound on coefficients in a different basis.

## 2. Three smaller matrices

Work first modulo $p>312$, writing $d=(p-1)/2$, $\epsilon=(-1)^d$ and $E=(1-t^2)^d$ as in [the digit proof](digits.md). In this section $t$ is the row variable. The split row pairs have the form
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
where $W_i,Z_i$ now denote coefficients of one pair. Formula (D1) applies to the coefficients of $y^{22}(1-y)^3 W$ and $y^{22}(1-y)^3 Z$. Its shift by one in the first term gives the index $21$. The column filter at order $3p$ acts as $(1-s^p)^3$ modulo $p$. Thus reordering by fine index $l$ gives these same maps for each $l$, with a factor $\epsilon$ on $\mathcal A$. By the preceding dual bases, $p^2 B$ and $A$ reduce, by **the same** left and right changes, to the simultaneous direct sum of
$$
                 B_e=\mathcal B|_{\ker b_e},\qquad
                 \epsilon A_e=\epsilon\mathcal A|_{\ker b_e}
 \tag{S4}
$$
with multiplicities $1,d,d$. Here each restriction is a matrix with its rows indexed by any basis of $\ker b_e$. To see explicitly why this is a simultaneous change, the maps in (S3) are identical on every fine index, so applying the dual fine changes to the two sides preserves their componentwise pairing.

## 3. The prime set and the operator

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

The test uses interpolation at $0,\ldots,53$, with two extra values at $-1,101$. All denominators are units at the witness prime. The last column implies that every factor degree divides $53$ and all factors occur simply. The field-root test and the degree give irreducibility over the finite field and hence over $\mathbb Q$ by reduction. The witness primes are those of [the earlier Chebyshev-basis tests][roots]. We reconstruct the determinants in the new coordinates.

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
It has rank $53p$ and its kernel meets its image only at zero. The rank upstairs is also $53p$, by the split slope row bound and reduction.

## 4. Proof of Theorem 1

Embed $K$ into a completion at a prime above $p$, with valuation ring $\mathcal O$, uniformizer $\pi$ and residue field $k$. Its residue degree is at most $52$, so $F$ has no nonzero root in $k$. All vectors and matrices with bars below are reduced over $k$.

Equation (S1) gives $p^{-2} S^i u=R S^i v$. Hence $v\ne0$. Scale the pair to make $v$ integral with nonzero reduction. Put $x=p^{-2}u$ and choose $h\ge0$ so $x_*=\pi^{-h}x$ is integral with nonzero reduction. The image of $R$ on $\mathcal O^n$ is saturated, since a minor of size its rank is a unit and elimination at that minor gives a direct summand. Thus all $S^i\bar x_*$ for $i\le l$ are in the image of $\bar R$.

A dependence in (S2) would give a polynomial relation of degree at most $t$ between $x_*$ and $v$. Scale its coefficients to be integral with at least one a unit. Both $\bar x_*$ and $\bar v$ are nonzero polynomials, so both reduced multipliers are nonzero. If $h>0$, every $S^i\bar v$ for $i\le l$ is in the kernel of $\bar R$. The two products in the relation lie in disjoint subspaces. Neither can be zero because the shifts have no truncation. This is a contradiction.

If $h=0$, the relation gives $\bar x=fZ$, $\bar v=gZ$ with $Z\ne0$, nonzero $f,g\in k[z]$ of degrees at most $t$, by taking the gcd. For every polynomial $a$ of degree at most $l$ we have $\bar R(a g Z)=a f Z$ by (S1). With $D=160$ and $(D-1)t\le l$ this gives
$$
       \bar R^i(g^D Z)= f^i g^{D-i}Z,\qquad 0\le i\le D .
$$
Each step uses just $a=f^{i-1}g^{D-i}$ multiplying $gZ$. For instance $\deg(g^D Z)=\deg(\bar v)+(D-1)\deg g<n$ and $\deg(f^D Z)=\deg(\bar x)+(D-1)\deg f<n$. The intermediate degrees are between these bounds. Thus all products fit in the $n$ coefficients. By (S5), $g^D Z F(f/g)=0$. A nonconstant rational function of $z$ is transcendental over $k$ since $z$ would otherwise be algebraic over $k$. A nonzero constant cannot be a root either. This proves Theorem 1.

[roots]: ../DET-proposal-alephnan-20261124-pencil-roots/proof.md
