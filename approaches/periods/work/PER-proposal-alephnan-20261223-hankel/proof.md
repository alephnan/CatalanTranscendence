# Hankel rank of a single rounded power vector

## 1. Rate check

Write $G=\sum_{j\ge0}(-1)^j/(2j+1)^2=L(2,\chi_{-4})$ with the primitive odd character modulo four. In the normalization of #177, write $c_j$ for its $b_j$ and put

$$
\begin{aligned}
W_j&=580j^2+976j+411,\qquad R_0=0,\quad c_0=1/450,\\
R_{j+1}&=R_j+W_jc_j,\qquad
\frac{c_{j+1}}{c_j}=\frac{32(j+1)^3(2j+1)}{9(6j+7)^2(6j+11)^2},
\qquad F_j=18(6j+5)^2c_j.
\end{aligned}
$$

Take $h=n,\ q=n+1,\ N=2n^2,\ Y=R_N=A/D$ in lowest terms with $D>0$. The original prescribed degree is $n$. Define

$$
\epsilon=q^3F_n,\qquad
T=2^{\left\lfloor\log_2(F_nq^4/(F_N(N+1)^4))\right\rfloor},\qquad
B=\lfloor T/q^2\rfloor,\qquad M=\left\lceil 2/(qF_n)\right\rceil,\qquad \delta=1/M .
$$

Here $B$ caps a scalar. The common denominator in #177 has a different meaning. With $\lambda=\log(729/4)$, the exact ratio
$e^\lambda F_j/F_{j-1}=(1-1/(2j))(1-1/(36j^2))^{-2}$ gives
$F_j\asymp e^{-\lambda j}/\sqrt{j+1}$ by summing logarithms. In natural logs this yields

$$
\log M=\lambda n-\tfrac12\log n+O(1),\quad
\log B=2\lambda n^2-\lambda n-\tfrac{11}2\log n+O(1),\quad
BF_N=O(\delta n^{-7}).
$$

For $n\le L\le2n$, call $z\in\mathbb Z^{L+1}$ admissible when

$$
\lfloor B/M^L\rfloor\le b=z_0\le B,\qquad |z_i-bY^i|<\delta\quad(1\le i\le L). \tag{1}
$$

We need a minor of order $d+1$ for the transfer below. The logarithm of the homogeneous supply $B/M^L$ is at least $n\log n+O(n)$ even at $L=2n$. The surplus allows an extra fixed number of shifts. At full length the interpolation argument in [the rank proof](rank.md) spends at most $(11/16)n\log n$ of that secondary term at $d=\lfloor\sqrt{n\log n}/4\rfloor$. For the two shorter windows the normalized resultant costs are $667/675$ and $15645708/15771875$, both strictly below one. Proceed with these orders. The method gives no full-order margin at $d=n$.

| $n$ | $\lfloor\log_2 T\rfloor$ | $\lfloor\log_2(B/M^n)\rfloor$ | $\lfloor\log_2(B/M^{2n})\rfloor$ |
|---:|---:|---:|---:|
| 8 | 887 | 399 | −82 |
| 9 | 1134 | 519 | −89 |
| 10 | 1412 | 654 | −96 |

The [replay](replay.py) also gives rigorous lower bounds $-2256,588,11253$ for the last column at $n=1000,5000,10000$. Indeed
$1/(2\sqrt j)\le e^{\lambda j}F_j\le2/\sqrt j$ for $j\ge1$. The product of $1-1/(2i)$ lies between $1/(2\sqrt j)$ and $1/\sqrt{j+1}$ by induction, and $\prod_{i=1}^j(1-1/(36i^2))\ge1-2/36$. Thus $M\le5e^{\lambda n}/\sqrt n$ and the two floors give $B\ge e^{\lambda(N-n)}q^2/[16(N+1)^4]$ at these sizes. Take binary logs of
$(4n/(25\cdot729))^n q^2/[16(N+1)^4]$. The three smaller witnesses use $L=n$.

### Diagonal identity

