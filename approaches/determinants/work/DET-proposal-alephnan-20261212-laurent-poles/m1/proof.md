# An irrationality exponent for Catalan’s constant using a Laurent reduction at the negative endpoint

## 1. Rate check and statement

**Theorem (proved here, target M1, author manuscript).** Let
$$
 G=\sum_{j=0}^\infty\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4}),
$$
where the character is the primitive odd character modulo four. For every real
$\mu>64125792/695983$, every sufficiently large positive integer $b'$ and every integer $a$ one has $|G-a/b'|>(b')^{-\mu}$. In particular
$$
        \mu(G)\le\frac{64125792}{695983}
               =92.1370090936\ldots <92.138 .
$$
The starting denominator is ineffective. There is no quadratic exclusion, assertion of linear independence with $\pi^2$, or transcendence conclusion. The proof is submitted for review.

Take $N\ge1$ integral and use the design
$$
 (n,b,q,g,h,\kappa,w)=(56,7,2,6,-1,-4,9)N,\qquad
 d=\frac{n-g-\kappa}{N}=54.
$$
The criterion compares a nonzero rational value of a cleared minor with an upper bound on the entire disk of radius $e^{-\rho N}$. The minor may depend on the rational argument. The decay $D$ and the log clearing cost $\Lambda$ below are per $N^2$, and all logs are natural. We need a positive gap $\eta=D-\Lambda$ and $\mu\eta>d\rho$. Our bounds are
$$
 \begin{aligned}
 D&=6458.45611,& \Lambda&=6312.29968,&
 \eta&=146.15643,\\
 \rho&=56\cdot4.45318=249.37808,&
 d\rho/\eta&=64125792/695983 .
 \end{aligned}                                                     \tag{1}
$$
The arithmetic includes all necessary prime powers and a factorial of log size $o(N^2)$ to pass from integral values to integral coefficients. For each nonzero integer polynomial we take coefficients in ascending powers, divide by the gcd, and choose the leading coefficient positive. The bound is already sufficient before division by that content. All estimates pertain to the same minors.

**Numerical checks.** The [replay](replay.py) reproduces the rate $269.786965\ldots$ in [Litsey v7, §§2 and 8][v7] and $238.979062\ldots$ for [G239, §§1–3][g239]. It also checks the threshold arithmetic of [#184, §1][prior] from its stated rates. These are comparison controls. The [primitive calculations](controls.md) at two rounded versions of the present design and the exact shape for $N=1$ give the following diagnostic logs per $n^2$. If $P=f\det\widehat{\mathcal A}$ is primitive, these are $-\log|\det\widehat{\mathcal A}(G)|$, $\log|f|$ and $-\log|P(G)|$, divided by $n^2$. The asymptotic gap in these units is at least $\eta/56^2$.

| $(n,b,q,g,h,\kappa,w)$ | Degree | Raw decay | Primitive cost | Net |
| --- | ---: | ---: | ---: | ---: |
| $(14,2,1,2,0,-1,2)$ | 13 | 1.9252166 | 1.5892162 | 0.3360004 |
| $(28,4,1,3,-1,-2,5)$ | 27 | 1.9109230 | 1.7300396 | 0.1808834 |
| $(56,7,2,6,-1,-4,9)$ | 54 | 1.9886069 | 1.8507896 | 0.1378173 |

For $N=4096,16384,65536$ in the exact design, adding just the factorial cost $\log((dN)!)/N^2$ to $\Lambda$ gives thresholds $92.23107,92.16339,92.14432$. Other lower-order terms are omitted from this illustration. Neither set of checks gives an effective threshold.

**Change of method.** [G239, Theorem 1.1][g239] states $238.9791$ and the accompanying remark reports $238.5225$ for an alternate computation. [The pole determinant of #184, §1][prior] gives an author bound below $131.033$ by counting filtered kernels only at primes above twice the pole order. Here the denominator of the first input has a larger order $w=9N$ and the nominal exponent $h_P=-5N$ is negative. This lowers the growth at infinity while retaining a positive zero order $h_P+w=4N$ at $1$. For primes smaller than twice the pole order the reduced moment may involve a rational function with a pole in the new variable. The [Laurent transfer](../laurent.md) recovers a common denominator and permits the full kernel calculation on $N<p\le(51/2)N$ as $N$ grows. The determinant estimate on the disk uses a new trial for these terminal orders. The positive gap in (1) warrants the full proof. See [scope and attribution](../scope.md) for the review status.

## 2. The minors

Put
$$
 L=n+b+q,\quad C=L+g,\quad H=C+h,\quad A_0=b+q+2g,\quad
 h_P=h+\kappa,\quad h_D=h-\kappa .
$$
Thus $(A_0,L,C,H,h_P,h_D)=(21,65,71,70,-5,3)N$.
Set $B_j(s)=s^{b+j}(1-s)^q$, $0\le j<n$. For the rational rows $(P,D_*)$ use the physical moment and slope
$$
 \begin{aligned}
 M_j(P,D_*)&=\operatorname{FP}\int_{-1}^1\int_0^1
 \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\tfrac32{\bf1}_{t>0}D_*(t)\right)
       \frac{B_j(s)}{1-ts}\,ds\,dt ,\\
 L_j(P)&=4[s^0]\frac{P(1/s)B_j(s)}{\sqrt{1-s^2}} .
 \end{aligned}                                                      \tag{2}
$$
At the negative endpoint keep the finite part, the constant coefficient after integration over $-1+\delta\le t\le1$ and expansion at $\delta=0$. The divergent terms are half-integral powers as justified in [the local formulas](../digits.md). The square root in the coefficient extraction has value one at zero. Write $\widehat{\mathcal A}(X)$ for the matrix of
$M_j(P,D_*)+(X-G)L_j(P)$ on these rows in the indicated order.

* For $A_0\le i<C-\kappa$ take $P=t^i(1-t)^{h_P+w}/(1+t)^w$. Take $D_*$ equal to $(1-t)^{h_D}$ times the truncation through degree $L-1$ of
  $tP/((1-t)^{h_D}\sqrt{1-t^2})$.
* For $L\le i<C+\kappa$ take $P=0$ and $D_*=t^i(1-t)^{h_D}$.

These are separate index sets. Their sizes are $54N$ and $2N$. The rows are a basis for pairs with $(1+t)^wP$ polynomial of degree $<H+w$ and $D_*$ polynomial of degree $<H$, satisfying the orders at $1$ of at least $h_P+w,h_D$ respectively, $P=O(t^{A_0})$, and contact
$$
                D_*\equiv tP/\sqrt{1-t^2}\pmod {t^L}.
$$
Indeed the first component has a free quotient of length $C-\kappa-A_0=n-g-\kappa$ after imposing the pole allowance and two prescribed zeros. Contact uniquely fixes the first $L$ coefficients of the quotient of $D_*$ by $(1-t)^{h_D}$. There are $g+\kappa$ free coefficients above these. The same description applies modulo any odd prime. The [moment evaluation](../digits.md#1-rational-arrays-and-the-pencil) shows that the coefficients of the matrix belong to $\mathbb Q$. In particular contact cancels the $\zeta(2)$ contribution in all raw columns before the finite differences of order $q$.

Delete $e\le2$ first-range rows $I$ and $e$ arbitrary columns $J$. Use
$$
          P_{I,J}(X)=\det\widehat{\mathcal A}(X)_{I^c,J^c}.
$$
The zero-slope rows ensure $\deg P_{I,J}\le dN$ whenever the polynomial is nonzero. No determinant size is chosen by a primality condition.

## 3. Three estimates

1. **Nonvanishing at the requested point.** The [Wronskian proof](rank.md) gives rank at least $n-2$ at every complex input. The pure tail rows are independent there. They can be extended to a row basis, so the complementary deleted rows all lie in the first range. Choosing independent columns gives a nonzero allowed minor.
2. **Clearing.** The [local moment formulas](../digits.md), [dyadic estimate](digits.md), [residue-space count](corank.md) and [prime integral](arithmetic.md) give a single positive integer $B_N$ with $\log B_N\le(\Lambda+o(1))N^2$ and $B_N P_{I,J}\in\mathbb Z[X]$ for all allowed minors. The proof uses the prime number theorem. Uniformity includes the choice of the rational input because the coefficient multiplier is fixed before that choice.
3. **Complex disk.** By the [change of local frame](analytic.md), for $|X-G|\le e^{-\rho N}$ every allowed minor satisfies
$$
               |P_{I,J}(X)|\le \exp((-D+o(1))N^2).                  \tag{3}
$$
   After elimination of the solved Taylor conditions, the change at $z=0$ supplies precisely the slope in (2). The nonunit pivot factor $2^{w(h_D+2q)}$ is included. The [volume inequality](../energy.md) bounds the determinant by an energy, and the [trial with modified interpolation](surface.md) certifies both its value and the allowed perturbation. The final border in [§6](analytic.md#6-arbitrary-allowed-deletions) uses distinct circles for separate coefficient extractions, making the error uniform even for indices that grow with $N$.

The proofs of the three estimates are included here. In particular there is no invocation of a conditional rate, of irrationality of $G$, or of a numerical lower bound on the determinant.

## 4. The rational contradiction

Fix $\mu>d\rho/\eta$ and choose a constant $v$ with $d/\eta<v<\mu/\rho$. For each sufficiently large integer $b'$ take $N=\lceil v\log b'\rceil$. Suppose some integer $a$ satisfies $|G-a/b'|\le(b')^{-\mu}$. Since $N/\log b'\to v$ this rational number is in the disk of (3). Choose an allowed minor nonzero there. Its denominator divides $(b')^{dN}$ after multiplication by $B_N$. Consequently
$$
      1\le (b')^{dN} B_N |P_{I,J}(a/b')|
        \le\exp\big((d/v-\eta+o(1))N^2\big)<1
$$
for every sufficiently large $b'$. This contradiction proves the theorem, with no coprimality restriction.

[v7]: https://hexagonmath.org/pdf/2610.00187v7
[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[prior]: https://github.com/alephnan/CatalanTranscendence/blob/012dca35d4494bb8f1fdccff151c813dde9698ef/approaches/determinants/work/DET-proposal-alephnan-20261212-negative-end/proof.md
