# A bounded corank on thirty-three prime intervals

## 1. Rate, decision and theorem

The target is M3 for Catalan's constant $G=L(2,\chi_{-4})$ with the primitive odd character modulo four. The achieved rung is **none**. We prove a uniform rank estimate in characteristic $p$ in the actual split matrix. It gives a common divisor at every label of the first vector of a column pair preserving a fixed number of shifts, with a transpose version for row pairs. There is no algebraicity assumption.

Use the rational pencil $B+XA$ of §2 at $(58,9,3,5,3)N$ and let $\mathcal I$ be the union of these closed intervals,
$$
\begin{aligned}
 &[128/63,106/51],\quad [128/61,67/31],\quad [59/27,11/5],\quad [29/13,59/26],\\
 &[67/29,59/25],\quad [128/53,32/13],\quad [5/2,61/23],\quad[8/3,11/4],\\
 &[58/21,59/21],\quad[29/10,59/20],\quad [64/21,53/17],\quad [16/5,128/39],\\
 &[10/3,58/17],\quad[59/17,29/8],\quad [11/3,59/16],\quad[67/18,4],\\
 &[128/31,30/7],\quad[128/29,32/7],\quad [75/16,64/13],\quad [5,58/11],\\
 &[59/11,11/2],\quad [67/12,59/10],\\
 &[73/12,25/4],\quad [32/5,61/9],\quad [64/9,53/7],\quad [8,146/17],\\
 &[150/17,128/13],\quad [10,11],\quad [67/6,59/5],\quad [146/11,150/11],\\
 &[128/9,106/7],\quad [128/7,64/3],\quad [53/2,59/2].
\end{aligned}
$$
Set
$$
   \Gamma_N=\prod_{p\ {\rm prime},\ p/N\in\mathcal I}p^2,\qquad
   \gamma=2|\mathcal I|=\frac{86811680099425273}{3071425569111900}=28.26429\ldots .
$$
By the [prime number theorem for the log-weighted prime count, Sutherland, slide 3](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3) $\log\Gamma_N=(\gamma+o(1))N$. All logs here are natural. The prime $p$ in the product is separate from the scale $N$, which ranges over all positive integers.

**Criterion.** Let $Bu+Av=0$ with integral vectors and $\|v-Gu\|_\infty\le e^{-\delta N}$. With a divisor $\Gamma_N$ of every $u_j$, a relation $x^{\mathsf T}v=0$ of log norm per $N$ below $\delta+\gamma$ by a positive constant forces $x^{\mathsf T}u=0$. The same holds on arbitrary finite concatenations. For $\delta=1/16$ and $\|v\|_\infty\le e^{418N}$, a common space of dimension at most fifteen by the integer box test requires
$$
             15\beta>418,\qquad \beta<\delta+\gamma .
$$
We can take $\beta=28.32$, since $15\beta=424.8$ and $\delta+\gamma>28.326$. This changes the dimension estimate even without any divisibility information at two. On adjoining primes a three-coordinate projection gives a paired-support restriction for the column vectors. It adds log rate $5$ per $N$ to the prefix divisor. With the explicit extra hypotheses (S5) this crosses the threshold for prefix dimension at most five, since $5(\delta+\gamma+5+28.5+31.75\log2)>418$. See [the relation and product implications](relations.md).

**Three controls.** Here the rate is $N^{-1}\log\Gamma_N$ from the actual sieved primes. The fourth column adds $\delta$ and the fifth is the slack $15(\delta+N^{-1}\log\Gamma_N)-418$. These controls illustrate the exponent only. For the additional prime products $\Pi,\Pi_m$ in the relation proof with $m=\lfloor\sqrt N\rfloor$, the log rates at these scales are $9.518878,9.478717,9.485294$ and $5.010721,4.974297,4.995045$, respectively. The controls do not certify an effective cutoff for any consequence of the prime number theorem or of reduction of the finite systems.

| $N$ | Prime count | Rate | With $\delta$ | Slack |
| ---: | ---: | ---: | ---: | ---: |
|4096|5366|28.205684|28.268184|$6.0228$|
|16384|19071|28.319483|28.381983|$7.7297$|
|65536|68205|28.214154|28.276654|$6.1498$|

