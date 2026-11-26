# The entire two-row Chebyshev-exterior family after integral correction

The general row correction removes all odd moment denominators. When the two exterior values are kept equal to the original Chebyshev values, its remaining primitive gcd can be controlled uniformly. The argument applies as well to any bounded positive integral correction carrying the same slopes.

**Proposition 8.** Fix a positive definite integer symmetric matrix $B$ of size two with off-diagonal entry $w\ne0$. Write $a_n=T_n(3)$, $A_n=a_n^2$. For every independent choice $m,n\ge1$ use integral affine rows of slopes $A_m,A_n$ whose evaluations at $G$ are in some fixed interval $[0,C]$. Let $J$ be the determinant after adding $B$ to those diagonal rows, let $c=\operatorname{content}J$, and $P=J/c$, $q=\operatorname{lc}P$. Then $qP(G)\gg_{B,C}1$, uniformly in both choices. In particular no choice of such rows meeting these hypotheses can produce a quadratic-degree exclusion by this score. If $m\ne n$ and $m/\gcd(m,n),n/\gcd(m,n)$ have different parity, even $c\mid w^2$. The bound applies to the corrected Chebyshev rows of [Corollary 2](correction.md) and also to integer rounding choices satisfying the stated real bounds.

**Proof.** In any two-row integral construction in this setting write
$$
 J=(A_1X+d_1)(A_2X+d_2)-w^2 .
$$
Its three coefficients give $c\mid A_1A_2$, $c\mid A_1d_2+A_2d_1$ and $c\mid d_1d_2-w^2$. Multiply the middle quantity by $A_1d_1$ and use the other two divisibilities to obtain $c\mid w^2 A_1^2$. Exchanging the indices proves
$$
                        c\mid w^2\gcd(A_1,A_2)^2.                     \tag{11}
$$
For equal slopes $A$, the same coefficients show that $c$ divides
$$
 A\big((d_1-d_2)^2+4w^2\big)=A(d_1+d_2)^2-4A(d_1d_2-w^2).
$$
The difference $d_1-d_2$ is bounded by the real row conditions and the fixed diagonal of $B$. The nonzero integer in parentheses is bounded uniformly. Thus $c\ll_{B,C}A$ in the equal case.

For unequal indices put $g=\gcd(m,n)$, $u=m/g,v=n/g$, $\lambda=3+2\sqrt2$. All $a_j=(\lambda^j+\lambda^{-j})/2$ are positive odd integers by the recurrence, and $\lambda$ is an integral unit. If an odd integer $d>1$ divides both $a_m$ and $a_n$, then $\lambda^{2m}=\lambda^{2n}=-1$ in $(\mathbb Z/d\mathbb Z)[\sqrt2]$. Raising these two equalities to $v,u$ respectively shows that $u,v$ must both be odd. Then Bézout integers $h,k$ with $hu+kv=1$ satisfy $h+k$ odd. This gives $\lambda^{2g}=-1\bmod d$, hence $d\mid a_g$, including each prime power of the gcd. Conversely $a_g\mid T_u(a_g)=a_m$ for odd $u$, since $T_u$ is an odd integer polynomial. Therefore the gcd is exactly $a_g$ in the odd-quotient case, and one otherwise. Bézout exponents may be negative since $\lambda$ is a unit.

If $u,v$ are distinct positive odd integers, $u+v\ge4$. For $x>0$, $\cosh(kx)\ge\cosh(x)^k$ by Jensen's inequality on $e^x,e^{-x}$ with the convex function $t^k$. Thus $a_m a_n\ge a_g^{u+v}\ge a_g^4$. Equation (11) now gives $c^2\le w^4 A_mA_n$ in the unequal case, with the same inequality when the gcd is one. Since at $G$ the full matrix lies between $B$ and $B+CI$, its determinant has uniform positive lower and upper bounds. Finally
$$
                qP(G)=A_m A_n J(G)/c^2 .
$$
This proves the constant lower bound for all indices. ∎
