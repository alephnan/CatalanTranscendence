# Exact growth for polynomials in fixed shifts of the Catalan tail

Let $\chi=\chi_{-4}$ be zero on even integers, $1$ on $1\bmod 4$, and $-1$ on $3\bmod 4$. Put
$$
G=L(2,\chi)=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
s_k=\sum_{j<k,\ j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
U_k(X)=(-1)^k(X-s_k),\qquad u_k=U_k(G).
$$
All logarithms are natural. For a nonzero rational polynomial its **primitive representative** is its unique rational multiple with integer coefficients, content one and positive leading coefficient.

## Theorem

Fix one $F(x,T)\in\mathbb Q(x)[T]$ of degree $d\ge1$ in $T$. For every sufficiently large integer $k$, define $P_k$ to be the primitive representative of $F(k,U_k(X))$. It has degree $d$, is nonzero at $G$, and satisfies
$$
\lim_{k\to\infty}\frac{\log |P_k(G)|}{k}
=\lim_{k\to\infty}\frac{\log\|P_k\|_1}{k}=4d.
$$
Consequently, for every fixed integer $t\ge1$ the score for the [DET-0001 criterion](../../README.md) satisfies
$$
\lim_{k\to\infty}\frac1k\log\!\left(|P_k(G)|\,\|P_k\|_1^{\,t-1}\right)=4dt.
$$
Here $d$ is the degree of the constructed polynomial, $t$ the algebraic degree one would like to exclude. The limits concern each fixed $F$ individually.

To see why this covers determinants, fix a matrix size, a finite list of integer offsets $j$, and entries that are fixed polynomials in $U_{k+j}(X)$ over $\mathbb Q(k)$. The recurrence
$$U_{m+1}(X)=(2m+1)^{-2}-U_m(X)$$
expresses each $U_{k+j}(X)$ as $(-1)^j U_k(X)+r_j(k)$ with $r_j\in\mathbb Q(k)$. Use the recurrence backwards for negative $j$ and take $k$ large enough that all indices are nonnegative. The determinant then gives a single $F(k,U_k(X))$. Its reduced degree in $T$ determines $d$, even when rank cancellations lower the degree. If $F\in\mathbb Q(x)$ is nonzero, the primitive representative is the constant $1$ at every defined, nonzero specialization. An identically zero determinant supplies no witness.

## 1. The reduced denominator of the alternating sum

Write $q_k=\operatorname{den}(s_k)>0$ in lowest terms. We claim
$$\log q_k=4k+o(k).$$
Set $M=2k-1$ and $S(h)=\sum_{n=1}^{h}\chi(n)/n^2$, so $s_k=S(M)$. For every integer $h\ge1$, $S(h)>0$ by pairing consecutive positive and negative odd terms. Also $|s_k|\le1$.

The denominator divides $\mathrm{lcm}(1,\ldots,M)^2$. Write $\psi(y)=\sum_{p^a\le y,\ a\ge1}\log p$ and $\vartheta(y)=\sum_{p\le y}\log p$, summing over primes. Then $\log\mathrm{lcm}(1,\ldots,M)=\psi(M)$. The prime number theorem gives $\psi(y)=y+o(y)$ for real $y\to\infty$. Since $0\le\psi(y)-\vartheta(y)\le\sqrt y\log y$, it gives $\vartheta(y)=y+o(y)$ as well. In particular $\log q_k\le 4k+o(k)$. [Terence Tao, *246B, Notes 4*, 12 February 2021, Theorem 6](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/)

For the reverse inequality fix a real $\delta\in(0,2)$. For any odd prime $\delta k<p\le M$ put $h=\lfloor M/p\rfloor$. Separating multiples of $p$ gives the exact identity
$$
p^2s_k=\chi(p)S(h)+p^2\sum_{\substack{n\le M\\p\nmid n}}\frac{\chi(n)}{n^2}.
$$
The second term has $p$-adic valuation at least two, with the convention $v_p(0)=+\infty$. The integer $h$ lies between $1$ and $2/\delta$. For this fixed $\delta$ the possible $S(h)$ form a finite list of positive rational numbers. Once $k$ is sufficiently large, every $p>\delta k$ exceeds all prime divisors of their numerators and denominators. Thus the first term is a $p$-adic unit and $v_p(s_k)=-2$ for **all** primes in this interval. It follows that
$$
\log q_k\ \ge\ 2\bigl(\vartheta(2k-1)-\vartheta(\delta k)\bigr)
=(4-2\delta)k+o_\delta(k).
$$
Take the limit inferior in $k$ first, then let $\delta$ decrease to zero. This proves the claim. The order of limits accommodates genuine exceptional primes at finite indices. For example $S(5)=209/225$ has numerator $11\cdot19$.

## 2. What survives primitive normalization

Clearing the coefficients of $F$ by one rational function of $x$ gives an integer model $\sum_{i=0}^{d}a_i(x)T^i$ with $a_i\in\mathbb Z[x]$ and $a_d\ne0$. This scalar change preserves $P_k$ wherever both specializations are defined and nonzero. All further estimates use this model, still denoted by $F$.

Fix such a $k$, write $s_k=b/q$ in lowest terms, $\epsilon=(-1)^k$, and abbreviate $a_i=a_i(k)$. The polynomial
$$H(X)=q^dF(k,\epsilon(X-b/q))$$
is integral with leading coefficient $\epsilon^d a_d q^d$. If $C$ is the positive gcd of its coefficients, then
$$ C\mid |a_d|^{d+1}. $$
Indeed, fix a prime $p$, and write $e=v_p(q)$ and $f=v_p(a_d)$. If $e\le f$, the leading coefficient gives $v_p(C)\le de+f\le(d+1)f$. If $e>f$, $b$ is a $p$-adic unit. In the constant coefficient of $H$, the term $a_d(-\epsilon b)^d$ has valuation $f$ and every other term is divisible by $q$, so $v_p(C)\le f$. This proves the divisibility, including at primes dividing the leading coefficient of the model.

Let $A_k$ be the positive leading coefficient of $P_k$. It follows that
$$
\frac{q^d}{|a_d|^d}\le A_k=\frac{|a_d|q^d}{C}\le |a_d|q^d.
$$
As $|a_d(k)|$ is a nonzero integer of at most polynomial growth for all large $k$, $\log A_k=d\log q_k+O_F(\log k)$. The unnormalized coefficient norm of $F(k,U_k(X))$ is at most $\sum_i|a_i(k)|(1+|s_k|)^i$, also polynomially bounded. Its primitive scaling factor has absolute value $A_k/|a_d(k)|$, and $\|P_k\|_1\ge A_k$. Therefore
$$\log\|P_k\|_1=d\log q_k+O_F(\log k).$$

## 3. A fixed expression can cancel only finitely many asymptotic terms

By the [ENC-0001 moment identity](../../../enclosures/README.md) and the substitution $x=e^{-v}$,
$$
u_k=\frac12\int_0^\infty v e^{-2kv}\operatorname{sech}v\,dv .
$$
This integral has a full asymptotic expansion $f(k)$ in $1/k$ with rational coefficients. For a direct proof, expand $\operatorname{sech}v$ to any finite order at zero on $[0,1]$. The Taylor remainder of order $N$ is bounded by a constant times $v^{N+1}$. After multiplication by $v e^{-2kv}$ its integral is $O_N(k^{-N-3})$. Extending the polynomial integrals to infinity and bounding the original integral on $[1,\infty)$ introduces exponentially small errors. Each monomial integrates by $\int_0^\infty v^m e^{-2kv}\,dv=m!/(2k)^{m+1}$. Inverting the Taylor series of $\cosh v$ gives rational coefficients and, for example,
$$ f(k)=\frac1{8k^2}-\frac3{32k^4}+\frac{25}{128k^6}-\frac{427}{512k^8}+O(k^{-10}). $$

Regard the full formal series as $f(x)\in\mathbb Q((1/x))$. Uniqueness of asymptotic coefficients in the exact recurrence for $u_k$ gives the formal identity
$$ f(x+1)+f(x)=a(x),\qquad a(x)=(2x+1)^{-2}. $$
Here substitution $x\mapsto x+1$ means $1/x\mapsto(1/x)/(1+1/x)$ in the Laurent series. We claim that $f$ is transcendental over the **function field** $\mathbb Q(x)$.

Suppose it had monic minimal polynomial $M(x,Y)=Y^m+c(x)Y^{m-1}+\cdots$ over that field, with $m\ge1$. The monic polynomial $(-1)^mM(x+1,a(x)-Y)$ also has $f(x)$ as a root and has degree $m$. Minimality forces the two polynomials to coincide. Comparing coefficients of $Y^{m-1}$ gives
$$ c(x)=-m a(x)-c(x+1). $$
Thus $r(x)=-c(x)/m$ would be rational and satisfy $r(x)+r(x+1)=a(x)$. The right-hand side has one pole on the orbit $-1/2+\mathbb Z$. If $r$ has no pole there, the left-hand side is regular there. Otherwise let $i\le j$ be the least and greatest occupied indices of its poles on that orbit. The sum on the left has a pole at $-1/2+i-1$ from $r(x+1)$ alone, and another at $-1/2+j$ from $r(x)$ alone. These two positions are distinct. Both cases contradict the single pole of $a$. This proves the function-field claim.

Hence the formal Laurent series $F(x,f(x))$ is nonzero. It has a first term $c x^m$ with $c\in\mathbb Q\setminus\{0\}$ and $m\in\mathbb Z$. Finite sums and products of the all-orders expansion yield
$$ F(k,u_k)=c k^m(1+O_F(1/k)). $$
In particular $F(k,u_k)$ is eventually nonzero. Cancellation in a high-order approximation can make $m$ very negative for a particular $F$ while keeping it finite.

## 4. The determinant score

Since $U_k(G)=u_k$, the primitive evaluation obeys
$$ |P_k(G)|=\frac{A_k}{|a_d(k)|}|F(k,u_k)|. $$
Sections 2 and 3 give $\log |P_k(G)|=d\log q_k+O_F(\log k)$. Section 1 now gives rate $4d$ for both the evaluation and the coefficient norm. Adding the logarithms with their multiplicities gives the stated rate $4dt$.

For the [second positive determinant](../DET-proposal-alephnan-20261122-jshift/proof.md), the degree in $U_k$ is two. Its quadratic score therefore equals $\exp(16k+o(k))$. The earlier result also supplies a positive evaluation at every index and an explicit lower bound for $k\ge5$. The present theorem covers each fixed formula asymptotically, including formulas without a positivity argument. It leaves open individual exceptional zeros at small indices for a general formula, index-dependent families of growing complexity, and the arithmetic degree of the number $G$.
