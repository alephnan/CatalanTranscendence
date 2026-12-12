# Uniform nonvanishing by row recurrences

**Result R.** Let $b,q,g,h\ge0$ and $n\ge1$ be integers with $2g<n$. Let $0\le\kappa\le\min(g,h)$ be integral. With the split matrix and minor family in [§2 of the proof](proof.md), every complex $x$ satisfies
$$
 \operatorname{rank}\widehat{\mathcal A}(x)\ge n-2,\qquad
 P_{I,J}(x)\ne0\ \text{for some }I,J,\quad |I|=|J|\le2.
$$
The indices may depend on $x$. For small sizes the empty minor has value one. This adapts the argument of the [earlier rank proposal][rank] included here with the exact current conventions. No rank hypothesis is used.

## 1. The kernel

Fix $x\in\mathbb C$. Write $P,B$ for the same linear combination of the two split components, the second multiplied by $-3/2$, with complex coefficients. For $y=z/\sqrt{1-z^2}$ on the Taylor branch at zero,
$$
 \deg P,\deg B<H,\qquad (1-z)^{h_P}\mid P,\quad (1-z)^{h_D}\mid B,\qquad
 P=O(z^{A_0}),\quad B=O(z^{A_0+1}),\quad B+\tfrac32 yP=O(z^L).
 \tag{1}
$$
These are the support, endpoint and contact conditions of §2 of the proof. The row pairs are independent by the two monomial bases there. The combinations with $P=0$ have $B$ ranging over all multiples of $z^L(1-z)^{h_D}$ by polynomials of degree $<g+\kappa$.

Use $\mathcal M(i,j)=M^0(i,j)+4x c_{(i-j)/2}$ and $\mathcal Z(i,j)=Z^0(i,j)$ from [the moment evaluation](digits.md), extended linearly in the first argument. Before filtering, the row combination consists of
$\mathcal M(P,j)+\mathcal Z(B,j)$
for $b\le j<L$. The rows with vanishing $P$ described above are independent as matrix rows at every $x$. Indeed $\mathcal Z(i,j)=Z(i,j)$ for $i\ge L>j$. In the indicated monomial basis after removing the common nonzero scalar $-3/2$, their first $g+\kappa$ filtered columns are mixed moments with weights $t^L(1-t)^{h_D}$ and $s^b(1-s)^q$ on $(0,1)$ and kernel $1/(1-ts)$. Expand the determinant and symmetrize in each set of variables. The resulting integral, divided by $((g+\kappa)!)^2$, has the product of the weights multiplied by
$$
 \prod_{i<j}(t_j-t_i)(s_j-s_i)\det[1/(1-t_i s_j)].
$$
The Cauchy determinant formula makes this positive whenever both sets have distinct coordinates. The expansion is absolutely integrable since the kernel is integrable on the square. For $g=0$ independence holds vacuously. Thus **every nonzero left-kernel combination has $P\ne0$**.

## 2. From rows to functions

Put $Q=(1-z)^q$, $l=\log(1-z)$ with $l(0)=0$, $H_i^{(1)}=\sum_{k=1}^i1/k$, $a_i=\mathcal M(i,0)$, and $b_j'=\mathcal M(0,j)$. Define at zero
$$
 Z_*=\sum_{j\ge1}\frac{H_j^{(1)}}j z^j,\qquad
 M_*=\sum_{j\ge0}b_j'z^j,\qquad
 F=(1,l,Z_*,M_*)^t,\qquad Y=(0,0,1,\tfrac32 y)^t .
$$
At infinity use
$$
 u=\sum_{i\ge1}\frac{z^{-i}}i,\qquad
 m=\sum_{i\ge1}m_{i-1}z^{-i},\qquad
 v=\sum_{i\ge1}\frac{H_i^{(1)}}i z^{-i},\qquad
 a=\sum_{i\ge1}a_i z^{-i}.
$$
These series converge near the indicated points by the recurrences of [digits.md, §1](digits.md). Set $R=(Pm+Bu)_+$ and $S=(Pa+Bv)_+$ using the polynomial part at infinity, including the constant. We have
$$
 \sum_{j\ge0}(\mathcal M(P,j)+\mathcal Z(B,j))z^j
 =S+Rl+BZ_*+PM_* .
$$
Indeed increasing the monomial index from $i-1$ to $i$ multiplies either generating series by $z$ and adds $a_i+m_{i-1}l$ for $\mathcal M$ or $H_i^{(1)}/i+l/i$ for $\mathcal Z$. This follows from the diagonal recurrences, including $\mathcal Z(i,j)=\mathcal Z(i-1,j-1)-1/(ij)$ for $i,j\ge1$.

