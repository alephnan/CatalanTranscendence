# Exact odd divisor after separate linear restrictions

We prove [Theorem 2](proof.md). Keep $b=(p-1)/2$ and the
residue notation of [the Smith proof](smith.md).

## 1. Local minima

Use $p$-integral rational vectors satisfying (4) at just this
odd prime, with the same rational subspaces. Any such pair
can be multiplied on each side by integers prime to $p$ to
clear all denominators of the displayed vectors. Hence the
minimum valuation of $u^t v$ locally equals its global minimum
at $p$. This argument works also if powers of two are allowed
in denominators, measuring the odd gcd by the local minima.

We use the following elementary observation. If a family of
allowed local vectors depends linearly on $m$ free integral
parameters, imposing an extra rational subspace of codimension
$c$ leaves a space of parameter reductions of dimension at
least $m-c$ over $\mathbb F_p$. Indeed the pullback equations
have rational rank at most $c$. Clear denominators and diagonalize
over $\mathbb Z_{(p)}$ by choosing entries of minimum valuation
and clearing. The unused parameters are free even on reduction.
Thus an integral bilinear pairing of the parameters loses
at most the sum of the two codimensions in its rank modulo $p$.
This holds after factoring off any established common power
of $p$.

In particular the unrestricted integer pairings in (4) are
not all zero for large $n$, since the two rational dimensions
sum to more than $n$ and one can scale to meet integrality.
If $p^a$ clears $M$ at $p$, we can take $v,u$ each $p^a$
times integral vectors in their prescribed subspaces.
The pairing after removing $p^{2a}$ still has positive rank
for large $n$, uniformly in $p$. This bounds the minimum
between zero and $2a$ without any height input.

## 2. Small and middle bands

For $\epsilon n\le p\le2n/3$ and $n$ sufficiently large
depending on $\epsilon>0$, $p^2 M$ and its transpose are
invertible on reduction. Thus (4) forces
$v,u\in p^2\mathbb Z_{(p)}^n$, and this alone suffices for
local integrality. The minimum valuation is exactly four.

Take $2n/3<p<n$. For the first input put $x=v$ and for
the second put $x=H_1^{-1}u$. Both $x$ are integral at $p$.
In the second case the high components already lie in
$p\mathbb Z_{(p)}$. In either case $H_0x$ and $H_0 D x$ are
integral on the low rows and have valuation at least $-1$
on the high rows. In the second case they are integral
everywhere by transposition and diagonality of $H_1$.
The leading high block times $p^3$ forces every high
component of $x$ to be divisible by $p$. Next the leading
paired low blocks times $p^2$ force both components of each
low pair to be divisible by $p$.

The singleton vector $x_A$ reduces into the kernel of (8).
Indeed the elimination in §2 of the Smith proof changes
the low right side by integral terms since the high multipliers
in the $H_0$ elimination are divisible by $p$. Clearing the
paired labels preserves this integrality. The resulting
system on the original singleton variables gives (8)
after multiplication by $p$. The same holds for $D x$.
When $k\ge2$ the kernel has dimension at most one, and any
nonzero vector in it has two nonzero coordinates at distinct
labels. Such a vector cannot be an eigenvector of the reduced
diagonal. Hence $x_A\equiv0$ as well.

Now $x\equiv0$ everywhere, so the high equations force
$x_s\equiv0\bmod p^2$ at high $s$. In the second input
multiplication by $H_1$ costs one power on those labels.
It follows that **both $u$ and $v$ are divisible by $p$**.
The exception $k=1$ concerns at most one prime for each $n$.

For sharpness let $k$ grow at least as fast as a fixed positive
multiple of $n$. Take $v$ to be $p$ times an arbitrary vector
supported on $A$. This is allowed before the subspace
restriction. The high outputs of $H_0$ have poles at most one
there and all low outputs are integral, also with $Dv$.
On the opposite side take any $p$-integral vector $y$ on $A$
with $\sum_{r\in A} y_r=0$. Define
$$
 x_r=p y_r\ \ (r\in A),\qquad
 x_s=\frac{p^2}{4}\sum_{r\in A}\frac{y_r}{s-r}\ \ (s\in B),\qquad
 u=H_1x,                                                            \tag{11}
