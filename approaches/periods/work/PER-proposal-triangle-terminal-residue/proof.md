# A uniform obstruction for weighted triangle Hankel determinants

Let $\Delta=\{x,y\ge0:x+y\le1\}$ and $t=(2xy)^2$. Let $\mu$ be the
pushforward of $dx\,dy/(1-x^2-y^2)$ on $\Delta$ under $t$; it is
supported on $[0,1/4]$. Let $\nu$ be the arcsine probability measure on
$[0,1]$. The positive moments of $\mu$ are the evaluations at
$G=L(2,\chi_{-4})$ of the same affine rational forms
$L_m(X)=a_m+b_mX$ as in
[the predecessor proof, equation (4)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md).
The numbers $b_m$ are the moments of $\nu$. For integers $n\ge1$, $h,k\ge0$ define
$$
 \begin{aligned}
 L_m^{(k)}(X)&=\sum_{j=0}^k(-1)^j\binom{k}{j}L_{m+j}(X),\\
 D(X)&=\det[L_{h+i+j}^{(k)}(X)]_{0\le i,j<n},\qquad
 B_n(h,k)=[X^n]D,\\
 M(X)&=D(X)/B_n(h,k),\qquad P(X)=A M(X).
 \end{aligned}
$$
Here $P$ is the primitive integer form with positive leading coefficient
$A$. At $G$ and in the coefficient of $X$ of the pencil the moment
matrices are Gram matrices for $t^h(1-t)^k\mu$ and $t^h(1-t)^k\nu$.
Both are positive definite: the square of a nonzero polynomial cannot
vanish on an interval of positive density. Therefore $\deg P=n$, $P(G)>0$,
and $A$ is the least common positive denominator of the coefficients of
the monic $M$. A common prime dividing all coefficients after that
clearing would also divide the leading coefficient and contradict minimality.

**Theorem.** For every sequence of nonnegative integers $h=h_n,k=k_n$
with $\limsup_{n\to\infty} k_n/n\le1$, without any restriction on $h_n/n$,
$$
 \liminf_{n\to\infty}\frac{\log(P(G)\|P\|_1)}{n^2}\ \ge\ \frac3{1000}>0.
 \tag{1}
$$
If $k=o(n)$ this lower bound strengthens to
$$
 C_0=6-3\log4-\tfrac38(\log4)^2>1.12.
 \tag{2}
$$
The result concerns the triangle pencil and the coefficient-norm
criterion only. In particular, it gives no lower bound at a specified
hypothetical conjugate of $G$.

## 1. Local arithmetic after primitive normalization

Write $d=h+k$. Fix a prime $p\ge7$ with
$$
 d+n<p<2h,\qquad r=\min(n,p-d-n+1),\quad s=n-r,\quad
 \tau=\max(0,\min(r,\lfloor3p/4\rfloor-d-r+2)).
 \tag{3}
$$
Then $p/2<h<p$, $k+n<p/2$, and $n<p/2$. Every raw moment
index in the weighted pencil is at most $d+2n-2<p+n<3p/2$.
Use $u_m=a_m/b_m$ and $\epsilon=\chi_{-4}(p)$ as in
[the terminal-residue proof](residue.md).
We claim the monic integral reduction
$$
 \Phi(Y)=p^{2n}M(Y/p^2)\in\mathbb Z_{(p)}[Y],\qquad
 (Y-\epsilon)^\tau(Y-5\epsilon/6)^s\mid\overline{\Phi(Y)}
 \quad\text{in }\mathbb F_p[Y].
 \tag{4}
$$

