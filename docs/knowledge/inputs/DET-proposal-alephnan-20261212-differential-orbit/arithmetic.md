# The joint primitive cost

Let $D_k$ be the positive rational gcd of the nonzero minors of size $n-k$ of $[B\ A]$. We only apply this to full row rank matrices. We prove
$$
  -\log D_k\le(\Lambda+o(1))N^2,\qquad
  \Lambda=24733/4+(14009/8)\log2-395/24,\quad k=o(N),               \tag{P}
$$
including $k=0$. The calculation reproduces the [dual manuscript][dual] at caac4ed7867edf26f0407ce74e529fd7b5f8e1aa (unreviewed) with the adjustments at smaller sizes and an entry bound for the extra conditions. The notation of [the main proof, §2](proof.md) is used throughout. We reproduce the arithmetic of the [integer
kernel, (A1)][prior] and [two extra prime intervals, §2][shift]
in the normalization of (4)–(5), using the mixed moments and
prime calculations of [OpenAI §§2–3][oai] and [Litsey v7 §§2–4][lit].
Neither predecessor's review status is used.

## 1. Rational entries

Use the monomial columns $x^j$ before filtering. Put
$m_i=\int_{-1}^1 t^i |t|(1-t^2)^{-1/2}\,dt$ for $i\ge0$, with
$m_{-1}=0$. For odd $i$ this vanishes. For even $i\ge0$,
$m_i=2/((i+1)c_i)$ by integration by parts, where
$c_i=2^{-i}\binom i{i/2}$ and $c_i=0$ for all other indices.
With the two row weights in (5) separated and without $-3/2$,
the monomial entries are
$$
  M_0(i,j)=\sum_{k\ge0}\frac{m_{i+k}}{j+k+1},\qquad
  Z_0(i,j)=\sum_{k\ge0}\frac1{(i+k+1)(j+k+1)} .
$$
The geometric expansion is absolutely integrable by integrating in
$x$ first with $|t|$, leaving at most a logarithm times the original
integrable weight. For $K^-_i=M_0(i,0)$ and $K^+_j=M_0(0,j)$ one has
$$
 \begin{aligned}
 iK^-_i&=(i-1)K^-_{i-2}+m_{i-2}+m_{i-1} &&(i\ge1),\\
 (j-1)K^+_j&=(j-2)K^+_{j-2}+2/(j-1) &&(j\ge2).
 \end{aligned}                                                       \tag{P1}
$$
Drop zero multiples. Use $(i+1)m_i=i m_{i-2}$ for positive $i$.
In the first recurrence subtract the summands at the same index
$k$ to get $m_{i+k-2}-m_{i+k}$. In the second pair the summands at
$k-2,k$ for $k\ge2$ to get $m_{k-2}-m_k$. Include the two terms
omitted in the second sum.

For $M_0(0,0)$ integrate first in $x$, pair $t$ and $-t$ and set
$t=\sin\phi$. The integral of $\log((1+\sin\phi)/(1-\sin\phi))$
on $(0,\pi/2)$ becomes $-4\int_0^1\log y/(1+y^2)\,dy$ by
$y=\tan(\pi/4-\phi/2)$. This is $4G$ by integration of the series.
The value $K^+_1=\sum_{k\ge1}1/(2k^2 c_{2k})=\pi^2/4$ follows by
introducing $x^{2k}$ in that series. The result is $(\arcsin x)^2$
since both solve $(1-x^2)f''-xf'=2$ with zero initial data, and
one can increase $x$ to one. Thus $K^+_1=3\zeta(2)/2$ by the
Basel identity.

Use $k^\pm$ for the same recursions with $k^-_0=k^+_0=k^+_1=0$.
Write $H_i^{(a)}=\sum_{d=1}^i d^{-a}$, and put
$$
 \begin{aligned}
 M^0(i,j)&=\begin{cases} k^-_{i-j} & i\ge j,\\ k^+_{j-i}& i<j\end{cases}
            -\sum_{l=0}^{\min(i,j)-1}\frac{m_{i-l-1}}{j-l},\\
 Z^0(i,i)&=-H_i^{(2)},\qquad
 Z^0(i,j)=(H_i^{(1)}-H_j^{(1)})/(i-j)\quad(i\ne j).
 \end{aligned}
