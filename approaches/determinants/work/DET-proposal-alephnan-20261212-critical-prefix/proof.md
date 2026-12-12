# A critical prefix of the nonnegative Löwner graph

## 1. Rate check and decision

Let $G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$ for the
nontrivial character modulo four. Use $\nu=\nu_2$, $|2|_2=1/2$,
$c_k=4^{-k}\binom{2k}k$ and
$$
 \eta=\frac12\sum_{k\ge0}\frac1{(2k+1)^2 c_k}\in\mathbb Q_2.
$$
All logarithms are natural. The target is M3 and the attained
rung is **none**.

For two nonproportional integer linear forms $xX-y$ at each
large parameter $r$ on a fixed arithmetic progression, test bounds
$$
 \log |x|\le(\sigma+o(1))r,\qquad
 \log |xG-y|\le(\lambda+o(1))r,\qquad
 \log|x\eta-y|_2\le(-b+o(1))r .
$$
The first threshold is $b>\lambda$. To exclude a common approximation
$|aG-d|\le H^{-\alpha}$ and $|a\eta-d|_2\le H^{-\beta}$ at large
integer height $H=\max(|a|,|d|)$, take $r\sim T\log H$ and require
$$
 \max\{\sigma T-\alpha,1+\lambda T\}<\min\{\beta,bT\}.              \tag{1}
$$

Use $n=2r+1$ labels and the graph solution supported on
$0,\ldots,r$. At $r=3t$ take its coordinates $2t,2t+1$.
[Real estimates](real.md), [dyadic minors](graph.md) and
[odd-prime cancellations](primes.md) give the following rates.
These upper bounds persist on removing the entire content of
each linear form. In particular they allow the two primitive
contents to differ.
$$
 \begin{array}{c|ccc}
 &\sigma&\lambda&b\\\hline
 \text{common integer scaling}&9.6315\ldots&5.2998\ldots&6.0072\ldots\\
 \text{individual, certified}&<8.5650&<4.2334&>6.0072
 \end{array}
$$
The second row uses the large prime factors of $\binom r{2t}$
or $\binom r{2t+1}$ respectively, and two further sets of prime
intervals of total logarithmic weight greater than $.43007r$
eventually. With $(\alpha,\beta)=(1.442,3.387)$ equation (1)
holds at $T=.56375$. The [exact check](bounds.py) also
checks the strict product gain at **every** active coordinate.
See [finite controls](checks.md) for the primitive sizes and
both local evaluations at three scales.

**Theorem 1 (proved here).** For all sufficiently large
$H=\max(|a|,|d|)$, where $a,d\in\mathbb Z$,
$$
           |aG-d|>H^{-1.442}\quad\text{or}\quad
           |a\eta-d|_2>H^{-3.387}.                                  \tag{2}
$$
This is a simultaneous linear estimate. It gives neither an
irrationality exponent for real $G$ alone nor a quadratic exclusion.

## 2. Construction and uniform result

Take $T_0=0,\ T'_0=4X$, and propagate values and first
derivatives to the nonnegative integers by
$$
 T(z+1)=\frac{2z+2}{2z+1}\left(T(z)+\frac1{2z+1}\right).
$$
On $0,\ldots,n-1$ let
$$
 H(X)_{ij}=
 \begin{cases}
 (T_i-T_j)/(i-j),&i\ne j,\\
 T'_i,&i=j,
 \end{cases}
 \qquad H(X)=H_0+X H_1,\quad H_1=\operatorname{diag}(4/c_i),
 \quad M=-H_1^{-1}H_0 .
$$
Consider the rational pairs $(v,u)$ with $u=Mv$. Support
on a prefix of length $m$ means both parts vanish at $i\ge m$.
The first two sections of [the graph proof](graph.md) give
the complete parametrization. The dimension is $(2m-n)_+$.

**Theorem 2 (proved here).** At $n=2r+1$ the first nontrivial
prefix, $m=r+1$, gives a one-dimensional space with generator
$$
 \begin{aligned}
 A(k)&=\sum_{h=0}^r (-1)^h\binom rh^2\binom kh/c_{r-h},\\
 v_i&=(-1)^i\binom ri A(-i-1/2)\quad(0\le i\le r),\qquad
 v_i=0\quad(i>r),\qquad u=Mv .
 \end{aligned}                                                     \tag{3}
$$
For every active coordinate $i$ the sign of $v_i$ is $(-1)^i$
and $Gv_i-u_i>0$. Put $f(k)=\nu(k!)$, $w_k=k+f(k)$.
The dyadic error has the exact valuation
$$
 \nu(\eta v_i-u_i)
       =4r-1-w_i+3f(r)+f(2r-i)-f(r-i).                              \tag{4}
