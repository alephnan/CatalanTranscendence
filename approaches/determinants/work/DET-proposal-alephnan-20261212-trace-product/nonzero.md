# When a nonzero leading coefficient is forced

Use $B=418-1/16$ and $I$ from [the main proof](proof.md). Under (3) put $b_0=107.45$. Under just its two **real** estimates one may instead set $I=0$ and $b_0=119.42$. The criteria are
$$
                           4b_0>B,\qquad 7b_0>2B-I .
$$
The odd and dyadic hypotheses are still needed when invoking the congruence transfer (1).

**Claim.** Assume $\alpha$ is real quadratic as in the theorem. On every four coordinates, for all sufficiently large $N$, at least one of the following holds.

* There is a nonzero integral linear form of coefficient $\ell^1$ norm $\le\exp(b_0 N)$ annihilating both $U$ and $V$.
* There is an integral quadratic form $P$ of coefficient $\ell^1$ norm $\le\exp(b_0 N)$ with $S=T=0$ and $Q=P(U)\ne0$ in (4).

Thus on any simultaneous finite array, if the first kind of relations has codimension at least four after taking rational span, there is a form of the second kind supported on four coordinates. Indeed choose four axes independent modulo the first span. The scale cutoff is uniform as in proof §4.

## 1. Two lattices

Suppose both conclusions fail along a subsequence. For the counts take a fixed internal cutoff $b_1<b_0$ satisfying the same two strict inequalities. Use $x,y,H_x,H_1,H_2$ of proof §2. We have $H_x\le BN+o(N)$, $H_1\le H_x+O(1)$, $H_1\le (B-I)N+o(N)$ and $H_2=H_1+H_x+O(1)$ whenever the vectors are independent. For the real version use $I=0$, so the third bound follows from the first two.

If $x=0$, also $U=V=0$. If $x\ne0$ and $x,y$ are dependent, then $x$ represents a rational projective point of height $\le BN/2+o(N)$. The lattice of integral linear relations has rank three and this log covolume up to $O(1)$. It gives a short linear relation because $3b_1>B/2$. Such relations on $x$ are exactly those annihilating both $U,V$.

Thus $x,y$ are independent. Their span is the rational plane $L=\langle U,V\rangle$, and the lattice of linear forms vanishing on it has rank two and log covolume $H_1+O(1)$. Take two independent forms from the product bound of proof §2. As neither has log norm below $b_1 N$ we have
$$
 H_1\ge 2b_1 N-O(1),\qquad
 \log\|\ell_i\|_1\le H_1-b_1 N+O(1)\quad (i=1,2).                   \tag{13}
$$
Let $\mathcal A$ be the integral lattice of quadrics vanishing on the entire plane $L$, equivalently on its projective line. This lattice has rank seven and
$$
                      \log\operatorname{covol}\mathcal A=3H_1+O(1).
                                                                         \tag{14}
$$
Indeed take an integral basis $a,c$ of the saturated lattice in $L$ and form the three columns $a^{[2]},(a+c)^{[2]}-a^{[2]}-c^{[2]},c^{[2]}$. They are primitive jointly, meaning that their maximal minors have gcd one. To see this, extend $a,c$ to a unimodular basis and apply the induced invertible integral transformation on the monomial vectors. For the first two standard axes the columns are three coordinate vectors. The orthogonal complement is $\mathcal A$. Replacing $a,c$ by a real orthonormal basis changes their three-fold wedge by the cube of the basis-change determinant, by the symmetric square in dimension two. For orthonormal input this wedge has norm bounded above and below on the compact set of such pairs. The input area is $\exp(H_1+O(1))$, proving (14). Over $\mathbb Q$ the products of $\ell_1,\ell_2$ with coordinate variables span the space of $\mathcal A$, as is seen in coordinates taking them as two variables.

## 2. Counting the short vectors