$$
Then $Z_0=Z^0+{\bf1}_{i=j}\zeta(2)$ by partial fractions. Using
$M_0(i,j)-M_0(i+1,j+1)=m_i/(j+1)$ and (P1) gives
$M_0=M^0+4G c_{i-j}+\tfrac32\zeta(2)c_{j-i-1}$.
The contact (4) cancels the two $\zeta(2)$ contributions. In particular
the raw columns for $b\le j<L$ are
$$
 B_j^0=M^0(P,j)-\tfrac32 Z^0(D_*,j),\qquad
 A_j^0=4\sum_i [t^i]P\ c_{i-j},                                    \tag{P2}
$$
where a polynomial in the first argument acts linearly. It suffices
to bound every $(n-k)$-minor of this joint raw pool, since (5) filters
each pool by an integral matrix. At any prime we may also change
raw columns by invertible operations over the local integers, by
expanding minors using the inverse operations.

## 2. The prime two

In $\mathbb Q_2$ let $S(i,j)$ be the series defining $M_0(i,j)$.
Its valuation is at least $i-O(\log H)$ for $0\le i,j<H$ by
$v_2(m_a)\ge a+1-O(\log(a+2))$ and the bound on $j+k+1$ in
each term. The series converges, with the same recursions and
telescoping as in §1. Therefore
$$
 S(i,j)=M^0(i,j)+S(0,0)c_{i-j}+S(0,1)c_{j-i-1}.
$$
Add $S(0,0)A_j^0/4$ to $B_j^0$. The inverse operation costs at most
$O(n)$ powers in a minor, since the coefficient is fixed. With
$m_0=n-g=53N$, the first $m_0$ rows of this changed constant pool
are sums of an $S$ row of valuation $\ge i-O(\log H)$ and
$\sum_{a<L}([t^a]D_*)V_a$ with common rows $V_a$ of entry valuations
$\ge-O(\log H)$. Indeed the remaining terms are
$-S(0,1)[t^j]D_*$ by (4), and $-3Z^0(D_*,j)/2$. In these rows one
obtains the coefficients of $D_*$ from the first $L$ by dividing
by $(1-t)^h$, truncating, and multiplying back, all integrally.
Moreover $v_2([t^a]D_*)\ge i-a$ by (4). The pure second rows use
only harmonic entries with loss $O(\log H)$.

If $u$ slope columns occur, expand by their rows. Only first rows
can contribute, each with slope valuation $\ge j-i-h$. Taking the
smallest $u$ distinct labels $j\ge b$ and largest $u$ indices $i<C$
gives at least $u^2+(b-H)u$. On the remaining first rows, numbering between $m_0-u-k$ and $m_0-u$, take
the smallest possible $i\ge A_0$ and subtract at most the sum of the
largest $m_0-u$ distinct $a<L$ because repeated $V_a$ give zero.
Changing the remaining count by at most $k$ alters the index sums by $O(kN)$. Up to $O(n\log H+kN)$ the resulting valuation lower bound is
$$
 u^2+(b-H)u+(m_0-u)^2+(A_0-L)(m_0-u)
  =2u^2-127Nu+265N^2\ge-14009 N^2/8.
$$
There is no requirement of distinct labels **between** the pools.

## 3. Two powers of an odd prime

Put $h_z=c_z$ for even nonnegative $z$ and
$h_z=1/(z c_{z-1})$ for odd positive $z$. Thus
$h_{z+2}/h_z=(z+1)/(z+2)$. Division in (P1) gives
$$
 \frac{k^-_u}{h_u}=
 \begin{cases}
  \sum_z 2/(zh_z)^2&u\ \text{even},\\
  \sum_z 2/z &u\ \text{odd},
 \end{cases}\qquad
 \frac{k^+_{u+1}}{h_u}=\sum_z 2/(z^2 h_z).                         \tag{P3}
