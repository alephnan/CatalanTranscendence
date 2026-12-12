# Simultaneous tame symbols for logarithmic differentials

## Rate check

[Theorem 1](proof.md#1-rate-check) attains the prefix log-rate
$1/2+1/3=5/6$ but retains the logarithm at $-\alpha$. We test two
ways to change that calculation. Can a sum of logarithmic
differentials attain order two while avoiding the divisor of $R_D$,
or order three with the divisor allowed? In the second case the
candidate charge $1/3+1/4=7/12$ would save another $1/4$ if the
two prime thresholds shifted accordingly. The following obstruction
concerns the order and tame conditions only. We make no assumption
that they imply a denominator bound for arbitrary differentials.

## Class and conclusion

Use $z,W(z)=w$ from [the local calculation](delay.md) and put
$\zeta=e^{2\pi i/24}$. Denote the normalized factors in
[Theorem 2](letters.md) by
$$
 R_A=(1+w)/2,\qquad R_B=w,\qquad
 R_C=(2w^2+2w-1)/3,\qquad R_D=2w^2-1.
$$
Use the following ordered pairs of exponents $(a_j,b_j)$.

| $j$ | $(a_j,b_j)$ | Factor vanishing at both points |
|---|---|---|
|1|$(12,18)$|$R_A$|
|2|$(9,21)$|$R_B$|
|3|$(8,22)$|$R_C$|
|4|$(16,14)$|$R_C$|
|5|$(7,23)$|$R_D$|
|6|$(11,19)$|$R_D$|

Indeed $W(e^{iu})=\cos u+\sin u$. Write
$$
 H_0=z,\qquad H_j=\frac{z-\zeta^{a_j}}{z-\zeta^{b_j}}
 \quad(1\le j\le6),\qquad
 \omega_M=\sum_{j} S_j(w)\,d\log H_j,\qquad
 S_j(w)=\sum_{\ell} m_{\ell j}\log R_\ell(w).
$$
All logarithms of $R_\ell$ vanish at $w=1$. In the full case
$M=(m_{\ell j})$ is a **rational** $4\times7$ matrix with rows
$A,B,C,D$ and columns $0,\ldots,6$. In the reduced case omit row $D$
and columns $5,6$. The test applies before multiplication of the
whole differential by any nonzero scalar, such as $3/(2i)$. We do
not require the resulting Taylor coefficients in $x$ to be rational.
This includes the subclass for which they are rational.

These matrices allow rational linear combinations of products
$\log R\,d\log H$ with $R$ an integral monomial in the listed
$R_\ell$ and $H$ a rational function of $z$ over $\mathbb C$ with
divisor on the listed pairs and $0,\infty$, subject to
$\iota^*d\log H=-d\log H$ for $\iota(z)=i/z$. Indeed $\iota$ exchanges
the two points of each pair. Opposite orders follow by taking residues.
After dividing by the corresponding powers of the $H_j$ the divisor
is zero, so the quotient is constant. Expanding the products gives
the matrix above.

At a point $P$ write $r=\operatorname{ord}_P R$, $h=\operatorname{ord}_P H$,
using $R=R(W(z))$ in this formula. With tildes denoting local leading
coefficients in the same parameter, put
$$
  T_P(R,H)=(-1)^{rh}\widetilde R^{\,h}/\widetilde H^{\,r}.
$$
Call $M$ **tame** if for a positive common denominator $q$ of its
entries the simultaneous product
$$
  \prod_{\ell,j} T_P(R_\ell,H_j)^{q m_{\ell j}}
$$
is a root of unity at every $P$. This is independent of $q$ by
passing to a common multiple. It permits cancellation among summands.

For $K\ge1$ the **column test** requires each $S_j$ to vanish to
order at least $K$ at $w=1$. The **scalar test** requires the
coefficient $\omega_M/d\log z$ to vanish to order at least $K$ at
$z=1$. The column test implies the scalar test since all the
$d\log H_j$ are regular there. The same order is obtained in the
$x$ coordinate because $z-1=2ix+O(x^2)$ and $w-1=2x+O(x^2)$.

**Theorem 3 (proved here by a finite certificate).** For tame rational
matrices as above, either test at $K=2$ forces $M=0$ in the reduced
case. In the full case the solution space for either test at $K=2$
is the rational line with column zero equal to
$(-8,24,0,-5)^{\mathsf T}$ and all other columns zero, up to scaling.
For $K\ge3$ both spaces are zero. The surviving line gives the
logarithm of (7) in [Theorem 2](letters.md), with its singularity at
$-\alpha$. Its representative multiplied by $3/(2i)$ is $dA(x)$ of
[Theorem 1](proof.md), since $d\log z=2iT(x)\,dx/(1-x)$.

## Constants and the local equations

The tame symbol is independent of local parameter and multiplicative
in both arguments by its formula. Each $R_\ell$ is $\iota$-invariant.
Also $H_0(z)H_0(i/z)=i$, and $H_j(z)H_j(i/z)=\zeta^{a_j-b_j}$ for
$j>0$ by direct substitution. Thus the two simultaneous symbols at
any exchanged points are inverses modulo roots of unity. Rescaling
any original $H$ by a constant multiplies both symbols by the same
factor because $R$ has equal orders at the paired points. This
preserves their ratio. If some choice of constants makes both symbols
torsion, the square of the normalized symbol is torsion, and so is
the normalized symbol itself. Conversely the displayed $H_j$ give
one choice of constants whenever the matrix is tame. This proves
that allowing arbitrary choices of constants cannot enlarge the
solution space. It suffices to test zero and the first member of
each finite pair. The other points outside the divisors give symbol
one.

Put $d_j=|1-\zeta^j|=2\sin(\pi j/24)$ for $1\le j\le12$.
Every nonzero difference of two roots of unity is a positive real
distance times a root of unity, by the sine formula. Thus for the
displayed factors a simultaneous symbol at a tested point is torsion
exactly when its modulus is one. Use the basis
$$
  \log 2,\quad \log 3,\quad \log d_1,\quad \log d_2,\quad \log d_3.
$$
These numbers are rationally independent. Indeed
$$
 d_1^2=2-(\sqrt6+\sqrt2)/2,\qquad
 d_2^2=2-\sqrt3,\qquad d_3^2=2-\sqrt2.
$$
Clear denominators in a relation, exponentiate and square. Take
norms from $\mathbb Q(\sqrt2,\sqrt3)$ to $\mathbb Q(\sqrt6)$. The
norms of these three squares are $5-2\sqrt6,1,2$. Comparing with
the conjugate in $\mathbb Q(\sqrt6)$ forces the exponent of $d_1$
to vanish. Changing the signs of $\sqrt3$ and $\sqrt2$ separately
in the original squared relation now gives the same conclusion for
$d_2$ and $d_3$. Unique factorization separates $2$ and $3$.

Let $\delta(j)$ give the five coordinates of $2\log d_j$, extended
by sign symmetry and period $24$. Use $\delta(0)=0$ to omit a
vanishing factor whose local leading coefficient is one. The
nontrivial entries in [the table in the replay](tame.py) follow from
$$
 d_jd_{12-j}=d_{2j}\quad(1\le j\le6),\qquad
 d_1d_7=\sqrt2-1=d_3^2/\sqrt2,\qquad
 (d_4,d_6,d_8,d_{12})=(1,\sqrt2,\sqrt3,2).
$$
The first two identities are the double-angle and product-to-sum
formulas. The replay independently verifies all twelve entries by
arithmetic in $\mathbb Q(\sqrt2,\sqrt3)$ using the recurrence for
$2\cos(\pi j/12)$.

Let $E_\ell$ be the set of exponents in the table belonging to row
$\ell$. The normalized factorization is
$$
 R_\ell(W(z))=z^{-|E_\ell|/2}\prod_{e\in E_\ell}
                   \frac{z-\zeta^e}{1-\zeta^e}.
$$
Both sides have the same divisor and value one at $z=1$. Hence at
$P=\zeta^t$ the vectors for twice the logs of the leading moduli are
$$
 U_\ell(t)=\sum_{e\in E_\ell}\bigl(\delta(t-e)-\delta(e)\bigr),\qquad
 V_j(t)=\delta(t-a_j)-\delta(t-b_j)\quad (j>0).
$$
The column of the constraint matrix corresponding to $m_{\ell j}$
at this point is the five-vector
$$
 (\mathbf1_{t=a_j}-\mathbf1_{t=b_j})U_\ell(t)
       -\mathbf1_{t\in E_\ell} V_j(t)\qquad(j>0),
$$
and it is zero for $j=0$. At $P=0$ the entries for $j>0$ are zero
because $H_j(0)$ is a root of unity. For $j=0$ the vector is
$-\sum_{e\in E_\ell}\delta(e)$. Rational independence makes this
integer matrix an exact test for simultaneous tameness.

## Certificate and the scalar test

Order the unknowns by row and then by column of $M$. Include the
five equations per point, first at zero then in order of the pairs.
For $K\ge2$ append the row $(1,2,4,8)$ in each successive column
of $M$, truncating in the reduced case. This is twice the first
logarithmic derivative at $w=1$. For $K=3$ do the same with
$(-3,-12,-32,-144)$, twelve times the second derivatives of the
logarithms. These are precisely the column test equations.

| Case | $K$ | Matrix size | Minor order | Minor modulo $97$ |
|---|---:|---:|---:|---:|
| Reduced | 1 | $25\times15$ | 14 | 64 |
| Reduced | 2 | $30\times15$ | 15 | 84 |
| Reduced | 3 | $35\times15$ | 15 | 84 |
| Full | 1 | $35\times28$ | 25 | 45 |
| Full | 2 | $42\times28$ | 27 | 11 |
| Full | 3 | $49\times28$ | 28 | 25 |

[The certificate](tame.txt) gives the ordered row and column indices
for each determinant. Run `python3 -B tame.py --check` here to reproduce
the minors by elimination modulo $97$ and check the kernel vectors
over the integers. Each nonzero residue gives the stated lower
bound on rational rank.

Write $l_\ell=\log R_\ell$. For $K=1$ the reduced kernel contains
$U=(3l_B-l_A)\,d\log z$. The full kernel contains $U$ and
$$
 \begin{aligned}
 V&=l_D\,d\log z,\\
 J&=(-2l_A+5l_C+l_D)\,d\log(H_3/H_4)
       +(-2l_A-7l_C-7l_D)\,d\log(H_5/H_6).
 \end{aligned}
$$
Here each expression denotes its coefficient matrix. These integer
vectors give zero in the displayed local equations and are independent
by their entries. The minors therefore show they are bases. For
$K=2$ the vector $8U-5V$ passes the full column test, so all ranks
in the table are exact.

For the scalar test, direct differentiation with $u_j=2\pi a_j/24$
gives
$$
 \frac{d\log H_j}{d\log z}
    =i\frac{\sin u_j-\cos u_j}{w-\cos u_j-\sin u_j}\quad(j>0).
$$
At $w=1$ the two differences used in $J$ are $4i\sqrt3/3$ and
$2i\sqrt3$. The first derivatives of their logarithmic multipliers
are $13$ and $-43$. Thus in the coefficients relative to $d\log z$,
the linear terms in $w-1$ for $U,V,J$ have respective multipliers
$5/2,4,-206i\sqrt3/3$. Rational coefficients force the $J$
component to vanish if the linear term cancels. Only the full case
then allows a nonzero matrix, proportional to $8U-5V$. Its second
derivative is $38$, proving the assertion for every $K\ge3$.

For the column test one can even split the two quadratics into
individual factors $(w-c)/(1-c)$ while retaining rational matrix
entries. The first derivatives of their logarithms at one are
$1\pm\sqrt3/3$ for $R_C$ and $2\pm\sqrt2$ for $R_D$.
Independence of $1,\sqrt2,\sqrt3$ forces equal coefficients on each
conjugate pair in each column at $K\ge2$. This reduces that test to
the proved case. We make no scalar-test claim for split factors
or for matrices with general algebraic entries.

## Exact rates in the tame class

**Corollary 4 (proved here).** Take a nonzero tame matrix from
Theorem 3, without splitting the quadratic factors. Let $P(x)$ be
the zero-constant primitive of $c\,\omega_M$ in the $x$ coordinate,
with $c$ any nonzero complex scalar for which $P(x)\in\mathbb Q[[x]]$.
For the line in Theorem 3 the prefix log-rate is $5/6$. For every
other such matrix the exact rate is $3/2$ if the $J$ coordinate is
zero and $3/2+(\log 3)/2$ otherwise. These assertions also hold for $T(x)P(x)$, where
$T=1/\sqrt Q$ as in Theorem 1. In particular the minimum $5/6$
in the full class is attained on just one rational line of matrices.

On that line, $P$ is a rational multiple of $A$ by its nonzero leading
coefficient, and Theorem 1 applies. In all other cases the scalar
test at $K=2$ fails. Write
$$
 P'(x)=c\sum_j S_j(w(x))D_j(x),\qquad
 D_j(x)=\frac{d}{dx}\log H_j(z(x)),\qquad
 u_j=[x]S_j(w(x)),\quad v_j=D_j(0).
$$
Here $u_j$ is rational, $v_j$ belongs to $\mathbb Q(\zeta)$ and
$2[x^2]P=c\sum_j u_jv_j\ne0$. Hence $c$ is in the same number
field. At every sufficiently large prime $p$ reduce at any place
over $p$. The unit normalizations of $R_\ell(w(x))$ and
$H_j(z(x))/H_j(1)$ are integral power series with constant one.
Indeed $w(x)$ is rational with integral expansion, $z(x)$ is
integral locally by the square-root formula in (6)'s setup,
and the fixed nonzero leading constants are units outside finitely
many primes. Thus each $D_j$ is integral there.

For any such series $h(x)=1+v x+\cdots$ one has, truncating the first series before degree $2p$,
$$
 p\log h(x)\equiv v^p x^p\pmod{(p,x^{2p})},\qquad
 [x^{p-1}]\,(h'/h)\equiv v^p\pmod p .
$$
In fact only the $p$th power in the expansion of the logarithm can
survive in the first congruence, and the second follows at degree $p$
by differentiation. Applying this to the logarithms in $S_j$ and
then to the $H_j$ gives
$$
 \begin{aligned}
 p(p+1)[x^{p+1}]P&\equiv c\sum_j u_jv_j,\\
 2p^2[x^{2p}]P&\equiv c\sum_j u_j v_j^p
                       \equiv c\Big(\sum_j u_jv_j\Big)^p \pmod p .
 \end{aligned}
$$
Both residues are nonzero for all sufficiently large primes.
The prefix must therefore pay at least once by $p+1$ and twice by
$2p$. The prime number theorem as used in [the delay proof](delay.md)
gives the lower bound. Multiplication by $T$ preserves every prefix
denominator because both $T$ and its inverse are integral. This
lower bound excludes the costs at finitely many small primes.

### Upper bound and the prime three

Write
$$
 C_0=1+2x-x^2/3,\quad D_0^*=1+6x+x^2,\quad
 S_C=-2l_A+5l_C+l_D,\quad S_D=-2l_A-7l_C-7l_D.
$$
The partial fractions for $d\log H_j$ above give
$$
 \frac{P'}{T} =
 \frac{a(3l_B-l_A)+b l_D}{1-x}
  +h\left(\frac{4S_C}{3C_0}
                     +\frac{2(1-x)S_D}{D_0^*}\right) .                \tag{8}
$$
Here $a,b,h$ are the coordinates of $M$ on $U,V,J$ multiplied by
$2ic,2ic,-2\sqrt3 c$, respectively. In fact the ratios for the two
differentials in $J$ relative to $d\log z$ are
$2i\sqrt3(w+1)/(2w^2+2w-1)$ and $2i\sqrt3/(2w^2-1)$. Also
$R_C=C_0/(1-x)^2$ and $R_D=D_0^*/(1-x)^2$.

In the coefficient of degree $m$, each of $1/C_0$ and
$x C_0'/C_0$ costs at most $3^{\lfloor m/2\rfloor}$ in the
denominator by geometric expansion. The other polynomials inside
the logarithms, after splitting off $1-x$, are $1+x,1-x,D_0^*$,
whose reciprocals are integral. Hence, apart from a fixed clearing
of the algebraic constants, a prefix multiplier for $P$ is
$$
        D(N)D(N/2)\,3^{\mathbf1_{h\ne0}\lfloor N/2\rfloor}.
$$
Indeed the logarithm at index $k$ and the primitive at $n$ give a
denominator $kn$ with $1\le k<n\le N$. If both are divisible by
$p^j$ then $2p^j\le N$. The additional powers of three from the
rational functions are bounded by adding the floors of half their
degrees in each convolution term. A rational coefficient integral
over the integers is an integer, so clearing over the number field
suffices. This proves the matching bound for $h=0$.

For $h\ne0$, multiply $P'$ by $T^{-1}(1-x)C_0D_0^*$. The result
is a sum of polynomial multiples of logarithms. The coefficient
of $\log C_0$ is congruent to
$20h(1-x)D_0^*/3$ modulo $C_0$, which is nonzero at both roots of
$C_0$. The polynomial multipliers have degree at most four.
Differentiate five times. This gives a rational function with a genuine
pole at each of those two roots. The highest pole there comes from
placing all derivatives on the logarithm. The other logarithms are
regular locally. In lowest terms its denominator therefore contains
$C_0$. Multiply by the remaining denominator factor and use Bézout's
identity. Explicitly for the rational function $R=N_1/N_2$ take
$U_1N_1+U_2 C_0=1$ and obtain $1/C_0=U_1(N_2/C_0)R+U_2$.

These operations cost at most a constant in valuation and a fixed
shift of the prefix index. Differentiation multiplies coefficients by
integers, and $T^{-1}$ is integral. The coefficient $[x^{2m}]\,(1/C_0)$
has valuation exactly $-m$ at three by geometric expansion, since
only the product of $m$ quadratic terms attains that cost. The
prefix of $P$ thus pays at least $N/2-O(1)$ factors of three.
This is in addition to the lower bound at large primes. Combining
the bounds proves the stated exact rates.

As a check, the three columns in (8) at indices $1,2,3$ give
$$
 \begin{pmatrix}
 5&8&-412/3\\
 9/2&-8&12094/9\\
 37/6&176/3&-28198/3
 \end{pmatrix}
$$
with determinant $3090928/9$. This also shows directly that a rational
primitive forces $a,b,h$ rational. The [replay](replay.py) checks these
coefficients by the rational log derivatives and the indicated
multipliers through degree 240. The [saved output](output.txt) gives
three prefix controls for each column after integration against $T$.
