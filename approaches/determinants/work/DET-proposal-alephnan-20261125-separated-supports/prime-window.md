# The primitive Chebyshev determinants grow at Catalan's constant

Use the [irreducible Chebyshev pencil](irreducible.md), with fixed rank $r\ge1$, fixed admissible positive definite matrix $B$, and any positive integers $n_1,\ldots,n_r$. Set $N=\sum_i n_i$, $b=2\log(3+\sqrt8)$, $d_i=\operatorname{den}(L_0(H_i^2))$ in lowest terms, and let $q$ be the positive leading coefficient of the primitive integer polynomial $P$. Here $H_i(t)=T_{n_i}(2t-1)$ and $a_i=H_i(-1)$. The bounds below hold as $N\to\infty$, uniformly over the degree profiles for fixed $r,B$.

**Theorem 4 (proved here).** For every fixed $\varepsilon>0$,
$$
 \log q\ \ge\ 2\sum_{i=1}^r\big(\vartheta(4n_i)-\vartheta(4n_i/3)\big)
             -O_{r,\varepsilon}(N^{1/2+\varepsilon}),
            \qquad \liminf_{N\to\infty}\frac{\log q}{N}\ge\frac{16}{3}. \tag{11}
$$
where $\vartheta(x)=\sum_{p\le x}\log p$ sums over rational primes. In particular
$$
 \log P(G)\ge(16/3-b-o(1))N,
 \qquad \log\!\left(P(G)\|P\|_1^{d-1}\right)\ge(16d/3-b-o_{d}(1))N       \tag{12}
$$
for every fixed integer $d\ge1$. Both conclusions concern the actual primitive polynomial, including the effect of removing its content. Since $16/3>b$, its value and every one of these resultant scores tend to $+\infty$ on every sequence. Thus this irreducible pencil cannot achieve the [DET-0001 criterion](../../README.md) at any degree. This theorem uses the specific Chebyshev weights and the one diagonal moment per row in Theorem 3. The primitive leading coefficient of the original all-moments Angelesco determinant in [Theorems 1–2](rates.md) has a different arithmetic problem.

## A numerator modulo each prime in the range with one odd multiple

Write $d_n=\operatorname{den}(L_0(H_n^2))$, $H_n(t)=T_n(2t-1)$, and let
$$
 C_n(t)=\frac{H_n(t)^2-H_n(-1)^2}{1+t}=\sum_{k=0}^{2n-1}c_k t^k\in\mathbb Z[t].
$$
Then $L_0(H_n^2)=\sum_k c_k/(2k+1)^2$. If $4n/3<p<4n$ is an odd prime, the only denominator divisible by $p$ has $k=\ell=(p-1)/2$ and equals $p^2$. Hence $v_p(d_n)=2$ whenever $p\nmid c_\ell$. In particular the formula includes $p=4n-1$ when that is prime, and every odd prime immediately above $4n/3$.

Define $u=1+\sqrt2$, $u'=1-\sqrt2$ and $A_j=(u^j+u'^j)/2\in\mathbb Z$ for $j\ge0$. These integers have $A_0=A_1=1$ and $A_{j+2}=2A_{j+1}+A_j$. Set $s=2n-\ell-1\ge0$. We claim
$$
 c_\ell\equiv (-1)^s A_{4n-p}\pmod p .                                 \tag{13}
$$
Indeed $H_n^2=(1+T_{2n}(2t-1))/2$. The generating series for $T_d(x)$ equals $(1-xz)/(1-2xz+z^2)$ by its three-term recurrence. Subtract the instances at $x=2t-1,-3$ and divide by $2(t+1)$ to obtain
$$
 \sum_{d\ge0}\frac{T_d(2t-1)-T_d(-3)}{2(t+1)}z^d
 =\frac{z(1-z^2)}{\big((1+z)^2-4tz\big)(1+6z+z^2)}.
$$
The $t^\ell$ coefficient is $4^\ell z^{\ell+1}(1-z^2)/[(1+z)^{2\ell+2}(1+6z+z^2)]$. To extract $z^{2n}$, note $4^\ell=2^{p-1}\equiv1$, $2\ell+2=p+1$, and $(1+z)^p\equiv1+z^p$. Since $s=(4n-p-1)/2$ and $p>4n/3$, we have $0\le s<p$. The required coefficient modulo $p$ is
$$
 [z^s]\frac{1-z}{1+6z+z^2}=(-1)^s A_{2s+1}.
$$
The last equality follows from the initial coefficients $1,-7$ and the recurrence with characteristic roots $-u^2,-u'^2$. Since $2s+1=4n-p$, this proves (13).