$$
The sums use $0<z\le u$ of the parity of $u$. For $z\le H$ at odd
primes the valuations of $h_z$ have modulus $O(1+\log_p H)$ by
counting factorial multiples, at most one carry per base-$p$ digit.
Thus (P2) costs at most $O(1+\log_p H)$ powers per entry, and primes
above $H$ cost nothing. The entire log cost at odd primes at most
$2\sqrt H$ is $o(N^2)$ by summing the crude entry bound.

Fix $2\sqrt H<p\le H$, $p$ odd, and put
$e=(p-1)/2$, $\epsilon=(-1)^e$, $E(t)=(1-t^2)^e$.
For $0\le r<p$, $E_r=[t^r]E\equiv c_r$ and
$E_{p-1-r}=\epsilon E_r$. For $z=ap+r\le H$ we have
$$
\begin{array}{c|cc}
 &r\ \mathrm{even}& r\ \mathrm{odd}\\ \hline
 z\ \mathrm{even}&h_z\equiv E_r h_a&v_p(h_z)=1\\
 z\ \mathrm{odd}&p h_z\equiv\epsilon E_r h_a&v_p(h_z)=0 .
\end{array}
$$
For even $z$ compare binomial coefficients by
$(1+X)^p\equiv1+X^p$. The low digit of $z/2$ is $r/2$ or
$(p+r)/2$ respectively, with a single carry in the second case.
For odd $z$ and odd $r$ use the unit formula directly. For odd $z$
and even $r$ start at $ap$ using $c_{ap-1}\equiv\epsilon c_{a-1}$
and increment by two. Here $H<p^2/4$.

Consequently, with integral left sides at $p$,
$$
 \begin{aligned}
 p m_{z-1}&\equiv E_{p-1-r}m_{a-1},\\
 p^2 k^-_z&\equiv E_{p-1-r}k^-_a,\qquad
 p^2 k^+_{z+1}\equiv E_r k^+_{a+1}.                               \tag{P4}
 \end{aligned}
$$
Use $m_{z-1}=2h_z$ when $z$ is odd, zero otherwise. For odd $z$,
allocate one factor $p$ to $h_z$ and one to the sums of (P3).
Only odd multiples $jp$ survive, contributing $2/j$ or
$2/(j^2\epsilon h_j)$ respectively. For even $z$ use both factors
on the sums. The plus sum uses just even multiples $jp$ with terms
$2/(j^2 h_j)$. In the minus sum a prefactor with odd $r$ kills the
reduction. With even $r$ the contributing terms are the full blocks
$jp-i$, $j=2,4,\ldots,a$, $i=0,2,\ldots,p-1$. Stepping down by two
multiplies $p/(z h_z)$ by $(z-1)/(z-2)$, so
$p/((jp-i)h_{jp-i})\equiv c_i/(j h_j)$. Use
$\sum_{i=0}^{p-1}E_i^2=\binom{2e}e\equiv\epsilon$ to get (P4).

For $j=pJ+l$, $0\le l<p$, put $I=\lfloor(i-l)/p\rfloor$ and
$r=(j-i-1)\bmod p$, in $[0,p)$. With $M^0(-1,J)=k^+_{J+1}$,
$$
 p^2 M^0(i,j)\equiv E_r M^0(I,J),\qquad
 p^2 Z^0(i,j)\equiv{\bf1}_{i\equiv j\bmod p} Z^0(\lfloor i/p\rfloor,J).
$$
In the first formula apply (P4) to the boundary. In the subtracted
sum of §1 only denominators $kp$ remain. For $i\ge j$ write
$i-j=dp+\rho$ to get $E_r\sum_{k=1}^J m_{d+k-1}/k$ for this sum
after scaling. For $i<j$ write $j-i-1=dp+\rho$ to get
$E_r\sum_{k=d+2}^J m_{k-d-2}/k$ instead, with a possible earlier
term zero by $m_{-1}=0$. The second formula follows from
$p^a H_i^{(a)}\equiv H_{\lfloor i/p\rfloor}^{(a)}$.
Since $i+1+r=(I+1)p+l$, for $Q=t E P$ we obtain
$$
 X_{pJ+l}:=p^2 B^0_{pJ+l}\bmod p
  =\sum_{u\ge0}\left(M^0(u-1,J)[t^{pu+l}]Q
            -\tfrac32 Z^0(u,J)[t^{pu+l}]D_*\right).                 \tag{P5}
