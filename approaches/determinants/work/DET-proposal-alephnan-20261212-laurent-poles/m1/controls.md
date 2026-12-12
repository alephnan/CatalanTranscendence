# Finite controls for the negative endpoint

**Finite certificate.** These checks test the pole arithmetic, signs and basis factors. Their agreement supplies no uniform bound. All use Python 3.10+ and the standard library with assertions enabled. The proof uses the exact inequalities in [replay.py](replay.py). Floating-point logs are diagnostic only.

## Checking the Taylor determinant

The [modular checker](matrix_check.py) compares the bordered physical array with a direct expansion of the four marked frames, including the perturbation. Work modulo $1000003$, with $G=41$ and $\pi^2/4=19$ as formal substitutions. Use $\epsilon=0,3,-41$. None of these tests requires interpreting an actual period in a finite field.

For the physical matrix use the monomial recurrences and the polar recurrences of [§1](../digits.md). Shift $G$ to $G+\epsilon$ in the first moments. Divide each numerator at infinity by $(1+t)^w$ and then expand its remainder about $-1$ to build the polar terms. Here $w$ denotes the pole order. Use direct series for the contact. Write $Z$ for the bordered determinant (M8) with the physical entries, including the new parameters, after removal of all row and column factors.

For the Taylor determinant use monomial coefficient blocks of length $J_*+e$. Use the units $\pi U,\pi u$ and $\pi^2 V,\pi^2 v$ in the component formulas and their jets, so powers of $\pi$ disappear in the comparison. At $t=0$ take the negative of the scaled fourth component. The series of $\pi^2(S-T\phi)$ at $z=0$ starts with the entire sequence $M(j,0)$ as coefficients, by subtraction under the integral. At $t=0$, the positive powers in $-\pi^2 S$ have coefficients $M(0,j)$ for $j\ge1$, by geometric expansion. The corresponding second series use $-\tfrac32 Z(j,0)$ and $-\tfrac32 Z(0,j)$ in the moment notation.

At $-1$ first remove the already fixed jets of $D$. Then use the scaled $u+i p$ and subtract its multiple by the scaled $T$ from the fourth component. In degree $j$ in $1+t$ the remaining coefficient functions on the first input are respectively
$$
          -m((1+t)^{-j-1}),\qquad K_{j+1}-{\bf1}_{j\ge1}K_j,\qquad
          K_a=M((1+t)^{-a},0).
$$
The first formula is (M5). For the second use
$$
 \pi^2(S-T\phi)=\int_{-1}^1\mathfrak m(x)\frac t{t-x}
                                   \int_0^1\frac{ds}{1-xs}\,dx ,
 \qquad \mathfrak m(x)=|x|/\sqrt{1-x^2}.
$$
Near $-1$ the inner integral is analytic in $x$. Taking the regular part as in (M5) and multiplying by $t=-1+(1+t)$ gives the stated difference. The subtracted term involving $T i/d$ has only half-integral powers. These operations leave the squared determinant unchanged in the indicated units.

Use $\alpha_l=l+1$, $\xi_l=l+10$, $1\le l\le e$, and $F,\beta_l$ as in §6 of the matrix argument. Write $F_\infty=\operatorname{lc}F$, $\Delta=\prod_{l<m}(\beta_m-\beta_l)$ and $s$ for the number of components. Let $u_\infty$ be the total number of conditions at infinity in $t$. With $\tau$ the determinant in the scaled units, the checker verifies $\tau^2=(Z\mathcal F)^2$, where
$$
 \begin{aligned}
 \mathcal F={}&\chi\ 2^{w(h_D+2q)}\Delta^{s-2}
 F(1)^{2h+w+3q} F(-1)^{(s-2)w} \\
 &{}\cdot F_\infty^{u_\infty-sJ_*+b+q+w-e+1}
 \prod_l F(\xi_l)(1-\xi_l)^{h_P+w+q}.
 \end{aligned}
$$
Squaring removes the ordering sign. Indeed the diagonal product of evaluations from the extra fourth-component basis is, up to sign,
$F_\infty^{-(b+q+w)+e-1}F(-1)^w\Delta^2$.
Divide out this and $(F_\infty^{J_*}/\Delta)^s$. Triangular changes on all jets contribute the powers of $F(1),F(-1),F_\infty$ with exponents equal to the respective total jet counts, before division. The remaining factors are given by (M5a), the indicated $\chi$ and the ordinary evaluations of the first input.

In this [four-component calculation](analytic.md) take $s=4$, $u_\infty=2H-b$ and $\chi=1$. Use $e=0,1,2$ and
$$
 (n,b,q,g,h,\kappa,w)\in\{(12,2,0,2,2,1,1),(23,5,2,2,3,2,3),
                         (28,4,1,3,-1,-2,5),(56,7,2,6,-1,-4,9)\}.
$$
The [transcript](matrix.txt) gives 36 nonzero comparisons.

## Local reductions and the exact design family

