# Reflected resultants of the full primitive determinant

Use Litsey v7's unshifted design $(n,b,q,g,h)=(58,9,3,5,3)p$ for $G=L(2,\chi_{-4})$ and a rational prime index $p$. Write $\Delta_p(X)=\det(A_p^0+XL_p)$, $Q_p=(53p)!D_p\Delta_p$, and let $P_p=\pm Q_p/\operatorname{cont}(Q_p)$ be primitive with positive leading coefficient $q_p$. Let $m=53p$. All valuations use $v_p(p)=1$, with $v_p(0)=+\infty$. Algebraic roots are taken in $\overline{\mathbb Q}_p$ and counted with multiplicity. The source specifies the rational moment matrices, the special index-prime reduction and the integer clearing. [Litsey v7, (2.1)–(2.4), (3.5) and Proposition 3.6](https://hexagonmath.org/pdf/2610.00187v7)

**Theorem 1.** For coprime integers $u,v$ with $v>0$ set $r=u/v$, $e=v_p(v)$ and
\[
 R_p(u,v)=\operatorname{Res}_X\big(P_p(X),\,v^m P_p(r-X)\big)\in\mathbb Z.
\]
For every sufficiently large $p$, the following hold.

1. Whenever $e\ne2$, uniformly over all such $u,v$, the valuation is
   \[
   v_p(R_p(u,v))=(2+\min(e,2))m^2. \tag{1}
   \]
   In particular every fixed rational trace has exponent $2m^2$ at all sufficiently large indices.
2. The primes where (1) holds for **every** rational trace, including $e=2$, have natural density $0.0111089965382423\ldots$ among primes. Outside a finite set, the condition is precisely that none of the three base Frobenius permutations in §1 has a cycle of length 1 or 2. At each remaining sufficiently large prime some rational trace of denominator $p^2$ has a strictly larger valuation.
3. The full compositum of the three fixed splitting fields has Galois group $S_{53}^3$. The primes at which all three Frobenius permutations are 53-cycles have exact density $53^{-3}$. At every sufficiently large prime of this set, for every fixed positive integer $k$ with $53\nmid k$, every sum of exactly $k$ roots of $P_p$ has valuation $-2$ and, after multiplication by $p^2$, has residue degree 53. Repetition of a root is allowed. At $k=53$ there is a sum of 53 distinct roots in $\mathbb Q_p$. Its integer multiples give the obstruction at every positive multiple of 53.
4. The polynomial $\Phi_{p,2}(X)=\operatorname{Res}_Y(P_p(Y),P_p(X-Y))$ has integer content of valuation **exactly $2m^2$**. Its primitive part is a unit at every $p$-integral rational trace. More generally the iterated $k$-fold additive resultant of §6 has content valuation $2(k-1)m^k$ for each fixed $k$.

In part 3 the excluded finite set can depend on $k$. Section 3 gives a simultaneous growing range with an explicit, very small exponent. Section 4 determines the exact density when both the number of summands and the residue degree are bounded.

## 1. The fixed splitting fields

