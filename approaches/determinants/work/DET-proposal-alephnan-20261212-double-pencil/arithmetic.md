# A common multiplier for the two groups of columns

**Proved here.** Use the full matrix [(R1)](rank.md) specialized to
$(n,b,q,g,h,r,k)=(40,6,0,6,3,6,1)N$ and $\kappa=\pm4/3$,
with $N$ any positive integer. Thus
$$
 b=6N,\quad A=B=12N,\quad L=46N,\quad H=55N,\quad
 h_P=4N,\quad h_D=2N.
$$
Delete any $e\le6$ first-component rows and $e$ moment columns.
For each fixed sign a common positive integer multiplier clears every such minor at
all $x\in\mathbb Z$, with
$$
 \limsup_{N\to\infty}\frac{\log(\text{multiplier})}{n^2}
 \le\frac{U_*+(7089/8)\log2}{1600}
 <2.188478 .
 \tag{A}
$$
Here $U_*$ is the rational number at the end of §4.
A further factor $(33N)!$ clears the coefficients without changing
the exponent. This applies also to the corresponding reduced minors
in [the rank proof, §6](rank.md).

The starting points are the odd-prime pole estimates of
[OpenAI, §3][odd] and [Litsey, §3][v7] and the use of first digits
in [Litsey, G239, §3][paper]. We give all local arguments in
[digits.md](digits.md) and below. In addition to the moment columns
we have contact columns. They cause an extra dependence for one
class of primes modulo four, and a dimension count works in both
classes.

## 1. Combining the two powers of a prime

Use $F_j(x),C_j$ of [equation (3)](digits.md), $b\le j<L$.
By (5) there the prime two costs at most
$(7089/8)N^2+O(n\log(H+2))$ powers. The small odd primes
$p\le2\sqrt H$ together cost $O(n\sqrt H\log(H+2))=o(N^2)$
in the log by the entry estimate in that note. No prime $p>H$
contributes.

For any prime $2\sqrt H<p\le H$ multiply each of the $n$ moment
columns by $p^2$ and retain each contact column unchanged.
The resulting full matrix is integral at $p$ by
[equation (10)](digits.md). Its reduction has moment columns $X_j$
and contact columns $Y_j$. Write $\nu$ for any lower bound on
the corank of this reduction.

Suppose an invertible change of the scaled moment columns over
$\mathbb Z_p$ gives at least $c$ columns divisible by $p^2$.
This change preserves the corank modulo $p$. Every transformed
minor under consideration includes at least $(c-e)_+$ of those
columns, where $u_+=\max(u,0)$. Extract one factor $p$ from each
of the included columns divisible by $p^2$. They still vanish
modulo $p$. The reduction of the minor therefore still has rank
at most $2n-\nu$, giving at least $(\nu-e)_+$ further factors
of $p$ by elimination over the local integers. Cauchy–Binet with
the inverse change of columns transfers the bound to the original
scaled minor, because the contact columns stay fixed. Undoing
the scaling, the loss in powers of $p$ is at most
$$
 2(n-e)-(c-e)_+-(\nu-e)_+\ \le\ 2n-c-\nu .
 \tag{A1}
$$
We choose $0\le c,\nu\le n$ below.

## 2. Pairs and central columns

Put $\lambda=(-1)^{(p-1)/2}\kappa$ and
$\eta={\bf1}_{\lambda=4/3}$. The choice of $\eta$ depends on $p$
modulo four, with the two classes exchanged when $\kappa$ changes
sign. A pair has indices $\ell,p+\ell$ with
$$
 \max(b,H-2p)\le\ell<\min(p,L-p,A).
$$
These pairs are disjoint. In each one $X_\ell+X_{p+\ell}=0$
by [equation (11)](digits.md). If $\eta=1$, both columns are
already in the span of the contact columns by (11a).

**Lower range $2p\le H$.** Set
$$
 T=(\min(p,L-p,A)-\max(b,H-2p))_+ .
$$
The pair relations imply corank at least $(1+\eta)T$.
Take $a=T$ and $c=0$, so the first saving is $a+\eta T$.

**Upper range $2p>H$.** Put
$$
 \begin{aligned}
 J_*&=H-p,\qquad K_*=L-p,\qquad
 T=(\min(A,K_*)-b)_+,\\
 E_*&=(\min(b,J_*)-\max(0,K_*))_+,\qquad
 R=(K_*)_++(J_*-b)_+-T .
 \end{aligned}
$$
Here $b<p$ and $K_*\le J_*<\min(p,L)$. Outside the central range
$\max(b,J_*)\le j<\min(p,L)$ there are the low columns
$b\le j<J_*$ and the high columns $p+j$ with $0\le j<K_*$.
Among these $R+T$ noncentral columns there are $T$ pairs.
The central scaled columns vanish modulo $p$ by
[equation (12)](digits.md). Thus the available first saving is
$a+\eta T$ with $a=n-R$. Indeed the noncentral columns add
at most $R-\eta T$ to the rank beyond the $n$ contact columns.