In $\mathbb F_{p^2}$ choose either square root of $2$ and reduce $u,u'$ there. They are nonzero because $uu'=-1$. If $2$ is a quadratic residue modulo $p$, Frobenius fixes both and $A_{4n-p}\equiv A_{4n-1}$. Otherwise Frobenius interchanges them and $A_{4n-p}\equiv-A_{4n+1}$, since $1/u'=-u$. Thus the exceptions $p\mid c_\ell$ in the entire interval divide one of **two fixed nonzero integers** $A_{4n-1},A_{4n+1}$, independent of $p$.

## Prime divisors of these integers up to $4N$

Uniformly for $1\le j\le4N+1$ and fixed $\varepsilon>0$,
$$
 \sum_{\substack{p\le4N\\p\mid A_j}}\log p=O_\varepsilon(N^{1/2+\varepsilon}).       \tag{14}
$$
The integers $A_j$ are odd by recurrence. For an odd prime in (14) put $g=u^2=3+2\sqrt2$ in $\mathbb F_{p^2}^\times$ and let $h$ be its multiplicative order. From $u'=-u^{-1}$ and $u^j+u'^j=0$ modulo $p$ we obtain $g^j=(-1)^{j+1}$. Thus $h\mid 2j$. Moreover $g^p=g$ or $g^{-1}$ by the two Frobenius cases, so $h\mid p-1$ or $h\mid p+1$.

For each divisor $h\mid 2j$ with $h\le\sqrt N$, every corresponding prime divides the nonzero ordinary integer $|\operatorname{Norm}_{\mathbb Q(\sqrt2)/\mathbb Q}((3+2\sqrt2)^h-1)|$. Its logarithm is $O(h)$, since the conjugate of $3+2\sqrt2$ is its positive inverse. This bounds the sum of the logarithms of the distinct primes for this $h$. For $h>\sqrt N$, at most $2(4N/h+1)$ integers $p\le4N$ can satisfy $p\equiv\pm1\pmod h$, each contributing at most $\log(4N)$. There are $O_\eta(N^\eta)$ divisors of $2j$ for each $\eta>0$, uniformly here. Indeed for primes $p\ge2^{1/\eta}$ one has $a+1\le2^a\le p^{\eta a}$, and for each smaller prime $(a+1)/p^{\eta a}$ is bounded independently of $a$. Taking $\eta<\varepsilon$ and absorbing the logarithm proves (14).

## Overlapping windows and removing the common content

Discard globally the primes dividing any of $A_{4n_i-1},A_{4n_i+1},a_i$ for $1\le i\le r$. In absolute value $a_i=A_{2n_i}$ by the closed form of $T_{n_i}(3)$. By (14) the total discarded prime mass up to $4N$ is $O_{r,\varepsilon}(N^{1/2+\varepsilon})$.

At a retained prime $p$ in any of the windows all the $a_j$ are units. Clearing row $j$ of the pencil by $d_j$ gives an integral matrix. If $p\mid d_j$, this row reduces modulo $p$ to a single nonzero constant on its diagonal, the numerator of $L_0(H_j^2)$ in lowest terms. Expanding first on all such rows leaves a principal polynomial determinant whose leading coefficient is a product of the units $d_j a_j^2$ in the other rows. Consequently the raw determinant after row clearing has some coefficient prime to $p$. Its content costs no power of $p$, and its primitive leading coefficient obeys $v_p(q)=\sum_j v_p(d_j)$, also when the complementary principal matrix is empty. Equivalently this is (10) in [the polynomial construction](irreducible.md).

Every window containing this same $p$ contributes $v_p(d_i)=2$ by (13). Their contributions add, even if all the windows coincide. The prime 2 contributes at most $2r\log 2$ to the putative sum and is omitted. Therefore the sum of twice the prime masses of the $r$ windows can lose at most $2r$ times the global discarded mass. This proves the first inequality of (11). The prime number theorem gives $\vartheta(4n)-\vartheta(4n/3)=8n/3+o(n)$. For fixed $r$ its summed error is $o(N)$ uniformly in the profile: above any fixed cutoff it is at most an arbitrarily small multiple of $\sum n_i$, and the bounded indices contribute $O_r(1)$ with a constant depending on the cutoff. This proves the asymptotic lower bound. [Forster, *Analytic Number Theory*, §11.2, on the Chebyshev form of the prime number theorem](https://www.math.lmu.de/~forster/v/ann/annth_11.pdf)

Finally Theorem 3 gives $P(G)=q\prod_i\delta_i>0$ and $\log\prod_i\delta_i=-bN+O_B(1)$, with $\|P\|_1\ge q$. Since $3+\sqrt8<6<e^2$, $b<4<16/3$. Equations (11) and (12) follow. The [exact finite replay](prime_window_replay.py) independently forms integer Chebyshev polynomials and divides by $1+t$, tests Frobenius and the unique denominator term, and checks that content cannot remove overlapping prime powers in actual primitive determinants.
