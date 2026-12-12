# A disk estimate for the split moment determinants of Catalan’s constant

## 1. Rate check and statement

**Theorem (proved here, target M1, author manuscript).** Let
$$
 G=\sum_{j=0}^\infty\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4}),
$$
where the character is the primitive odd character modulo four. For every real
$\mu>88211203357/393168384$, every sufficiently large positive integer $b'$ and every integer $a$ one has $|G-a/b'|>(b')^{-\mu}$. In particular
$$
        \mu(G)\le\frac{88211203357}{393168384}
               =224.3598594056\ldots <224.36 .
$$
The starting denominator is ineffective. There is no quadratic exclusion, assertion of linear independence with $\pi^2$, or transcendence conclusion. The proof is submitted for review.

Take $M\ge1$ integral, $N=128M$, and use the design
$$
 (n,b,q,g,h,\kappa)=(7424,1113,380,673,483,90)M,\qquad
 d=\frac{n-g-\kappa}{N}=\frac{6661}{128}.
$$
The criterion compares a nonzero rational value of a cleared minor with an upper bound on the entire disk of radius $e^{-\rho N}$. The minor may depend on the rational argument. The decay $D$ and the log clearing cost $\Lambda$ below are per $N^2$, and all logs are natural. We need a positive gap $\eta=D-\Lambda$ and $\mu\eta>d\rho$. Our bounds are
$$
 \begin{aligned}
 D&=7481.5015,& \Lambda&=7420.06894,&
 \eta&=61.43256,\\
 \rho&=58\cdot4.56653=264.85874,&
 d\rho/\eta&=88211203357/393168384 .
 \end{aligned}                                                     \tag{1}
$$
The arithmetic includes all necessary prime powers and a factorial of log size $o(N^2)$ to pass from integral values to integral coefficients. For each nonzero integer polynomial we take coefficients in ascending powers, divide by the gcd, and choose the leading coefficient positive. The bound is already sufficient before division by that content. All estimates pertain to the same minors.

**Numerical checks.** The [replay](replay.py) reproduces the rate $269.786965\ldots$ in [Litsey v7, §§2 and 8][v7] and $238.979062\ldots$ for [G239, §§1–3][g239]. These are controls for the arithmetic comparison. With the present design the following displayed rates add $\log((dN)!)/N^2$ to $\Lambda$, leaving the other lower order terms out. The last column is $d\rho$ divided by that adjusted gap. These are finite checks of the normalization alone. They do not provide an effective threshold.

| $N$ | Degree cap | Added log cost per $N^2$ | Threshold |
| ---: | ---: | ---: | ---: |
| 4096 | 213152 | .14318103 | 224.88400 |
| 16384 | 852608 | .04019835 | 224.50677 |
| 65536 | 3410432 | .01115037 | 224.40059 |

As a separate finite check, the [primitive determinant replay](controls.md#4-primitive-determinants)
uses the full pencil at three smaller polynomial shapes with positive split.
Writing $R=\det\widehat{\mathcal A}$ and $fR$ for its positive-leading
primitive normalization, the entries are $-\log|R(G)|$, $\log|f|$ and
$-\log|(fR)(G)|$, each divided by $n^2$. The exact enclosures exclude zero
at each of these sizes. All three shapes are outside the asymptotic ray.

| $(n,b,q,g,h,\kappa)$ | Degree | Raw decay | Primitive cost | Net decay |
| --- | ---: | ---: | ---: | ---: |
| $(12,2,1,1,1,1)$ | 10 | 1.9815542 | 1.6550163 | 0.3265379 |
| $(20,3,1,2,1,1)$ | 17 | 1.9914980 | 1.7812001 | 0.2102978 |
| $(32,5,2,3,2,1)$ | 28 | 2.1253469 | 1.9692469 | 0.1561000 |

**Change of method.** [G239, Theorem 1.1][g239] states $238.9791$ and the accompanying remark reports $238.5225$ for an alternate computation. [The split manuscript #143][split] gives the conditional threshold $224.688773\ldots$ at different ratios. There the analytic hypotheses concern an auxiliary arc, a kernel and a block of endpoint coefficients. Here we impose the two endpoint orders directly, and changing $G$ changes one entry of a local holomorphic matrix. The energy inequality applied to that matrix controls all points of the disk, including possible zeros. It does not establish the hypotheses of #143 at its original parameters. See [scope and attribution](scope.md) for the reused arguments, comparisons and their review status.

## 2. The minors

Put
$$
 L=n+b+q,\quad C=L+g,\quad H=C+h,\quad A_0=b+q+2g,\quad
 h_P=h+\kappa,\quad h_D=h-\kappa .
$$
Thus $(A_0,L,C,H,h_P,h_D)=(2839,8917,9590,10073,573,393)M$.
Set $B_j(s)=s^{b+j}(1-s)^q$, $0\le j<n$. For polynomial rows $(P,D_*)$ use the physical moment and slope
$$
 \begin{aligned}
 M_j(P,D_*)&=\int_{-1}^1\int_0^1
 \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\tfrac32{\bf1}_{t>0}D_*(t)\right)
       \frac{B_j(s)}{1-ts}\,ds\,dt ,\\
 L_j(P)&=4[s^0]\frac{P(1/s)B_j(s)}{\sqrt{1-s^2}} .
 \end{aligned}                                                      \tag{2}
$$
The square root in the coefficient extraction has value one at zero. Write $\widehat{\mathcal A}(X)$ for the matrix of
$M_j(P,D_*)+(X-G)L_j(P)$ on these rows in the indicated order.

* For $A_0\le i<C-\kappa$ take $P=t^i(1-t)^{h_P}$. Take $D_*$ equal to $(1-t)^{h_D}$ times the truncation through degree $L-1$ of
  $tP/((1-t)^{h_D}\sqrt{1-t^2})$.
* For $L\le i<C+\kappa$ take $P=0$ and $D_*=t^i(1-t)^{h_D}$.

These are separate index sets. The rows are a basis for pairs of polynomials of degrees $<H$ satisfying the endpoint divisibilities, $P=O(t^{A_0})$, and contact
$$
                D_*\equiv tP/\sqrt{1-t^2}\pmod {t^L}.
$$
Indeed the first component has a free quotient of length $C-\kappa-A_0=n-g-\kappa$ after removing its two prescribed factors. Contact uniquely fixes the first $L$ coefficients of the quotient of $D_*$ by $(1-t)^{h_D}$. There are $g+\kappa$ free coefficients above these. The same description applies modulo any odd prime. The [moment evaluation](digits.md#1-rational-arrays-and-the-pencil) shows that the coefficients of the matrix belong to $\mathbb Q$. In particular contact cancels the $\zeta(2)$ contribution in all raw columns before the finite differences of order $q$.

Delete $e\le2$ first-range rows $I$ and $e$ arbitrary columns $J$. Use
$$
          P_{I,J}(X)=\det\widehat{\mathcal A}(X)_{I^c,J^c}.
$$
The zero-slope rows ensure $\deg P_{I,J}\le dN$ whenever the polynomial is nonzero. No determinant size is chosen by a primality condition.

## 3. Three estimates

1. **Nonvanishing at the requested point.** The [Wronskian proof](rank.md) gives rank at least $n-2$ at every complex input. The pure tail rows are independent there. They can be extended to a row basis, so the complementary deleted rows all lie in the first range. Choosing independent columns gives a nonzero allowed minor.
2. **Clearing.** The [local moment formulas](digits.md), [residue-space count](corank.md) and [prime integral](arithmetic.md) give a single positive integer $B_N$ with $\log B_N\le(\Lambda+o(1))N^2$ and $B_N P_{I,J}\in\mathbb Z[X]$ for all allowed minors. The proof uses the prime number theorem. Uniformity includes the choice of the rational input because the coefficient multiplier is fixed before that choice.
3. **Complex disk.** By the [change of local frame](analytic.md), for $|X-G|\le e^{-\rho N}$ every allowed minor satisfies
$$
               |P_{I,J}(X)|\le \exp((-D+o(1))N^2).                  \tag{3}
$$
   After elimination of the solved Taylor conditions, the change at $z=0$ supplies precisely the slope in (2). The [volume inequality](energy.md) bounds the determinant by an energy, and the [trial with modified interpolation](surface.md) certifies both its value and the allowed perturbation. The final border in [§6](analytic.md#6-arbitrary-allowed-deletions) uses distinct circles for separate coefficient extractions, making the error uniform even for indices that grow with $N$.

The proofs of the three estimates are included here. In particular there is no invocation of a conditional rate, of irrationality of $G$, or of a numerical lower bound on the determinant.

## 4. The rational contradiction

Fix $\mu>d\rho/\eta$ and choose a constant $v$ with $d/\eta<v<\mu/\rho$. For each sufficiently large integer $b'$ take $N=128\lceil v\log b'/128\rceil$. Suppose some integer $a$ satisfies $|G-a/b'|\le(b')^{-\mu}$. Since $N/\log b'\to v$ this rational number is in the disk of (3). Choose an allowed minor nonzero there. Its denominator divides $(b')^{dN}$ after multiplication by $B_N$. Consequently
$$
      1\le (b')^{dN} B_N |P_{I,J}(a/b')|
        \le\exp\big((d/v-\eta+o(1))N^2\big)<1
$$
for every sufficiently large $b'$. This contradiction proves the theorem, with no coprimality restriction.

[v7]: https://hexagonmath.org/pdf/2610.00187v7
[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[split]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/proof.md