To get the second saving, replace each paired high column by
its sum with the low one. Of the remaining $R$ noncentral columns,
one represents each $V_\ell$ in (11) for $0\le\ell<J_*$ up to
sign, except possibly for
$\max(0,K_*)\le\ell<\min(b,J_*)$. In fact the low column works
for $\ell\ge b$. For $\ell<b$ and $\ell<K_*$ the high column
is unpaired and its reduction is $-V_\ell$, since $\ell<A$.
Choose one scaled representative $B_\ell$ for each represented
index with $B_\ell\bmod p=\sigma_\ell V_\ell$, $\sigma_\ell=\pm1$.

For each central $j$ add to $p^2 F_j(x)$ the sum of
$p\sigma_\ell B_\ell/(j-\ell)$ over the represented indices.
All denominators are units since $0\le\ell<J_*\le j<p$.
By (12), after dividing the changed central columns by $p$ their
reductions span a space of dimension at most $E_*$. Use an
invertible change among them adapted to the kernel modulo $p$,
lifting it to a matrix over $\mathbb Z_p$ with unit determinant.
Apply this change
directly to the scaled columns before division. We obtain at least
$$
 c=(n-R-T-E_*)_+
$$
columns divisible by $p^2$. The same count applies if the high
range or the low range is empty.

## 3. A second way to bound the first saving

For $p\ge N/2$ define
$$
 \begin{aligned}
 d_\ell&=\#\{i\in[A,H)\cap\mathbb Z:i\equiv\ell\bmod p\},\\
 r_\ell&=\#\{j\in[b,L)\cap\mathbb Z:j\equiv\ell\bmod p\},
       \qquad 0\le\ell<p .
 \end{aligned}
$$
Let $s_p=(p-1)/2$ and let the three orders be
$$
              \mathbf m=(h_P+s_p,\ s_p,\ h_D).
$$
For any three nonnegative integers $\gamma=(\gamma_1,\gamma_2,\gamma_3)$, write $|\gamma|=\gamma_1+\gamma_2+\gamma_3$. A further valid lower bound for the corank of the scaled full matrix modulo $p$ is
$$
 f_\gamma(p)=
 \sum_{\ell=0}^{p-1}(2d_\ell+1-2r_\ell-|\gamma|)_+
  -1-\sum_{i=1}^3(m_i-\gamma_i p)_+ .                              \tag{A2}
$$

To prove this, take a linear combination of rows over $\mathbb F_p$.
Its two components $(P,D)$ are arbitrary polynomials supported in
$[A,H)$ with orders at least $h_P,h_D$ at $1$, respectively.
Indeed the indicated monomial multiples in the full matrix form
bases over any field. Write $Q=t(1-t^2)^{s_p}P$ as in
[the local formulas, §3](digits.md). The possible $Q$ are precisely
the polynomials supported in $[A+1,H+p)$ of orders at least
$h_P+s_p$ at $1$ and $s_p$ at $-1$. This follows by division,
since the divisor has degree $p$ and order one at zero.

Temporarily allow $Q$ to start at $A$ and postpone all conditions
at $1,-1$. In residue class $\ell$, the polynomials
$Q_\ell(w),D_\ell(w)$ of (10) have $d_\ell+1$ and $d_\ell$
coefficient positions, respectively. Require
$$
  (1-w)^{\gamma_1}(1+w)^{\gamma_2}\mid Q_\ell(w),\qquad
                   (1-w)^{\gamma_3}\mid D_\ell(w).
$$
This imposes at most $|\gamma|$ linear conditions. Also set to
zero the $2r_\ell$ entries of the two groups at indices congruent
to $\ell$, using the right sides of (10) as linear forms.
No other residue class occurs in those equations. Hence the sum
of positive parts in (A2) is a lower bound for the dimension
before restoring the postponed conditions.

Require $[t^A]Q=0$ at cost at most one. Since
$Q=\sum_\ell t^\ell Q_\ell(t^p)$ and similarly for $D$, the imposed factors
give orders at least $\gamma_1p,\gamma_2p,\gamma_3p$ at the three indicated places in characteristic $p$.
The remaining orders cost at most the last sum in (A2) by coefficient comparison in each local expansion. Every resulting pair corresponds to a unique row
combination, now annihilating both column groups by (10).
This proves (A2).

It suffices for the maximum to take $\gamma_i$ equal to $\lfloor m_i/p\rfloor$ or one more. Below the floor, increasing $\gamma_i$ saves $p$ global conditions and costs at most one per residue. Above the ceiling there is no further global saving. Starting at all floors, if $j$ of the three entries are increased choose those with the $j$ largest remainders.

Use $\nu=\max(a+\eta T,\max_\gamma f_\gamma(p))$ in (A1), omitting (A2) for $p<N/2$. The first alternative is at most $n$ by disjointness in the lower range and $R\ge T$ in the upper range. For (A2), $\sum(d_\ell-r_\ell)_+\le H-L=9N$. If $|\gamma|\ge1$ this bounds the local positive-part sum by $18N$. For $\gamma=0$ and $p\le22N$ the sum is at most $18N+p\le n$. For $\gamma=0$ and $p>22N$ subtract at least $2s_p+1=p$ in (A2). The same $c$ from §2 applies whichever first bound is best.