[checks.py](checks.py) compares small arrays with [the local formulas](../digits.md). It tests 32 dyadic orders at 72 bits, 120252 monomial cells, 6968 central reductions and the full first-digit formula in 59232 polar cells. Of 187 filtered comparisons, 140 use poles and 52 use negative splits. The pole exceeds $s_p$ in 46 comparisons. Nine checks use the exact shape at $N=1,2$. At $x=1$ modulo 11 the predicted and measured coranks are both two. See [digits.txt](digits.txt).

[residual.py](residual.py) tests the remaining residue equations in the exact design family. It uses reduced polar moments from (P1)–(P2), expanding each $\Phi_J(y^i/(1+y)^\sigma)$ by division. After using (10) it retains the whole solution space of each residue. It imposes the remaining conditions at $1,-1$ by row reduction on the polynomial interpolation constraints of [corank.md, §2](corank.md). This tests the combinatorial bound given the reduction. It does not assemble the entire physical matrix. The ten samples in [residual.txt](residual.txt) cover every value $\sigma=0,1,\ldots,9$ used at $p>N$. Each direct nullity equals the stated positive lower bound.

## Primitive determinants

[finite.py](finite.py) gives the two rounded examples and one exact design in [the main proof](proof.md). Start with the $P$ rows and all $D$ rows from $b+q$ up to $H-h_D-1$. Apply the column filter both to the moment and to the contact $tP/\sqrt{1-t^2}-D$. Eliminate the $n$ filtered contacts with the first $n$ second-component rows by unit triangular pivots. These contact conditions are equivalent to the whole congruence through $L-1$, because both series already vanish below $b+q$. The surviving $n$ rows are precisely the split basis in the proof. On polar terms the checker uses the recurrence for $(1+t)^{-j}$ and then $t=(1+t)-1$ to propagate the numerator powers. The contact and slope terms on each first-component row are also checked independently with the expansions at zero and infinity.

Run `python3 -B finite.py --details` for the full records. The signed hexadecimal fields give the primitive integer coefficients in ascending powers with positive leading coefficient, height, sum of absolute coefficients, signed multiplier numerator with positive denominator, and two numerators for the interval containing $P(G)$ with denominator $2^{6n^2+200}$. All three intervals exclude zero. [finite.txt](finite.txt) gives $n,q,\kappa$, degree, the three diagnostic logs per $n^2$ in the main table and SHA-256 of each JSON line excluding its newline.

Multiply each resulting
row by its denominator lcm, obtaining an integer matrix $A+tB$ of
size $m=n$. The script takes no degree reduction for granted.
By determinant expansion a coefficient bound is
$$
             C=\prod_i\sum_j(|A_{ij}|+|B_{ij}|).
$$
The calculation modulo a sequence of distinct primes reconstructs
each integer coefficient when the accumulated modulus exceeds $2C$.
Here $p=1+d2^{252}$ with $d$ positive odd and $d<2^{252}$. The
test $3^{(p-1)/2}\equiv-1\bmod p$ proves primality. At every prime
factor the order of $3$ is divisible by $2^{252}$, so each such
factor exceeds $\sqrt p$.

Use only primes with $A$ invertible. Row elimination returns
$\det A$ and $A^{-1}B$. By matching row operations with inverse
column operations, put $A^{-1}B$ in upper Hessenberg form $H$.
If $P_j$ denotes the corresponding leading principal determinant of
$I+tH$ of size $j$, expansion along its last column gives
$$
 P_0=1,\qquad
 P_j=P_{j-1}+
 \sum_{i=1}^j(-1)^{j-i}t^{j-i+1}H_{ij}
            \left(\prod_{u=i}^{j-1}H_{u+1,u}\right)P_{i-1}.
$$
Hence $\det(A+tB)=(\det A)P_m$ modulo each prime. Independent
fraction-free elimination checks the reconstructed polynomial at $3$
and, for $n=14,28$, compares the full and reduced determinants in
absolute value at $3$. Remove the signed coefficient gcd after
reconstruction. The multiplier $f$ from the rational polynomial to the primitive one is the product of row denominators divided by this signed gcd.

## Real intervals

Use the geometric expansion in $(1-x^2)/2$ to write
$$
 G=\int_0^1\frac{-\log x}{1+x^2}\,dx
    =\sum_{j\ge0}2^{-j-1}D_j,\qquad
 (C_j,D_j)=\int_0^1(1-x^2)^j(1,-\log x)\,dx .
$$
The first equality follows by integrating finite geometric sums in
$-x^2$, with remainder bounded by $1/(2k+1)^2$ after $k$ terms.
Here $C_0=D_0=1$, and integration by parts gives
$(2j+1)C_j=2j C_{j-1}$,
$(2j+1)D_j=2j D_{j-1}+C_j$ for $j\ge1$.
The error after $l$ terms is at most $2^{-l}$ since $D_j\le1$.
All endpoints use outward rounding on this binary grid, including interval Horner evaluation. The interval width times $10^{12}$ is checked to be smaller than the absolute left endpoint.