First, the beta product in
[the predecessor, equation (5)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
has the form
$$
 B_n(h,k)=b_*^n\prod_{j=0}^{n-1}
  \frac{j!(h+1/2)_j(k+1/2)_j}{(d+1)_{n+j-1}},
 \qquad
 b_*=\frac{(1/2)_h(1/2)_k}{d!}.
$$
Here $(z)_j$ denotes the rising factorial and empty products equal one.
The mass $b_*$ has $p$-valuation one: only $(1/2)_h$ has a factor
divisible by $p$, and it has exactly one. All numerator factors in
the product are units; the odd factors of $(h+1/2)_j$ are between
$p$ and $2p$, and those of $(k+1/2)_j$ are below $p$. A denominator
product has one factor of $p$ if $j\ge p-d-n+1$, and none otherwise.
Its largest factor is less than $3p/2$. Thus $v_p(B_n(h,k))=n-s=r$.

Now scale each raw affine entry to $b_mY+p^2a_m=b_m(Y+p^2u_m)$,
then take the same $k$th alternating differences as before.
These entries are $p$-integral by the first part of (2) in
[the residue proof](residue.md). When $h\le m<p$ the coefficient
$b_m=4^{-m}\binom{2m}{m}$ has $v_p(b_m)=1$. In each of the first $r$
rows the largest raw index is at most
$d+(r-1)+(n-1)\le p-1$. Divide those rows by $p$. The resulting
matrix $W'(Y)$ is integral and $\Phi(Y)=\det W'(Y)/(B_n(h,k)/p^r)$.
The denominator is a unit, so the reduction is monic of degree $n$.

In the split into $r$ and $s$ rows and columns, the lower left block of
$W'$ vanishes modulo $p$: its raw indices satisfy the same upper bound
$p-1$ and those rows were not divided. In the upper left $r$ by $r$
block, the first $\tau$ rows have largest raw index at most
$\lfloor3p/4\rfloor$. Every raw index in those rows is at least
$h\ge(p+1)/2$, so every raw term there has the residue factor
$Y-\epsilon$ even after row division. Taking the alternating
differences preserves this factor. The block determinant contains
$(Y-\epsilon)^\tau$.

If $s>0$, write indices of the lower right block starting at zero.
The largest raw index on its anti-diagonal is
$d+2r+s-1=p$. Before the anti-diagonal, every raw contribution is
divisible by $p$. On it, only the last shift of the difference survives
with coefficient $(-1)^k b_p$, a unit since $v_p(b_p)=0$. The terminal
congruence makes each anti-diagonal entry a unit times $Y-5\epsilon/6$.
Reverse the columns to see that the determinant of this block is a
unit times $(Y-5\epsilon/6)^s$. If $s=0$ this factor is one. Multiplying
the diagonal block determinants proves (4), regardless of any
unknown finite-field rank away from these factors.

Both roots are nonzero; in fact they are distinct because $p$ is not
2 or 3. The order at $Y=0$ of the monic reduction is at most $n-s-\tau$.
Consequently, for $M=\sum_{j=0}^n c_j X^j$, some $j\le n-s-\tau$ has
$v_p(p^{2(n-j)}c_j)=0$. We obtain the primitive bound
$$
                           v_p(A)\ \ge\ 2(s+\tau).           \tag{5}
$$
If $\tau=n$, the bound is an equality: all coefficients of the scaled
monic polynomial are integral, and its constant coefficient is a unit
because the reduction is $(Y-\epsilon)^n$.

## 2. Sum two disjoint prime strips at finite slopes

Suppose $h/n\to\alpha$, $k/n\to\kappa$ with finite nonnegative limits.
Let $L=\log 4$. The prior exact valuations for $p>4(n+d)$
([predecessor equations (1), (6)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md))
contribute $2n^2+o(n^2)$ to $\log A$ at all such slopes. The two strips
below lie at $p<2h$ and so are disjoint from that contribution.

1. In the **terminal strip** $d+n<p<\min(2h,d+2n)$, keep just $2s$
   from (5). The rate of the forced prime product is
   $2\int_{\alpha+\kappa+1}^{\min(2\alpha,\alpha+\kappa+2)}
        (\alpha+\kappa+2-x)\,dx$ when the interval is nonempty.
   With $w=\max(0,\min(1,\alpha-\kappa-1))$ this is
   $T=2w-w^2$. It depends only on the nonzero terminal residue.
2. In the **plateau-only strip**
   $\max(d+2n,4(d+n)/3)<p<2h$ we have $r=n$, $s=0$.
   When $a=\alpha-2\kappa>2$, the limiting lower endpoint is
   $4(\alpha+\kappa+1)/3\ge\alpha+\kappa+2$. The forced-prime rate is
   the integral of $2\min(1,3x/4-\alpha-\kappa-1)$ up to $2\alpha$.
   Its value is
   $$
       W(a)=
       \begin{cases}
           0,& a\le2,\\
           (a-2)^2/3,&2\le a\le4,\\
           4(a-3)/3,&a\ge4.
       \end{cases}                                        \tag{6}
   $$
   Indeed the increasing line starts at zero, reaches $(a-2)/2$
   at the right endpoint before clipping, and has slope $3/4$.
   Clip at one and integrate the linear and constant pieces.
   At $a=2$ we need only the zero bound, so moving endpoints at
   this boundary pose no additional hypothesis.

We use the ordinary prime number theorem in the form
$\vartheta(x)=\sum_{p\le x}\log p=x+o(x)$, so
$n^{-1}\sum_{un<p\le vn}\log p\to v-u$ at fixed positive endpoints.
Step-function approximation gives the integrals of these bounded
piecewise linear functions. Changing a scaled endpoint by $o(1)$
changes the normalized prime logarithm mass by $o(1)$, by sandwiching
with fixed intervals. Floor/ceiling and strict-endpoint errors cost
$o(n^2)$ in the sums; the row-count rounding contributes at most
$O(\vartheta(Cn))$ with $C$ fixed. Thus
$$
                    \liminf n^{-2}\log A\ge 2+T+W(a).      \tag{7}
$$

For the sharper rate when $\kappa=0$, keep the terminal strip's
$\tau$ as well as $s$. For $x\le4$ the normalized sum of the row counts
is $\min(1,\alpha+3-5x/4)$ in that strip. For $x\ge4$ the plateau
count is zero and $s/n$ tends to $\alpha+2-x$. Integrating twice this
piecewise-linear function yields
$$
 T_0(\alpha)=
 \begin{cases}
  0,&0\le\alpha\le1,\\
  2(\alpha-1),&1\le\alpha\le4/3,\\
  2(\alpha-1)-(6\alpha-8)^2/20,&4/3\le\alpha\le2,\\
  1+(3-\alpha)^2/5,&2\le\alpha\le3,\\
  1,&\alpha\ge3.
 \end{cases}                                               \tag{8}
$$
For the middle pieces the first kink is at $x=4(\alpha+2)/5$.
On $[4/3,2]$ the loss from the constant integrand is a triangle of
doubled area $(6\alpha-8)^2/20$. For $2\le\alpha\le3$, split the
strip at $x=4$; the upper portion adds $(\alpha-2)^2$, and the
portion below 4 adds $2(3-\alpha)-4(3-\alpha)^2/5$.
All pieces agree at the endpoints. In particular primes
$4n<p<h+2n$ must not be discarded: for $h\sim3n$ they supply all
of the terminal rate. The proof is valid when $k=o(n)$ as well as
when $k=0$, since the limiting endpoints and the normalized row
counts in the integrals are the same.

## 3. A same-family analytic lower bound

Let $\tilde\mu$ be the image of $\mu$ under $z=4t$. The change of
variables and density lower bound in
[the predecessor, §4 and equation (8)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
give $\tilde\mu\ge(1-z)\nu/2$. Since $(1-z/4)^k\ge(3/4)^k$,
Gram comparison for positive definite matrices gives the exact bound
$$
 M(G)\ge 4^{-n(n-1+h)}2^{-n}(3/4)^{nk}
                     \frac{B_n(h,1)}{B_n(h,k)}.             \tag{9}
$$
If $h,k=O(n)$ the one-step ratio $B_n(h,1)/B_n(h,0)$ has logarithm
$O(n)$, by the exact ratio in predecessor equation (5).
For $k\ge1$, the remaining beta ratio $B_n(h,0)/B_n(h,k)$ is
the product over $0\le j<k$, $0\le i<n$ of
$1+(h+n-1/2)/(j+i+1/2)$. The function
$u\mapsto\log(1+C/u)$ is convex when $C>0$,
as seen by differentiating twice. Jensen's inequality at the mean
denominator $(k+n-1)/2$ therefore gives
$$
 \liminf \frac{\log M(G)}{n^2}\ge -(1+\alpha)L+\eta,\qquad
 \eta=\kappa\log\rho,\qquad
 \rho=\tfrac34\left(1+\frac{2(1+\alpha)}{1+\kappa}\right).  \tag{10}
$$
When $\kappa=0$ the extra term is zero; (9) and the exact one-step
comparison also give the inequality at indices with $k=0$.
Since $P(G)=A M(G)$ and $\|P\|_1\ge A$, (7) and (10) give the
**lower**, not upper, quadratic score rate
$$
          4+2\big(T+W(\alpha-2\kappa)\big)-(1+\alpha)L+\eta. \tag{11}
$$
All coefficients and estimates refer to the same $P$.

## 4. Positive margins, including the endpoint $\kappa=1$

Assume $0\le\kappa\le1$. The following computations use
$1.38629<L<1.38630$, $\log(3/2)>2/5$,
$\log(15/4)>13/10$, and $\log(21/4)>1.65822$.
For example these rational inequalities follow by summing
$\log x=2\sum_{\ell\ge0}z^{2\ell+1}/(2\ell+1)$ with
$z=(x-1)/(x+1)$ through $\ell=31$ and bounding the tail by a
geometric series. The [replay](replay.py) checks them in exact rational arithmetic.

* For $\alpha\le\kappa+1$, we have $\rho\ge3/2$, so the lower bound
  (11) is at least $4-(2+\kappa)L+(2/5)\kappa
  \ge4-3L+2/5>3/1000$. For $\kappa+1\le\alpha\le\kappa+2$,
  add $2T$, use the same lower bound on $\eta$, and drop $W$.
  The resulting expression is concave in $\alpha$, so its minimum
  is at an endpoint. The left endpoint has the bound just stated;
  the right endpoint has at least $6-4L+2/5>3/1000$.
* For $\kappa+2\le\alpha\le2\kappa+2$, we have $T=1$.
  Also $\rho\ge(3/4)(3+4/(1+\kappa))\ge15/4$.
  Hence the rate is at least $6-3L-\kappa(2L-13/10)$
  and thus at least $6-5L+13/10>3/1000$.
* For $\alpha\ge2\kappa+2$, set $a=\alpha-2\kappa\ge2$.
  Then $T=1$, $\rho=(3/4)(3+2a+5\kappa)/(1+\kappa)$, and
  (11) equals
  $$
     6+2W(a)-(1+a)L-\kappa(2L-\log\rho).
  $$
  For fixed $\kappa$, this expression is increasing for $a\ge4$,
  since the linear part has slope $8/3-L>0$ and $\rho$ increases
  with $a$. On $2\le a\le4$, $\rho$ is decreasing in $\kappa$ and
  at most $(3/4)(3+2a)\le33/4<16$. Thus
  $\kappa(2L-\log\rho)$ is nonnegative and increasing in $\kappa$.
  The worst bound occurs at $\kappa=1$ and becomes
  $$
    F(a)=6+\tfrac23(a-2)^2-(a+3)L+\log\big(3(a+4)/4\big).
  $$
  On this interval $F''(a)=4/3-1/(a+4)^2\ge47/36>13/10$.
  The stated rational logarithm bounds give $F(3)>0.00708$ and
  $|F'(3)|=|4/3-L+1/7|<0.09$. Therefore, by completing the
  square in the strong-convexity bound at 3,
  $$
      F(a)\ge F(3)+F'(3)(a-3)+\tfrac{13}{20}(a-3)^2
          > 0.00708-\frac{0.09^2}{2(13/10)}>3/1000.
  $$
  The increasing part for $a\ge4$ inherits the same margin.

When $\kappa=0$, replace $T$ by $T_0$ in (11) to get (2).
For $0\le\alpha\le1$ the rate is at least $4-2L>C_0$. On
$[1,4/3]$ the bound increases; on $[4/3,2]$ it is concave with
endpoint values exceeding $C_0$. On $[2,4]$ use $T_0\ge1$ and
$W=(\alpha-2)^2/3$. Completing the square gives the lower bound
$6-3L-3L^2/8=C_0$. Beyond 4 the bound increases with slope $8/3-L$.
These are bounds for the guaranteed contribution, not a claim about
the exact asymptotic growth of $A$.

## 5. Superlinear $h$ and sequences without a limiting slope

If $h/n\to\infty$ and $k=O(n)$, eventually every prime in
$3h/2<p<2h$ satisfies (3), all rows divide, and the whole pencil
lies in the plateau: $h>p/2$ and $d+2n-2\le\lfloor3p/4\rfloor$.
Then $\tau=n$ in (4) and $v_p(A)=2n$ exactly. The prime number
theorem at proportional endpoints yields
$\log A\ge (1-o(1))nh$ from this strip alone. This argument needs
no uniformity of the old large-prime rate as $h/n\to\infty$.

For the real bound at these indices, use the alternative exact
inequality in
[predecessor equation (9)](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md),
derived with $(1-z/4)^k\ge(1-z)^k$. In its ratio the numerator
of $(k+1/2)_n/(h+k+n)_n$ is at least $n!/2^n$ and the denominator
is at most $(h+k+2n)^n$. Since $n!\ge(n/e)^n$, this gives
$$
 M(G)\ge4^{-n(n-1+h)}\left[\frac{n}{4e(h+k+2n)}\right]^n.
$$
Dividing its logarithm by $nh$ gives a lower limit at least $-L$:
$(n-1+h)/h\to1$ and
$\log(4e(h/n+k/n+2))/h\to0$.
Thus $\liminf \log(P(G)\|P\|_1)/(nh)\ge 2-L>0$, which is
stronger than an $n^2$-normalized positive bound in this regime.

For the general sequence in (1), take any subsequence along which
the normalized score approaches its lower limit. A further subsequence
has $k/n\to\kappa\in[0,1]$ and $h/n\to\alpha$ in the compactification
$[0,\infty]$. For finite $\alpha$, §§2–4 apply; for infinite $\alpha$
the preceding superlinear bound applies. The same argument with
$\kappa=0$ gives (2). This proves the lower rates for every such sequence.

## 6. Scope of the obstruction and first remaining gap

Under the hypothesis that $G$ has exact degree two, the nonzero
integer resultant gives $P(G)\|P\|_1\ge C^{-n}$ for a constant
$C$ depending only on its minimal polynomial
([DET-0001](../../../determinants/README.md)).
A strictly negative exponential rate along a subsequence could
contradict this; (1) rules out that construction strategy for the stated
weights. It does not bound $|P(G')|$ at an actual hypothetical second
conjugate $G'$. No degree of $G$ is excluded here.

For a concrete next case take $h=k=8n$: then both new strips with
$p<2h$ are empty when $p>d+n$. The lower rate furnished by (11)
there is $4-9\log4+8\log(9/4)<0$. This is a gap in the **bound**,
not evidence of a usable witness. One falsifiable next obligation is
to examine the first scaled residue after dividing out the leading
Gram valuation when $d+n>p$ and the alternating difference crosses the
raw moment $m=p$. For example, at $h=k=8n$ and
$4(2h+2n-2)/5<p<2h$, the raw range is below $5p/4$ but contains $p$,
so the unweighted block argument cannot simply be reused. A genuine
witness would instead require a favorable upper bound on the
primitive height and value, or a bound at the actual conjugate.
