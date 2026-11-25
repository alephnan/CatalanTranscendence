# Bounding every coefficient through weighted monic bases

Use the notation and the simultaneous first-kind and companion row basis of the [elementary height bound](height.md). Define $g(x)=x\log x$ and $F(x)=x^2(\log x/2-1/4)$, both zero at zero. Thus $F'=g$. Write $B(x,y)=g(x+y)-g(x)-g(y)$ and

$$
 I(v)=\tfrac12\int_0^v\{g(x)+g(x+6)-2g(x+3)\}\,dx,\quad
 J=\int_0^5\{B(73+x,x)-B(3,x)\}\,dx.
$$

**Theorem.** For the actual rational determinant,

$$
 \log\|\Delta_p\|_1\le(c+o(1))p^2,\qquad
 c=1417\log2+I(53)+I(58)-5B(70,3)-J=911.78586199\ldots .          \tag{1}
$$

In particular $\log\|Q_p\|_1\le(7305+o(1))p^2$ by Litsey Proposition 3.4. This global height and the published neighborhood bound apply to one polynomial in its original normalization. The primitive representative satisfies both bounds with the additional divisor $C_p$ as in (2) of the elementary proof. The bound is an upper estimate. We do not identify the true height exponent. [Elementary simultaneous row change and precise input normalization](height.md)

## Monic polynomials for a fixed difference

For a positive integer $u$ write $W_u(z)=(1-z)^u$. For degree $j\ge0$ take the monic polynomial

$$
 f_{j,u}(z)=\binom{j+u}{u}^{-1}
 \sum_{i=0}^j\binom{i+u}{u}\binom{j-i+u-1}{u-1}z^i .               \tag{2}
$$

Put $w_{j,u}=\|W_u f_{j,u}\|_1$. In coefficient Euclidean norm and in length respectively,

$$
 v_{j,u}^2:=\|W_u f_{j,u}\|_2^2=\frac{j!(j+2u)!}{(j+u)!^2},\qquad
 v_{j,u}\le w_{j,u}\le\sqrt{j+u+1}\,v_{j,u} .                      \tag{3}
$$

To verify this take the inner product with $W_u z^k$. The inner products of the weighted monomials of indices $i,k$ are $(-1)^{i-k}\binom{2u}{u+i-k}$ by binomial convolution. Extend the numerator coefficient in (2) to a polynomial in the integer index $i$ of degree $2u-1$, with the usual polynomial extension of the binomial. Its alternating difference of order $2u$ is zero. When $0\le k<j$, the missing indices $k-u\le i<0$ and $j<i\le k+u$ all vanish in one of the binomials. Thus the inner product is zero. When $k=j$, the sole nonzero missing index $i=j+u$ gives the positive ratio $\binom{j+2u}{u}/\binom{j+u}{u}$ for the truncated sum. Monicity then gives (3). Positivity of the coefficients and their convolution at $z=1$ also give

$$
 V_{j,u}:=\|f_{j,u}\|_1=\frac{\binom{j+2u}{j}}{\binom{j+u}{j}},\qquad
 \frac{V_{j,u}}{v_{j,u}}=\sqrt{\frac{\binom{j+2u}{2u}}{\binom{2u}{u}}}.                  \tag{4}
$$

For $u=h=3p$ and $j<53p$, (4) gives $V_{j,h}/w_{j,h}\le16^h$ eventually, uniformly in $j$. Indeed $\binom{j+2h}{2h}\le(e\,59/6)^{2h}$ and $\binom{2h}{h}\ge 4^h/(2h+1)$, while $59e/12<16$. The factor $\sqrt{2h+1}$ is subexponential in $h$.

## The upper companion and the columns

Change the upper monomial rows to $f_j=f_{j,h}$, for $0\le j<d$, producing pairs $(f_j,\mathcal H f_j)$. Change the columns from $s^{b+k}(1-s)^q$ to $s^b(1-s)^q f_{k,q}(s)$, $0\le k<n$. Both are monic triangular operations of determinant one. The new column coefficient length is $w_{k,q}$. Reversing row coefficients about $C-1+h=H-1$ turns the row numerator into $(-1)^hW_h f_j$. For the companion the analogous reversed polynomial is $(-1)^h W_h\mathcal H f_j$.

The good part $\mathcal H(W_h f_j)$ of the latter has length at most $(h+j)w_{j,h}$ by the divided-difference formula on each monomial. The difference is a low-degree polynomial. More explicitly,

$$
 \mathcal H(W_h f_j)(z)-W_h(z)\mathcal H f_j(z)
 =-\sum_{l=0}^{h-1}(1-z)^l\int(1-t)^{h-1-l}f_j(t)\,d\mu(t).        \tag{5}
$$

