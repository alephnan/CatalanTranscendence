# Odd-prime bound for the rational determinant

The notation is that of [(3)–(4)](proof.md). For a polynomial
let $v_p$ mean the least valuation of its coefficients, with
$v_p(p)=1$. We prove
$$
 \sum_{p>2}v_p(d_n)\log p
   =-\sum_{p>2}v_p(\Delta_n)\log p
   \le (197/96+(5/8)\log 2+o(1))n^2 .                                          \tag{8}
$$
The equality uses the primitive positive-leading polynomial.

## 1. The cost at a node

For $i\ge0$ one has
$$
 \begin{aligned}
 c_i T_i&=\sum_{h=0}^{i-1}\frac{c_h}{2h+1},\\
 c_i T'_i&=4X+\sum_{h=0}^{i-1}\frac{c_h}{2h+1}
 \left(-\frac2{2h+1}
    +\sum_{l=h}^{i-1}\left(\frac1{l+1}-\frac2{2l+1}\right)\right).
 \end{aligned}                                                       \tag{9}
$$
For the derivative, iterate (3) at $z,z+1,\ldots,z+i-1$ before
differentiating at zero. Each inhomogeneous contribution uses
the product of the multipliers from $h$ to $i-1$, times
$1/(2(z+h)+1)$. The homogeneous product multiplies $T(0)=0$
in its derivative term. For $j\ge1$, backward recurrence gives
$$
          T_{-j}=j c_j\left(2-4X+
                     \sum_{h=2}^j\frac1{h c_h(2h-1)}\right).        \tag{10}
$$

At every odd prime $p$ the valuations of $c_h$ are nonnegative
and at most $O(1+\log_p n)$ in these ranges, by the factorial
formula. The displayed expressions and the one division in (4)
give the same order of pole for each entry. Primes up to
$\sqrt{2n+1}$ therefore cost $O(n^{3/2}\log(n+2))$ in all.
Above $3n/2$ no odd prime is needed. Indeed the largest
nonnegative node is $3n/4-1$, the negative magnitudes are at most
$n/2$, and the differences of distinct labels are below $5n/4$.

Now $\sqrt{2n+1}<p\le3n/2$. Write each label as $i=kp+r$,
$0\le r<p$. Give it a nonnegative integer weight $d(i)$.
The following table holds also for negative labels, with $k$
the floor quotient.

| Residue | Weight zero for | Weight otherwise |
| --- | --- | ---: |
| $0\le r<p/2$ | $k=0$ | 1 |
| $p/2<r<p$ | $k=-1$ | 2 |

We have $v_p(T_i)\ge-d(i)$ at every label.
For nonnegative $i$, $v_p(c_i)=\mathbf1_{r>p/2}$ by one
factorial digit. If $i<p/2$ all denominators in (9) are units.
Otherwise the sum in the first line costs at most one power.
For a negative node $-j$, $v_p(jc_j)$ is one if either $p\mid j$
or $j\bmod p>p/2$ and zero otherwise. Thus it is one precisely
when $(-j)\bmod p<p/2$. Each summand in (10) costs at most
two powers, and all are integral if $j<p/2$. This proves the
table bound. For a diagonal entry $T'_i$, (9) gives a pole of
order at most $d(i)+1$ and order zero or less if $d(i)=0$.
Off the diagonal (4) gives
$$
 -v_p(H_{ij})\le\max(d(i),d(j))+\mathbf1_{i\equiv j\bmod p}.         \tag{11}
$$
These bounds include the two coefficients of each affine entry.

## 2. Bounding a permutation

Fix $t\in\{0,1,2\}$. Pay the following baseline for a permutation
of $I$ onto $J$,
$$
 nt+\sum_{i\in I}(d(i)-t)_+ +\sum_{j\in J}(d(j)-t)_+.               \tag{12}
$$
The per-entry payment is at least the larger node weight.
A further unit in (11) or on the diagonal may be needed only
within a common residue and when $t$ lies between the two
weights, endpoints included. In such a residue the only weights
are $0$ and $D_r$, with $D_r=1$ on the lower half and $2$ on
the upper half. Two zero weights in one residue require no
additional payment. They would have the same label by the table,
hence an integral diagonal entry.

Write $l_I,h_I$ for the numbers of zero and positive weights in
this residue of $I$, and likewise $l_J,h_J$. Thus an upper
bound for the extra units in the residue is
$$
 B_t=\begin{cases}
  \min(l_I,h_J)+\min(h_I,l_J),&t<D_r,\\
  \min(l_I+h_I,l_J+h_J,h_I+h_J),&t=D_r,\\
  0,&t>D_r .
 \end{cases}                                                         \tag{13}
$$
In the middle case every extra unit needs one positive endpoint.
All these estimates are uniform over permutations, so they
also bound the denominator of the full determinant.

## 3. Integrating the residue counts

Let $x=p/n$. Scale the lists by $1/n$ and count at
$0\le y<x$ the integers $k$ for which $kx+y$ is in the
indicated interval or union of intervals. Denote the full
counts by $A,B$, respectively,
$$
   [-1/4,3/4),\qquad [-1/2,-1/4)\cup[0,3/4).