At index one take the 59-by-58 rectangular pair $A,S$ of predecessor PR #34, including its successor row. For $\sigma=0,+1,-1$ put
\[
 D_\sigma(Z)=\det\big((A_i+ZS_i)+\sigma(A_{i+1}+ZS_{i+1})\big)_{0\le i<58}.
\]
Sections 1–2 of #34 give their degree 53, irreducibility and pairwise nonproportionality over $\mathbb Q$. Its full index-prime identity, for all sufficiently large $p$, is
\[
 \overline{p^{2n}\Delta_p(Y/p^2)}
 =c_p\overline D_0(\epsilon Y)
        \big(\overline D_+(\epsilon Y)\overline D_-(\epsilon Y)\big)^{(p-1)/2},
 \quad \epsilon=(-1)^{(p-1)/2},\quad c_p\in\mathbb F_p^\times. \tag{2}
\]
The polynomial on the left is $p$-integral. After omission of finitely many leading coefficients, constant coefficients, denominators, discriminants and pairwise resultants, each $D_\sigma$ has separable reduction with both endpoints units. Thus $P_p$ has degree $m$, all $\beta$ satisfy $v_p(\beta)=-2$, and their scaled residues are exactly the 159 elements $\epsilon\bar\theta$ for $\theta$ a root of one of the three fixed polynomials. Each residue occurs, including the roots of the repeated factors in (2). This follows by factoring the monic integral polynomial over $\overline{\mathbb Q}_p$ and reducing each factor. The primitive $P_p$ is a $p$-adic unit multiple of $p^{2n}\Delta_p(X)$ since the latter has a unit constant and integral coefficients. Its leading coefficient therefore has valuation $2m$. [PR #34, §§1, 2 and 4](../DET-proposal-alephnan-20261124-pencil-roots/proof.md)

Let $E$ be the splitting field of $D_0D_+D_-$ over $\mathbb Q$ and $\Gamma=\operatorname{Gal}(E/\mathbb Q)\subseteq S_{53}^3$. Here are the degrees of the irreducible factors modulo three primes. Repeated degrees represent different squarefree factors.

| Prime | $D_0$ | $D_+$ | $D_-$ | Odd permutation coordinates |
| ---: | --- | --- | --- | --- |
| 83 | 1, 1, 4, 47 | 26, 27 | 6, 19, 28 | $0,+$ |
| 89 | 1, 3, 3, 46 | 1, 16, 36 | 53 | $0$ |
| 97 | 2, 3, 48 | 1, 1, 15, 17, 19 | 3, 3, 6, 6, 11, 24 | $-$ |

The [certificate](certificate.json) reconstructs each field polynomial from the original rational matrices at 54 nodes, then tests two additional nodes, both endpoints and squarefreeness. If its monic reduction is $f$, the degree of $\gcd(f,X^{s^j}-X)$ at the field prime $s$ is $\sum_{d\mid j}d\,c_d$, with $c_d$ the number of irreducible factors of degree $d$. Successive integer subtractions give the table. Each defining polynomial has monic integral separable reduction at these primes, so its splitting field is unramified there. The Frobenius in the compositum realizes the three indicated cycle types simultaneously. [Stevenhagen–Lenstra, pp. 31–34](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf)

The Frobenius at 83 raised to $186732$ gives a 47-cycle in the first coordinate and the identity elsewhere. The same Frobenius raised to $461916$ gives a 19-cycle only in the third coordinate. The Frobenius at 97 raised to $50160$ gives a 17-cycle only in the second coordinate. Each displayed power is the least common multiple of the other cycle lengths and is coprime to the retained length.

For each $i$, the intersection of $\Gamma$ with the $i$th coordinate copy of $S_{53}$ projects to a normal subgroup $H_i$ of the full projection $\Gamma_i$. The transitive group $\Gamma_i$ is primitive because 53 is prime. The orbits of a normal subgroup form a block system, and $H_i$ contains the indicated nonidentity cycle. Thus $H_i$ is transitive and also primitive of degree 53. Its prime cycle fixes at least three points, so Jordan's theorem gives $A_{53}\subseteq H_i$. Applying this in all three coordinates proves $A_{53}^3\subseteq\Gamma$. The sign vectors in the table generate the whole quotient $(\mathbb Z/2)^3$. Therefore $\Gamma=S_{53}^3$. Chebotarev gives natural density for each union of conjugacy classes in this direct product. In particular the fraction of elements which are 53-cycles in all three coordinates is $(52!/53!)^3$. [Jones, Theorem 1.1](https://doi.org/10.1017/S000497271300049X) · [Stevenhagen–Lenstra, natural density and Chebotarev's theorem](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf)

## 2. Which sums of roots have the same residue?

Label the 159 fixed roots by $\theta_{\sigma,i}$. If $\sum a_{\sigma,i}\theta_{\sigma,i}\in\mathbb Q$ for rational coefficients, apply the transposition of any two roots in a single coordinate and subtract. One obtains
\[
 (a_{\sigma,i}-a_{\sigma,j})(\theta_{\sigma,i}-\theta_{\sigma,j})=0.
\]
Consequently the coefficients are constant inside each of the three families. Conversely such a combination is rational because it is a sum of the three rational traces. In particular the sums of two different multisets having the same three family sizes are distinct in characteristic zero. This last assertion holds at every multiset size, since a constant difference of multiplicities with zero sum in a family of size 53 is zero.

