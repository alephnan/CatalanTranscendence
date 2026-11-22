# A quadratic test from the beta series

## Construction at an interior point

Define $F(z)=\sum_{j\ge0}(-1)^j z^j/(2j+1)^2$ near zero. Its integral $\int_0^1(-\log t)/(1+zt^2)\,dt$ gives $F(1)=G$. Set $z=w/(1-w)$ and $f(w)=F(z)$. Then $f(1/2)=G$, and for $|w|<1$,
$$
 f(w)=(1-w)\sum_{k\ge0} I_k w^k,\qquad
 I_k=\int_0^1(-\log t)(1-t^2)^k\,dt
     =\sum_{j=0}^k\frac{(-1)^j\binom kj}{(2j+1)^2}.
$$
The geometric series in $w(1-t^2)$ is dominated on every compact subdisk. The rational Taylor coefficients provide the input to the calculation. The original enclosure uses these same integrals at $w=1/2$. [ENC-0001](../../../enclosures/README.md)

For each $1\le n\le6$ we find a nonzero triple $A,B,C\in\mathbb Q[w]$, each of degree at most $n$, such that
$$
 A(w)+B(w)f(w)+C(w)f(w)^2=O(w^{3n+2})\qquad(w\to0).
$$
The system has $3n+3$ unknown coefficients and $3n+2$ homogeneous equations. In these six cases the kernel has dimension one and the displayed order is exact. Evaluate $A,B,C$ at $1/2$, clear denominators, divide by the gcd of all coefficients and choose the positive leading coefficient. This gives $P_n(X)$ in ascending powers of $X$. A high order at $w=0$ alone supplies no estimate on the primitive integer value $P_n(G)$.

## Exact finite results

Let $S_n=\|P_n\|_1|P_n(G)|$. The table gives closed dyadic bounds by their exponents. For example, the first entry in the last column means $2^{37}\le S_1\le2^{38}$. The certificate records each primitive triple, its degree, height, coefficient norm, and signed rational enclosure. All six signs are resolved. [Full certificate](certificate.txt) · [Replay](replay.py)

| $n$ | Vanishing order | Sign of $P_n(G)$ | Bounds on $\log_2\lvert P_n(G)\rvert$ | Bounds on $\log_2 S_n$ |
| ---: | ---: | :---: | :---: | :---: |
| 1 | 5 | $+$ | $[8,9]$ | $[37,38]$ |
| 2 | 8 | $-$ | $[58,59]$ | $[144,145]$ |
| 3 | 11 | $-$ | $[135,136]$ | $[308,309]$ |
| 4 | 14 | $+$ | $[247,248]$ | $[540,541]$ |
| 5 | 17 | $+$ | $[378,379]$ | $[813,814]$ |
| 6 | 20 | $-$ | $[555,556]$ | $[1174,1175]$ |

For $n=1$, the primitive polynomial is $115307527-172089454X+50442552X^2$. The analytic cancellation survives in its value relative to its coefficients. Its absolute value at $G$ already exceeds $250$. To exclude a hypothetical quadratic $G$, the fixed-degree resultant criterion needs an infinite family with $P_n(G)\ne0$ and $S_n\to0$. These six values give a finite failure of this test. Its asymptotic behavior remains open. [DET-0001](../../../determinants/README.md)

## What a change of variable can achieve

**Proved here for every $n\ge0$.** Solving the same type-I problem in $1,F(z),F(z)^2$ at $z=0$ and evaluating at $z=1$ gives exactly the same set of primitive polynomials. For any coefficient polynomial $A$ of degree at most $n$, send it to
$$
 A^\sharp(z)=(1+z)^n A\!\left(z/(1+z)\right).
$$
The inverse sends $D$ to $(1-w)^nD(w/(1-w))$. Apply the map to all three coefficients. The substitution has order one at the origin and its clearing factor is a unit there, so it preserves the vanishing order of the full remainder. At $z=1$ the three entries all acquire the same factor $2^n$. This also preserves a zero specialization if one occurs. Primitive normalization removes the common factor in each nonzero triple. The calculation works for arbitrary kernel dimension. It explains why moving the point of evaluation inside the disk of convergence supplies no improvement by itself in this family.

A separate author check used the full coefficient matrix in the original variable $z$. Clearing each row gives an integer matrix with one more column than rows. Its alternating maximal minors form a kernel vector. Evaluating at $z=1$ amounts to summing each of the three blocks of that vector. Fraction-free elimination followed by primitive normalization reproduced all six triples. This computation cross-checks the linear solver used in the replay.

## A tractable question about the integer coefficients

Let $n\ge1$, $L=3n+1$ and let $p$ be a prime with $L+1<p\le2L+1$. The Padé equations use Taylor coefficients only through order $L$. Put $m=(p-1)/2$ and $U=(-1)^m(w/(1-w))^m$ as a truncated series modulo $w^{L+1}$. Set $R_p=\mathbb Z_{(p)}[w]/(w^{L+1})$, where $\mathbb Z_{(p)}$ consists of rationals with denominator coprime to $p$.

**Proved here.** In the truncated series ring over $\mathbb Q$, there is a $V\in R_p$ with
$$
 f=V+p^{-2}U,\qquad
 p^2 f^2\equiv 2UV\pmod{p^2R_p}.
$$
Among the odd integers $2j+1$ with $0\le j\le L$, only $2m+1=p$ is divisible by $p$. Remove exactly that summand from $F(w/(1-w))$ to obtain $V$. Also $2m=p-1>L$, so $U^2=0$ at this truncation. Squaring proves the congruence. The replay verifies the coefficient identities at every eligible prime for each of the six tested indices.

The first remaining calculation is to carry these congruences through the maximal minors of the Padé coefficient matrix and the gcd of the **three specialized coefficients**. A large denominator of one matrix entry can disappear in that gcd. Comparing the surviving primitive height with a remainder estimate at $w=1/2$ would decide whether the resultant test is viable here. A proof that $\liminf S_n>0$ would retire this family. A subsequence with $S_n\to0$ and nonzero evaluations would exclude exact degree two. The formal symmetric-square description in the [research note](research.md) leaves this quantitative question open.

The [prime-factor continuation](prime-factors.md) carries this calculation through specialization, tests the criterion through $n=24$ and identifies the remaining height contribution.
