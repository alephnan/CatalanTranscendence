# Localizing all roots of the prime-index pencil

Use Litsey v7's unshifted design $(n,b,q,g,h)=(58,9,3,5,3)N$ for $G=L(2,\chi_{-4})$, with $L=n+b+q$, $C=L+g$ and $H=C+h$. Write
$$
\Delta_N(X)=\det(A_N^0+XL_N),\qquad
Q_N=(53N)!D_N\Delta_N,\qquad P_N=\pm Q_N/\operatorname{cont}(Q_N).
$$
Here $P_N$ is primitive with positive leading coefficient whenever $Q_N\ne0$. All local valuations take $v_p(p)=1$. Subscripts on a matrix distinguish the slope $L_N$ from the design integer $L$. [Litsey v7, (2.1)–(2.4), (3.5)](https://hexagonmath.org/pdf/2610.00187v7)

**Theorem.** There is a set of rational prime indices of natural density at least $53^{-3}$ among primes such that the following statements hold simultaneously at every index $p$ in the set. Put $m=53p$.

1. The degree of $P_p$ is $m$. For every root $\beta\in\overline{\mathbb Q}_p$, the element $p^2\beta$ is a unit whose residue has exact degree 53 over $\mathbb F_p$. The degree of every irreducible factor of $P_p$ over $\mathbb Q_p$, and hence over $\mathbb Q$, is divisible by 53. There is an irreducible local factor of degree exactly 53.
2. For every nonzero $M(X)=\sum_{j=0}^t a_jX^j\in\mathbb Z[X]$ of degree $0\le t\le52$, uniformly in its height,
   $$
   v_p\!\left(\operatorname{Res}(P_p,M)\right)
     =m\min_{0\le j\le t}\bigl(v_p(a_j)+2(t-j)\bigr).                 \tag{1}
   $$
3. The threshold for (1) is sharp. At each such $p$ and each integer $s\ge1$, there is a primitive degree-53 integer $M$ for which the left side of (1) equals its displayed right side **plus $53s$**.

The coefficients and roots in these statements belong to the auxiliary determinant polynomial. They do not assert a degree for the number at which the determinant is analytically small.

## 1. A polynomial identity at the index prime

Define rectangular rational matrices $A,S$ with 59 rows and 58 columns at the base $N=1$. Rows $0,\ldots,57$ use $A^0_1,L_1$. Row 58 uses the same moment formula with the successor row polynomials, exactly as in Litsey's Proposition 3.6. For $\sigma=0,+1,-1$ set
$$
D_\sigma(Z)=\det\!\left((A_r+ZS_r)+\sigma(A_{r+1}+ZS_{r+1})\right)_{0\le r<58}.
$$
The symbol inside the determinant denotes its rows, each of length 58. Let $\varepsilon=(-1)^{(p-1)/2}$ and $e=(p-1)/2$. With a bar denoting reduction modulo $p$, the full identity in $\mathbb F_p[Y]$ is
$$
\overline{p^{2n}\Delta_p(Y/p^2)}
=2^{-58p(p-1)/2}\,\overline D_0(\varepsilon Y)
  \left(\overline D_+(\varepsilon Y)\overline D_-(\varepsilon Y)\right)^e .
                                                                    \tag{2}
$$
Here $n=58p$ and it suffices to take $p>312$ away from fixed base denominators. In particular (2) determines all residues of scaled roots and their multiplicities whenever the endpoint coefficients are units. Litsey's Proposition 3.6 provides the specialization at $Y=0$. The indeterminate in (2) scales the slope **without** the factor $p^2$.

For the proof let $P_r(t),D_r(t)$ be the source's two row polynomials, with the index $N$ understood. The three fixed determinant polynomials $D_\sigma(Z)$ use the subscript $0,+,-$ only in the above base-matrix sense. Let $a(k)=[t^k]\,(1-t^2)^{-1/2}$ for $k\ge0$ and zero otherwise. In $\mathbb F_p[[t]]$,
$$
(1-t^2)^{-1/2}=W(t)(1-t^{2p})^{-1/2},\quad W(t)=(1-t^2)^{(p-1)/2},
\qquad t^{p-1}W(t^{-1})=\varepsilon W(t).
$$
The first identity follows by squaring and checking constant terms. For an unfiltered column $pJ+l$, $0\le l<p$, put
$$
P'_u=[t^{(u+1)p+l}]tW(t)P_r(t),\qquad D'_u=[t^{up+l}]D_r(t).
$$
Litsey's Lemma 3.2 and the raw digit formula for the scaled rational part give $\sum_u (P'_u M(u,J)-\tfrac32D'_u Z(u,J))$, using his rational moment arrays. By (2.3) of the paper the unscaled slope is $4\sum_i P_r[i]a(i-pJ-l)$. Its reduction is $4\varepsilon\sum_u P'_u a(u-J)$. Indeed writing $i-(pJ+l)=kp+d$, $0\le d<p$, the coefficient $W[d]a(k)$ is reflected to $\varepsilon W[p-1-d]a(k)$ in $P'_{J+k}$. Negative indices in the series contribute zero, and the identity also follows by summing the degree-$p-1$ support of $W$ before the coarse convolution. Thus adding $YL_p$ replaces the coarse rational form $M(u,J)$ by $M(u,J)+4\varepsilon Y a(u-J)$ with precisely the same extracted pair of polynomials. [Litsey v7, §3.2 and Proposition 3.6](https://hexagonmath.org/pdf/2610.00187v7#page=11) · [PR #25, §1, equation (2), including the slope reflection](../DET-proposal-alephnan-20261124-off-index-content/proof.md)

Write $r=p r_0+i$, $0\le i<p$. The Frobenius identities for the extracted row polynomials are
$$
(P'_u,D'_u)=[x^u]\big(a_{li}(\underline P_{r_0},\underline D_{r_0})
                   +b_{li}(\underline P_{r_0+1},\underline D_{r_0+1})\big),
$$
where underlining means base index 1, $b=a\Pi$, $\Pi e_0=0$, $\Pi e_i=e_{p-i}$ for $i>0$, and $\det a=2^{-p(p-1)/2}$. These are polynomial identities before applying either moment form. OpenAI's palindromic-basis proof gives the identities for $C=pC_0,h=ph_0,g=pg_0$ by factoring the coarse monomial and coarse filter. It uses $w^{p r_0+i-pg_0}=(w^p)^{r_0-g_0}w^i$, also at negative indices. The one extra $w^p$ in the fine expansion gives exactly the successor row. Litsey applies the same identity to the present 58-row base. The filter $(1-S)^{3p}$ in raw column shifts reduces to $(1-S^p)^3$ and preserves $l$. [OpenAI, pinned proof, “Two palindromic bases” through “The residue blocks and their determinant”](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/nonvanishing.tex) · [Litsey v7, proof of Proposition 3.6](https://hexagonmath.org/pdf/2610.00187v7#page=15)

In the reordered fine and coarse coordinates the scaled matrix is consequently
$a^T\otimes B_0+b^T\otimes B_1$. Here $B_0$ is the first 58 rows of $A+\varepsilon YS$, and $B_1$ is its successor block. Right multiplication by $(a^T)^{-1}\otimes I_{58}$ leaves $I_p\otimes B_0+\Pi^T\otimes B_1$. In odd characteristic the eigenvalues of $\Pi^T$ are $0$ once and each of $1,-1$ exactly $e$ times, by taking the sum and difference of the two basis vectors in each swapped pair. Its diagonalization proves (2). The original row and column permutations are identical permutations of $58p$ positions, so their two signs multiply to one.

## 2. Three arithmetic certificates

Each $D_\sigma$ has degree at most 53. For $\sigma=0$ the original slope rows pair around row 5, leaving 53 independent rows at most. For $\sigma=\pm1$, rows $r$ and $9-r$ of the slope block are proportional with factor $\sigma$ for $r=0,\ldots,4$, by $S_j=S_{10-j}$. These five disjoint pairs again give the upper bound.

The following finite checks prove that all three rational polynomials are irreducible of exact degree 53.

| Fixed determinant | Witness prime $q$ | Degree modulo $q$ | Roots in $\mathbb F_q$ | $Z^{q^{53}}$ modulo its monic reduction |
| --- | ---: | ---: | ---: | --- |
| $D_0$ | 673 | 53 | 0 | $Z$ |
| $D_+$ | 421 | 53 | 0 | $Z$ |
| $D_-$ | 577 | 53 | 0 | $Z$ |

In each case the reduced polynomial divides the separable polynomial $Z^{q^{53}}-Z$. Thus each of its irreducible factors has degree dividing the prime 53. The field-root scan excludes degree one. The full degree is 53, so there is exactly one irreducible factor with multiplicity one. All fixed matrix coefficients are integral at the witness prime. A factorization in $\mathbb Q[Z]$ would give a factorization modulo the witness, by Gauss's lemma after clearing denominators and taking primitive parts; the degree survives reduction. Distinctness up to rational scalars follows independently from
$D_\sigma(1)/D_\sigma(0)\equiv972,11,112\pmod {1009}$ in order $0,+,-$. The three denominators here are units. In particular the product has 159 distinct roots over $\overline{\mathbb Q}$ and, outside a finite set, its reduction has 159 distinct roots over $\overline{\mathbb F}_p$.

Every polynomial in the table is reconstructed from the original rational moments and slopes at 54 direct determinant values. Four extra nodes check each interpolation. The replay includes the 54 ascending residues normalized by constant coefficient; this finite-field normalization preserves all factors. For a separate check of (2), literal rational moments in two smaller designs test both coefficients of the pencil in every original matrix entry, for both values of $\varepsilon$. [Exact output](certificate.json) · [Replay](replay.py)

## 3. Simultaneous irreducibility at a positive density of prime indices

Let $E$ be the compositum of the splitting fields of the three fixed polynomials over $\mathbb Q$, and $\Gamma=\operatorname{Gal}(E/\mathbb Q)$. Acting on their three root sets embeds $\Gamma$ into $S_{53}^3$. Each of the three projection groups is transitive by §2, hence has order divisible by 53 by orbit–stabilizer. A Sylow 53-subgroup $U$ of $\Gamma$ projects onto a Sylow 53-subgroup of each projection group: the index of its image divides $[\Gamma:U]$. Each projected Sylow group has order 53 because $v_{53}(53!)=1$. The kernel of each projection restricted to $U$ therefore has size $|U|/53$. Their union has size at most $3|U|/53<|U|$. An element $u$ outside the union acts as a full 53-cycle on each root set. No independence of the three splitting fields is needed.

The centralizer of $u$ in $\Gamma$ embeds in the product of its three centralizers in $S_{53}$, each cyclic of order 53. Chebotarev's density theorem gives the Frobenius conjugacy class of $u$ natural density $1/|C_\Gamma(u)|\ge53^{-3}$. Discard ramified primes, primes in denominators, leading or constant coefficients, or discriminants or pairwise resultants of primitive representatives, as well as $p\le312$. Only finitely many primes are discarded. Call the resulting set $\mathcal P$. At each $p\in\mathcal P$, the three reductions are pairwise distinct irreducibles of degree 53 up to scalars: their factor degrees are the Frobenius cycle lengths on the three root sets. Substitution $Z=\pm Y$ preserves all these properties for either congruence class of $p$ modulo four. [P. Stevenhagen and H. W. Lenstra Jr., “Chebotarëv and his density theorem”, natural density and Frobenius cycle type, pp. 31–34](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf)

## 4. Factor degrees and the resultant

Write $F(Y)=p^{2n}\Delta_p(Y/p^2)$ for $p\in\mathcal P$. Its coefficients are in $\mathbb Z_p$ and by (2) its constant and degree-$m$ terms are units, with $m=53p$ the source upper bound. Hence it has degree $m$, and every root $\gamma$ is a unit: a root of positive valuation leaves the constant term uniquely minimal, and negative valuation leaves the leading term uniquely minimal. Its residue is a zero of one of the three irreducible degree-53 factors in (2). Each root of $P_p$ is $\beta=\gamma/p^2$. Thus the residue field of $\mathbb Q_p(\beta)$ contains $\mathbb F_{p^{53}}$. Its residue degree, and then its local degree, is a multiple of 53. Factoring over $\mathbb Q_p$ proves the divisibility for each global irreducible factor as well.

The factor $\overline D_0(\varepsilon Y)$ in (2) occurs exactly once and is relatively prime to the rest. Scaling $F$ to monic by its unit leading coefficient and applying coprime Hensel factorization gives a monic $H_0\in\mathbb Z_p[Y]$ of degree 53 lifting the monic factor. Its irreducible reduction implies its irreducibility over $\mathbb Q_p$. Each field generated by its roots has degree 53 and residue degree 53, hence is unramified. This proves the local degree-53 assertion. The factors from $D_+$ and $D_-$ have high multiplicity in (2); nothing here asserts that their lifts split into degree-53 polynomials.

The primitive $P_p(X)$ is a scalar times $F(p^2X)$. The constant of the latter is a unit and all its coefficients are integral at $p$, so primitivity forces the scalar to be a unit. Consequently $v_p(\operatorname{lc} P_p)=2m$. For $\beta=\gamma/p^2$ as above put $w=\min_j(v_p(a_j)-2j)$. Reduction of
$$
p^{-w}M(\beta)=\sum_{j=0}^t p^{-w-2j}a_j\gamma^j
$$
is the value of a **nonzero** polynomial of degree at most $t$ over $\mathbb F_p$ at the residue of $\gamma$. When $t<53$ that residue has degree too large for this to vanish. Thus $v_p(M(\beta))=w$ at each of the $m$ roots, counted with multiplicity. The resultant product formula gives $2mt+mw$, which is (1).

For sharpness fix $s\ge1$. Approximate the coefficients of $H_0$ by a monic integer $H$ of degree 53 such that $H\equiv H_0+p^s\pmod {p^{s+1}}$ coefficientwise, and set $M(X)=H(p^2X)$. Its constant is a unit at $p$, and its leading coefficient is a power of $p$, so it is primitive. At each of the 53 roots $\gamma$ of $H_0$ one has $v_p(H(\gamma))=s$. At all remaining roots of $F$ the residue of $H(\gamma)$ is nonzero by the coprime factorization in (2). For this $M$, $\min_j(v_p(a_j)-2j)=0$ since $H$ is monic. The exact excess over (1) is therefore $53s$.

## 5. Consequence for Catalan's constant and the remaining estimate

The same fixed set $\mathcal P$ now works simultaneously for all possible minimal polynomials of degree 1 through 52, at arbitrary coefficient height, and even rules out roots of $P_p$ of any algebraic degree indivisible by 53. This strengthens earlier nonvanishing with an index threshold depending on the chosen algebraic number. Separately, the near-root result in PR #10, §3 applies along $\mathcal P$: the resulting distinct irreducible factors with complex roots approaching $G$ must all have degree divisible by 53. For example its distance bound is $\exp[-(2+54.68745/53+o(1))p]$ or smaller at these primes, using $m=53p$ and the prime number theorem. [PR #10, §§2–4](../DET-proposal-alephnan-20261122-prime-factors/proof.md) · [Litsey v7, Theorem 5.1 and §8(d)](https://hexagonmath.org/pdf/2610.00187v7#page=52)

For a hypothetical fixed minimal polynomial $M$ of $G$ with $t\le52$, its leading coefficient is a unit for all sufficiently large $p\in\mathcal P$. Formula (1) then gives exponent **zero** at the index prime. In particular it supplies no growing positive divisor of this fixed resultant. To exclude exact degree two one still needs to bound the full signed conjugate value after content normalization. Writing $a>0$ for the leading coefficient of $M$, $r$ for its trace, the needed upper bound along suitable indices is $a^m |P_p(G)P_p(r-G)|<1$. Local degree restrictions on the roots of $P_p$ alone give no such inequality.