Take eight independent quadrics from the length-product bound on the exact relation lattice as in proof §2, ordered by coefficient $\ell^1$ norm. Their sum of log norms is at most $H_1+H_x+O(1)$. Let $j$ of these have log norm $\le b_1 N$, and let $a_i$ be the sum of the first $i$ log norms for $i\le j$. All $j$ belong to $\mathcal A$, since $S=T=0$ and, by the failure of the second conclusion, $Q=0$ makes the polynomial (4) identically zero. Thus $j\le7$ and
$$
                    a_j+(8-j)b_1 N\le H_1+BN+o(N).                   \tag{15}
$$

Whenever $j\ge2$, the first two quadrics are coprime over $\overline{\mathbb Q}$. A common factor would be a unique common linear factor, rational up to scaling. One of the two rational linear factors would vanish at $x$ and have primitive coefficient log norm at most $b_1N+O(1)<b_0N$ by the product estimate in proof §2, a contradiction.

[The line resultant](elimination.md) in §1 applied to the first two quadrics shows
$$
           H_1\le 2a_2+O(1),\qquad a_j\ge jH_1/4-O(1)
                                  \quad (j\ge2),                       \tag{16}
$$
by ordering the norms. For $j=0,1$, (15) contradicts $7b_1>2B-I$ since $H_1\le (B-I)N+o(N)$. For $j=2,3,4$, (15) and (16) give
$$
       (8-j)b_1 N\le (2-j/4)BN+o(N),
$$
impossible since $b_1>B/4$.

Finally, for $5\le j\le7$, extend the $j$ vectors to seven independent members of $\mathcal A$ by the products in §1. By (13), (14) and the volume bound by the product of lengths,
$$
             3H_1\le a_j+(7-j)(H_1-b_1N)+O(1).
$$
An independent full-rank integral list spans a sublattice, which is enough for this direction of the inequality. Substituting (15) now gives
$$
         BN+o(N)\ge (j-5)H_1+(15-2j)b_1N\ge 5b_1N-O(1),
$$
again impossible. This proves the claim.

## 3. What the test observes

For a proposed minimum polynomial of $G$, suppose (3) holds with real target $G$ and there is no simultaneous linear relation of log norm at most $107.45N$ on the four chosen coordinates. Under $F(G)=0$ a form passing (6) with $Q\ne0$ must exist within this radius, and the form just proved to exist satisfies $W/Q=\sigma$. When $r\ne2\theta$ every form passing (6) with $Q\ne0$ in this radius must give that same ratio by (1). If additionally $F(\theta)\ne0$, every such form satisfies
$$
                  \nu_2(Q)\ge 2s_N-\nu_2(F(\theta)),
$$
by evaluating (4) at $\theta$. Thus a contrary ratio or a valuation failure on any one of these forms suffices against that proposal. The leading coefficient $Q\ne0$ allows division. It does **not** say that the small value $P(V-GU)$ is nonzero. A failure of one of the necessary conditions at unbounded indices is still needed for this strategy.

## 4. A nonzero coefficient without any quadratic hypothesis

Now take **any fixed nonzero real number** in the real bounds (3), denoted $G$ here for the Catalan application. Keep **all** the divisibility conditions there. Fix $r\in\mathbb Q$. Put $b_2=128.26$, so
$$
                  7b_2>836+d,\qquad b_2<2\delta+2d+2e.
$$
For every sufficiently large index and any four such coordinates, either there is a nonzero integral linear form annihilating $U,V$ of log norm at most $b_2 N$, or there is an integral quadratic form of log norm at most $b_2 N$ with
$$
                     S=0,\qquad D_N^2\mid W,\qquad Q\ne0.             \tag{17}
$$
In particular the latter conclusion holds on any simultaneous array whose linear relations through that radius have codimension at least four, using four of its coordinates. There is no hypothesis on the algebraic degree of the real number.