$$
The slope columns are integral at every odd prime, so their
reductions after multiplication by $p^2$ are zero. We will also need their unscaled reductions,
$$
 A^0_{pJ+l}\equiv4\epsilon\sum_{u\ge0} c_{u-1-J}[t^{pu+l}]Q .        \tag{P6}
$$
Indeed in characteristic $p$ we have $(1-t^2)^{-1/2}=E(t)(1-t^{2p})^{-1/2}$. Apply this to $c_{i-j}$ and reflect $E_r$ as above.

## 4. Counting the loss

For $l\ge H-2p$ only digits $u\le2$ of $Q$ and $u\le1$ of $D_*$
occur in (P5). With row polynomials now listed as vectors put
$$
 U_l=2[t^l]Q-\tfrac32[t^l]D_*,\qquad
 V_l=2[t^{2p+l}]Q-\tfrac32[t^{p+l}]D_* .
$$
For columns in range one has $X_l=V_l$ and $X_{p+l}=U_l-V_l$ by
substitution of $J=0,1$. For $l<A_0$ we have $U_l=0$.

For $2p\le H$ count the integer indices $l$ in
$[\max(b,H-2p),\min(p,L-p,A_0))$, say $T$ of them. In each pair
replace the high column by the sum with the low one. It loses at most
one power. There are at most $n+q-T$ constant columns losing two,
so any joint minor loses at most $2n-(T-q)_+$ powers.

For $2p>H$ put $j_*=H-p,\ k_*=L-p$. In the central range
$\max(b,j_*)\le j<\min(p,L)$,
$$
                   pB^0_j\equiv-\sum_{0\le l<j_*} V_l/(j-l).
$$
Indeed $|i-j|<p$ so the boundary terms are integral by (P3).
In the subtracted sum the denominators $j-l$ are units. Only
$i\ge p+l$ can contribute after multiplication by $p$, via
$p m_{i-l-1}\equiv 2E_{2p+l-1-i}$ from (P4). The only poles of
$Z^0(i,j)$ have $i=p+l$ with $pZ^0(i,j)\equiv1/(l-j)$.
This proves the formula. Define
$$
 T=(\min(A_0,k_*)-b)_+,\quad
 R_0=(k_*)_++(j_*-b)_+-T,\quad
 F=(\min(b,j_*)-\max(0,k_*))_+ .
$$
There are $(j_*-b)_+$ low and $(k_*)_+$ high columns outside the
central range. Form $T$ sums as above with $b\le l<\min(A_0,k_*)$.
There remain $R_0$ unsummed columns representing all $V_l$ up to
sign in (P5) for $l<j_*$, except possibly the $F$ gaps
$k_*\le l<b$. Indeed the low column works for $l\ge b$, the high
one for smaller $l$ when available. Adding integral multiples of
$p$ times unsummed columns to central columns cancels the represented
terms in the single-power formula. A basis change lifting one adapted
to the remaining reduction leaves at most $F$ central columns losing
a power. Thus the total loss is at most
$\min(2n,n+R_0,2R_0+T+F)$.

By substitution these loss bounds divided by $N$ interpolate linearly
through the following points in $\xi=p/N$.

| $\xi$ | $0$ | $59/2$ | $69/2$ | $39$ | $81/2$ | $48$ | $69$ | $70$ | $78$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| loss | $116$ | $116$ | $106$ | $106$ | $103$ | $73$ | $10$ | $8$ | $0$ |

## 5. Two further savings

Write $k$ locally for the number of blocks below, and $k_0=o(N)$ for the deletion count of (P).

With $k=2$ for $64/3<\xi\le53/2$ and $k=3$ for
$16<\xi\le53/3$, the preceding charge is $2n$. In these disjoint
ranges use every integer
$$
              \max(L,A_0+kp+1)\le r<\min(H,b+(k+1)p).
