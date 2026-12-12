# Four-mark comparison with all contact columns

**Finite certificate.** The purpose is to test the new endpoint lengths and basis factors in [the matrix argument](matrix.md) independently of the [primitive reconstruction](finite.md). Agreement at these sizes supplies no asymptotic bound.

## Checking the Taylor determinant

Adapted from [the initial all-slope controls][base], the [modular checker](matrix_check.py) compares the bordered physical array with a direct expansion of the four marked frames, including the perturbation. Work modulo $1000003$, with $G=41$ and $\pi^2/4=19$ as formal substitutions. Use $\epsilon=0,3,-41$. None of these tests requires interpreting an actual period in a finite field.

For the physical matrix use the monomial recurrences and the polar recurrences of [§1](../digits.md). Shift $G$ to $G+\epsilon$ in the first moments. Divide each numerator at infinity by $(1+t)^w$ and then expand its remainder about $-1$ to build the polar terms. Here $w$ denotes the pole order. Use direct series for the contact. Write $Z$ for the bordered determinant (M8) with the physical entries, including the new parameters, after removal of all row and column factors.

For the Taylor determinant use monomial coefficient blocks of length $J_*+e$. Use the units $\pi U,\pi u$ and $\pi^2 V,\pi^2 v$ in the component formulas and their jets, so powers of $\pi$ disappear in the comparison. At $t=0$ take the negative of the scaled fourth component. The series of $\pi^2(S-T\phi)$ at $z=0$ starts with the entire sequence $M(j,0)$ as coefficients, by subtraction under the integral. At $t=0$, the positive powers in $-\pi^2 S$ have coefficients $M(0,j)$ for $j\ge1$, by geometric expansion. The corresponding second series use $-\tfrac32 Z(j,0)$ and $-\tfrac32 Z(0,j)$ in the moment notation.

At $-1$ first remove the already fixed jets of $D$. Then use the scaled $u+i p$ and subtract its multiple by the scaled $T$ from the fourth component. In degree $j$ in $1+t$ the remaining coefficient functions on the first input are respectively
$$
          -m((1+t)^{-j-1}),\qquad K_{j+1}-{\bf1}_{j\ge1}K_j,\qquad
          K_a=M((1+t)^{-a},0)=\gamma_a\quad(a\ge1).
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

Here $w=\ell$, $s=5$, $u_\infty=3H-2b$, $\chi=\kappa^{b+q}$. In the direct jets at $-1$ undo the change of the third row in (M4) using the $R$ jets of the same length, as in §4, before scaling. At $t=0$ (M7) therefore adds $4\epsilon R$ in the negated fourth component. In the direct physical array the contact includes $\kappa$ times the coefficient from infinity. Shifting $G$ in the moments implements the physical column after addition of the contact.

The [transcript](matrix.txt) covers $e=0,1,3,6$, $(\epsilon,\kappa)=(0,1),(3,11/13),(-41,-4/3)$, for each of
$$
  (n,b,q,g,h,r,k,\ell)\in\{(16,2,0,2,0,2,-2,3),
                          (32,4,0,5,-1,5,-3,6)\}.
$$
The final comparisons take the exact design at $N=1$ with $\epsilon=3,\kappa=11/13$ and $e=0,6$. All 26 comparisons are nonzero.

[base]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/matrix_check.py
