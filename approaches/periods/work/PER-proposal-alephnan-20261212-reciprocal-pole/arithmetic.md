# Clearing the two rational coordinates

This proves the arithmetic assertions for the [Legendre forms](proof.md).
Write $d_m=\operatorname{lcm}(1,\dots,m)$.
We use the prime number theorem in the forms
$\log d_m=m+o(m)$ and $\sum_{p\le m}\log p=m+o(m)$.

## 1. A short combination killing the quadratic logarithm

For any odd prime $p$ and $n=kp+r$ with $0\le r<p$ we have
$$
 P_n(w)\equiv P_r(w)P_k(w^p)\pmod p,\qquad
 \deg(P_r\bmod p)\le\min(r,p-1-r).                                 \tag{A1}
$$
Indeed the coefficient formula and the binomial digit rule
give this directly. For an index $ap+b$, $0\le b<p$, the
factor $\binom n{ap+b}$ vanishes modulo $p$ when $b>r$.
The other factor $\binom{n+ap+b}{ap+b}$ vanishes if $r+b\ge p$.
In the remaining case the product splits as stated, using
$(1+w)^p\equiv1+w^p$.

Write $Q_j=P_j(-3)$ and use $B_j,C_j,U_j,X_j$ for the operations
in (4) applied to $P_j$. We first show
$$
        \log\gcd(Q_n,Q_{n+1})=o(n).
$$
The consecutive determinant
$Q_j Z_{-3}(P_{j+1})-Q_{j+1}Z_{-3}(P_j)$ equals $-2/(j+1)$.
It starts at $-2$ and the same three-term recurrence holds for
$Z_{-3}(P_j)$ for $j\ge1$ since $\int P_j=0$ there.
Thus the gcd divides $2d_{n+1}$. Fix a large integer $K$.
The prime powers over $p\le n/K$ contribute at most $n/K+o(n)$
to its logarithm. Larger primes with $p\mid n+1$ contribute
$O(\log n)$, and for all others $k$ is bounded, $Q_k$
is a nonzero fixed integer and $r+1<p$. For large $n$, (A1)
and a common zero would imply $Q_r=Q_{r+1}=0\bmod p$,
contradicting the recurrence down to $Q_0=1$.
Let $K$ grow after the limit in $n$.

From (A1), in $\mathbb F_p[w]$,
$$
 B_n(w)= B_r(w)P_k(w^p)+Q_r(w+3)^{p-1}B_k(w^p).                     \tag{A2}
$$
Here and below (A2) is read modulo $p$.
The low degree in the first term is at most $(p-3)/2$.
If $j<p^e$ for an odd prime $p$, iterating (A1) on
the $e$ digits gives degree at most $(p^e-1)/2$ for
$P_j\bmod p$ and hence at most $(p^e-3)/2$ for $B_j\bmod p$.
Consequently, for $j\le n+2$ and
$n+2<p^e\le2n+3$, the sole possible denominator $2i+1$
divisible by $p^e$ has $i=(p^e-1)/2$, and $p$ divides $b_i$.
The remaining cost at that term is at most $p^{e-1}\le n+2$.
Thus the three values $X_n,X_{n+1},X_{n+2}$ have common
denominator dividing $d_{n+2}$ for all sufficiently large $n$.
Their absolute sizes are at most $e^{(\alpha+o(1))n}$ by
$$
   X(P)=\int_0^1\frac{P(t^2)-P(-3)}{t^2+3}\,dt                     \tag{A3}
$$
and (5).

Consequently there is a nonzero integer triple $a$ with
$\|a\|_\infty\le e^{(\sigma+o(1))n}$ such that
$$
          P_*=\sum_{j=0}^2 a_jP_{n+j},\qquad X(P_*)=0 .
$$
For example, after clearing $d_{n+2}$ let $H_*$ be the largest
absolute coefficient of this one equation. Compare the number
of triples in $[0,T]^3$ with the $6T H_*+1$ possible values,
taking $T=\lceil4\sqrt{H_*+1}\rceil$ and subtracting two triples.

Every such short nonzero triple has $Q(P_*)\ne0$ for all large
$n$. Otherwise subtract $(a_2/(n+2))R_{n+1}$ and multiply
by $n+2$. The remaining integer pair annihilates
$(Q_n,Q_{n+1})$ and has norm below $e^{(\sigma+o(1))n}$.
A nonzero pair would require $e^{(\alpha+o(1))n}$ by the gcd
bound and (5). But a multiple of $R_{n+1}$ alone cannot
annihilate $X$ unless zero. Choose the sign giving $Q(P_*)>0$.
By (A3) and $|P_j|\le1$ on $[0,1]$,
$$
            Q(P_*)\le e^{(\sigma+o(1))n}.                          \tag{A4}
$$

## 2. Local congruences

Call $p$ eligible for the moment if $p^2>2(n+2)$, $p\le n$,
$p>19$, and the indices $n-16,\ldots,n+2$ all have the same
quotient $k$ on division by $p$.
For any such index $j=kp+r$, set $\epsilon(t)=(-3t)^{(p-1)/2}$.
Then
$$
 \begin{array}{ll}
 p C_j(t)\equiv\epsilon(t)Q_r C_k(t),&
 p U_j(t)\equiv Q_r U_k(t),\\
 p^2 Z_3(C_j)\equiv\epsilon(3)Q_r Z_3(C_k),&
 p^2 Z_c(U_j)\equiv Q_r Z_c(U_k),\\
 p Z_c(P_j)\equiv P_r(c)Z_c(P_k) .                               \tag{A5}
 \end{array}
