# A single congruence for linear independence

Use the moments in [(1)](arithmetic.md). Instead of projecting
the rational coefficients onto one slope, put
$$
  X=G/2,\qquad Y=\pi^2/16,\qquad
  B^0(P)=b(P;0),\qquad B^1(P)=2(b(P;1)-b(P;0)).
$$
Here $b(P;r)$ denotes the unscaled $b$ at parameter $r$.
The pair of errors is $(A X+B^0,A Y+B^1)$, where $A=a(P)$.
The second error is twice the difference of the unscaled integrals
at parameters one and zero. In particular on the rows $P_j$ of
[(6)](analytic.md) both errors are
$O(\exp(-\gamma j+O(\log(j+2))))$ by (7).
Write $v_j=(A_j,B^0_j,B^1_j)$ for these rows.

## 1. Exact joint index

Let $\Gamma_N=\sum_{j=0}^N\mathbb Z v_j$. Through degree two
it is $\mathbb Z^3$, since in the monomial basis the rows are
$(1,0,0),(0,1,1),(4,1,0)$. For $N\ge2$,
$$
 [\Gamma_N:\mathbb Z^3]=
   \operatorname{lcm}_{1\le i\le N,\ i\ {\rm odd}}(i)^2
   \operatorname{lcm}_{1\le i\le N/2,\ i\ {\rm odd}}(i)^2.           \tag{17}
$$
Its log is $3N+o(N)$ by the prime estimate used in (5).
For $j\ge3$, $[\Gamma_j:\Gamma_{j-1}]$ is $p^2$ at $j=p^e$
and $j=2p^e$ for every odd $p$ and $e\ge1$, and one elsewhere.
Thus a **single** coefficient class modulo a number at most
$j^2$ still suffices at each step.

Indeed the first coordinates are integral and the last two
are integral at two by (1), or by projecting onto $r=0,1$.
At any odd prime localize at $p$, that is, allow coefficients
of denominators prime to $p$. For $q=p^e\le N<p^{e+1}$ put
$\delta=\chi^e$ with $\chi=(-1)^{(p-1)/2}$. In the last two
coordinates the local group is, writing $R=\mathbb Z_{(p)}$,
$$
 \begin{cases}
 p^{-2(e-1)}R^2+p^{-2e}R(\delta,1),&q\le N<2q,\\
 p^{-2e}R^2,&2q\le N .
 \end{cases}                                                        \tag{18}
$$
To see this, use the monomial rows. Before $q$ the old group
is full at exponent $2(e-1)$ by induction. The bound on even
degrees before $2q$ is unchanged. For odd degrees $2k+1$
from $q$ to $2q-1$ the row is
$$
      4^{2k} d_k^2\left(\sum_{i=0}^k c_i^2,1\right).
$$
It is in the first group by (4), with $4^{2k} d_k^2$ of
valuation exactly $-2e$ at $q$. At $2q$ the second component
is zero and the first has valuation exactly $-2e$ by the
second-jump proof in the moment calculation. This proves
(18), with the cases $p>N$ integral. The index in (17)
is the product of these local indices, since the quotient
by $\mathbb Z^3$ is finite and localization keeps its
$p$-primary part.

Equivalently, a rational triple with integral first coordinate
is in $\Gamma_N$ if its last two coordinates satisfy (18)
and the stated integrality conditions at the other primes.
For instance, if its class modulo $\Gamma_N$ were nonzero
of order $m$, any prime divisor of $m$ would detect it after
localization. This gives a finite membership test for every
step of the following algorithm.

## 2. The coverage test

Define
$$
 \begin{aligned}
  S_N^{(2)}(K_0)&=\left\{\sum_{j=0}^N z_j v_j\in\mathbb Z^3:
                  z_j\in\mathbb Z,\ |z_j|\le K_0(j+1)^2\right\},\\
  L_N^{(2)}(K_0)&=\max\left\{m\ge1:
          S_N^{(2)}(K_0)\bmod m=(\mathbb Z/m\mathbb Z)^3\right\}.
 \end{aligned}                                                      \tag{19}
$$
The following assertions are equivalent.

* $1,\pi^2,G$ are linearly independent over $\mathbb Q$.
* For some fixed integer $K_0\ge1$, $L_N^{(2)}(K_0)$ is unbounded.
* For some such $K_0$ and arbitrarily large integers $k$, at some
  $N$ there is a triple
  $$
               (a,b,c)\in S_N^{(2)}(K_0),\qquad
               (a,b,c)\equiv(0,k,k^2)\pmod{k^3}.                   \tag{20}
  $$