To prove this assume no linear relation of that size. If $U,V$ are dependent they cannot both vanish under this assumption. Write $U=m w,V=n w$ with primitive $w$. If the rational point is high enough that every integral linear relation has log norm exceeding $b_2 N$, its log height is at least $3b_2N-O(1)$ by the length-product bound. Yet $D_N\mid m$ by primitivity and $m\ne0$ by the real error bound. Thus the height is at most $(418-d)N+o(N)$, impossible since $3b_2>418-d$.

In the independent case use the same rational plane $L$ and its Plücker height $H_1=h(U\wedge V)$. The estimates (13)–(14) hold with $b_1$ any fixed number strictly below $b_2$ with $7b_1>836+d$, by their purely rational proofs. The lattice of integral forms satisfying the first two conditions of (17) has rank nine and log covolume at most $(836+d)N+o(N)$. Indeed $\operatorname{den}(r)S/D_N$ is a nonzero integral linear functional in the ten coefficients, of log norm at most $(836-d)N+o(N)$ by (3). It is nonzero by independence, since its coefficient matrix would otherwise give $U\otimes(V-rU/2)+(V-rU/2)\otimes U=0$. Its integral kernel has covolume at most its norm. The condition on $W$ costs index at most $D_N^2$.

Any member of this lattice of log norm at most $b_2 N$ with $Q=0$ has $W=0$. Indeed $P(V-XU)=W$ identically, so $|W|\le\exp((b_2-2\delta+o(1))N)$ and $\nu_2(W)\ge 2s_N$ by evaluating at $G$ and at $\theta$. Combine with the odd divisor of $W$. Thus, if the second conclusion fails, all the short members belong to $\mathcal A$.

Take nine independent vectors by the product bound and order them by length. Use $j,a_j$ as in §2 with the new $b_1$. We have $j\le7$ and
$$
                      a_j+(9-j)b_1 N\le(836+d)N+o(N).
$$
For $j=0,1$ the left side is at least $8b_1N$. For $2\le j\le4$, (16) applies since the short quadrics vanish on $L$ and a common linear factor would contradict the linear exclusion at the larger $b_2$. By (13) the left side is at least $(9-j/2)b_1N-O(1)\ge7b_1N-O(1)$. For $5\le j\le7$ use the same extension to seven vectors as in §2, giving $a_j\ge(j-4)H_1+(7-j)b_1N-O(1)\ge(j-1)b_1N-O(1)$. All cases contradict $7b_1>836+d$. This proves (17) under the linear exclusion.

When $r\ne 2\theta$, (17) gives $|Q|\ge\exp((2d+e+o(1))N)$ by the polarization in proof §1. Consequently
$$
          \left|\frac WQ-(rG-G^2)\right|
                \le\exp((b_2-2\delta-2d-e+o(1))N)<\exp(-17N).
$$
In fact the same error bound holds for the primitive linear form. Put $\Delta=\gcd(Q,W)>0$, $q=|Q|/\Delta$ and $p=\operatorname{sign}(Q)W/\Delta$. The congruences give $D_N^2\mid\Delta$ and
$$
            W=(r\theta-\theta^2)Q+P(V-\theta U),\qquad
            \nu_2(\Delta)\ge s_N-O(1).
$$
Consequently
$$
   |p-(rG-G^2)q|\le\exp((b_2-2\delta-2d-e+o(1))N)
                      <\exp(-17.4N).
$$
When also $r\ne2G$, the identity $(r-2G)Q=P[U,V-GU]$ yields
$$
         1\le q,\qquad \max(|p|,q)\le\exp((B+b_2-2d-e+o(1))N)
                                <\exp(400.67N).
$$
These are size bounds for forms with the specified trace and congruence structure. No lower bound for their absolute value is obtained.

Under the proposed quadratic equation with that trace, the ratio would have to be **exactly** $\sigma$ for large indices by (1). Forcing the ratio to fail this equality remains open.

## 5. Sharpness check on the linear alternative

One might suspect that every four coordinates satisfying (3) automatically have a common linear relation short enough for §4. Here is a check at unbounded indices, including the construction of four coordinates with a nonzero leading coefficient in the sense of (17). **Only the arithmetic profile is imposed.** These coordinates need not satisfy any moment matrix equations.

