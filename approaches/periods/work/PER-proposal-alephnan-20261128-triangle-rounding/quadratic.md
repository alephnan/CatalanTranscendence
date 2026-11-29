# A prime interval excludes bounded quadratic resultants

Fix the order $n=1$. For $m=h+k$ and nonnegative integers $h,k$, write the positive-leading primitive pencil as $P_{m,h}(X)=AX-B$, with $A>0$ and $\gcd(A,B)=1$. The root is $B/A=G-\lambda_{m,h}$. For every fixed real quadratic irrational $\alpha$ and every sequence with $m\to\infty$ and $h/m\to x\in(0,1/4)$,
$$
                     A^2\,|\alpha-B/A|\ \longrightarrow\ \infty.       \tag{1}
$$
This statement uses the prime-divisibility lemma of PR #89 and the affine moment recurrence of PR #12. It makes no assumption on the arithmetic nature of $G$. The application to a conjugate of $G$ is conditional on such a conjugate existing. The argument gives divergence without a lower bound exponential in $m$.

## 1. Two facts about the reduced denominator

The weighted rational form is $U+VX$, where $U$ and $V$ are the $k$th signed binomial sums of $a_{h+j}$ and $b_{h+j}$, respectively. The arcsine mass gives $0<V\le1$, and $B/A=-U/V$ in lowest terms. For $n=1$, (9) of PR #89 gives $v_p(A)=2$ whenever
$$
      p>11,\qquad \max\{\max(h,k)+1,\,2(\min(h,k)+1)\}<p<m.
