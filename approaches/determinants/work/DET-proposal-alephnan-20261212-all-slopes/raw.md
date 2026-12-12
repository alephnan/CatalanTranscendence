# Clearing by vanishing on all unfiltered columns

**Proved here.** In the [design of the main proof](proof.md), with
$\kappa$ any fixed nonzero rational number, let $D_N^{\rm raw}$ be
a common positive integer multiplier clearing all coefficients of
all permitted minors of [(R1)](rank.md). We can choose it with
$$
 \limsup_{N\to\infty}\frac{\log D_N^{\rm raw}}{n^2}
 \le \frac{2\cdot63\cdot83-1197612833/360360+2151\log 2}{3969}
 < 2.17323776 .                                                     \tag{U1}
$$
This suffices for the irrationality argument with decay $2.17577333$.
We use [the local formulas](digits.md) and §§1–2 of
[the common clearing proof](arithmetic.md), including (A2).
We give the rest of the calculation here. In particular it is
independent of the estimates (A4) and (A5).

## 1. Row combinations at a prime

Let $N$ be a positive integer and take
$$
 n=63N,\quad b=9N,\quad q=2N,\quad A=B=18N,\quad
 L=74N,\quad H=83N,\quad \ell=8N .
$$
Fix an integer $x$. For an odd prime $2\sqrt H<p\le H$ outside
the denominator of $\kappa$, multiply every moment column by $p^2$
and retain the contact columns. The entire matrix is then integral
at $p$. Write $\nu$ for a lower bound on its corank modulo $p$
after the column differences. We now give three such bounds when
$p>10N$.