On the integration interval, interpolate the two pointwise bounds $|f_j(t)|\le V_{j,h}$ and $|(1-t)^hf_j(t)|\le w_{j,h}$. The integral in (5) has absolute value at most $w_{j,h}\max(1,V_{j,h}/w_{j,h})^{(l+1)/h}\le w_{j,h}16^{l+1}$.

Crucially, each error term is *only* a companion moment. Reversing $(1-z)^l$ gives $\pm t^{H-1-l}(1-t)^l$. Its least exponent is $H-h=C>L-1$, whereas every column has largest exponent at most $L-1$, where $L=70p$. Thus all these moments are genuine Cauchy integrals with no diagonal correction. Expand $1/(1-ts)$ on $(0,1)^2$. For term index $v\ge1$ the row integral is $\mathrm B(H-1-l+v,l+1)$, where $\mathrm B(A,l+1)=1/(A\binom{A+l}{l})$. It is at most $v^{-1}\binom{H-1}{l}^{-1}$. The absolute column integral is at most $w_{k,q}/(b+v)$. Since $\binom{H-1}{l}\ge((H-1)/l)^l\ge25^l$ for $1\le l<h$, summing over $v,l$ bounds the entire error by a fixed constant times $w_{j,h}w_{k,q}$. The term $l=0$ obeys the same summation bound. The column argument also justifies termwise integration by absolute convergence.

Consequently every transformed upper entry, as a polynomial in $X$, has length at most $O(n(1+\log H))w_{j,h}w_{k,q}$. This uses the elementary rational moment and slope bounds for the first polynomial and for $\mathcal H(W_h f_j)$, and the integral just established for the otherwise large commutator. Estimating the commutator by its raw coefficient length would give a weaker exponent.

## Weight in the pure companion rows

After the monomial row change, reverse the $g$ pure rows to write their numerators $t^{L+i}(1-t)^h$, $0\le i<g$. Up to the already extracted common scalars their entries are ordinary Cauchy integrals. Apply a determinant-one monic row change $t^i\mapsto J_i(t)$, where

$$
 J_i(t)=\frac{(-1)^i}{i!\binom{L+h+2i}{i}}\,t^{-L}(1-t)^{-h}
 \frac{d^i}{dt^i}\{t^{L+i}(1-t)^{h+i}\} .                         \tag{6}
$$

This is a polynomial of degree $i$ and its leading coefficient is one, as follows from the endpoint zeros and the leading term before differentiation. In the expansion of the kernel, its row integral at $v\ge1$ is

$$
 b_{i,v}=\int_0^1t^{L+v-1}(1-t)^h J_i(t)\,dt
 =\frac{\binom{v-1}{i}}{\binom{L+h+2i}{i}}\,\mathrm B(L+v,h+i+1).
$$

This follows by integrating (6) by parts $i$ times, with zero boundary terms at each endpoint. For $v>i$ its ratio to $\mathrm B(L+v,h+1)$ equals

$$
 \frac{\binom{h+i}{i}}{\binom{L+h+2i}{i}}
 \prod_{s=1}^i\frac{v-s}{L+v+h+s} .
$$

It is zero for $v\le i$. Summing the product with the absolute column moments $\le w_{k,q}/(b+v)$ therefore bounds the lower entry by

$$
 \zeta(2)w_{k,q}\binom{L+h}{h}^{-1}\frac{\binom{h+i}{i}}{\binom{L+h+2i}{i}} .          \tag{7}
$$

## Exponent and relevance to the resultant

Use submultiplicativity of polynomial length in each determinant product, then multiply by $n!$ and the triangular multiplier $3^g2^{\binom{d-1}2+\binom g2}$ of the original Chebyshev rows. Every upper row contributes $w_{j,h}$ times a polynomial factor, and every column contributes $w_{k,q}$. Formula (7) gives the remaining lower-row factors. Stirling's bound with error $O(\log(p+1))$ for every factorial up to $O(p)$ makes the sums Riemann integrals, including endpoints by $0\log0=0$. The two weighted products yield $I(53),I(58)$. The two lower-row factors give $-5B(70,3)-J$. This proves (1). The [replay](replay.py) bounds every logarithm by rational series and gives independent exact moment and Gram controls.

For a fixed hypothetical minimal polynomial of $G$ of degree $t\ge2$ and leading coefficient $a>0$, eventual nonzero evaluation from #10 and DET-0001 give a positive integer resultant in absolute value. Equations (1) and (2) of the elementary bound show directly that algebraic degree $t$ is impossible if on a sequence of primes with a strict fixed margin

$$
 t\log C_p>(t-1)\log L_p+((t-1)c-\eta+\epsilon)p^2 .
$$

The bounded-degree leading coefficient and the sizes of the fixed conjugates cost only $O(p)$. No such content estimate is proved here. The [residue test](sieve.md) instead uses the same global height at the other conjugates and the published smallness at the real value simultaneously.