$$
Use the same weights with $y<x/2$ called low and $y>x/2$
called high. For a fixed $x$ and choice of $t$, (12)–(13)
give the payment per $n$
$$
  t+\int_0^x
        \big((D_r-t)_+(h_I+h_J)+B_t\big)\,dy .                       \tag{14}
$$
Here and below one may increase this by $O((1+1/x)/n)$
for the discrete sum over residues. Indeed the counts are
constant between $0,x/2,x$ and the residues of the list
endpoints, with size $O(1+1/x)$. The total contribution of
these errors to the log cost is $o(n^2)$, by summing
$O((1+n/p)\log p)$ even over all integers up to $3n/2$.

### The band $0<x\le 2/3$

Write $\tau=1/(4x)$, $u=\{\tau\}$, $d(s)=\operatorname{dist}(s,\mathbb Z)$
and $h=y/x$. We claim (14) is at most
$$
                 \frac52-\frac{x}{2}\big(d(\tau)+d(3\tau)\big).
$$
Ignore sets of measure zero in these computations.
The two counts have integrals one. Their difference is the
count on $[-1/4,0)$ minus that on $[-1/2,-1/4)$. After
discarding full periods the former occupies $[1-u,1)$
in $h$, and the latter occupies $[1-2u,1-u)$ modulo one.
Cancel their overlap to obtain
$$
 A-B=\mathbf1_{[1-u,1-u+d(u))}(h)-
       \mathbf1_{[1-u-d(u),1-u)}(h).
$$
Moreover the high-half counts have integrals
$$
 \begin{aligned}
 \int_{x/2}^x A\,dy&=\tfrac12+\tfrac x2(d(u)-d(3u)),\\
 \int_{x/2}^x B\,dy&=\tfrac12+\tfrac x2(d(2u)-d(u)-d(3u)).
 \end{aligned}
$$
Indeed in $[0,v)$ the total high-half length is
$(v-x d(v/x))/2$, and reflection exchanges the halves.

If $u\le1/2$, take $t=2$. In (14) the integral costs at
most $\int_{x/2}^x\min(A,B)\,dy$. Subtract $x d(u)$ from
the stated high-half integral of $A$, because the whole
positive part of $A-B$ is high. This proves the claim in
this case.

If $u>1/2$, take $t=1$. In the high half $B_1$ is at most
the number of zero weights, so the whole integrand there
is at most $A+B$. In the low half its bound is $\min(A,B)$.
The resulting total payment is at most
$$
           2+\int_{x/2}^x B\,dy-\int_0^{x/2}(A-B)_+\,dy .
$$
The last integral equals $x\min(1-u,u-1/2)=x d(2u)/2$,
which proves the claim.

### The band $2/3\le x\le3/2$

Take $t=0$ and use (14) directly. This gives the following
upper bound, affine between successive points.

| $x$ | $2/3$ | $3/4$ | $1$ | $5/4$ | $3/2$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bound | $7/3$ | $17/8$ | $5/4$ | $1/2$ | $0$ |

For a finite verification sort $0,x/2,x$ and the least
nonnegative residues of $-1/2,-1/4,0,3/4$ modulo $x$.
On each resulting interval use the midpoint to count the
integers in (14). The order can change only when two boundary
labels differ by a multiple of $x$, or a boundary label
is a half-integer multiple of $x$. These possibilities are
covered by the vertices $m/(4j)$ in the displayed range with
$1\le m\le 6$, $1\le j\le 3$. Between vertices the counts
are fixed on intervals of affine lengths. Their integrals are
continuous at a collision since a disappearing interval has
length tending to zero. The [exact replay](replay.py) checks
all these vertices and midpoints.

### Total cost

The upper bound has a continuous extension to $x=0$ with
value $5/2$. The prime number theorem
$\sum_{p\le z}\log p=z+o(z)$ therefore bounds the normalized
log cost by its integral plus $o(1)$, by step approximation.
The second band contributes $8/9$. For $a=1/4,3/4$,
$$
 \int_0^{2/3}x d(a/x)\,dx=a^2\int_{3a/2}^\infty \frac{d(t)}{t^3}\,dt.
$$
For $z=3a/2$ integrate twice by parts on the linear segments.
The jumps of $d'$ at $j/2$ have size $2(-1)^j$ and the
boundary terms at infinity vanish. Thus
$$
 \int_z^\infty\frac{d(t)}{t^3}\,dt
 =\frac{d(z)}{2z^2}+\frac{d'(z)}{2z}
       +2\sum_{j>2z}\frac{(-1)^j}{j}
 =\begin{cases}
   8/3-2\log2,&z=3/8,\\
   121/81-2\log2,&z=9/8 .
  \end{cases}
$$
Here we used the alternating harmonic series. The first band
contributes $5/3-145/288+(5/8)\log2$. Adding both parts
gives $\Lambda=197/96+(5/8)\log2$, proving (8).
