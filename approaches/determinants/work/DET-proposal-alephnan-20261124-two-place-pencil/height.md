# Primitive height at zero shift

Use the pencil of [the dyadic formula](proof.md), set the shift to zero, and write $Q_n=Q_{n,0}$, $P_n=h_nQ_n$, with $h_n$ the least common denominator of all coefficients of the monic polynomial $Q_n$. Thus $P_n$ is primitive with positive leading coefficient. Write $\|F\|_1$ for the sum of the ordinary absolute values of the coefficients. We prove
$$
 \limsup_{n\to\infty}\frac{\log h_n}{n^2}\le \frac{14}3,\qquad
 \limsup_{n\to\infty}\frac{\log\|Q_n\|_1}{n^2}\le2\log2-1.             \tag{1}
$$
All logarithms without a subscript are natural. The primitive coefficient bound is consequently $K=11/3+2\log2$.

## Denominators at odd primes

Set $N=n-1$, $a=N+i$, $b=N-k$, $d=i+k$, and $B=(4C)^{-1}A$. For $p$ odd, $C$ is integral and invertible at $p$ since $\det C=2^{-N(2n-1)}$. For an integer $m\ge1$ write $L_m=\operatorname{lcm}(1,\dots,m)$. The companion arithmetic note proves that $2\cdot4^{2n}L_{4n+1}^2$ clears the entries of $A$. It also proves that $v_2(h_n)=n$ for $n\ge2$. [Companion arithmetic proof, equations (1)–(6) and uniform denominator bound](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/arithmetic.md) · [Companion dyadic proof](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/dyadic.md)

For an integral matrix over $\mathbb Z_p$ with rank at most $r$ modulo $p$, every $j$-minor is divisible by $p^{\max(j-r,0)}$. Indeed its Smith normal form has at most $r$ unit diagonal entries. The coefficients of $Q_n$ are sums of principal minors of $B$. This gives the following upper bounds on $e_p=v_p(h_n)$.

* If $p\le\sqrt{4n+1}$ is odd, $e_p\log p\le2n\log(4n+1)$ by the entry denominator. These primes contribute $o(n^2)$ in total.
* If $\sqrt{4n+1}<p\le n$, the entry denominator gives $e_p\le2n$.
* If $n<p<2n$, set $t=(p-1)/2$, $s=(n-1-t)_+$ and $v=(2n-1-p)_+=2s$. The first $s$ columns of $p^2A$ may contribute at most $s$ to its rank modulo $p$. All remaining columns obey $(p^2 A)_{ik}\equiv(-1)^t c_{i+k-p}$ by equations (2)–(5) of the companion arithmetic proof, taking $c_j=0$ for $j<0$. These columns are supported on the last $v$ rows. Thus $p^2B$ is integral and has rank at most $r=\min(n,3s)$ modulo $p$. The minor bound implies $e_p\le n+r$.
* If $2n<p\le4n+1$, each entry of $pA$ is integral, and every row with $a\le t$ vanishes modulo $p$ in $pA$. To see this, use equation (2) of the companion note:
$$
 A_{ik}=c_d\sum_{j=1}^{d}\frac1{2j^2 c_j^2}
       -\sum_{u=1}^{b}\frac{2}{(2u-1)(2(d+u-1)+1)c_{d+u-1}}.
$$
Here $d<p$, $b<n$, so $j$ and $2u-1$ are units. For $0\le j<p$, $v_p(c_j)$ is zero if $j\le t$ and one otherwise. Consequently every term of the first sum including its outer $c_d$ has valuation at least $-1$. In the second sum, $0\le d+u-1\le a-1<p$ and $2(d+u-1)+1$ has a factor of $p$ only at $d+u-1=t$, when the corresponding $c_t$ is a unit. If $a\le t$, then $d\le t$ and $d+u-1<t$, so the entire entry is integral. The rank of $pB$ modulo $p$ is at most the number $r=(2n-2-t)_+$ of remaining rows. Hence $e_p\le r$.
* If $p>4n+1$, then $e_p=0$ by the entry denominator.

The prime number theorem integrates these piecewise linear bounds against $\sum_{p\le x}\log p\sim x$. The small primes, dyadic contribution, bounded rounding errors and endpoints cost $o(n^2)$. Thus
$$
 \limsup\frac{\log h_n}{n^2}
 \le 2 + \int_1^2\!\big(1+\min(1,3-3x/2)\big)\,dx
       +\int_2^4\!(2-x/2)\,dx
 = 2+\frac53+1.
$$

## Archimedean coefficient length

At the real $G$ the entries of $A+4GC$ have the positive bimoment expression
$$
 \int_{[0,1]^2} x^{N+i} y^{N-k}\,d\mu(x,y),\qquad
 d\mu=\frac{dx\,dy}{2\sqrt{1-x}\sqrt y(1-xy)}.
$$
The measure has total mass $4G<4$. This is the change of variables $x=t^2,y=s^2$ in the even mixed moments. [Companion real proof, first display](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md)

Put $p_0=1$ and $p_i(x)=\sqrt{2}\,T_i(2x-1)$ for $i\ge1$, and let $U$ be the matrix changing the row monomials to this basis. Arcsine orthogonality gives $UCU^{\mathsf T}=I$. The $ij$ entry of $U(A+4GC)U^{\mathsf T}$ is the integral of $x^N p_i(x)y^Np_j(1/y)$ against $\mu$. For $0\le x\le1$, $|p_i(x)|\le\sqrt2$. The Chebyshev formula at arguments at least one gives, for $0<y\le1$,
$$
 y^N |p_j(1/y)|\le\sqrt2\,y^{N-j}(1+\sqrt{1-y})^{2j}.
$$
With $u=\sqrt{1-y}$, the last power product is $(1-u)^{N-j}(1+u)^{N+j}$, with maximum at $u=j/N$ for $N>0$. At $j=N$ take the endpoint limit. Set
$$ f(t)=(1-t)\log(1-t)+(1+t)\log(1+t),\qquad 0\log0=0. $$
Since $f\ge0$, each entry in column $j$ of
$$ (X-G)I+U(A+4GC)U^{\mathsf T}/4 $$
has coefficient length at most $4\exp(Nf(j/N))$. The determinant is $Q_n(X)$, including its monic normalization. The triangle inequality and submultiplicativity of coefficient length give
$$ \log\|Q_n\|_1\le \log(n!)+n\log4+N\sum_{j=0}^N f(j/N). $$
The function is continuous at both endpoints, so the Riemann sums converge to $\int_0^1 f(t)\,dt=2\log2-1$. This proves (1).