$$
The last ratio $u_r/v_r$ is the ratio of the two
[Zudilin recurrence solutions](endpoint.md), including
$r=0$. In particular
$$
                   \nu(\eta-u_r/v_r)=4w_r-1.                        \tag{5}
$$

For $r\ge1$ let $D$ be the odd part of $\operatorname{lcm}(1,\ldots,2r)$
and put
$$
          C=2^{2w_r+1}c_r D^2,\qquad X_i=C v_i,\qquad Y_i=C u_i.
$$
These are integers. Uniformly for $0\le i\le r$,
$$
 \begin{aligned}
 |X_iG-Y_i| &\le \exp((4+4\log2+o(1))r)\,4^{-i},\\
 |X_i\eta-Y_i|_2&\le 2^{-10r+2i+O(\log(r+1))}.
 \end{aligned}                                                     \tag{6}
$$
Hence the log of the product is at most
$-(6\log 2-4-o(1))r$. Both estimates can also be made
uniform in $i$ by multiplying each pair by $4^i$.
The real and dyadic factors of this multiplication cancel in
the product. These rescaled pairs are coordinate evaluations.
The common graph equation was asserted for (3) and its scalar
multiples.

For clarity, the degree-one primitive polynomial at position $i$
has ascending coefficients
$$
  (-1)^i(-Y_i,X_i)/d_i,\qquad d_i=\gcd(|X_i|,|Y_i|).
$$
Its leading coefficient is positive. Its height and coefficient
length are respectively $\max(|X_i|,|Y_i|)/d_i$ and
$(|X_i|+|Y_i|)/d_i$. Its value at $G$ has sign $(-1)^i$.
The [control records](examples.json) give exact rational intervals
for all sampled polynomials.

## 3. The individual rates

Use $\ell(x)=x\log x$ with $\ell(0)=0$ and
$h(z)=-\ell(z)-\ell(1-z)$ for $0\le z\le1$. Define
$$
 \begin{aligned}
 g(z)&=\max_{0\le t\le1}
 \{2h(t)+\ell(t+z)-\ell(t)-\ell(z)\},\\
 L(z)&=\ell(2-z)-\ell(1-z),\\
 \omega&=\frac13\sum_{k=0}^{511}\left(
 \frac1{k+1/4}-\frac1{k+1/3}+\frac1{k+3/4}-\frac1{k+5/6}
 \right).
 \end{aligned}
$$
For $i/r\to z$, [the real proof](real.md) gives
$$
 \frac1r\log|v_i|\to h(z)+g(z),\qquad
 \frac1r\log(Gv_i-u_i)\to L(z)-g(z).                                 \tag{7}
$$
By (4) and the valuation of $C$ the dyadic gain on the
integer pair is $(10-2z)\log 2$ per $r$. The valuation of
its common content is at most $\nu(X_i)=1+\nu\binom ri=O(\log(r+1))$.

For $r=3t,\ i=2t,2t+1$, [the odd proof](primes.md) gives
$\log d_i\ge (h(2/3)+\omega+o(1))r$. Thus with $z=2/3$,
$c=4+4\log2-\omega$, the primitive forms satisfy the
introductory bounds with
$$
      \sigma=c+g(z),\qquad
      \lambda=c+L(z)-g(z)-h(z),\qquad b=(10-2z)\log 2.               \tag{8}
$$
In particular (8) uses guaranteed cancellation and does not
presuppose exact individual common divisors.

## 4. Proof of the simultaneous estimate

Take $r=3\lfloor T\log H/3\rfloor$ with $T=.56375$. The
two primitive polynomials have positive leading coefficients
and opposite signs at $G$ by Theorem 2. Their coefficient pairs
are independent, so at least one pair $(x,y)$ gives a nonzero
integer $a y-d x$. In each completion evaluate
$$
           a y-d x=(aZ-d)x-a(xZ-y)
$$
at $Z=G,\eta$, respectively. If both inequalities in (2)
fail, the ordinary absolute value of this integer is at most
$H^{\max\{\sigma T-\alpha,1+\lambda T\}+o(1)}$ and its dyadic
absolute value is at most $H^{-\min\{\beta,bT\}+o(1)}$.
Here $|x|_2,|a|_2\le1$. By (1) the product tends to zero.
Every nonzero integer has product at least one. This proves
(2), including the case of nonprimitive input pairs.
