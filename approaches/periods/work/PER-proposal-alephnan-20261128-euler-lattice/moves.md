# Four consecutive Euler increments

Keep the notation in [the phase test](realization.md). Write $F(X)=3X^4-10X^3-199X^2-584X-488$ and
$$
 K(X)=2X(X+1)F(X),\qquad K(-1/2)=3909/32 .
$$
For $i\ge0$ start with $\alpha_0=\beta_0=1$, $\tau_0=\eta_0=0$, and for $x=X+i$ update
$$
 \alpha_{i+1}=\frac{x\alpha_i}{2x+3},\quad
 \beta_{i+1}=\frac{(2x+3)\beta_i}{2x+4},\quad
 \tau_{i+1}=\frac{(2x+3)\tau_i}{2x+4}+\frac1{(x+2)^2},\quad
 \eta_{i+1}=\eta_i+\frac1{2x+3}.
$$
Define $s(x)=1/(2x)+1/(x+1)$ and the row
$$
 M_i(X)=(\alpha_i,\ \alpha_i s(X+i),\ \alpha_i\beta_i,\
                 \alpha_i[\tau_i+s(X+i)\eta_i]).
$$
The rational recurrence for the actual Euler increments gives the evaluation identity
$$
 (a_{j+i},c_{j+i})/a_j=(M_{i1},\,M_{i2}H_j+M_{i3}t_j+M_{i4})\big|_{X=j}.
$$
Here $M_{i1}$ is its first coordinate. Write $M$ for the matrix with the first four rows, indexed $i=0,1,2,3$. The same recursions, with an individual operator annihilating the first coordinate, are in PR 98, Theorem 3. [Exact source revision](https://github.com/alephnan/CatalanTranscendence/blob/8b2b19c92591c81e7173a7fd3540cd206917d2ba/approaches/periods/work/PER-proposal-alephnan-20261128-interpolation-arithmetic/saturation.md)

Put $J=(2X+3)(2X+5)$ and define the row $d$ by
$$
\begin{aligned}
 d_0/J={}&-X^2(X+1)^2(3X^3+7X^2-40X-96),\\
 d_1/J={}&2(X+1)^2(9X^5+51X^4-52X^3-812X^2-1648X-968),\\
 d_2/J={}&-(36X^7+396X^6+1039X^5-3996X^4-30081X^3\\
         &\hspace{26mm}-71842X^2-77536X-32000),\\
 d_3/J={}&2(X+4)^2(2X+7)^2(3X^3-2X^2-45X-52).
\end{aligned}
$$
For the second row $e$ set $D=(X+2)(X+3)(X+4)(2X+3)(2X+5)(2X+7)$ and use
$$
 e=2(X+1)D\left(-X^2(X+1),\ 2(X+1)(3X^2+9X+5),\
 -(2X+5)(6X^2+27X+26),\ 2(X+4)(2X+5)(2X+7)\right).
$$
The rational-function identities are $d M=(K,0,0,0)$ and $e M=(0,0,0,K)$. In particular these integral moves realize $K(j)a_j(1,0)$ and $K(j)a_j(0,1)$ for every $j\ge1$. Each is a combination of the four raw increments with coefficients $O((j+1)^{10})$ and preserves the total cutoff mass.

The [exact replay](replay.py) verifies all eight identities at $X=1,\ldots,100$. This suffices as a polynomial identity check. A common denominator for every row entry through $i=4$ is
$$
 L=2\prod_{h=0}^4[(X+h)(X+h+1)(X+h+2)^2(2X+2h+3)^2(2X+2h+4)]^2 .
$$
The product formulas for $\alpha,\beta$, the single sums for $\eta$ and the iterated affine formula for $\tau$ give this denominator directly. The entries are bounded at infinity, so each numerator after multiplying by $L$ has degree at most $\deg L=70$. The integer coefficients of $d,e,K$ have degree at most ten. Checking at more than 80 distinct regular points therefore proves the identities over $\mathbb Q(X)$.

The determinant of $M(1)$ is nonzero, as checked by rational elimination in the replay. It follows that $M_4$ is a rational-function combination of the first four rows. Clearing denominators gives fixed integer polynomials $b_i(X)$ such that $b_4$ is nonzero and
$$
 b_4(j)(a_{j+4},c_{j+4})
       =\sum_{i=0}^3 b_i(j)(a_{j+i},c_{j+i}).
$$
All coefficients have polynomial growth, and $b_4(j)\ne0$ for all sufficiently large positive integers $j$.
