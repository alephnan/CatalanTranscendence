# Odd divisors of the individual forms

Use $r\ge1$ and the notation of [the theorem](proof.md).
Here $i$ is an active coordinate. The odd-prime estimates
for the matrix and the two cancellations below are proved
directly. Write $\nu_p(p)=1$.

## 1. A common integer scaling

Let $p$ be odd and $e=\lfloor\log_p(2r)\rfloor$.
For $0\le j,k\le r$ we have
$$
  \nu_p(c_jT_j)\ge-e,\qquad
  \nu_p(M_{jk})\ge-2e .                                               \tag{18}
$$
Indeed $P_j=c_jT_j$ satisfies
$P_{j+1}=P_j+c_j/(2j+1)$, starting at zero.
For $Z_j=c_j T'_j|_{X=0}$, differentiation gives
$$
 Z_{j+1}-Z_j=
 -\frac{2P_j}{(2j+1)(2j+2)}
 -\frac{2c_j}{(2j+1)^2(2j+2)}
 -\frac{2c_j}{(2j+1)^2}.
$$
Adjacent factors are relatively prime, so $\nu_p(Z_j)\ge-2e$.
For $j\ne k$ let $a=\nu_p(j-k)$. The terms in
$$
 \nu_p(c_j)=\sum_{l=1}^e
       \left(\left\lfloor\frac{2j}{p^l}\right\rfloor
                       -2\left\lfloor\frac{j}{p^l}\right\rfloor\right)
$$
are zero or one. The analogous count for $c_k$ agrees for
$l\le a$. Thus $\nu_p(c_j/c_k)\ge a-e$, sufficient for
$M_{jk}=-c_j(T_j-T_k)/(4(j-k))$.

The binomial formula (3) yields
$$
 V_j=c_r v_j=(-1)^j\binom rj F_j,\qquad
 F_j=\sum_{a=0}^r\binom{2r}{2a}\binom{2a}a4^{-a}
                                  \binom{j+a-1/2}a.                 \tag{19}