The box in (19) contains all integral triples with
$|a|\le|A_N|$, $|aX+b|,|aY+c|\le1$ for all sufficiently large
$N$ and $K_0$ above a fixed constant. This follows by the
[strip proof](residues.md#2-exact-representation-of-a-strip).
Replace (11) by subtracting $z_j v_j$ to enter $\Gamma_{j-1}$.
The class of $v_j$ generates $\Gamma_j/\Gamma_{j-1}$ and its
order is at most $j^2$ by (17). Thus the nearest choice has
the same coefficient bounds. Both residual errors are bounded
by summability, and the residuals at the fixed cutoff lie in
a bounded subset of a fixed lattice. Conversely every triple
from the box has $|a|\le C_1 N^2|A_N|$ for large $N$ and
$|aX+b|,|aY+c|\le C_2$ for all $N$, even for smaller fixed
$K_0$, by (7) and (7a).

If $uX+vY=p$ with $u,v,p\in\mathbb Z$ and $(u,v)\ne(0,0)$,
the integer $p a+u b+v c$ is bounded in absolute value by
$(|u|+|v|)C_2$. Scale to a primitive relation. This functional
is onto modulo every $m$, so coverage is bounded. Moreover,
in (20) it is congruent to $u k+v k^2\bmod k^3$. The distance
of this residue from zero goes to infinity, a contradiction.
The converse will give coverage of **each** fixed modulus for
all sufficiently large $N$ in the independent case.

## 3. Quantitative transfer

Put
$$
  \lambda_2(H)=\min_{(p,u,v)\in\mathbb Z^3\setminus\{0\}}
      \max\{|u|,|v|,H|p-uX-vY|\}.
$$
For $K_0$ sufficiently large and fixed,
$$
           \log L_N^{(2)}(K_0)
              =\log\lambda_2(e^{\sigma N})+O_{K_0}(\log N).         \tag{21}
$$
Here the subscript indicates the number of target constants.
The elementary argument will work in any fixed dimension.

For a Euclidean lattice $\mathcal L$ of full rank $d$ let
$s$ be the shortest nonzero length of its dual, the lattice
of real vectors having integral scalar products with
$\mathcal L$. Every point is within $C_d/s$ of $\mathcal L$
for a dimension constant. To prove this, take a shortest dual
vector $w$. It is primitive, so its products with primal
vectors run through $\mathbb Z$ by Bézout. Move the point by
at most $1/(2s)$ to a hyperplane with integral product. The
lattice there is a translate of $\mathcal L\cap w^\perp$.
The dual in that hyperplane is the orthogonal projection of
the full dual. Indeed any integral functional on the section
extends by assigning zero to one lattice vector with product
one with $w$. For a nonzero projected dual vector, choose a
lift with parallel component of length at most $s/2$ by
subtracting an integer multiple of $w$. The projection has
length at least $\sqrt3\,s/2$. Induction proves the distance
bound, with $C_1=1/2$ and $C_d^2=1/4+4 C_{d-1}^2/3$.

Apply this to the image of $\mathbb Z^3$ under
$$
              (a,b,c)\longmapsto (a/H,aX+b,aY+c).
$$
In maximum norm its dual shortest length is $\lambda_2(H)$,
as follows by taking the scalar products with the three columns.
Thus the Euclidean shortest dual length is at least
$\lambda_2(H)$. Every translate of $m$ times the image lattice
meets the unit cube centered at zero with coordinate bound one
when $C_3 m\le\lambda_2(H)$. In particular this holds for
the translate given by any prescribed residue triple.
For an upper bound, a primitive minimizing functional
$p a+u b+v c$ has absolute value at most
$(1+2T)\lambda_2(H)$ in the strip of height $H$ and both
errors at most $T$. As before this bounds the modulus.
The two strip inclusions, (7a) and
$\lambda_2(H)\le\lambda_2(tH)\le t\lambda_2(H)$ for $t\ge1$
give (21). Under independence $\lambda_2(H)\to\infty$ by
finiteness of bounded integer vectors. This proves the
remaining implication of §2.

For completeness define $\omega$ as the supremum of $w\ge0$
for which $|p-uX-vY|\le Q^{-w}$ with $0<\max(|u|,|v|)\le Q$
for arbitrarily large real $Q$. Define $\widehat\omega$ using
all sufficiently large $Q$. Then
$$
 \liminf_N\frac{\log L_N^{(2)}(K_0)}N=\frac{\sigma}{1+\omega},
 \qquad
 \limsup_N\frac{\log L_N^{(2)}(K_0)}N=\frac{\sigma}{1+\widehat\omega}.
                                                                        \tag{22}
$$
Indeed for $w>0$ and $H=Q^{1+w}$, the approximation condition
at $Q>1$ is equivalent to $\lambda_2(H)\le Q$.
The two quantifiers give the lower and upper limits,
respectively, by letting $w$ approach each supremum from
both sides. The endpoints use $1\le\lambda_2(H)\le H$
and $1/(1+\infty)=0$. Sampling $H=e^{\sigma N}$ changes
the continuous limits only by the factor $\sigma$, as in
(16). No lower growth estimate for (19) is asserted here.