$$
Here the evaluations are at integers and the congruences are
in the rationals integral at $p$. In the $C$ sum after multiplying
by $p$ only indices $i=lp+(p-1)/2$ survive. In (A2) their
coefficient is $Q_r$ times the coefficient of $w^l$ in $B_k$
times $(-3)^{(p-1)/2}$, by the binomial expansion.
For $U$ the surviving indices of $B_j$ are $lp+p-1$, so
the last factor is $1$. For the second line use
$$
             Z_c(w^i)=\sum_{b=1}^i c^{i-b}/b .
$$
Both denominators have to be multiples of $p$, so that
the same argument applies, keeping only $b$ divisible by $p$.
In the last line, (A1) and $b$ divisible by $p$ give the
low factor $P_r(c)$ by Fermat's congruence.

Require additionally $X_k\ne0\bmod p$. This loses no primes
above $n/K$ for fixed $K$ and all sufficiently large $n$:
$k\ge1$, and $X_k<0$ by (A3), $|P_k|\le1$ on $[0,1]$ and
$Q_k>1$. From $X(P_*)=0$ the first congruence gives
$\sum_{i=0}^2 a_i Q_{n+i-kp}=0\bmod p$.
By (A1) this implies $p\mid Q(P_*)$.
All log coefficients in (4), including the individual
$b_c$ coefficients, are now $p$-integral for $P_*$.
The two rational slots have at worst a simple denominator at
$p$, by the second line of (A5).

## 3. Two independent corrections at almost all primes

Let $j=n-14,\ldots,n+1$. For $V_j$ of (6) the rational slots
in (4) are
$$
 -6 Z_3(P_j+P_{j-1}),\qquad -\sum_{c\in S}m_c Z_c(Y_j).
$$
After multiplying both by $p$, their reductions are the
values on these 16 consecutive indices of
$$
 \begin{split}
 -6 Z_3(P_k)(P_r(3)+P_{r-1}(3)),\\
 -\sum_{c\in S}m_c Z_c(P_k)
  (P_{r+1}(c)-P_r(c)-P_{r-1}(c)+P_{r-2}(c)),                      \tag{A6}
 \end{split}
$$
where $r=j-kp$. For fixed $k\ge1$ and each $c\in S\cup\{3\}$,
$Z_c(P_k)\ne0$ over $\mathbb Q$. In fact $|P_k(c)|>1$ by
the integral formula in §3 of the proof, and $w-c$ has constant
sign on the integration segment. We may therefore require these
factors to be units at $p$, again losing no primes above $n/K$
for fixed $K$ and all large $n$.

Here is the rank argument for (A6). For each of the eight points
$c$ take two indeterminates in place of $P_r(c),P_{r-1}(c)$ at
the starting $r=n-14-kp$. Generate one backward and sixteen
forward terms by the Legendre recurrence, treating $r$ as a
variable. At each of the sixteen consecutive indices form the
sum over the points of the corresponding two-term or four-term
expression in parentheses in (A6), with the two-term expression
at $3$. This gives a square matrix over $\mathbb Q(r)$.

Its determinant is nonzero. At $r\to+\infty$ each recurrence
tends to the constant recurrence with distinct roots
$\lambda_c,\lambda_c^{-1}$. All sixteen roots are distinct,
since their paired sums are $2(1-2c)$, and none is $1$ or
$-1$. In a basis of geometric solutions the limiting determinant
is Vandermonde times nonzero factors $1+x^{-1}$ or
$x-1-x^{-1}+x^{-2}$ at those roots $x$.
We may exclude the prime divisors of the finitely many nonzero
integer polynomial factors needed to specialize this matrix
and its inverse at $n-14$. Their total log weight is $O(\log n)$.
For all other eligible primes the specialization at
$n-14-kp$ is invertible modulo $p$.

A dependence between the two rows of (A6) would now make all
sixteen starting values zero after scaling the pair at $3$
by the first multiplier times $-6Z_3(P_k)$ and each other pair
by the second multiplier times $-m_c Z_c(P_k)$.
No original pair vanishes in both positions, by the backward
recurrence to $P_0=1$. Thus the two rows have rank two.

## 4. Clearing and freedom to round

Call primes meeting all requirements in §§2–3 good and put
$M=\prod_{p\ {\rm good}}p$. Then
$$
    \log M=n+o(n),\qquad
    \log Q(P_*)\ge n-o(n).                                         \tag{A7}
$$
Indeed the crossing of a multiple of $p$ among the nineteen
indices costs at most $O(\log n)$ in log weight. For each fixed
$K$ all other exclusions above $n/K$ also cost $O_K(\log n)$
for sufficiently large $n$. Send $K$ to infinity after $n$.

For $P_*$ the denominators in (4) divide $d_{n+2}^2$,
by the digit argument for all prime powers in §1. For each
$V_j$, just $d_{n+2}$
suffices by (6)–(7). Hence
$$
               L_*=(d_{n+2}/M)^2=e^{o(n)}
$$
clears the parts away from the good primes for every row.
At every good prime use (A6) to cancel the two rational slots
of $P_*$ simultaneously after multiplication by $p$.
The integer log coefficients of the $V_j$ cannot spoil the other
cancellations. By the Chinese remainder theorem we obtain sixteen
residue classes $t_j\bmod M$. Every representative gives integral
log and rational coordinates in (4) for
$$
             P=L_*\left(P_*+\sum_{j=n-14}^{n+1} t_j V_j\right).      \tag{A8}
$$
The integer $Q(P)=L_* Q(P_*)$ is independent of the representatives,
$X(P)=0$, and (A4) and (A7) give the two claimed bounds on $q$.