$$
In fact $\binom ra^2 c_r/c_{r-a}=\binom{2r}{2a}\binom{2a}a4^{-a}$.
The generalized binomial on the right is integral at every
odd prime, as follows by approximating $j+a-1/2$ by
nonnegative integers in $\mathbb Z_p$. Therefore $V_j$
and $D^2 c_r u_j$ are integral at every odd prime by (18)
and support. The dyadic calculation in [the graph proof](graph.md)
finishes integrality of $X_i,Y_i$. The prime number theorem,
in the form $\log\operatorname{lcm}(1,\ldots,N)=N+o(N)$
recalled in [Zudilin v3, p. 2](https://arxiv.org/pdf/math/0201024v3#page=2),
gives $\log D=2r+o(r)$. Omitting powers of two costs only
$O(\log(r+1))$. This and Stirling's formula give
$\log C=(4+4\log2)r+o(r)$, completing (6).

## 2. Two tests for primes above the square root

Now $\sqrt{2r}<p\le2r$. Put $b_0=(p-1)/2$ and use $R,I,K$
for the least nonnegative residues of $r,i,k$ modulo $p$.
Call a residue high if it exceeds $b_0$ and low otherwise.
We prove
$$
 \nu_p\gcd(X_i,Y_i)\ \ge\
 {\bf1}_{I>R}+{\bf1}_{\,I>b_0,\ I\le (2R\bmod p)} .                \tag{20}
$$
The first test is the binomial carry, the second will use
a finite sum and the high-to-low coupling of the matrix.

At these primes $\nu_p(c_k)$ is one at high residues and
zero at low ones. By (18), $p^2M$ is integral and in
row $i$, modulo $p$, it has the following restrictions.

- For high $I$ only columns of residue $I$ can contribute.
- For low $I$ only columns of residue $I$ or of high
  residue can contribute.

Indeed distinct residues give unit differences, and
$\nu_p(T_k)\ge-1-\nu_p(c_k)$. If $I>R$, the $V_k$ of
residue $I$ are divisible by $p$ from (19). When $I$ is
also low, every high residue exceeds $R$ as well. Thus
$(p^2 M V)_i$ is divisible by $p$. In this notation the
vector $V$ is zero outside the active set. Since $X_i$ and
$Y_i$ differ by units from $p^2V_i$ and $(p^2 M V)_i$,
respectively, this proves the first test.

## 3. A polynomial on the residue classes

Define over $\mathbb F_p$
$$
 \begin{aligned}
 A_0&=\min(R,(R+b_0)\bmod p),&
 B_0&=\max(R,(R+b_0)\bmod p),\\
 F(Z)&=\sum_{a=0}^{A_0}
       \binom{A_0}a\binom{B_0}a\binom{Z+a-1/2}a .
 \end{aligned}
$$
For a given quotient $q=\lfloor k/p\rfloor$ the reduction
of $F_k$ is $F(K)$ times a scalar depending only on $q$ and
whether $K$ is high.

Here is the digit argument. Use the elementary congruence
$$
 \binom{x_0+p x_1}{a_0+p a_1}
    \equiv \binom{x_0}{a_0}\binom{x_1}{a_1}\pmod p
$$
for $0\le x_0,a_0<p$ and $x_1\in\mathbb Z_p$.
For nonnegative integers it follows by comparing coefficients
in $(1+z)^{x_0}(1+z^p)^{x_1}$ modulo $p$. Continuity gives
the indicated extension. In (19) write $a=a_0+p a_1$ and
replace the last binomial by $(-1)^a\binom{-k-1/2}a$.
If $a_0>b_0$ the central binomial coefficient is zero modulo
$p$. Otherwise $2a$ has low digit $2a_0$ and quotient $2a_1$.
For $-k-1/2$ the quotient after removing its low digit is
$-q-1/2-{\bf1}_{K>b_0}$. Thus the sum factors, with the
bound on $a$ enforced by $\binom{2r}{2a}=0$ for $a>r$.
One may sum over $0\le a_1\le r$ and all low digits.
The low part of the first three factors of (19) is
$$
 \binom{2R\bmod p}{2a_0}\binom{2a_0}{a_0}4^{-a_0}
     =\binom{R}{a_0}\binom{R-1/2}{a_0}\quad\bmod p
$$
by grouping even and odd factors. Its support lies in
$a_0\le A_0\le b_0$. This proves the factorization.

Suppose $I>b_0$ and set $d=I-b_0-1$. Then the last binomial
in $F(I)$ equals $\binom{d+a}d$ modulo $p$, a polynomial in $a$
of degree $d$. Hence
$$
              A_0+B_0-d\ge p \quad\Longrightarrow\quad F(I)=0 .
$$
Indeed expand that polynomial in $\binom ah$ for $0\le h\le d$.
Vandermonde summation gives for each $h\le A_0$
$$
 \sum_a\binom{A_0}a\binom{B_0}a\binom ah
       =\binom{A_0}h\binom{A_0+B_0-h}{A_0}.
$$
The last binomial vanishes modulo $p$ since $A_0,B_0<p$
and its numerator factorial includes $p$, with both
denominator factorials prime to $p$. Terms with $h>A_0$
are zero. The hypothesis here is exactly the second test
of (20) for high $I$, since $A_0+B_0-d$ is
$2R-I$ for high $R$ and $2R-I+p$ for low $R$.

## 4. The extra power in the overlap

Under the second test, $V_k$ vanishes modulo $p$ for $K=I$.
For high $R$ we have $I\le 2R-p<R$, so only one power
is claimed and §2's high row proves it.

For low $R$ we have $I>R$ and must prove **two** powers.
The same-residue $V_k$ now have both the binomial factor
$p$ and $p\mid F_k$. Other high residues have $p\mid V_k$
and $p\mid p^2 M_{ik}$. For low $K$, one has
$$
                  p M_{ik}\equiv
              -\frac{p c_i T_i}{4(I-K)}\pmod p .
$$
It remains to show $\sum_{K\ \mathrm{low}} V_k/(I-K)=0$
modulo $p$, where the sum ranges over active labels $k$
with the indicated residues.

At each fixed quotient of $k$ the terms for $K>R$ vanish,
and every residue $0,\ldots,R$ is present. By §3 and the
digit formula for $\binom rk$, the contribution is a scalar
multiple of
$$
 \sum_{K=0}^R(-1)^K\binom RK\frac{F(K)}{I-K}
     =\frac{(-1)^R R! F(I)}{I(I-1)\cdots(I-R)}=0 .
$$
This is interpolation at $0,\ldots,R$, valid since
$\deg F\le A_0=R$ and $I>R$. This completes (20).

## 5. Counting the savings

For the first test in (20), the count with weights $\log p$
equals $\log\binom ri+o(r)$ uniformly. Indeed the omitted
primes $p\le\sqrt{2r}$ cost $O(\sqrt r\log r)$ since
the binomial valuation counts carries and is at most
$\lfloor\log_p r\rfloor$.

Now take $r=3t$ and $i=2t$ or $2t+1$. For each
$k=0,\ldots,511$ include primes satisfying either of
$$
 \begin{aligned}
  k+1/4+2/p&<t/p<k+1/3-2/p,\\
  k+3/4+2/p&<t/p<k+5/6-2/p .
 \end{aligned}                                                       \tag{21}
$$
For large $t$ these disjoint windows lie in the allowed
prime range. Put $y=t/p-k$ and $\epsilon=i-2t\in\{0,1\}$.
In the first window, $I/p=2y+\epsilon/p>1/2$ and
$(2R\bmod p)/p=6y-1\ge I/p$. In the second, the two
expressions are $2y-1+\epsilon/p>1/2$ and
$6y-4\ge I/p$. The padding in (21) ensures these are
the indicated residues also at the endpoints of the
integer ranges. Thus every included prime triggers the
second test even when it also triggers the first.

The prime number theorem gives total weight
$(\omega+o(1))r$ in (21), with $\omega$ in §3 of
[the theorem](proof.md). In detail, the log weight up
to $y$ is $y+o(y)$ by the lcm form after discarding
higher powers, which cost $O(\sqrt y\log y)$.
Passing from padded to unpadded bounds moves only
$O(1)$ integers in each fixed window. This proves
the common-divisor estimate used in (8).