For any fixed irrational real target $\xi$, use the rates in (3), replacing $\alpha$ by $\xi$. Prescribe $D_N,s_N,\theta$ there for all positive integers $N$. On any such four coordinates the least coefficient $\ell^1$ norm of a nonzero integral simultaneous linear relation has log at most
$$
             \left(\frac{B-I}{2}+o(1)\right)N,\qquad
                    \frac{B-I}{2}=167.08289\ldots .                   \tag{18}
$$
Indeed for independent $U,V$ this follows by taking two linear forms as in (13) and using $H_1\le(B-I)N+o(N)$. In the dependent case the argument of §4 gives an upper rate $(418-d)/3$ or a coordinate relation. The rate in (18) is attained along an unbounded sequence for every such $\xi$.

Choose primitive $(q,p)$, $q>0$ arbitrarily large, with $|p-\xi q|\le 1/q$. For existence partition the unit interval into $m$ equal parts and use $m+1$ fractional parts of multiples of $\xi$. Subtracting and reducing gives $q\le m$ with error at most $1/m$, and irrationality forces unbounded reduced denominators. Complete to a unimodular matrix $J$ with columns $(q,p),(q',p')$ using Bézout, reducing $q'$ modulo $q$ so $|q'|\le q$. Then $|p'-\xi q'|\le 2/q$ by the determinant. Take $N$ a nearest integer to $2\log q/(418+\delta)$, passing to strictly increasing $N$.

In the input coordinates of $J$, take the inverse image of the lattice of $(u,v)\in\mathbb Z^2$ with $D_N\mid u$ and $\nu_2(v-\theta u)\ge s_N$. Its index is $D_N 2^{s_N+1}$. Indeed $u$ must be even, and for each multiple of $2D_N$ there is exactly one admissible residue of $v$ modulo $2^{s_N}$. Use the length-product bound to choose two independent integral columns $w_1,w_2$ of this preimage with lengths $l_1\le l_2$ in $\ell^1$ and
$$
               D_N 2^{s_N+1}\le l_1 l_2\ll D_N 2^{s_N+1}.
$$
Put $R_i=\lfloor\exp(BN/2)/l_i\rfloor$. Both grow exponentially since $B/2>I$, and $\log(R_1R_2)=(B-I)N+o(N)$. Set
$$
 k=\lfloor\sqrt{R_1R_2}/4\rfloor,\qquad c=\min(k,R_2),\qquad
 f=\lceil k/c\rceil .
$$
Then $k f\le R_1$. If $c=k$ this follows from $k\le R_1$, otherwise $k f\le 2k^2/R_2$. Use the four columns of
$$
       \begin{pmatrix}U^{\mathsf T}\\ V^{\mathsf T}\end{pmatrix}
           = J [\,w_1\ \ w_2\,]
              \begin{pmatrix}1&k&k f&0\\0&0&1&c\end{pmatrix}.         \tag{19}
$$
The two local conditions are preserved. Every input to $J$ has norm at most $2\exp(BN/2)$. Output coordinates have size $O(q\exp(BN/2))$ and real errors $O(\exp(BN/2)/q)$, giving exactly the rates in (3). The implied constants can depend on $\xi$.

Any integral relation $a$ on these columns of norm less than $k$ has $a_1=0$ by reduction modulo $k$, then $a_3=-c a_4$ and $a_2=f c a_4$. Since $fc\ge k$, this forces $a=0$. Conversely $(-k,1,0,0)$ is a relation. This proves sharpness in (18). The choice of slots is independent of $r$.

Thus for any fixed $r$ these slots supply (17) along the unbounded sequence, including the ratio estimate for $r\ne2\theta$. This applies to the target $G$ on just the hypothesis of its irrationality. For a quadratic irrational of trace $r$ the very same construction also supplies the exact ratio $\sigma$ in §3. It tests the feasibility of a nonzero coefficient and leaves open the required nonzero error for $G$.
