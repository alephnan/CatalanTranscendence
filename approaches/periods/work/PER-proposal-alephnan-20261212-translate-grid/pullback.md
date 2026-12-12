# The two-center cost under rational substitution

Use [the family and conventions](poles.md) and suppose $\mu\ne0$.
Let $u$ be its largest atom in the sense of support and $U=u^3$.
For the rational map $\varphi\in K(t)$ fixing $0,1$, write
$$
        \varphi(c+y)=c+A_c y^{e_c}+O(y^{e_c+1}),\qquad
        A_c\ne0,\quad e_c\ge1\quad(c=0,1).
$$
The absolute values of the $A_c$ enter both the complex estimate
and the finite cost. They cancel by the product formula.

## 1. Units and reciprocal distances

The symmetry gives $u>1$. The largest and smallest support points
of $\nu$ are $U,1/U$. Indeed the highest product is unique in the
convolution cube, and cannot occur in either lower term. The mass
at one is one. In particular the singular set $S$ in [§2](poles.md)
includes $\pm i,\pm i/U,\pm iU$ and all the corresponding preimages
under $h,w$.

The inverse of $u$ cannot be a conjugate of $u$ since the nonzero
mass would have to be its own negative. Thus $T=(u-1)^2/u$ is a
totally positive algebraic integer different from 1. Equality
would give the two conjugate roots of $X^2-3X+1$. The nonzero
integer norm of $T-1$ has modulus at least 1, so some conjugate
of $T$ is at least 2. Both the conjugate of $u$ and its inverse
belong to the support. Consequently $u\ge2+\sqrt3$.

Write $\operatorname{GM}$ for geometric mean over all embeddings
of a common splitting field. Since $\operatorname{GM}(T)\ge1$,
$$
 \operatorname{GM}(U+1/U)
  =\operatorname{GM}(2+9T+6T^2+T^3)\ge18 .
$$
This is the inequality that the geometric mean of a sum of positive
vectors is at least the sum of their geometric means. It follows by
dividing each vector by its geometric mean and applying weighted
arithmetic–geometric mean in each coordinate. Since $U$ is a unit
and all its conjugates are positive,
$$
                  \operatorname{GM}|1-i/U|\ge\sqrt{18}.              \tag{A1}
$$