For a left-kernel combination let $T$ truncate $Q(S+Rl+BZ_*+PM_*)$ to powers below $b+q$, taking $T=0$ when $b+q=0$. Its coefficients before truncation at $b+q+k$, $0\le k<n$, are $(-1)^q$ times the filtered equations. Define
$$
 C_0=(QS-T,\ QR,\ QB,\ QP),\quad
 J=(0,1,-u,-m)^t,\quad I=(1,0,-v,-a)^t .
$$
The map from the left kernel to the space $\mathscr V$ of such polynomial rows is linear and injective. At zero and infinity respectively,
$$
 \begin{aligned}
 C_0 F&=O(z^L),&C_0 Y&=O(z^L),\\
 C_0 J&=O(z^{q-1}),& C_0 I&=O(z^{b+q-1}).
 \end{aligned} \tag{2}
$$
The first line uses the filtered equations and (1). The second follows from removal of the polynomial parts and $\deg T<b+q$.

On polynomial rows take the operator $\nabla C=KC'+CN$ with
$$
 K=z(1-z^2),\qquad
 N=\begin{pmatrix}
 0&0&0&0\\
 -z(1+z)&0&0&0\\
 0&-(1+z)&0&0\\
 -4x&-2z&0&1
 \end{pmatrix}.
$$
For $C_{i+1}=\nabla C_i$ we will use
$$
 KF'=NF,\quad KY'=NY,\quad KJ'=NJ,\quad NI-KI'=-z(1+z)J.
 \tag{3}
$$
In fact $KZ_*'=-(1+z)l,\ KM_*'=M_*-4x-2zl,\ Ky'=y$ by the series equations. At infinity the corresponding identities are
$Ku'=1+z,\ Km'=m+2z,\ Kv'=z(1+z)u,\ Ka'=a+4x+z(1+z)m$.
Comparing coefficients uses (1) of [the moment evaluation](digits.md) with starts $a_0=b_0'=4x$, $a_1=2$, $b_1'=0$. In particular $2a_2=4x+2$, giving the required constant term in the last identity.

## 3. A nonzero determinant of successive rows

Suppose $C_0\ne0$. For $B\ne0$ the determinant $W$ of rows $C_0,C_1,C_2,C_3$ is a nonzero polynomial. To see this, let $e_j$ be standard columns numbered from one. On $0<z<1$ consider the four solution columns for $KV'=NV$ given by $F,e_3,y e_4$ and
$$
 V=(0,1,l-\log z,t(z))^t,\qquad Kt'=t-2z .
$$
They are an invertible system, with $t$ obtained by integrating $(t/y)'=-2/(z\sqrt{1-z^2})$. For each solution column $V_*$ the successive functions $C_i V_*$ are obtained from $C_0V_*$ by repeated application of $K\,d/dz$. Thus it suffices to show that the four products are independent over constants. Indeed their derivative Wronskian then has a nonzero germ at any interior point. One can make the orders of the analytic germs distinct by constant basis changes, and the leading coefficient of the Wronskian then contains a nonzero Vandermonde determinant. Replacing $d/dz$ by $K\,d/dz$ changes the determinant by a power of $K$.

The products $QB$ and $yQP$ are independent since $P\ne0$ and $y^2$ has a simple pole at one. The fourth product has logarithmic coefficient $-Q(B+2yP)\ne0$ near zero since $t=y(-2\log z+\text{analytic})$. The other three products are analytic there. To distinguish $C_0F$, write $s=\sqrt{1-z}$ near one. The derivative $Z_*'=-l/(z(1-z))$ gives
$Z_*=l^2/2+A_0^*(s)+A_1^*(s)l$
with analytic $A_0^*,A_1^*$. But $((M_*-4x)/y)'=-2l/(z\sqrt{1-z^2})$, whose differential in $s$ is analytic times $l$. Thus $M_*$ is a sum of meromorphic functions in $s$ times $1,l$. The coefficient of $l^2$ in $C_0F$ is $QB/2$, nonzero even if $B(1)=0$. The powers of $l$ are independent over meromorphic germs in $s$ by continuation around zero, which translates $l$ by $4\pi i$. This proves the asserted independence.

If $B=0$ the third component of every $C_i$ is zero. Use the determinant of $C_0,C_1,C_2$ in the remaining three coordinates and the projected columns $F,y e_4,V$. The same logarithm at zero eliminates $V$. The coefficient $T_1$ of $l$ in $M_*$ near one satisfies $KT_1'=T_1-2z$ by (3). No rational function satisfies this equation. A leading negative power at zero would require its exponent to equal one, and for a regular expansion at zero the term of degree one would require $0=-2$. Therefore $Q(R+PT_1)$ is a nonzero germ. This logarithmic coefficient distinguishes $C_0 F$ from $yQP$ and gives a nonzero polynomial determinant in the three-coordinate case as well.

## 4. Counting orders and choosing the deleted rows