Here is a direct check of the input from Kh. Hessami Pilehrood and T. Hessami Pilehrood, [proof of Theorem 3 and Corollary 2](https://dmtcs.episciences.org/articles/504/download#page=10), at parameter zero with both steps divided by four. Take horizontal and vertical increments

$$
f(j,k)=\frac{(-1)^{j+k}16^j(j!)^2(2j)!}{\prod_{i=0}^{2j}(2k+2i+1)^2},\qquad
g(j,k)=f(j,k)\frac{40j^2+56j+19+24jk+16k+4k^2}{2(2k+4j+3)^2}.
$$

The ratios to $f(j,k)$ at $(j+1,k)$ and $(j,k+1)$ are
$-32(j+1)^3(2j+1)/[(2k+4j+3)^2(2k+4j+5)^2]$ and $-(2k+1)^2/(2k+4j+3)^2$. Substitution gives
$f(j+1,k)-f(j,k)=g(j,k+1)-g(j,k)$.
Thus path sums from $(0,0)$ agree. A horizontal then a vertical step on the diagonal sum to $W_jc_j$, with $f(j,j)=F_j$ by the ratios and first value. At fixed row the vertical boundary steps tend to zero as the column tends to infinity. The horizontal tail alternates with decreasing magnitude and first ratio $-1/9$. Hence

$$
\tfrac89 F_j\le G-R_j=\sum_{k\ge j}f(j,k)\le F_j .
$$

In particular $R_1=137/150$ gives $0.9<Y<G<23/25$. The bound $i(23/25)^{i-1}\le25/2$ follows by summing the first $i$ terms of a geometric series.

### From a Hankel minor to an actual row

Write $H_d(z)=(z_{i+j})_{0\le i\le d,\ 0\le j\le L-d}$. Suppose $|z_0|\le B$ and $|z_i-z_0Y^i|<\delta$ for $1\le i\le L$. If $d\le n$, $2d\le L$ and $H_d$ has row rank $d+1$ over $\mathbb Q$, take independent columns as a square matrix $V$. Each column $v$ has $|v_0|\le B$ by integrality and $|v_i-v_0Y^i|<2\delta$. For any $w\in\mathbb Z^{d+1}$ take $x=V^{-1}w$ over $\mathbb Q$ and round $x/q$ coordinatewise to an integer vector $m$. Then $a=w-qVm=V(x-qm)$ satisfies

$$
a\equiv w\pmod q,\qquad |a_0|\le q(d+1)B/2\le T/2,\qquad
|a_i-a_0Y^i|\le q(d+1)/M\le\epsilon/2 .
$$

No inverse modulo $q$ is required. For $w=e_d$, the error at $G$ is at most $\epsilon/2+(25/2)TF_N=o(1)$. Thus unbounded $d$ along such hits meets all three quantifiers of #193's `UnboundedRows` simultaneously, with Lean scalar $a_0$ and integer coefficients $(a_i-[i=d])/q$. At $d=n$ this also supplies (22) of #177. The smaller degrees used below suffice only for the first implication. Pairing the last $t+1$ entries with a hypothetical fixed degree-$t$ relation at $G$ would give an integer congruent to its leading coefficient modulo $q$, of absolute value $o(1)$.

## 2. Theorem A · all adjacent minors

Assume (IM), the statement of [Litsey v7, Theorem 1.1](https://hexagonmath.org/pdf/2610.00187v7#page=2),

$$
|G-a/v|>v^{-\mu},\qquad \mu=270
$$

for every integer $a$ and every sufficiently large positive integer $v$. This implies irrationality by taking multiples of a fixed denominator. For every sufficiently large $n$ and **each** $n\le L\le2n$ there is **one** admissible $w$ for which
$\Delta_j(w)=w_jw_{j+2}-w_{j+1}^2\ne0$ for all $0\le j\le L-2$.

### A vector with room for shifts

We first construct an anchor $a^*$, using only irrationality here. Partition $(\{jY^i\})_{1\le i\le L}$ for $0\le j\le\lfloor B/4\rfloor$ into equal boxes with $M_*=\lceil1.002M\rceil$ bins per coordinate. A positive gap $b'$ between two indices in one box supplies an integral vector $x$ of floor differences with $x_0=b'$ and $|x_i-b'Y^i|<1/M_*$. If $b'\le M/10$, expanding each $\Delta_j(x)$ gives an integer of absolute value at most $4b'/M+2/M^2<1$. All vanish. Since $x_0,x_1>0$, the vector is geometric, with reduced slope $p/v$ satisfying $v^L\mid b'$. Hence $v\le M^{1/n}=O(1)$ while $p/v\to G$, impossible along any infinite subsequence.

Subtract the extreme indices of a fullest box and their floors. Its number of gaps is at least $\lfloor\lfloor B/4\rfloor/M_*^L\rfloor$ and tends to infinity. Since $M/(M_*/M)^{2n}\to\infty$, we obtain
$\lfloor B/M^L\rfloor\le a_0^*\le B/4$ and error $<0.999\delta$. This argument also supplies the anchor for Theorem B.

### A grid with small coefficients

Set $r=3200,\ K=\lfloor n^{1/10}\rfloor,\ C=10^5r$. Repeat the box argument at length $L+r$, cap $\lfloor B/(CK)\rfloor$ and $CKM$ bins per axis. Even the trivial lower bound one on gaps gives a vector $z$ with error $<\delta/(CK)$ and

$$
\log z_0\ge\log B-(L+r)\log M-(L+r+1)\log(CK)-O(1)
\ge0.8n\log n-O_r(n).
$$

All entries are positive since $Y>0.9$. Form $w_j=a_j^*+\sum_{i=0}^r c_i' z_{j+i}$ for integer $K\le c_i'\le2K$. Every choice meets (1). Integrality gives $z_i\le z_0$ and the added scalar and error are at most $2(r+1)B/C$ and $4(r+1)\delta/C$, respectively. If no choice works, some $j$ has $\Delta_j(w)=0$ on a subset $U$ of size at least $(K+1)^{r+1}/L$.

At this position, a positive geometric triple has reduced slope $p/v$, with $v^2\mid w_j$ and $|G-p/v|<3\delta/w_j$ by (1) and $BF_N=o(\delta)$. Two possible $w_j$ differ by at most a factor of two. Distinct slopes would be separated by at least $1/\sqrt{w_jw'_j}$, exceeding $3\delta(1/w_j+1/w'_j)$. So the slope is fixed throughout $U$.

Set $t_i=vz_{j+i+1}-pz_{j+i}$ for $0\le i\le r$. The form $t\cdot c'$ is constant on $U$. Its range on $\{0,\ldots,K\}^{r+1}$ has size at most $2^{r+1}L$, since translates of $U$ by representatives of distinct values are disjoint in $[K,3K]^{r+1}\cap\mathbb Z^{r+1}$.

For $0\le s<\mu$ take the forms $\sum_{i=0}^{r-\mu}c_i't_{i+s}$ on the smaller cube $0\le c_i'\le K$. Each has the same range bound by zero padding. The number of outputs is $O_r(n^\mu)$ while $(r-\mu+1)/10=293.1>270$. Subtract equal-output inputs to get a nonzero $P=\sum p_i X^i$ of degree at most $r-\mu$ and height at most $K$. Then $y_s=\sum_i p_i z_{j+i+s}$ satisfies $v y_{s+1}=p y_s$ for $s<\mu$. Thus $v^\mu\mid y_0$, and $|y_0|\le w_j$ by positivity and $c_i'\ge K$ on $U$. Here $v\to\infty$ by irrationality. By (IM), $v^\mu>w_j/(3\delta)>w_j$, so $y_0=0$. Consequently

$$
|P(Y)|\le\frac{(r+1)K\delta}{CKz_0Y^j}\le\exp(-0.8n\log n+O_r(n)). \tag{2}
$$

### Recovering from a failed grid

The polynomial in (2) can vary with $n$. Use it to restrict occupied boxes. Put $e=\deg P\ge1$ (a nonzero integer constant fails (2)), $H=\|P\|_1=O_r(n^{1/10})$, $K'=4L$, $M'=CK'M$, $J=\lfloor\exp(0.6n\log n)\rfloor$. For $0\le j\le J$ bin $x_i=\{jY^i\}$, $1\le i\le L+r$, at resolution $1/M'$. Each available block satisfies
$\operatorname{dist}(\sum_{\ell=0}^e p_\ell x_{i+\ell},\mathbb Z)\le J|P(Y)|<1/M'$.

Given the preceding $e$ bins, $p_e x_{i+e}$ modulo one lies in an arc of length at most $(H-|p_e|+2)/M'$. Its preimage under multiplication by $p_e$ consists of $|p_e|$ arcs with that total length. At most $2H+2$ bins are possible, including wraparound. Thus at most
$(M')^e(2H+2)^{L+r-e}\le\exp(0.2n\log n+O_r(n))$
boxes occur. Extreme differences now give a positive vector $z'$ with errors $<1/M'$ and scalar between $\exp(0.4n\log n-O_r(n))$ and $J$.

Use the same grid with $z'$ and $K'\le c_i'\le2K'$. The error bound persists, and the added scalar is $O_r(LJ)=o(B)$. For each $j$, the quadratic polynomial $\Delta_j(w)$ has coefficient $\Delta_{j+i}(z')$ on $(c_i')^2$. If these all vanished then $r+3$ consecutive positive entries would be geometric. The reduced slope would have $v^{r+2}\mid z'_j$ and $|G-p/v|<3/(M'z'_j)$ since $JM'F_N=o(1)$. This contradicts (IM) as $v\to\infty$ and $r+2\ge\mu$. The product over $j$ is therefore nonzero of degree at most $2(L-1)$. Repeated univariate interpolation shows it cannot vanish on the whole grid of $4L+1$ choices per variable. This proves Theorem A.

### Why this does not settle growing rank

Let $u=\sqrt{35}-5$, $v=-\sqrt{35}-5$, $m=3n^2$. The traces $z_i=(u+10)^m u^i+(v+10)^m v^i$ are integers and $|z_i-z_0u^i|\le u^m(1+|v|^{2n})=o(\delta)$ through $2n$. Their adjacent determinants are $140(-10)^{m+i}$, yet $z_{i+2}=-10z_{i+1}+10z_i$ forces rank at most two. This illustration is at $u$. It explains why a second argument is needed for [growing orders](rank.md).