$$
This statement is after removing the content of the integer pencil. If $h/m\to x\in(0,1/4)$, the lower endpoint divided by $m$ tends to $1-x$. Fix $1-x<c_0<c_1<1$. For all sufficiently large $m$ **every** prime of $(c_0m,c_1m)$ divides $A$. This individual divisibility is the arithmetic input. In particular $A\to\infty$. [PR #89, primitive lemma (9), submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

We also need an upper bound on $\log A$. A deliberately coarse common denominator for all $a_j,b_j$ through $j=m$ is
$$
       D_m=\prod_{j=1}^m (2j)(4j-3)!\,(4j)(4j-1).
$$
Indeed the multiplier in step $j$ of the affine recurrence has denominator $2j$, and the inhomogeneous term has a denominator dividing $(4j-3)!(4j)(4j-1)$. Induction from $(a_0,b_0)=(0,1)$ clears both coefficients simultaneously, and earlier denominators divide $D_m$. The integers $D_m U,D_m V$ represent the pencil. Thus $A$ divides $D_m V$, and $1\le A\le D_m$. The factorial bound $\log(n!)\le n\log n$ gives
$$
                         \log(2A)=O(m^2\log(m+2)).                  \tag{2}
$$
[PR #12, equations (4) and (5), submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md)

## 2. A quadratic form on a fixed nonzero level

We prove the following more general assertion. Suppose every prime in a fixed interval $(c_0m,c_1m)$ divides a positive integer $A_m$, with $0<c_0<c_1$ fixed and $\log(2A_m)=O(m^C)$ for some fixed $C>0$. The index $m$ may run through any sequence tending to infinity. For every fixed integral binary quadratic form
$$
            Q(B,A)=aB^2+bBA+cA^2,\qquad a>0,\quad
            \Delta=b^2-4ac>0\ \text{nonsquare},
$$
and any integers $B_m$, we have $|Q(B_m,A_m)|\to\infty$.

Otherwise a subsequence gives the same signed integer $s=Q(B,A)$ at every index. It is nonzero since $A>0$ and $Q(X,1)$ is irreducible over $\mathbb Q$. In $K=\mathbb Q(\sqrt\Delta)$, let a bar denote conjugation and set
$$
             z=2aB+bA+A\sqrt\Delta,\qquad z\bar z=4as=:D\ne0.       \tag{3}
$$
Both $z$ and $\bar z$ are algebraic integers. Their principal ideals divide $(D)$, so there are only finitely many possibilities for $(z)$. Pass to an infinite subsequence on which $(z)=(\gamma)$, choosing $\gamma$ from that subsequence. The units of this real quadratic field are $\{\pm\epsilon^j:j\in\mathbb Z\}$ for a fundamental unit $\epsilon>1$ in our chosen embedding. Consequently
$$
       w=\frac{z}{\bar z}=\rho\,\eta^j,\qquad
       \rho=\frac{\gamma}{\bar\gamma},\quad
       \eta=\frac{\epsilon}{\bar\epsilon}\in\mathcal O_K^\times .     \tag{4}
$$
Both $\rho$ and $\eta$ have norm one. For every forced prime $p\nmid 2D\Delta$ and every prime ideal $\mathfrak p$ above it, $\bar z$ is invertible modulo $\mathfrak p$ and $z-\bar z=2A\sqrt\Delta\equiv0$. Hence
$$
                              w\equiv1\pmod{\mathfrak p}.            \tag{5}
$$
[Dirichlet's unit theorem, Milne, *Algebraic Number Theory* v3.08, Theorem 5.1](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### 2a. When the orbit ratio has a nonzero finite valuation

Suppose $v_{\mathfrak q}(\rho)=v\ne0$ at a prime ideal of $K$, with normalized integer valuation. Choose an odd prime $\ell$ not dividing $v$. Pass to an infinite subsequence with $j\equiv r\pmod\ell$ and put $u=\rho\eta^r$. Then $v_{\mathfrak q}(u)=v$. Let
$$
            L=K(\zeta_\ell),\qquad E=L(u^{1/\ell}).
$$
The degree $[L:K]$ divides $\ell-1$, and $L/K$ is Galois. Every ramification index over $\mathfrak q$ therefore divides $\ell-1$. Thus $u$ still has a valuation coprime to $\ell$ at every prime of $L$ over $\mathfrak q$, so it cannot be an $\ell$th power in $L$. In particular $E\supsetneq L$.

Both fields are Galois over $\mathbb Q$. For $E$, every automorphism on $L$ sends $u$ to $u$ or $u^{-1}$, since $u\in K$ has norm one. All roots of both binomials are in $E$, because $\zeta_\ell\in L$. This proves normality, and characteristic zero gives separability.

Unramified rational primes splitting completely in $L$ but not in $E$ have natural prime density
$$
                              [L:\mathbb Q]^{-1}-[E:\mathbb Q]^{-1}>0 .
$$
In particular every $(c_0m,c_1m)$ for sufficiently large $m$ contains such a prime outside any fixed finite exceptional set. Indeed a set of natural prime density $\delta>0$ has $\big(\delta(c_1-c_0)+o(1)\big)m/\log m$ primes in the interval, by differencing its counting function and applying the prime number theorem. The fields, the residue $r$ and the interval constants have all been fixed *before* letting $m$ grow. [Chebotarev in natural density, Milne v3.08, Definition 8.30 and Theorem 8.31](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

Choose this $p$ excluding $\ell$, the primes of (3), the ramified primes, and the primes in the numerator or denominator ideals of $u$. At any prime of $L$ above $p$, the residue field is $\mathbb F_p$ and it contains all $\ell$th roots of unity. If $u$ were an $\ell$th power in that residue field, all roots of $X^\ell-u$ would lie there and be distinct. Frobenius would fix the roots and $L$, so $p$ would split completely in $E$. More explicitly, the roots are local units with distinct reductions outside the excluded primes, making reduction injective on this finite set of roots. But (4) and (5) give $u\equiv\eta^{-(j-r)}$, an $\ell$th power. This is a contradiction.

### 2b. When the orbit ratio is a unit

Otherwise $\rho$ has zero valuation at every finite prime, so $w\in\mathcal O_K^\times$. Write $w=\pm\epsilon^t$. At fixed norm $D$, (3) gives
$$
       |2aB+bA|^2=\Delta A^2+D,\qquad
       \max(|z|,|\bar z|)=O(1+A).
$$
Since $z\bar z=D$, both $|w|$ and $|w|^{-1}$ are $O((1+A)^2)$. Thus $|t|=O(\log(2A))=O(m^C)$. The case $w=1$ forces $A=0$. The case $w=-1$ forces $\Delta A^2=-D$, which bounds $A$. As the forced prime divisors give $A\to\infty$, we may take $N=2|t|\ge1$.

There are $\asymp m/\log m$ rational primes in $(c_0m,c_1m)$ that split in $K$. For each such prime outside the finite exceptions choose one prime ideal above it, and let $d$ be the multiplicative order of the reduction of $\epsilon$ in $\mathbb F_p^\times$. By (5), $\epsilon^{2t}\equiv1$. Hence $d$ divides both $N$ and $p-1$. Count all the primes satisfying these restrictions for the *same* $N$.

- For $d\mid N$ with $d\le\sqrt m$, each prime of order $d$ divides the nonzero integer $|N_{K/\mathbb Q}(\epsilon^d-1)|$. Its logarithm is at most $d\log\epsilon+\log4$ since $|\bar\epsilon|=\epsilon^{-1}$. Its distinct prime divisors in the interval therefore number $O((d+1)/\log m)$.
- For $d\mid N$ with $d>\sqrt m$, the congruence $p\equiv1\pmod d$ allows at most $c_1m/d+1=O(\sqrt m+1)$ integers in the interval.

Together these bounds give $O(\tau(N)\sqrt m)=m^{1/2+o(1)}$ primes, which is $o(m/\log m)$. Here $\tau(N)=N^{o(1)}$ in the usual upper-bound sense and $N=O(m^C)$. Explicitly, for any fixed $e>0$, the factors $(j+1)/q^{ej}$ are at most one at all large primes $q$ and have bounded supremum in $j$ at the finitely many small primes. Multiplication yields $\tau(N)\ll_e N^e$, including bounded $N$. This contradicts the required number of split primes and finishes the proof of the assertion.

## 3. Return to the exact rounding target

Let $T(X)=aX^2+bX+c$ be the primitive minimal polynomial of any fixed real quadratic irrational $\alpha$, and write $\alpha'$ for its other root. For $P=AX-B$ we have exactly
$$
       \operatorname{Res}(T,P)=A^2 T(B/A)
         =Q(B,A)=aA^2(B/A-\alpha)(B/A-\alpha').                    \tag{6}
$$
If (1) failed, a subsequence would satisfy $A^2|B/A-\alpha|\le C'$ for some finite $C'$. Since $A\to\infty$, the other factor tends to $\alpha-\alpha'\ne0$. This would bound (6), which Sections 1 and 2 exclude.

In particular, suppose that $G$ is quadratic with a smaller real conjugate $\alpha$. At $x=x_\alpha$, PR #89 gives $F(x)=G-\alpha$. For each nearest integer $h_m$ to the exact root $H_m(x)$, set $A_m=\operatorname{den}(G-\lambda_{m,h_m})$. The derivative estimate in the [rounding proof, Sections 2–3](rounding.md) gives
$$
       |\alpha-B/A_m|=|\lambda_{m,h_m}-F(x)|
         \asymp_x \frac{\|H_m(x)\|_{\mathbb Z}}{m}.
$$
This also covers ties. Since $h_m/m\to x$, (1) yields
$$
                 \frac{A_m^2}{m}\,\|H_m(x_\alpha)\|_{\mathbb Z}
                    \ \longrightarrow\ \infty .                     \tag{7}
$$
For any integer $h$ in a bounded strip about $H_m(x)$ the analogous estimate uses $|h-H_m(x)|$ and the denominator of that same $h$. Comparing the nearest-integer distance with a denominator from a different rounding would lose this implication.

Finally, conditionally on $G$ having any fixed degree $d\ge2$ with primitive minimal polynomial $T$, the order-one family satisfies
$$
              \min_{0\le h\le m}|\operatorname{Res}(T,P_{m,h})|
                         \ \longrightarrow\ \infty .                 \tag{8}
$$
Indeed a bounded sequence has a subsequence with $h/m$ converging in $[0,1]$. Off the exceptional slopes, PR #89, Section 3, already proves divergence, including at $0$ and at the support endpoint $1/4$. At a remaining slope, (6) and Section 2 cover degree two. For $d\ge3$, Roth's theorem at the smaller real conjugate gives $\liminf m^{-1}\log|\operatorname{Res}(T,P)|\ge2x(d-2)>0$ as in the [rounding proof, Section 4](rounding.md). The off-exceptional bounds used here are from the pinned revision of #89. [PR #89, actual resultant and exceptional slopes](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md) · [Roth, 1955, p. 2, Theorem](https://doi.org/10.1112/S0025579300000644)

The fixed-level argument leaves open whether the quadratic resultant can grow as $\exp(o(m))$ along an exceptional subsequence. As the level $s$ varies, the choice of orbit, the fields in Section 2a, and the index from which the prime counts apply may all change. A rate claim would need bounds uniform in those data. Equations (7)–(8) use the single rational root at order one. Separate work on bounded higher orders under the quadratic hypothesis appears in [PR #93's claim review](https://github.com/alephnan/CatalanTranscendence/blob/1b39a47843a64d5423d5b90a446bda2eaa508560/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-growth/README.md).