At each finite place of the splitting field set
$$
 d_{v,c}=\max_{\alpha,\alpha'\in S}
   \left|\frac{1}{\alpha-c}-\frac{1}{\alpha'-c}\right|_v,\qquad
 D_c=\sum_{v\nmid\infty}n_v\log d_{v,c}.
$$
The pair $i,-i$ gives $d_{v,0}\ge|2|_v$ and $d_{v,1}\ge1$.
In fact
$$
 D_0\ge-\tfrac14\log 2,\qquad
 D_1\ge\max\{\tfrac12\log18,\ \log(a+b)+\tfrac12\log2\}.             \tag{A2}
$$
To see this let $\gamma_1,\gamma_2$ be the two roots of $w(x)=i$.
Their reciprocals satisfy $Y^2+HY-(H+1)/i=0$. Evaluation at $1/i$
gives $i-1$, so $d_{v,0}\ge |1-i|_v^{1/2}$. For the other center,
$(\gamma_1-1)(\gamma_2-1)=1-i$. At a dyadic place at least one of
the two reciprocals of the differences has norm at most $2^{1/4}$,
strictly below $|1/(i-1)|_v=\sqrt2$. Thus $d_{v,1}\ge\sqrt2$ there.
At odd places $|1/(i-1)|_v=1$. At all places, comparison with the
two points giving these lower bounds shows
$d_{v,1}\ge |1/(1-i/U)|_v$, including ties. Summing and using (A1)
proves the first lower bound for $D_1$.

At primes dividing $a+b$, the sum
$(\gamma_1-1)+(\gamma_2-1)=-2+ia/(a+b)$ has norm $|a+b|_v^{-1}>1$.
The product has norm at most one, so the larger norm equals
$|a+b|_v^{-1}$ and the smaller equals $|1-i|_v |a+b|_v$.
This gives $d_{v,1}\ge |1-i|_v^{-1}|a+b|_v^{-1}$ by comparison
with $1/(i-1)$. Together with the other primes this proves (A2).

We record a strengthening valid also for $\mu=0$. With no cube
to use, omit the lower bound involving $\sqrt{18}$. The points
$i,-i$ and the two roots over $i$ still give the previous argument with
$$
 D_0\ge\log b-\tfrac14{\bf1}_{2\mid a}\log 2,\qquad
 D_1\ge\log(a+b)+\tfrac12\log2 .                                  \tag{A2a}
$$
For the improvement at zero, the two reciprocals of $\gamma_1$
and $\gamma_2$ have sum $-H$ and product $i(H+1)$. At any prime
dividing $b$, the norm of the sum and of the product is $|H|_v>1$.
The two norms are then $|H|_v$ and 1, and the distance is $|H|_v$.
If both $a,b$ are odd, the sum has norm one at 2 and the product
has norm less than one, again giving distance one. At 2 for even
$a$ use the earlier estimate $|1-i|_v^{1/2}$. This proves (A2a).
The substitution calculations in §§2–3 through (A4) only use
these singularities and continue to hold without a cube, with
the covering estimates for the corresponding punctured sphere.

## 2. Finite places after substitution

At $c$ use the variable $y=t-c$. For distinct $\alpha,\alpha'\in S$
the rational function
$$
    \frac{1-(\varphi(t)-c)/(\alpha-c)}
         {1-(\varphi(t)-c)/(\alpha'-c)}
$$
has constant coefficient one. Its finite zeroes and poles have
$t$-coordinates among $\mathcal B$ of (P3). Factoring it into
products and quotients of $1-y/(\beta-c)$ therefore bounds the
absolute value of its coefficient at $y^{e_c}$ by $M_{v,c}^{e_c}$
at every finite place, even when some preimages are at infinity.
That coefficient has modulus $|A_c|_v$ times the corresponding
reciprocal separation. Hence
$$
       e_c\Lambda_c \ \ge\ D_c-
                        \sum_{v\mid\infty}n_v\log |A_c|_v .          \tag{A3}
$$
This uses the product formula on $A_c$. It applies to maps defined
over the full chosen number field. A single affine change of scale
cannot improve the combined estimate.

## 3. Complex charts after substitution

In one complex embedding take a simply connected proper planar
domain $\Omega$ in the variable $t$ supporting a single holomorphic
branch of the translated germ. A second marked point is used only
when it matches on this branch. Write $r_c$ for conformal radius
at an included mark. If both marks occur, let $g_\Omega$ be the
negative log pseudohyperbolic distance between them in $\Omega$.

By [the singularity check](poles.md), $\varphi$ maps this chart
holomorphically into the sphere minus $S$, allowing the value infinity.
Use the unramified universal covering radii $R_0,R_1$ and upper
bound $g$ on the negative log distance of two lifts from
[the covering estimate](covering.md). Map the disk onto $\Omega$
with its center going to $c$, compose with $\varphi$ in this embedding
and lift to the universal disk with $c$ lifted to zero. The resulting
disk map has a zero of order $e_c$. Schwarz's lemma gives
$$
                   |A_c|_v r_c^{e_c}\le R_c .
$$
Indeed the leading coefficient at zero has modulus at most one
by applying the maximum principle after division by the corresponding
power. The same argument bounds the image modulus by the original
modulus raised to $e_c$. In the two-point case the image of the
other mark is a lift of $1-c$. Applying the argument from either mark
gives $e_c g_\Omega\le g$ for both $c$. In particular
$$
                 g_\Omega\le g/\sqrt{e_0e_1}.                       \tag{A4}
$$

Let $k_0,k_1$ be the numbers of jets on this branch, using zero
for a missing mark. Combine (P4), (A3) and (A4), distributing the
term $-\log |A_c|_v$ to the corresponding infinite place before
averaging. In twice the leading difference of arithmetic cost and
complex gain the resulting lower bound at this embedding is
$$
  (D_0-\log R_0)\frac{k_0^2}{e_0}
 + (D_1-\log R_1)\frac{k_1^2}{e_1}
 -2g\frac{k_0 k_1}{\sqrt{e_0 e_1}} .
$$
By the covering estimate this is at least
$(k_0^2/e_0+k_1^2/e_1)/8$. The same conclusion holds if one mark
occurs alone. The sum of the squares over all marks with multiplicities
is unchanged by any different matching at another embedding.

## 4. The delay-three example

At the first weights of [the previous replay][prior] use
$c=(1,-11,111,312,-312)$, with a factor $1/2$ on the signed
sum of the complete root sets for $d=1,\ldots,5$ as in
[the pole construction](poles.md). The three roots for $s=2$
in the direct sets each have mass $101/2$ before cancellations.
The top root $u$ of $X^3-12X^2+10X-1$ exceeds $11$ by evaluating
at $11$. For $s<2$ the corresponding cubic adds
$(2-s)X^2$ to this polynomial, hence stays positive on $[u,\infty)$. Every reciprocal root is below $10$,
by $X^3-10X^2+(10+s)X-1>0$ for $X\ge10$. Thus the top atom
survives. The cubic is irreducible since neither possible
rational root is a root. The first elementary symmetric sums of
the cubes of its roots and of their inverses are $1371$ and
$643$. Hence
$$
 \operatorname{Norm}_{\mathbb Q(u)/\mathbb Q}(1+u^{-6})
            =2+1371^2-2\cdot643+643^2-2\cdot1371=2289064 .
$$
Already $D_1\ge(\log2289064)/6>2.44$ by the comparison with $i/U$.
At the actual $H=10^7$ we have $D_1>16.46$ by (A2). Using
$U>11^3$ in (C1) then gives $D_0-\log R_0>21.63$ and
$D_1-\log R_1>14.96$. These strict inequalities are checked
in [the replay](replay.py). They illustrate the size of the
two costs despite the small source denominator.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/77b17daef3df97bae7b5f4b42705fc0f2fde7b29/approaches/periods/work/PER-proposal-alephnan-20261211-trace-series/certificate.txt