Let $B_0=2H+4q+b$. Consider a four-row determinant, using possibly different starting elements of $\mathscr V$ and derivative orders. At zero take the four columns $F,Y,e_2,e_4$, whose determinant is a unit. By (2)–(3) the first two products keep orders at least $L$ through every derivative, since $K$ vanishes at zero. The fourth component keeps order at least $A_0$ under $K\,d/dz+1$. At one the second component keeps order at least $q$ and the third and fourth keep orders at least $h_D+q$ and $h_P+q$ respectively, by the triangular equations. Consequently the determinant has orders
$$
 \operatorname{ord}_0\ge 2L+A_0,\qquad
 \operatorname{ord}_1\ge 2h+3q
$$
whose lower bounds sum to $B_0$.

At infinity take columns $I,J,e_3,e_4$, of determinant one. For $C_0$ the growth exponents are bounded above by
$$
 (d_1,d_2,d_3,d_4)=(b+q-1,q-1,H+q-1,H+q-1).
$$
For $C_i$ the corresponding bounds are $d_j+2i$ because
$$
 C_{i+1}J=K(C_iJ)',\qquad
 C_{i+1}I=K(C_iI)'-z(1+z)C_iJ,
$$
with $d_1\ge d_2$ by $b\ge0$. The last two components use $K\,d/dz$ and $K\,d/dz+1$. The argument works unchanged for negative exponents. The degree bound for a determinant of total derivative order $r$ is thus $B_0-4+2r$.

We claim $\mathscr V$ has span over $\mathbb C(z)$ of dimension at most two. Four independent rows contradict the bounds with $r=0$. If three rows are independent, adjoining any $\nabla C$ for $C\in\mathscr V$ gives a zero determinant by $r=1$. Their rational span is stable under $\nabla$ by the product rule. If some member of $\mathscr V$ has $B\ne0$, its four rows in §3 contradict stability in dimension three. If all have $B=0$, omit coordinate three. In that case (1) implies $\operatorname{ord}_0 P\ge L-1$. With the projected columns $F,e_2,e_4$ at zero and $I,J,e_4$ at infinity, any three starting rows give a determinant of degree at most $H+3q+b-3$, but with orders at least $2L-1$ at zero and $h_P+2q$ at one. The excess of the order sum is $n-g+\kappa+2$. This proves the claim.

Suppose $\dim_{\mathbb C}\mathscr V\ge3$. Then $n-g-\kappa\ge3$ by the independent zero-slope tail rows. For each $C_0\in\mathscr V$, take the four limits at infinity after dividing its products with $I,J,e_3,e_4$ by the respective powers $z^{d_j}$. This linear map over constants has rank at most two. Indeed all three-row minors after the column operations vanish identically as Laurent series by the rational span bound, hence vanish on passage to the limits. Choose a nonzero $C_0$ in the kernel of this map. Its four exponents at infinity all improve to $d_j-1$, and the derivative argument preserves the improvement.

If $B=0$, the three-row determinant from §3 still has orders summing to at least $2L-1+h_P+2q$. Its degree is at most $H+3q+b-3-3+2(0+1+2)=H+3q+b$. The excess $n-g+\kappa-1>0$ contradicts nonvanishing.

For $B\ne0$ use the four-row determinant $W$ of §3. We improve three of its estimates.

* At zero, in each of the columns for $F,Y$, the coefficients at order $L$ in the four successive products form a multiple of $(1,L,L^2,L^3)^t$ by (3). This holds also for zero leading coefficients. The dependence adds one to the order bound at zero.
* At $-1$, replace the four rows by $C_0,C_1,B_*,(\nabla+2)B_*$ where $B_*=(\nabla-1)C_1$. This unit triangular operation preserves $W$. The matrix $N(-1)$ is idempotent of rank one, so $C_1(-1)$ belongs to its row space and $B_*(-1)=0$. Since $K'(-1)=-2$, the last row vanishes there and its quotient by $z+1$ takes the value $B_*'(-1)N(-1)$. Remove a factor $z+1$ from each of the last two rows. The second and last rows now take values in the same line, adding another factor. Thus $\operatorname{ord}_{-1}W\ge3$.
* At infinity, $d_3=d_4$. The coefficient pair at exponent $d_3-1+2i$ in the last two components of $C_i$ is obtained from the preceding pair by multiplication by $-(d_3-1+2(i-1))$ at $i\ge1$. Only the derivative can contribute at the top exponent. This dependence decreases the degree bound by one.

We obtain
$$
 \deg W\le B_0-4-4+2(0+1+2+3)-1=B_0+3,\qquad
 \operatorname{ord}_0 W+\operatorname{ord}_1 W+\operatorname{ord}_{-1} W\ge B_0+4.
$$
This contradicts §3 and proves the rank bound. Finally extend the $g+\kappa$ independent tail rows to a basis of the row space using first-range rows. The complement $I$ lies in the first range and has size at most two. Choosing independent columns of the resulting full-row-rank matrix gives the required minor, with column complement $J$.

[rank]: https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