Every nonempty sum of fixed roots with nonnegative integer multiplicities is nonzero. Indeed a zero sum could only use equal multiplicities throughout each family. The three traces $T_\sigma=-[Z^{52}]D_\sigma/[Z^{53}]D_\sigma$ all lie strictly between 48 and 49. To check the signs on the actual matrices, subtract slope-paired rows to make rows $0,\ldots,4$ constant. For $\sigma=0$ use partner $10-i$ and multiplier 1. For $\sigma=\pm1$ use partner $9-i$ and multiplier $\sigma$. Writing the remaining rows as $a_i+Zs_i$, the determinant $Z^{53}D_\sigma(1/Z)$ is the determinant with the first five rows constant and the others $s_i+Za_i$. Fraction-free elimination at $Z=0$ to first order gives its constant and linear coefficients with a common row multiplier. Their negative ratio is $T_\sigma$. The [replay](replay.py) requires every integer division to be exact, checks the three rational inequalities, and stores numerator and denominator for every trace. Positivity certifies the nonzero sum even for complete orbits.

There is also a smaller check for pairs alone. At 1009 the constant-one normalizations $D_\sigma(Z)/D_\sigma(0)$ take values $(972,11,112)$ at $+1$ and $(154,736,998)$ at $-1$. The two sets are disjoint. By irreducibility, each $D_\sigma(Z)$ is coprime in $\mathbb Q[Z]$ to each $D_\tau(-Z)$, including when $\sigma=\tau$. Thus every sum of two fixed roots is nonzero, independently of the splitting group computation.

Fix $k\ge1$. Delete the finitely many rational primes under places at which any nonzero sum of at most $k$ fixed roots reduces to zero, or any two distinct sums with the same three family sizes and length at most $k$ coalesce. There are finitely many such numbers and they are integral away from finitely many primes. At a remaining prime, let $g\in\Gamma$ be a Frobenius element for a chosen place. For every multiset $J$ of at most $k$ labels, let $s(J)=\sum_{\theta\in J}\bar\theta$. Then $s(J)$ is nonzero for nonempty $J$ and
\[
 s(J)^{p^d}=s(J)\quad\Longleftrightarrow\quad g^dJ=J \qquad(d\ge1). \tag{3}
\]
Indeed $g^d$ permutes labels within each family, so the two sides of the comparison of sums have the same family sizes. Equation (3) follows by the separation just established. By (2) every multiset of labels occurs as the residue labels of a tuple of roots of $P_p$ when repetition is allowed. The common scalar $\epsilon\in\mathbb F_p^\times$ preserves all the degree and nonzero tests.

## 3. A growing range and the 53-root threshold

For an optional simultaneous version put $h=[E:\mathbb Q]=(53!)^3$. Choose a positive integer $B$ clearing integrality of all 159 roots, for example the product of the positive leading coefficients of their three primitive integer polynomials. Write $M=\max(1,\max_{\theta,\iota}|B\iota(\theta)|)$ over all complex embeddings of $E$. A nonzero difference of sums of length at most $k$, allowing the empty sum, becomes an algebraic integer $d$ after multiplication by $B$. Every complex absolute value of $d$ is at most $2kM$. If it reduces to zero at a place over $p\nmid B$, the nonzero integer norm of $d$ is divisible by $p$, hence $p\le (2kM)^h$. Thus after deleting the fixed bad primes of (2), §2 applies **simultaneously** to $1\le k<p^{1/h}/(2M)$. The exponent is positive but extremely small.