$$
Take $(0,t^r)$ and $k$ further pairs
$$
 P=t^{r-jp-1}(1-t^2)^{(p+1)/2},\qquad
 D_*=t^{r-jp}[\sqrt{1-t^{2p}}]_{\le jp},\qquad 1\le j\le k .
$$
They satisfy the support conditions, (4) and the required endpoint
order for $P$, since in this characteristic
$tP/\sqrt{1-t^2}=t^{r-jp}\sqrt{1-t^{2p}}$. Defer the endpoint
order for $D_*$. For the latter $k$ pairs
$Q=t^{r-jp}(1-t^{2p})$. Every coefficient under consideration for
this $r$ has the same residue $r\bmod p$ in $Q,D_*$. There are at
most $k$ matching column labels since $r\ge L$ and $r-(k+1)p<b$.
Use the right side of (P5) as a linear functional before imposing the
last endpoint condition. Choose a nonzero combination killing the raw
constant columns. It gives a nonzero pair by the distinct lowest
degrees of $Q$ and the pure second pair. Different $r$ give independent
combinations since $H-L=8N<p$.

Restoring $(1-t)^h\mid D_*$ costs at most $h$ equations in total.
Now the pairs are actual row combinations. They also annihilate
the scaled slopes. The corank of the scaled pool is at least
$$
     c_{N,p}=\big(\min(H,b+(k+1)p)-\max(L,A_0+kp+1)-h\big)_+ .
$$
The scaled pool has reduced rank at most $n-c_{N,p}$. Thus every minor of size $n-k_0$ has valuation at least $(c_{N,p}-k_0)_+$ after scaling, by clearing unit pivots. Even before using the smaller scaling cost this saves $c_{N,p}-O(k_0)$ powers against $2n$. Up to $O(1/N)$, $c_{N,p}/N$ interpolates
linearly as follows.

| $k$ | $\xi$ | savings | area |
| --- | --- | --- | --- |
| 2 | $64/3,23,24,53/2$ | $0,5,5,0$ | $185/12$ |
| 3 | $16,69/4,53/3$ | $0,5/4,0$ | $25/24$ |

The [prime number theorem, Sutherland slide 3](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3) in the
form $\sum_{p\le x}\log p\sim x$ and approximation by step functions
convert the loss and saving curves to their integrals. Omitting the
small-prime range in these integrals affects the log bound by
$o(N^2)$. The odd cost per $N^2$ is at most $24733/4-395/24+o(1)$.
The $O(k_0)$ powers per prime cost $O(N k_0)=o(N^2)$ in total. Adding §2 gives (P) since the valuation of the gcd is the minimum over the chosen size at each prime.

## 6. Heights of added conditions

For $m=o(N)$ the same formulas give a single common denominator of log size $O(N)$ for entries evaluated on the original and expanded split rows of [the operator argument](operators.md) through label $n+m-1$, using the rational arrays even where contact has been relaxed. Indeed all exponents are $<H$ eventually since $H-L=8N$. At odd primes the maximum entry loss $O(1+\log_p H)$ gives log cost $O(H)$ by the prime number theorem. At two, $h_z$, its inverse and powers of $z$ in (P3) lose $O(H)$ powers by the factorial formulas. Products in each term involve boundedly many such factors, even after the split rows and the column filters. The same bounds include the coefficients of $tP/\sqrt{1-t^2}$ to the orders used, moments $m_i$ and rational integrals $\int_0^1 t^j\,dt$ at all required nonnegative exponents. Thus the other linear conditions in the operator argument have the same common denominator bound. In real absolute value every entry also has log upper bound $O(N)$ by the displayed factorial, binomial and harmonic sums. Clearing denominators preserves this estimate.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/arithmetic.md
[shift]: https://github.com/alephnan/CatalanTranscendence/blob/13ae1b61a474d070f05f02c0ae4c8377368e9f2a/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/digits.md
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf
[lit]: https://hexagonmath.org/pdf/2610.00187v7

[dual]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/arithmetic.md