**Theorem (proved here).** Let $n=58N$ and let $T$ be the right shift of length $n$, with zero filled at label zero and the last entry discarded. Define
$$
 \begin{aligned}
 \mathcal K &=\{(u,v)\in\mathbb Z^{2n}:Bu+Av=0\},\\
 \mathcal L &=\operatorname{rowspan}_{\mathbb Q}[B\ A]\cap\mathbb Z^{2n}.
 \end{aligned}
$$
Use column arrays also for elements $(b',a)$ of $\mathcal L$. For every sufficiently large integer $N$ we have the following.

1. For every prime $p$ with $p/N\in\mathcal I$, $p^2B$ is integral at $p$ and its reduction has corank at most $125$.
2. If $(T^j u,T^j v)\in\mathcal K$ for $0\le j\le125$, and the last $125$ entries of $u$ vanish, then $\Gamma_N\mid u_i$ for every $i$. Without the last-entry condition, the same conclusion holds for $i<n-250$ if shifts through $250$ are preserved.
3. If $((T^{\mathsf T})^j b',(T^{\mathsf T})^j a)\in\mathcal L$ for $0\le j\le250$, then $\Gamma_N\mid a_i$ for every $250\le i<n$. If the first $125$ entries of $a$ vanish, shifts through $125$ suffice to give the divisor at **all** labels.
4. For $59N<2p<78N$, the shifts through $125$ of part 2 give the low-label divisibility (R9). With the tail-zero hypothesis they also give paired support (R8) after one fixed integral transformation. In particular (R10) recovers all transformed coordinates modulo $p^2$ from the low ones.
5. The shift families without size bounds have the rank lower bounds of §8. The [common relations and trace tests](relations.md) follow under their stated size and shift conditions. In particular the dimension bound fifteen uses part 2 alone. The comparison with the separate prefix calculation there has its own explicit hypotheses.

There is no claim that $p^2B$ is always invertible modulo $p$ in these intervals. A corank independent of all parameters suffices for the shift argument.

## 2. Matrix normalization

Use
$$
 \begin{gathered}
 n=58N,\quad b=9N,\quad q=h=3N,\quad g=5N,\quad
 L=n+b+q=70N,\quad C=75N,\quad H=C+h=78N,\quad A_0=22N.
 \end{gathered}
$$
Write $c_i=[t^i]\,(1-t^2)^{-1/2}$, zero for negative indices, and
$\phi_f(x)=x^b(1-x)^q f(x)$ with $f(x)=\sum_{j=0}^{n-1}f_jx^j$.
Take rows $(P,D_*)$ with degrees $<H$, both divisible by $(1-t)^h$, with lower orders and contact
$$
          \operatorname{ord}_0P\ge A_0,\qquad
          D_*\equiv tP/\sqrt{1-t^2}\pmod {t^L}.                      \tag{R1}
$$
Thus $\operatorname{ord}_0 D_*\ge A_0+1$. The split basis consists of
$$
 \begin{array}{lll}
 A_0\le i<C & P=t^i(1-t)^h,&D_*=(1-t)^h[t^{i+1}/\sqrt{1-t^2}]_{<L},\\
 L\le i<C   & P=0,&D_*=t^i(1-t)^h .
 \end{array}
$$
Here brackets keep only degrees below the subscript. Divide by $(1-t)^h$ to see that the first $53N$ coordinates are free and determine the second polynomial in degrees below $L$. The last $5N$ are free as well. This works also over fields of odd characteristic.

In each row use
$$
 \begin{aligned}
 A(f)&=4[t^0]P(1/t)\phi_f(t)/\sqrt{1-t^2},\\
 M(f)&=\int_{-1}^1\int_0^1\left(\frac{|t|P(t)}{\sqrt{1-t^2}}-
       \frac32{\bf1}_{t>0}D_*(t)\right)\frac{\phi_f(x)}{1-tx}\,dx\,dt,
       \qquad B=M-GA .
 \end{aligned}                                                       \tag{R2}
$$
The [raw entry proof](digits.md) gives rationality, integrality of $A$ at odd primes, integrality of $p^2 B$ for $2\sqrt H<p\le H$, and (P5) for its reduction on the raw powers before filtering. Every prime in the theorem is in this range eventually.

## 3. Separation of the residue classes

All calculations in this section use $\mathbb F_p$ or its algebraic closure. Put
$$
       e=(p-1)/2,\qquad E=(1-t^2)^e,\qquad Q=tEP .
$$
Then $Q$ has degrees below $H+p$, order at least $A_0+1$, and
$$
 \begin{aligned}
 &(1-t)^{e+h}(1+t)^e\mid Q,\qquad (1-t)^h\mid D_*,\\
 &D_*\equiv Q(1-t^{2p})^{-1/2}\pmod {t^L}.                            \tag{R3}
 \end{aligned}
$$
This follows from $(1-t^2)^{-1/2}=E(1-t^{2p})^{-1/2}$ in characteristic $p$. Conversely (R3), the order of $Q$ and the degree caps recover (R1) on dividing by $tE$.

Temporarily **enlarge** the row space in (R3) by allowing $Q$ to start at $A_0$, retaining the order of $D_*$ implied by the new contact and its degree cap $<H$. This adds at most one dimension, since setting $[t^{A_0}]Q=0$ recovers the original. We keep the right side of (P5) as the linear functional of these enlarged rows. We will prove a kernel bound of $124$ on the filtered columns for this enlarged system. Removing the extra row then gives $125$.

For a residue $0\le l<p$ collect
$$
 Q_l(y)=\sum_{i\ge0}[t^{pi+l}]Q\,y^i,\qquad
 D_l(y)=\sum_{i\ge0}[t^{pi+l}]D_*\,y^i,\qquad
 \phi_l(y)=\sum_{i\ge0}[x^{pi+l}]\phi_f\,y^i .
$$
Put $\xi=p/N$, $z=l/N$, and
$$
   (a,d,k,b_0)=
      \left(\left\lceil\frac{u-z}{\xi}\right\rceil\right)_{u=22,78,70,9}.
                                                                        \tag{R4}
$$
Each entry counts the indices $i\ge0$ with $pi+l<uN$. For fixed $\xi$ these four counts have at most five intervals of constancy in $0\le z<\xi$, left endpoints included. To handle small $\xi$, put
$$
 m_0={\bf1}_{\xi<6},\qquad n_0={\bf1}_{\xi<3},\qquad
 \eta=e+h-m_0p,\quad \rho=h-n_0p=q-n_0p .
$$
Throughout the chosen intervals $2<\xi$ and $\xi$ stays a positive distance from $3,6$. In particular $0<\eta,\rho<p$ for large $N$.

First impose the multiples of $p$ in the positive-endpoint orders of the rows and the columns. For example $(t-1)^p=t^p-1$, so $(t-1)^{m_0 p}\mid Q$ is equivalent to $(y-1)^{m_0}\mid Q_l$ for every $l$, by the unique residue-class decomposition over the polynomials in $t^p$. Define
$$
 Q_l=(y-1)^{m_0}\widehat Q_l,\qquad
 D_l=(y-1)^{n_0}\widehat D_l,\qquad
 \phi_l=(1-y)^{n_0}\widehat\phi_l.
$$
Temporarily setting aside the remaining endpoint conditions, the enlarged row choices are independent by residue. They constitute a space $R_l$ defined by the displayed local divisibilities together with
$$
  Q_l \text{ supported in }[a,d],\qquad \deg D_l<d,\qquad
  D_l\equiv Q_l(1-y^2)^{-1/2}\pmod {y^k}.
$$
The contact uses the original $Q_l,D_l$, since multiplication by a series in $t^p$ does not mix residues. Thus before the local divisibilities the coefficients of $D_l$ in $[k,d)$ are free. The coefficients of $\widehat\phi_l$ have labels $b_0\le j<k-n_0$ because its removed factor has degree $n_0$ and nonzero constant term.

For $w=(Q_l,D_l)\in R_l$, write $C_l(w)$ for the raw row of length $k-b_0$ given by (P5),
$$
     C_l(w)_j=\sum_i\left(M^0(i-1,j)[y^i]Q_l-\tfrac32 Z^0(i,j)[y^i]D_l\right),
        \qquad b_0\le j<k .
$$
Let $\mathcal C_l(w)$ be its action on $\widehat\phi_l$. Its entries at $b_0\le j<k-n_0$ are $C_l(w)_j$ for $n_0=0$ and $C_l(w)_j-C_l(w)_{j+1}$ for $n_0=1$. Define $E_l$ in four dimensions by
$$
 E_l=\{ (\widehat Q_l(1), Q_l(-1), \widehat D_l(1),\lambda):
                       w\in R_l,\ \mathcal C_l(w)=\lambda{\bf1}\}.     \tag{R5}
$$
The evaluation at $-1$ uses the undivided $Q_l$.

We use the following two assertions, proved by the [finite calculation](certificate.md) for the intervals in §1.

* The rows $\mathcal C_l(w)$ together with $\mathbf1$ span the entire space of length $k-b_0-n_0$.
* Put $J=\operatorname{diag}(1,-1,1,1)$ and $d_i(\xi)$, in coordinate order, equal to
$$
                    (\xi/2+3-m_0\xi,\ \xi/2,\ 3-n_0\xi,\ \xi-3+n_0\xi).
$$
For a subspace $S$ of the four-dimensional space over $\overline{\mathbb F}_p$ with dimension $1\le r\le4$, define
$$
    \kappa_l(S)=\dim E_l-\dim\big(J^l E_l\cap S^\perp\big),
$$
using the ordinary bilinear coordinate pairing. If $\mathscr B(S)$ consists of the $r$-element coordinate sets whose restrictions give a basis of $S^*$, then
$$
 \sum_{l=0}^{p-1}\kappa_l(S)\ge
       N\min_{I\in\mathscr B(S)}\sum_{i\in I}d_i(\xi)-5/2.             \tag{R6}
$$

## 4. Four polynomials

Let a filtered column belong to the kernel of the enlarged system. Its equations give vanishing of
$\sum_l\mathcal C_l(w_l)\cdot\widehat\phi_l$ on the row space with all endpoint conditions imposed. The dot uses the coefficient vector on the stated labels.

The remaining three row conditions in (R3) are precisely the vanishing, as $\ell$ ranges from zero through the given residual order minus one, of
$$
   \sum_{l=0}^{p-1} l^\ell \widehat Q_l(1),\qquad
   \sum_{l=0}^{p-1} l^\ell (-1)^l Q_l(-1),\qquad
   \sum_{l=0}^{p-1} l^\ell \widehat D_l(1)
$$
with orders $\eta,e,\rho$, respectively. Indeed at $1$ divide the polynomials by the factors $(t^p-1)^{m_0}$ and $(t^p-1)^{n_0}$ before applying $(t\,d/dt)^\ell$. At $-1$ use the original polynomial and $(-1)^p=-1$. These tests are exact since all remaining orders are less than $p$ and the points are nonzero.

Hence the functional is in the span of those equations. There exist polynomials $Z_1,Z_2,Z_3$ of degrees strictly less than $\eta,e,\rho$ respectively, giving for every $w\in R_l$
$$
  \mathcal C_l(w)\cdot\widehat\phi_l=
        Z_1(l) \widehat Q_l(1)+(-1)^lZ_2(l)Q_l(-1)+ Z_3(l)\widehat D_l(1).
$$
The column condition $(1-x)^q\mid\phi_f$ gives a fourth polynomial $Z_4$ of degree $<p-\rho$ with $Z_4(l)=-\widehat\phi_l(1)$. Indeed after dividing by $(1-x^p)^{n_0}$ the prescribed values satisfy $\sum_l l^i Z_4(l)=0$ for $0\le i<\rho$. The evaluations of polynomials of degree $<p-\rho$ satisfy these equations by the field sums through power $p-2$, and both spaces have dimension $p-\rho$ by Vandermonde independence.

The vector polynomial $Z=(Z_i)_{1\le i\le4}$ thus satisfies
$$
             Z(l)\perp J^l E_l,\qquad
             \deg Z_i<N d_i(\xi) .                                  \tag{R7}
$$
If $Z=0$, the first finite assertion and $\widehat\phi_l(1)=0$ give $\widehat\phi_l=0$ for all $l$. Hence the kernel dimension is at most the dimension of the vector polynomials (R7). In detail, choose the first three polynomial multipliers linearly on the kernel by solving the linear system on a basis. This gives an injection, since the original filter on $f$ is injective.

## 5. The step-two Casoratian

Suppose the space (R7) has dimension greater than $124$ over $\overline{\mathbb F}_p$. Fix $\alpha\notin\mathbb F_p$ in that closure and impose that every component vanish to order $31$ at $\alpha$. These are $124$ linear conditions, so take a nonzero solution.

Let $S$ be the constant span of the coefficient vectors of $Z$, $r=\dim S$, and choose $I\in\mathscr B(S)$ giving the minimum in (R6). Then the $r$ component polynomials indexed by $I$ are independent over the constants. Form the polynomial
$$
        W(X)=\det\big[Z_i(X+2j)\big]_{i\in I,\ 0\le j<r}.
$$
It is nonzero. By constant row operations give the polynomials distinct degrees $m_i<p$, since each $N d_i(\xi)\le p$. Replace columns by the successive forward differences of step two. The top coefficient after extracting the leading terms of the polynomials is the determinant of the falling factorials $(m_i)_{\underline j}$ times $\prod_j 2^j$. This is a nonzero Vandermonde times units, since the degrees are distinct modulo $p$. Before either operation the row degrees give
$$
                  \deg W\le N\sum_{i\in I}d_i(\xi).
$$

At each integer $l$ for which $l,l+2,\ldots,l+2(r-1)$ stay in a single interval of constancy of (R4) and below $p$, every column at $X=l$ comes from $S\cap(J^lE_l)^\perp$. The parity in (R7) is unchanged. Thus the determinant vanishes to order at least $\kappa_l(S)$. Indeed, at least that many columns can be made zero there by an invertible constant change of columns. At most $10(r-1)$ labels have been omitted, accounting for at most $10r(r-1)$ in the sum (R6).

The determinant also has the factors $(X-\alpha+2j)^{31}$ from its columns. Their roots lie outside $\mathbb F_p$. Its total required order is at least
$$
         N\sum_{i\in I}d_i(\xi)-5/2-10r(r-1)+31r
                          >N\sum_{i\in I}d_i(\xi)
$$
for every $1\le r\le4$. This contradicts the degree. Thus the asserted enlarged kernel bound holds, proving part 1.

## 6. Divisibility by two powers

Fix $p$ as in the theorem, set $c=125$ and $B_p=p^2 B$. For a preserved shift $(T^j u,T^j v)\in\mathcal K$ we have
$$
                   B_p T^j u\equiv0\pmod{p^2}
$$
since $A$ is integral at $p$. In particular the reductions of these $T^j u$ lie in a fixed space of dimension at most $c$.

For the transpose statement we need a similar observation over $\mathbb Z_p$. For any $(b',a)\in\mathcal L$ take $y\in\mathbb Q_p^n$ with
$$
                   B_p^{\mathsf T}y=p^2b',\qquad A^{\mathsf T}y=a.
$$
Put $B_p^{\mathsf T}$ in Smith form over $\mathbb Z_p$. All but at most $c$ diagonal entries are units, so in these domain coordinates the corresponding components of $y$ are in $p^2\mathbb Z_p$. Contributions to $a$ from those components lie in $p^2\mathbb Z_p^n$. The other contributions sum to an element of a fixed $\mathbb Q_p$-space $Y$ of dimension at most $c$, even if some coordinates of $y$ have denominators at $p$. The sum is integral since $a$ is. Hence
$$
                 a\in (Y\cap\mathbb Z_p^n)+p^2\mathbb Z_p^n .
$$
The intersection is saturated, so its reduction has dimension $\dim Y\le c$, by extending an integral basis to a basis of $\mathbb Z_p^n$. All preserved transpose shifts satisfy the same statement. Moreover, a shifted vector divisible by $p$ satisfies the same reduction condition **after** division by $p$, since $Y$ is a space over the field. This last fact holds on the column side directly by dividing the displayed congruence there by $p$.

For any right shifts through $c$, a vector whose reduction has first nonzero coordinate at $i<n-c$ would give $c+1$ independent reductions, by the distinct first nonzero indices. This is impossible here. Therefore the initial vector is zero modulo $p$ outside the last $c$ labels. If those labels were zero integrally, divide the vector by $p$ and repeat using the same shifts to get zero modulo $p^2$ everywhere. Without that condition, if shifts through $2c$ are preserved then $T^c u$ is divisible by $p$ everywhere. Apply the first-power argument to $T^c u/p$ and the next $c$ shifts to get $p^2\mid u_i$ for $i<n-2c$. Reversing the order of coordinates gives both transpose conclusions. Finally combine the disjoint prime powers.

## 7. Adjacent primes and paired support

For every sufficiently large $N$ consider a prime with $59N<2p<78N$. Write $c=125$ and let $u(t)$ denote the polynomial of the first vector. Suppose shifts through $c$ are in $\mathcal K$, and first suppose the last $c$ entries of $u$ vanish integrally. Then
$$
 (1+t)^c u(t)\equiv(1+t^p)r_p(t)\pmod p,\qquad
 \operatorname{supp} r_p\subset
       [\max(0,69N-2p-c),10N+c).                                    \tag{R8}
$$
Here the support consists of exponents with nonzero coefficients. Even without the last-entry hypothesis we will obtain
$$
                   p\mid u_j \quad\text{if } 0\le j<69N-2p-c .       \tag{R9}
$$

For these primes every shifted vector $T^i u$ is still in the kernel of $p^2 B\bmod p$. In §§3–4 retain only $Z_1,Z_2,Z_3$ and put
$$
 E'_l=\{(v_1,v_2,v_3):(v_1,v_2,v_3,0)\in E_l\},\qquad
 J'=\operatorname{diag}(1,-1,1).
$$
For every vector in the enlarged kernel the three polynomials satisfy the projected conditions (R7), with these spaces and signs. Their possible triples have dimension at most $93$ by the same Casoratian proof as in §5, using [the three-dimensional version](certificate.md) of (R6). Indeed imposing order $31$ at $\alpha$ now costs at most $3\cdot31$ conditions and $r\le3$. The construction of the first three polynomials in §4 uses only the row conditions.

Consider linear combinations of the $c+1$ shifted vectors, parametrized by $R(t)=\sum_{i=0}^c R_i t^i$ over $\mathbb F_p$. At most one extra linear equation ensures the enlarged kernel condition, by §3. Then impose that the three polynomial multipliers, chosen linearly as in §4, vanish identically. The dimension bound of $93$ costs at most $93$ more linear conditions. Thus we may take $R\ne0$ over $\mathbb F_p$, since ranks over the prime field and its algebraic closure agree.

Write $u^\circ=[Ru]_{<n}$ and $\phi^\circ=t^b(1-t)^q u^\circ$. For every residue its coefficients are orthogonal to the raw local rows $\mathcal C_l(w)$ for all $w\in R_l$, by the zero multipliers. The first local rank assertion and the existence of a nonzero last coordinate in $E_l$ force the coefficients to vanish there, since the constant row is then in the span. By [§5 of the finite certificate](certificate.md) the sole exceptional type is $(1,2,2,0,0,0)$, covering exactly
$$
                  \max(b,H-2p)\le l<A_0 .
$$
For this type the raw row for $Q_l=y$ has $D_l=y$ and entries $(-3/2,3/2)$ by (P1)–(P2), so the coefficients at $l,p+l$ must agree. Thus $\phi^\circ=(1+t^p)g$ with $g$ supported in the displayed interval. Since $1+t^p$ is coprime to $t^b(1-t)^q$ in odd characteristic, it follows that
$$
       u^\circ=(1+t^p)r,\qquad
       \operatorname{supp}r\subset[\max(0,69N-2p),10N).
$$
As $\operatorname{ord}_0 R\le c$, the low coefficients of $Ru$ already prove (R9) without any assumption on the tail.

When the tail of $u$ vanishes as assumed, no product $Ru$ needs truncation. Factor $R=(1+t)^a R_0$ with $a\le c$ and $R_0(-1)\ne0$. Then $R_0\mid r$ because $1+t^p=(1+t)^p$. Taking $r_p=(1+t)^{c-a}r/R_0$ proves (R8), since division can lose at most $c$ in the order and the gain in degree is at most $c$. This argument uses a fixed transformation $(1+t)^c$ simultaneously for all the primes.

### Recovery modulo the square of each adjacent prime

Assume the tail zeros and shifts through $c$. Write $u^*=(1+t)^c u$ and call the labels $0\le j<10N+c$ low. For every higher label $j$ there are coefficients $\lambda_{ji,p}$ over $\mathbb Z/p^2\mathbb Z$, fixed for the entire family at $N,p$, such that
$$
          u^*_j\equiv \sum_{i\ {\rm low}}\lambda_{ji,p}\,u^*_i
                                              \pmod {p^2}.           \tag{R10}
$$
Indeed, the transformed arrays modulo $p^2$ form a module, and it suffices to show that projection onto the low labels is injective. If these entries vanish modulo $p^2$, (R8) first gives $u^*=0\bmod p$, since $10N+c<p$ and all coefficients of $r_p$ appear in the low positions. Thus $u=0\bmod p$. For the divided vector $u/p$ the tail zeros remain and we still have
$$
             (p^2 B) T^i(u/p)\equiv0\pmod p\qquad (0\le i\le c)
$$
by the two-power congruence in §6. These leading equations were all that was required to obtain (R8). Applying it again proves $u^*=0\bmod p^2$, as needed.

Each higher coordinate is consequently a linear functional on the image of the projection. Such a functional extends to the full low coordinate module. Indeed, by Smith reduction a change of ambient basis puts the image in the form generated by coordinate vectors and $p$ times other coordinate vectors. For example, lift the image to its full preimage in the free $\mathbb Z_p$-module on the low labels. This preimage contains $p^2$ times the free module, so the Smith exponents are at most two. On any generator $p e_i$ the prescribed value is killed by $p$ and hence is $p$ times an available value for $e_i$ modulo $p^2$. This proves (R10).

## 8. Families preserving the shifts

We verify that the two shift hypotheses occur in large rational spaces, **without** the size conditions of [the relation estimates](relations.md). For any fixed integer $a\ge0$ and all large $N$, the projected spaces of $u$ and $a'$ in column pairs $(u,v)$ and row pairs $(b',a')$, respectively, have dimension at least $42N-5a$ over $\mathbb Q$ under the shifts through $a$ with the corresponding $a$ tail or initial zeros. Clearing denominators gives the same rank lower bound on integral pairs.

For $-a\le l\le a$ write $\mathcal R_l$ for the row polynomials of §2 with $A_0,L$ replaced by $A_0+l,L+l$. The dimension is $n-2l$ by the same basis construction. Use the raw rational formulas (P2) to extend $B,A$ by bilinearity to those rows and arbitrary polynomial degrees in the column variable, keeping the original filter. This definition applies without needing integral identities beyond the original contact range. For $R=(P,D_*)$ write $R/t=(P/t,D_*/t)$, and define
$$
 I(R)=\sum_{i\ge1}\left([t^i]P\,m_{i-1}
               -\tfrac{3}{2i}[t^i]D_*\right),\qquad
 \mu(f)=\int_0^1 x^b(1-x)^q f(x)\,dx .
$$
The rational entries satisfy
$$
 \begin{aligned}
 B(R,xf)&=B(R/t,f)-I(R)\mu(f),\\
 A(R,xf)&=A(R/t,f).
 \end{aligned}
$$
Indeed the raw diagonal differences between $(i-1,j)$ and $(i,j+1)$ for $M^0,Z^0$ are $m_{i-1}/(j+1)$ and $1/(i(j+1))$, respectively. Also $R/t\in\mathcal R_{l-1}$ for $R\in\mathcal R_l$ in the stated range.

On column pairs impose the $n+2a$ equations $B(R,u)+A(R,v)=0$ for all $R\in\mathcal R_{-a}$, the last $a$ entries zero in both arrays, and $\mu(x^i u)=0$ for $0\le i<a$. These give dimension at least $n-5a$. Iterating the two identities proves all required shifts, since no truncation occurs and $\mathcal R_{-j}\subseteq\mathcal R_{-a}$ for $0\le j\le a$. The rank of $A$ on $\mathcal R_0$ is at least $42N$. In fact the rows of the first family with $A_0\le i<n+b-h$ and the columns $j=i+h-b$ give a triangular minor with diagonal $4(-1)^h$ by the constant coefficient formula in (R2). Thus the dimension lost on projection to $u$ is at most $n-42N$.

On row pairs take $R\in\mathcal R_a$ and $(b',a')$ its arrays on the original columns. Impose
$$
 I(R/t^i)=B(R,x^{n+i})=A(R,x^{n+i})=0,\qquad a'_i=0
                                    \quad(0\le i<a).
$$
The identities show that the transpose shifts through $a$ equal the arrays of $R/t^j\in\mathcal R_{a-j}\subseteq\mathcal R_0$, since the extra columns discarded by truncation have zero entries. The same triangular minor with lower bound $A_0+a$ gives rank at least $42N-a$ for the projection to $a'$ before these $4a$ equations, proving the assertion.