When all three permutations are 53-cycles, (3) allows only residue degrees 1 and 53 for any fixed multiset sum. It is 1 precisely when all 53 multiplicities inside each individual family are equal. This requires the total size to be divisible by 53. For $53\nmid k$ every sum of $k$ scaled roots therefore has degree exactly 53. For $k=53$ take the 53 roots of the degree-53 monic factor of $p^{2n}\Delta_p(Y/p^2)$ lifting the simple $D_0(\epsilon Y)$ factor in (2), after unit normalization. The coprime Hensel factor has coefficients in $\mathbb Z_p$ and separable irreducible reduction. The sum of its 53 distinct roots is its rational $p$-adic trace, a unit by §2. Dividing by $p^2$ gives a sum of distinct roots of $P_p$ in $\mathbb Q_p$. For each fixed positive multiple $53j$ repeat these 53 roots $j$ times. The residue of this sum is rational after scaling. This proves the sharp first failure at 53 while giving the degree-53 conclusion again at 54. [PR #34, §4, Hensel factor](../DET-proposal-alephnan-20261124-pencil-roots/proof.md)

## 4. Exact densities for a bound on the number of summands and on residue degree

For $k,t\ge1$ fixed, let $\mathcal S_{k,t}$ be the primes where the residue of every sum of $p^2\beta$ with between 1 and $k$ summands has degree greater than $t$. Repetitions are allowed. Define
\[
 B_{k,t}=\{ab:1\le a\le k,\ 1\le b\le t\}\cap\{1,\ldots,53\},\qquad
 c_0=1,\quad c_n=\frac1n\sum_{\substack{1\le j\le n\\j\notin B_{k,t}}}c_{n-j}.
 \tag{4}
\]
The natural density of $\mathcal S_{k,t}$ is **exactly $c_{53}^3$**.

A cycle of length $\ell$ under $g$ breaks under $g^b$ into cycles of length $\ell/\gcd(\ell,b)$. A nonempty $g^b$-stable multiset of size at most $k$ exists if and only if one such cycle has length at most $k$, since every stable multiset is a sum of full orbits with multiplicities. For some $b\le t$ this is equivalent to $\ell\in B_{k,t}$. One direction takes the divisor $\gcd(\ell,b)$ and the other uses $b$ from $\ell=ab$. Equation (3) now says exactly which triples of permutations must be counted. In a uniform permutation on $n$ letters, the cycle of a marked letter has length uniform on $\{1,\ldots,n\}$, and the remaining permutation is uniform conditionally on this cycle. Hence $c_n$ is precisely the proportion of permutations avoiding $B_{k,t}$. The direct-product group and the Chebotarev theorem prove (4). If $k\ge53$ or $t\ge53$ the density is zero. The certificate gives the exact fractions underlying these examples.

| Maximum number of summands $k$ | Maximum excluded residue degree $t$ | Natural density among primes |
| ---: | ---: | ---: |
| 1 | 1 | $0.0497870683678639\ldots$ |
| 2 | 1 | $0.0111089965382423\ldots$ |
| 2 | 2 | $0.00524751839918138\ldots$ |
| 3 | 2 | $0.00117087962080385\ldots$ |
| 1 | 52 | $1/148877$ |
| 52 | 52 | $1/148877$ |

## 5. The reflected integer resultant

Write $\beta_1,\ldots,\beta_m$ for the roots of the **primitive** $P_p$. The product formula, with every ordered pair included, gives
\[
 R_p(u,v)=v^{m^2}q_p^{2m}
         \prod_{i,j=1}^m (r-\beta_i-\beta_j). \tag{5}
\]
For every sufficiently large prime all $p^2(\beta_i+\beta_j)$ are units by §2, independent of $u,v$. If $e<2$, the valuation of each factor in (5) is $-2$. If $e>2$, the denominator of $r$ dominates and the valuation is $-e$. At $e=2$, the valuation equals $-2$ unless the nonzero rational residue $\overline{p^2r}$ is one of the scaled pair sums. The baseline valuation in (5) is consequently
\[
 m^2\big(e+4-\max(e,2)\big)=(2+\min(e,2))m^2.
\]
Here $2m\,v_p(q_p)=4m^2$. Any matching pair at $e=2$ raises the valuation strictly, allowing $+\infty$ if the resultant vanishes. A nonzero rational scaled pair sum can always be matched by $r=c/p^2$ with integer $1\le c<p$, and gives such a counterexample to equality. One can also choose the numerator in its residue class to avoid the finitely many actual root sums, giving a **finite** strict excess. A rational residue for a single root already gives one for its doubled root, which stays nonzero at these odd primes. Thus the primes where (1) is uniform over every rational trace coincide up to finitely many exceptions with $\mathcal S_{2,1}$ from (4). This proves parts 1–2.

The finite controls recompute all possible scaled rational trace residues at index 457. All 457 polynomials $\gcd(f(X),f(c-X))$ are constant for the full product $f$ of the three signed reductions. At index 331 the sign $\epsilon=-1$ gives root 27 and the rational residue $54$ for its doubled root. The monic gcd is $X-27$. These tests concern the full fixed residue polynomial in (2). They illustrate the exceptional-denominator case directly without assuming an effective bound on the finite exclusions of §2. [Exact certificate](certificate.json)

## 6. Exact polynomial content of the additive resultants

Define $\Phi_{p,1}=P_p$ and recursively
\[
 \Phi_{p,k+1}(X)=\operatorname{Res}_Y(P_p(Y),\Phi_{p,k}(X-Y))\in\mathbb Z[X].
\]
For $D=m^k$, the product formula and induction show that $\Phi_{p,k}$ has degree $D$, leading coefficient $q_p^{k m^{k-1}}$ and one root $\beta_{i_1}+\cdots+\beta_{i_k}$ per ordered tuple with repetitions. The leading coefficient has $p$-valuation $2kD$. Every such sum has valuation $-2$ by §2 for all sufficiently large $p$ depending on $k$. Hence its constant coefficient has valuation $2(k-1)D$, while the elementary symmetric expression for its coefficient of degree $j$ has valuation at least $2(k-1)D+2j$. It follows that
\[
 v_p(\operatorname{cont}\Phi_{p,k})=2(k-1)D,\qquad
 v_p(\operatorname{lc}U_{p,k})=2D,\qquad
 U_{p,k}=\Phi_{p,k}/\operatorname{cont}\Phi_{p,k}. \tag{6}
\]
In particular $U_{p,k}(r)$ is a unit at every $r\in\mathbb Z_p$. At $k=2$, $R_p(u,v)=v^{m^2}\Phi_{p,2}(u/v)$, so the $2m^2$ powers of $p$ at fixed rational traces in (1) are precisely the content of the new polynomial. If the starting pencil is $Q_p=\pm C_pP_p$ one must additionally remove its $C_p^{2m}$ from this reflected resultant.

There is an exact test on the primitive $U_{p,k}$ itself. On $\mathcal S_{k,t}$ of §4, for every $1\le j\le k$ and every nonzero $A(X)=\sum_{\ell=0}^s a_\ell X^\ell\in\mathbb Z[X]$ of degree $s\le t$, uniformly in its height,
\[
 v_p\big(\operatorname{Res}(U_{p,j},A)\big)
   =m^j\min_{\ell}\big(v_p(a_\ell)+2(s-\ell)\big). \tag{7}
\]
Indeed at a root $\gamma$ of $U_{p,j}$ with scaled unit residue $z=\overline{p^2\gamma}$, put $w=\min_\ell(v_p(a_\ell)-2\ell)$. The reduction of $p^{-w}A(\gamma)$ is the value of a nonzero polynomial of degree at most $s$ at $z$. The degree of $z$ exceeds $t$, so the value is a unit. Multiplying over the $m^j$ roots and using (6) proves (7). On the complementary sufficiently large primes one of the scaled sums of some length $j\le k$ has residue of degree $d\le t$. Lift its monic minimal polynomial over $\mathbb F_p$ to monic $H\in\mathbb Z[X]$ and take $A(X)=H(p^2X)$. The right side of (7) is $2dm^j$, while at least one factor $A(\gamma)$ has positive valuation and all others are integral. This proves that (4) also gives the maximal density for uniform validity of (7). At the triple-53-cycle primes, §3 supplies (7) for any fixed exact $j$ with $53\nmid j$ and $t\le52$, even when $j>52$.

The nonzero integer needed to exclude an exact quadratic $G$ with primitive minimal polynomial $aX^2+bX+c$ and trace $r=-b/a$ is $a^m P_p(G)P_p(r-G)$ in absolute value. Formula (6) locates the $p^{2m^2}$ of (5) in the auxiliary trace polynomial's content. PR #34, formula (1), gives valuation zero for the fixed quadratic norm at its 53-cycle primes whenever $p\nmid a$. A new archimedean estimate for the full signed value at $r-G$, or sufficient arithmetic at other places of the quadratic norm itself, is still required. [Quadratic norm and local resultant](../DET-proposal-alephnan-20261124-pencil-roots/proof.md) · [Actual signed conjugate target](../DET-proposal-signed-conjugate-followup/proof.md)