$$
with remaining entries zero. Then $u$ and the low rows of
$H_0 x$ and $H_0 D x$ are integral. On a high row $s$
the possible pole of order one in $H_0 x$ cancels by
$K_1=(-4)$ and the high to low coupling in §2 of the
Smith proof. For $H_0 D x$ subtract $s$ times this equation.
The extra pole vanishes since $\sum y_r=0$.
After removal of $p^2$ the pairing of the two parameter
spaces reduces to the ordinary diagonal pairing with nonzero
weights $4/c_r$ on the singleton labels and the one sum
condition on $y$. Its rank is $k-1$. Hence the minimum
remains two after the two codimension losses of $o(n)$.

## 3. Large primes

Take $n<p<2n-1$. Here $A=[0,b]$ and $B=[b+1,n-1]$.
Set $h=|B|$ and $d=p-n=b-h$. Suppose $d$ is at least a fixed
positive multiple of $n$. For any polynomial $Q$ of degree
below $d$ with $p$-integral rational coefficients define
$$
  z_r(Q)=\frac{L_B(r)Q(r)}{L_A'(r)}\quad (r\in A),\qquad
  L_E(Z)=\prod_{j\in E}(Z-j),\qquad z_s(Q)=0\quad(s\in B).
$$
By partial fractions,
$$
   \sum_{r\in A}\frac{z_r(Q)}{Z-r}
       =\frac{L_B(Z)Q(Z)}{L_A(Z)}=O(Z^{-2})\quad (Z\to\infty).
$$
In particular the vector sums to zero and the left side
vanishes at every $s\in B$. The same vanishing holds for
$Dz(Q)$ by the zero sum. In the high rows of $H_0 z(Q)$
the terms involving the high value $T_s$ therefore vanish
exactly, leaving only integral low values divided by units.
The same holds for $H_0 D z(Q)$, and all the low rows
are integral directly. Thus we can take
$v=z(Q)$ and $u=H_1 z(Q_1)$ with two independent polynomial
parameters.

On low $r$ the congruence $c_r\equiv(-1)^r\binom br$
gives $c_r L_A'(r)\equiv(-1)^b b!$. Hence, up to a unit
scalar in the field, the reduced pairing is
$$
 \sum_{j=0}^b
       \frac{(-1)^j(j+1)_h^2}{j!(b-j)!}\,Q(b-j)Q_1(b-j).
$$
Here $j=b-r$ and $L_B(r)^2=(j+1)_h^2$.
This is case II of [the shift lemma (9)](smith.md) with
$k=d$. It has rank at least $d-1$, so the imposed rational
subspaces still permit a unit pairing at $p$.

## 4. Summation

For fixed $\epsilon>0$ the local minima are eventually
four on $[\epsilon n,2n/3]$, two on
$[(2/3+\epsilon)n,n)$ and zero on
$[(1+\epsilon)n,2n-1)$. The constants in the dimension
test are uniform there. In the omitted strips between
$\sqrt{2n}$ and $2n$ the crude bound in §1 is $O(1)$.
Above $2n$ it is zero. The [entry estimates](local.md)
give cost $o(n)$ for primes below $\sqrt{2n}$.
Apply the prime number theorem as in the main proof and
let $\epsilon$ decrease to zero. This gives
$$
           \lim \frac{\log g_n}{n}
                    =4\cdot\frac23+2\cdot\frac13=\frac{10}{3}.
$$
The common odd divisor of all coordinates of either input
has log rate $5/3$ by the same lower bounds at each prime.
Indeed their two coordinate gcds multiply to a divisor of
$g_n$, so the two lower rates force equality for both.

In particular every $u^t O v$ with an integral matrix $O$
has the product of these two coordinate gcds as a divisor
at odd primes. If a family of such tests includes $O=I_n$,
the joint odd gcd has the same rate $10/3$ by (5).
