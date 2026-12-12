# A fixed corank allowance

We give the needed part of the [earlier rank calculation, §§3–5][rank]
directly. Its sharper bound two is unnecessary here. Use the row
conditions (4) of [the main proof](proof.md) and put $D=-3D_*/2$.
Let $x\in\mathbb C$ be arbitrary. We prove that $B+xA$ has corank
at most 12.

For the raw arrays in [the arithmetic proof](arithmetic.md) write
$\mathcal M(i,j)=M^0(i,j)+4x c_{i-j}$, $\mathcal Z=Z^0$,
$a_i=\mathcal M(i,0)$, $b_j'=\mathcal M(0,j)$ and let $H_i^{(1)}$
be the harmonic numbers. In a polynomial argument the arrays act
linearly on monomial coefficients. Put $l=\log(1-z)$, $Q=(1-z)^q$,
$y=z/\sqrt{1-z^2}$ near zero. Use the series
$$
 \begin{aligned}
 M_*&=\sum_{j\ge0}b_j'z^j,& Z_*&=\sum_{j\ge1}H_j^{(1)}z^j/j,\\
 u&=\sum_{i\ge1}z^{-i}/i,& m_*&=\sum_{i\ge1}m_{i-1}z^{-i},\\
 v&=\sum_{i\ge1}H_i^{(1)}z^{-i}/i,& a&=\sum_{i\ge1}a_i z^{-i}.
 \end{aligned}
$$
For polynomial parts at infinity including constants, set
$R=(Pm_*+Du)_+$ and $S=(Pa+Dv)_+$. Then
$$
 \sum_{j\ge0}\big(\mathcal M(P,j)+\mathcal Z(D,j)\big)z^j
     =S+Rl+DZ_*+PM_* .
$$
Indeed, increasing a monomial exponent from $i-1$ to $i$ multiplies
the previous series by $z$ and adds $a_i+m_{i-1}l$ or
$H_i^{(1)}/i+l/i$ respectively, by the two diagonal recurrences.
The following products involve two columns at each end,
$$
 F=(1,l,Z_*,M_*)^t,\quad Y=(0,0,1,3y/2)^t,\qquad
 I=(1,0,-v,-a)^t,\quad J=(0,1,-u,-m_*)^t .
$$
Truncate $Q(S+Rl+DZ_*+PM_*)$ below degree $b+q$ to obtain $T$.
The row $C_0=(QS-T,QR,QD,QP)$ of a left null vector satisfies
$$
  C_0F,C_0Y=O(z^L),\qquad C_0 I=O(z^{b+q-1}),\quad C_0J=O(z^{q-1}),
$$
the last two estimates at infinity. Indeed the coefficients of
degrees $b+q$ through $L-1$ are the filtered equations up to sign
in the first product, the second uses (4), and the other two follow
from the polynomial parts. The row map is linear and injective.
A nonzero such row has $P\ne0$ by the pure rows in §2 of the main proof.

Write $K=z(1-z^2)$ and
$$
 U=\begin{pmatrix}
 0&0&0&0\\-z(1+z)&0&0&0\\0&-(1+z)&0&0\\-4x&-2z&0&1
 \end{pmatrix},\qquad
 C_{j+1}=K C_j'+C_j U .
$$
By coefficient comparison,
$KF'=UF,\ KY'=UY,\ KJ'=UJ,\ UI-KI'=-z(1+z)J$.
For example $K M_*'=M_*-4x-2zl$, $K Z_*'=-(1+z)l$.
At infinity the identities are $Ku'=1+z$, $Km_*'=m_*+2z$,
$Kv'=z(1+z)u$, $Ka'=a+4x+z(1+z)m_*$.

## Independence of the iterates

If $D\ne0$ then $\det(C_j)_{0\le j\le3}$ is a nonzero polynomial.
To see this, multiply the rows by the following invertible matrix
of solution columns of $KF'=UF$ on $0<z<1$,
$$
           F,\ e_3,\ y e_4,\ (0,1,l-\log z,T_*(z))^t ,
      \qquad (T_*/y)'=-2/(z\sqrt{1-z^2}).
$$
Here $e_i$ are standard columns numbered from one. After multiplication
the determinant is a Wronskian for $K\,d/dz$. For analytic germs,
independence over constants implies nonvanishing. Indeed ordinary
derivatives give the same determinant up to a power of $K$, and a
basis with distinct vanishing orders has a nonzero leading
Vandermonde factor.

The products with $e_3,y e_4$ are independent since $y$ is
irrational over $\mathbb C(z)$. The product with the last column has
logarithmic coefficient $-Q(D+2yP)$ at zero, a nonzero germ. All
others are analytic there. At $z=1$ use $w=\sqrt{1-z}$.
Since $Z_*'=-l/(z(1-z))$, integration gives $Z_*=l^2/2$ plus
terms of degree at most one in $l$ with meromorphic coefficients
in $w$. The derivative of $(M_*-4x)/y$ is
$-2l/(z\sqrt{1-z^2})$, integrable in the $w$ coordinate with at
most one log. Thus the product with $F$ has nonzero quadratic
coefficient $QD/2$. Powers of $l$ are independent over meromorphic
germs in $w$ by continuing around zero repeatedly. This proves the
claimed independence, including when the polynomial coefficients
vanish at one.

If $D=0$ delete the third coordinate, which stays zero in each
$C_j$. The projected columns other than $e_3$ prove nonvanishing
of the analogous three-row determinant. The only change is that the
linear coefficient of $l$ at one in the product with $F$ is now
$Q(R+P T_1)$, where $K T_1'=T_1-2z$ follows by comparing logarithms
in the equation for $M_*$. No rational solution exists. Comparing
leading negative powers rules out a pole at zero and comparing the
coefficient of $z$ then gives a contradiction. Hence this linear
coefficient is a nonzero germ.

## Order count

If the left nullity exceeds 12, choose a nonzero combination reducing
all four orders of growth at infinity of
$C_0(I,J,e_3,e_4)$ by three relative to
$$
             b+q-1,\ q-1,\ H+q-1,\ H+q-1 .
$$
This costs at most twelve linear conditions. For $C_j$ these improved
bounds increase by at most $2j$ by the differential identities above,
including for the $J$ correction in the $I$ column since $b\ge0$.
The four-column transformation has determinant one. At zero the
orders in the first two products with $F,Y$ persist and the last
component retains order at least $A_0$. The transformation with
columns $F,Y,e_2,e_4$ has constant determinant of modulus one.
At one, columns three and four retain order $h+q$, column two at
least $q$, by the formula for $C_{j+1}$.

Consequently for $D\ne0$ the four-row determinant has degree at most
$2H+4q+b-4-12+2(0+1+2+3)=2H+4q+b-4$.
Its orders at zero and one sum to at least
$2L+A_0+2h+3q=2H+4q+b$, impossible. For $D=0$ use (4) to obtain
$\operatorname{ord}_0 P\ge L-1$ and delete coordinate three.
The three-row degree is at most $H+3q+b-3-9+2(0+1+2)$
by the projected columns $I,J,e_4$. The orders sum to at least
$2L-1+h+2q$ using $F,e_2,e_4$ at zero. The latter bound is strictly
larger as $n>g$. This proves the corank bound for every $x$.

[rank]: https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