## 4. Summing the powers

For $z=p/N$ write $a(z),T(z),c(z)$ for §2 with $N=1$ and
$p$ replaced by $z$. The original counts are exactly $N$ times
these quantities. On $0\le z<1/2$ they all vanish. For
$1/2\le z\le55$ and $0\le u<z$, define
$$
 D_z(u)=
 \left\lceil\frac{55-u}{z}\right\rceil-
 \left\lceil\frac{12-u}{z}\right\rceil-
 \left\lceil\frac{46-u}{z}\right\rceil+
 \left\lceil\frac{6-u}{z}\right\rceil .
$$
At $u=\ell/N$ this equals $d_\ell-r_\ell$.
Set $\mathbf m(z)=(4+z/2,z/2,2)$ and
$$
 F(z)=\max_\gamma\left(
 \int_0^z (2D_z(u)+1-|\gamma|)_+\,du
  -\sum_{i=1}^3(m_i(z)-\gamma_i z)_+\right).
$$
Then $\max_\gamma f_\gamma(p)=NF(z)+O(1)$ uniformly. At $z=p/N$
each ceiling is constant on each half-open interval
$[\ell/N,(\ell+1)/N)$ in the integral. The error comes only from
the single coefficient at $A$ and $s_p=p/2-1/2$. Its bound holds for every $\gamma$ before taking the maximum. The floor and remainder argument of §3 applies also to the integral with $z$ in place of $p$.

All scaled functions used here are bounded and piecewise linear
with finitely many pieces. By the [prime number theorem in
arithmetic progressions](https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3) for the fixed modulus four,
$\sum_{p\le x,\ p\equiv i\bmod4}\log p=x/2+o(x)$ for $i=1,3$.
Differencing and approximation by step functions convert the
sum of (A1) times $\log p$, divided by $N^2$, to at most
$$
 4400-I-\tfrac12(I_++I_-)+o(1)
$$
for the odd primes, where the base cost is $2\cdot40\cdot55$ and
$$
 \begin{aligned}
 I &=\int_{1/2}^{55}(a(z)+c(z))\,dz,\\
 I_+ &=\int_{1/2}^{55}\max(T(z),F(z)-a(z))\,dz,\\
 I_- &=\int_{1/2}^{55}\max(0,F(z)-a(z))\,dz .
 \end{aligned}
$$
Here $+$ denotes $\lambda=4/3$ and $-$ denotes $\lambda=-4/3$.
The total contribution of the uniform $O(1)$ errors in the
unscaled powers is $O(N)$ in the log. The discarded small primes
contribute $o(N^2)$ as in §1.

**Exact computation.** [arithmetic.py](arithmetic.py) splits
$[1/2,55]$ at the changes of the elementary branches
$$
 43/2,\ 49/2,\ 55/2,\ 34,\ 40,\ 46,\ 49
$$
and at all $v/k$ in range for positive integers $k$, where $v$
is $2$, $8$ or a positive difference of two members of
$\{0,6,12,46,55\}$. We include five extra subdivision points
$86/7,16,86/5,22,28$ to tighten the lower sum.
To see the elementary cuts directly, on the
first three pieces $a=T$ equals $0,2z-43,6$ successively with
$c=0$. After $55/2$ the five successive values of $a$ are
$2z-49,z-15,2z-55,z-9,40$, with
$T=\max(0,\min(6,40-z))$ and $c=\min(2z-55,z-15)$.
The additional cuts with $v=2,8$ include all changes of the positive parts $m_i(z)-\gamma_i z$.
The differences include every change in the order of the remainders
of $6,12,46,55$ modulo $z$, including their crossings of zero.
Between consecutive cuts, the ordered endpoints in $u$ are
affine in $z$, and $D_z(u)$ is constant on the interior of each
resulting strip since none of the four ceiling arguments there
can cross an integer. Thus the expression for each fixed $\gamma$ is affine on the piece.

On each of the 544 pieces the midpoint rule is exact for $I$.
For $I_\pm$ it gives a lower bound because each integrand is a
maximum of affine functions, hence convex there.
The [replay](arithmetic.py) gives $I=2851/2$ and the two rational lower sums. Substituting them yields an odd-prime log cost at most $(U_*+o(1))N^2$, where
$$
 U_*=
   \frac{78584596102050151896833743751848358818232942474103105376001581}
        {27216862369913290636472702778267548603751391523454248140800}.
$$
Adding (5) of [digits.md](digits.md) and dividing by
$n^2=1600N^2$ gives (A). For the numerical comparison use
$\log2=2\sum_{j\ge1,\ j\ {\rm odd}}1/(j3^j)$ through $j=23$,
with tail at most $9/(100\cdot3^{25})$ by a geometric series.

For each fixed sign take one product of prime powers using
the uniform upper bounds for all minors and all integer inputs. The degree of
each minor is at most $33N$ by the final paragraph of
[the rank proof](rank.md). Integer values at all integer arguments
give integer coefficients in the binomial basis by finite differences,
so multiplying by $(33N)!$ suffices for the ordinary coefficients
and costs $o(N^2)$ in the log.

[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[v7]: https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
