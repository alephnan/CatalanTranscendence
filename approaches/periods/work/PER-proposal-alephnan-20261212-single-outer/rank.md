# Jacobi identities and formal rank

Use [the notation and theorem in the rate proof](proof.md).
Here $N\ge3$, $P=P_N,\ n=5N,\ b=N,\ d=7N$.
All ranks below refer to rational coefficient matrices.

## 1. Two solutions and a Wronskian

Put $J=P/S^b\in\mathbb Z[y]$, integral by division by $S^b$
whose leading coefficient is a unit. With
$\lambda=n(n+2b+1)$ we have
$$
 (S^{b+1}J')'+\lambda S^bJ=0,\qquad
 (SP'-bS'P)'+\lambda P=0 .                                      \tag{R1}
$$
Indeed the map $f\mapsto Sf''+(b+1)S'f'$ preserves degree
bounds and is symmetric for the weight $S^b$ by parts. On the
orthogonal polynomial $J$ it acts by the leading scalar
$-\lambda$. Use $S^{b+1}J'=SP'-bS'P$ for the second equation.

The function $I_N$ of (10) also satisfies the second equation.
Integrate the equation for $P$ against $1/(y-z)$ and transfer
the derivatives by parts. The endpoint terms vanish since
$S^{b+1}J'$ and $SP$ vanish there. The resulting kernel against
$P$ is
$$
 \frac{2S(y)}{(y-z)^3}-(b+1)\frac{S'(y)}{(y-z)^2}
                          +\frac{\lambda}{y-z}.
$$
Expanding $S$ around $z$ gives the assertion.
Consequently $W=P I_N'-P'I_N$ satisfies
$SW'=(b-1)S'W$ and
$$
             W(z)=-\frac{(6N)!^2}{(5N)!(7N)!}S(z)^{b-1}.          \tag{R2}
$$
For the constant, (10) and the integer beta integral give first
term $(-1)^{n+1}(6N)!^2 z^{-n-1}/(12N+1)!$ at infinity.
The leading coefficient of $P$ is
$(-1)^{6N}\binom{12N}{5N}$, giving (R2).

Define
$$
  U(z)=\int_0^1\frac{P(y)-P(z)}{y-z}\,dy,\quad
  L_z=\int_0^1\frac{dy}{y-z},\quad I_N(z)=P(z)L_z+U(z).
$$
Thus $L_z'=-1/S(z)$ and
$$
 W=P^2 L_z'+P U'-P'U,\qquad (d_d/B_N)U\in\mathbb Z[z].           \tag{R3}
$$
In this display $d_d$ is the lcm through $d$, and $B_N$
comes from (8). The integrality follows by dividing $P/B_N$
and integrating.

## 2. The twelve-dimensional subspace

The evaluation $t=T(2)$ is free and $q=P(2)t$ with $P(2)\ne0$.
When $t=0$, write $T=(y-2)R$, $\deg R\le11$. Then
$V'=P R,\ v=0$ by orthogonality. There is a unique polynomial
$Q$ of degree at most eleven with
$$
 R=-\lambda Q-SQ''-(b+1)S'Q',\qquad
 V=S^{b+1}(QJ'-Q'J).                                            \tag{R4}
$$
The first map is triangular with nonzero diagonal
$(k-n)(k+d+1)$, $0\le k\le11$. Differentiate the second
expression and use (R1) and $V(0)=0$.

For $z=a,c,4,-2$ set
$$
 A_z=-S(z)Q'(z)-b S'(z)Q(z),\qquad B_z=S(z)Q(z).
$$
The correspondence
$$
  T\longmapsto ((A_a,B_a),(A_c,B_c),(A_4,B_4),(A_{-2},B_{-2}))
      \in\mathbb Q(i)^4\times\mathbb Q^4                          \tag{R5}
$$
is a rational isomorphism. Its kernel would give double roots
of $Q$ at the two real points and the four nonreal points
including the conjugates, impossible for a nonzero polynomial
of degree at most eleven. Both spaces have dimension twelve.
For integral $T$ all these coordinates are bounded by
$N^{O(1)}\|T\|_\infty$ and have a common denominator at most
$N^{O(1)}$, independent of $T$. This follows from the fixed
triangular system by its determinant and adjugate.

By (R4),
$$
 \begin{split}
 V(z)&=A_zP(z)+B_zP'(z),\\
 \int_0^1\frac{V(y)}{y-z}\,dy&=A_z I_N(z)+B_z I_N'(z),\\
 R_z&=A_z U(z)+B_z(U'(z)+P(z)L_z').
 \end{split}                                                     \tag{R6}
$$
For the second identity substitute (R4) and integrate the
derivative of $P$ by parts. With $F=S(y)/(y-z)$ the resulting
kernel against $P$ is
$-2FQ'-F'Q-b(S'/S)FQ$.
Its principal part has the displayed simple and double
coefficients, and its polynomial part has degree at most eleven.
That part integrates to zero. The last identity follows by
subtracting $V(z)L_z$ from the second one. Thus the identities
respect the formal rational terms.

The map from $(A_z,B_z)$ to $(V(z),R_z)$ has determinant
$W(z)\ne0$, by (R3). In particular the six real coordinates
of $(V(a),V(c),V(4),V(-2))$ can be chosen freely. On this
space (3) has rank five at $\tau\ne0$ and four at zero.
At $t\ne0$ the same count applies to the equations as linear
constraints on all thirteen coordinates, since they still
amount to at most those numbers of equations.

Independently, the rational constants in the pair (5) can be
chosen freely, using only $R_a$ whose two coordinates act by
$-2\Im R_a$ and $-2\Re R_a$. The joint vanishing of both sets
of nonconstant coefficients requires $t=0$ and (3) at zero
and at one. Under $t=0$ this sets all six coordinates of $V$
to zero. These observations give paired rank $1+6+2=9$,
and combined rank $1+5+1=7$ at nonzero $\tau$, or six at
zero. This proves the formal ranks in part 2 of the theorem.