Set $s=(p-1)/2$ and $\ell'=\min(\ell,s)$. In the row space over
$\mathbb F_p$ restrict the pole order in the first component to
at most $\ell'$. This means taking
$$
 P=t^A(1-t)^{6N}(1+t)^{-\ell'}R(t),\qquad \deg R<59N+\ell'.
$$
Indeed putting this over the original denominator multiplies $R$
by $(1+t)^{\ell-\ell'}$, giving degree $<67N$. Keep the second
component $D=t^A(1-t)^{6N}S(t)$, $\deg S<59N$, unrestricted.
For this part of the row space the reduction [(10)](digits.md)
applies even if $p\le2\ell$. Its proof uses $p>2\ell$ only
to ensure that all the principal parts being evaluated have
orders at most $s$, and this holds here. The polynomial parts
still have degree $<H$. One can lift $R,S$ to integer polynomials
in these formulas before applying (10).

Equivalently $Q=t(1-t^2)^sP$ and $D$ range over the pairs of
polynomials specified by
$$
 \begin{aligned}
 \operatorname{supp} Q&\subset[A+1,H+p),&
 (1-t)^{s+6N}(1+t)^{(s-8N)_+}&\mid Q,\\
 \operatorname{supp} D&\subset[A,H),&
 (1-t)^{6N}&\mid D .
 \end{aligned}
$$
Here $v_+=\max(v,0)$. Division by the displayed factors and the
powers of $t$ recovers $R,S$ with the stated degree bounds, since
$2s=p-1$. The pair determines the coefficients in the original
row basis injectively.

Temporarily start $Q$ at $A$ and postpone the endpoint divisibilities.
For $0\le a<p$ write $Q_a,D_a$ for the components in
$Q=\sum_a t^a Q_a(t^p)$ and likewise for $D$. For an interval
$I$ let $n_a(I)$ count its integers congruent to $a$ modulo $p$.
There are $n_a([A,H))+1$ coefficients of $Q_a$ and
$n_a([A,H))$ of $D_a$. Set **both** right sides in (10) to zero
at every label $pJ+a\in[b,L)$. This imposes at most
$2n_a([b,L))$ equations on these coefficients alone. Use the
right sides simply as linear expressions until all conditions
on $Q,D$ have been restored.

Choose one $k'\in\{0,1,2\}$ for all residues. For $k'\ge1$ also
impose $Q_a(1)=0$, and for $k'=2$ impose $D_a(1)=0$ as well.
The space of local solutions therefore has dimension at least
$$
 (1+2d_a-k')_+,\qquad d_a=n_a([A,H))-n_a([b,L)).
$$
These local spaces can be chosen independently. For a component
whose evaluation at one vanishes on every residue, the recombined
polynomial is divisible by $1-t^p=(1-t)^p$. Impose the rest
of the endpoint conditions by Taylor coefficients, and remove
the coefficient of $t^A$ from $Q$ by one additional equation.
Every resulting combination annihilates the unfiltered columns
modulo $p$, hence also the filtered ones. This proves
$$
 \begin{aligned}
 \nu\ \ge\ &\sum_{a=0}^{p-1}(1+2d_a-k')_+
  -(s+6N-p{\bf1}_{k'\ge1})_+\\
 &-(6N-p{\bf1}_{k'=2})_+-(s-8N)_+-1.                         \tag{U2}
 \end{aligned}
$$
The first order charge can be positive even for $k'=2$ when
$10N<p<12N$.

## 2. Two intervals of equal length

In $d_a$ the common interval $[18N,74N)$ cancels. What remains
is the incidence of $[74N,83N)$ minus that of $[9N,18N)$.
Each projects to an interval of length $9N<p$ on the circle
of residues, and their starts differ by $65N$. Thus $d_a$
takes values in $\{-1,0,1\}$. Each nonzero value occurs
$$
 m=\min\{9N,p-9N,\operatorname{dist}(65N,p\mathbb Z)\}
$$
times. Indeed the two counts agree by equal length. If the length
is greater than $p/2$, take both complements, interchanging
the signs. For the shorter length the overlap is that length
minus the circular distance, clipped below at zero.

Consequently the three sums in (U2) are $p+m,2m,m$ in order.
In units of $N$ put $z=p/N$ and
$$
 w=\min\{9,z-9,\operatorname{dist}(65,z\mathbb Z)\},\qquad
 u=(6-z/2)_+,\qquad v=(z/2-8)_+ .
$$
Dividing (U2) by $N$ and using $s/N=z/2+O(1/N)$ gives the
following three bounds up to $O(1/N)$ uniformly for $10<z\le83$,
$$
                   z/2+w-12-v,\qquad 2w-6-u-v,\qquad w-u-v.       \tag{U3}
$$

## 3. Integrated multiplier

Let $a(z),c(z)$ be the bounds of §2 of [arithmetic.md](arithmetic.md)
for $\nu$ and the extra saving $c$ in (A2), divided by $N$.
Use zero for both when $z\le16$. For $z>10$ let $F(z)$ be $c(z)$
plus the maximum of $a(z)$ and the three expressions (U3).
Take $F=0$ when $z\le10$. In (A2) we may use the stronger corank
bound with the same extra saving $c$, since the count of columns
divisible by $p^2$ there does not require a particular source
for the corank. For every permitted minor the loss in powers of
$p$ is therefore at most $N(126-F(z))+O(1)$, uniformly in $x$.

The [exact replay](raw.py) gives
$$
                  \int_{10}^{83} F(z)\,dz = \frac{1197612833}{360360}.
$$
To check the integration, use the following subdivision of
$[10,83]$.

* For the pair and central bounds, the changes of affine formula
  occur among $67/2,37,83/2,85/2,56,65,74$, by substituting the
  parameters in §2 of the common clearing proof. The pair bound
  is zero through $67/2$.
* Include $12,16$ for $u,v$. For $w$, include all crossings among
  $9,z-9$ and both signs of $65-iz$ for $0\le i\le7$. These
  include all changes of nearest multiple, since $65/z\le6.5$.

The four alternatives for $F$ are continuous and affine on each
resulting closed piece. The script recovers their lines from
endpoint values, subdivides at all crossings inside the piece
and integrates the maximum by the midpoint rule. It also checks
the three local sums directly for $N=1,2,4$ at all odd moduli
in $10N<p\le83N$, without requiring primality for these counts.
Run `python3 -B raw.py` with assertions enabled.

For large $N$ the finitely many odd primes in the denominator
of $\kappa$ lie below $2\sqrt H$. By the [prime number theorem,
DLMF (25.16.1) and (25.16.3)](https://dlmf.nist.gov/25.16.i),
$\sum_{p\le X}\log p=X+o(X)$, since the higher prime powers
contribute $O(\sqrt X\log X)$. Differencing and approximation
by step functions on $[0,83]$ now yield an odd-prime log cost
at most $(2\cdot63\cdot83-\int F+o(1))N^2$, including the
small primes by §1 of the common clearing proof. The $O(1)$
errors and rounding up to integer exponents cost $O(N)$ in
the log. Multiply the corresponding prime powers, including
the dyadic cost $(2151\log 2+o(1))N^2$ of [(5)](digits.md).
This clears the values at all integers. Each polynomial has
degree at most $n$, so multiplying also by $n!$ clears its
coefficients by finite differences in the binomial basis.
This last factor costs $o(n^2)$ in the log. Since $n^2=3969N^2$
we obtain (U1). The script bounds $\log 2=2\operatorname{atanh}(1/3)$
from above by the series through degree 23 and a geometric tail
starting at degree 25.
