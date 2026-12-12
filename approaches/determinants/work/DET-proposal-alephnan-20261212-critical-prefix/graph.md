# Supported pairs and the dyadic evaluation

Use the definitions in [the theorem](proof.md).
Empty sums and products have their usual conventions.

## 1. A single moment matrix at the two places

At either place use the function
$$
 T(z)=\sum_{k\ge0}\frac1{c_k}\left(
           \frac1{2k+1}-\frac1{2k+1+2z}\right).
$$
At the real place $c_k^{-1}=O(\sqrt{k+1})$ by Stirling's
formula. This gives locally uniform convergence, including
the first derivative, off the negative half-integers.
At two put $f(k)=k-s_2(k)$, where $s_2$ is binary digit sum.
Counting factors of two in $k!$ gives $f(k)=\nu(k!)$ and
$\nu(1/c_k)=w_k=k+f(k)$. The series and its first derivative
converge on the dyadic unit disk. In
$(2z+1)T(z+1)-(2z+2)T(z)$ the terms telescope as
$$
 (2z+2)\left(
 \frac{1}{c_k(2k+1+2z)}
 -\frac{1}{c_{k+1}(2k+3+2z)}\right).
$$
This proves the recurrence in §2 of the theorem at the required
arguments, where the terminal term tends to zero.

At two $T'(0)=4\eta$, with $\nu(\eta)=-1$ from the first term.
For the real value use
$\int_0^1(1-v^2)^k\,dv=1/((2k+1)c_k)$ by integration by parts.
Multiply by $y^{2k}$ and sum for $0<y<1$. Integrating the
geometric sum in $v$ gives
$\arcsin y/(y\sqrt{1-y^2})$. By positivity one more integration gives
$$
 \frac{T'(0)}2=\int_0^{\pi/2}\frac{\theta}{\sin\theta}\,d\theta
       =-2\int_0^{\pi/4}\log\tan t\,dt
       =2G .
$$
The middle equality uses the logarithmic antiderivative of
$1/\sin\theta$, with a zero boundary term. The last follows by
$u=\tan t$ and the finite geometric expansion of $1/(1+u^2)$
against $-\log u$, whose integrated remainder tends to zero.
Since the propagation of the derivative coefficient gives
$[X]T'_i=\prod_{k<i}(2k+2)/(2k+1)\cdot4=4/c_i$, we have
$$
        H(Z)_{ij}=\frac12\sum_{k\ge0}
        \frac{1}{c_k(k+1/2+i)(k+1/2+j)},\qquad Z=G,\eta              \tag{9}
$$
over the respective completions.

## 2. The supported space

Let $1\le m\le n$, $s=n-m$, $J=\{0,\ldots,m-1\}$ and
$S=\{m,\ldots,n-1\}$. For $v$ supported on $J$, the condition
that $u=Mv$ is also supported there is exactly
$H(G)_{S,J}v_J=0$, since this block has no diagonal.
Use rising factorials $(x)_a=\prod_{i=0}^{a-1}(x+i)$.
Identify $v_J$ with the polynomial $A$ of degree $<m$ given by
$$
 A(k)=\frac{(k+1/2)_m}{(m-1)!}\sum_{i<m}\frac{v_i}{k+1/2+i},
 \qquad v_i=(-1)^i\binom{m-1}i A(-i-1/2).                           \tag{10}
$$
Substitution into (9) turns the $s$ equations into
$$
 \sum_{k\ge0}\mu_n(k) A(k) P(k)=0\qquad(\deg P<s),\qquad
 \mu_n(k)=\frac{1}{2c_k(k+1/2)_n}
         =\frac{\sqrt\pi\,k!}{2\Gamma(k+n+1/2)}.                      \tag{11}
$$
Indeed the $s$ polynomials $(k+m+1/2)_s/(k+i+1/2)$ for
$i\in S$ form a basis by evaluation at $-i-1/2$.
The sums converge since the largest total degree is $n-2$.
If $m\le s$, take $P=A$ over the reals and use positivity.
If $m>s$, the $s$ conditions are independent by positivity on
the smaller space of degrees $<s$. The rational nullity is
the same because the original block is rational.

Here is an explicit parametrization in the second case.
Expanding $A(k)=\sum_{h<m}a_h\binom kh$, we have
$$
 a_h=(-1)^h\binom{m-1}h^2 \frac{Q(h)}{c_{m-1-h}},
 \qquad Q\in\mathbb Q[X],\qquad \deg Q<m-s .                          \tag{12}
$$
To prove it test (11) against the monic polynomials
$(k+n+1/2-j)_j$ for $0\le j<s$. Their binomial moments are
$$
 \sum_{k\ge0}\mu_n(k)\binom kh(k+n+1/2-j)_j
   =\frac{\sqrt\pi\,h!\,\Gamma(n-j-h-3/2)}
          {2\Gamma(n-j-1/2)^2}.
$$
Indeed the rising factorial reduces the gamma denominator,
after which the beta integral for $k!/\Gamma(k+n+1/2-j)$
and $\sum_{k\ge0}\binom kh x^k=x^h/(1-x)^{h+1}$ give the
display. The ratio
$\Gamma(n-j-h-3/2)/\Gamma(m-h-1/2)$ is polynomial in $h$
of degree $s-1-j$. It follows that the vector
$a_h h! (m-1-h)!c_{m-1-h}$ annihilates polynomials in $h$
of degrees $<s$. Formula (12) gives exactly that by the
vanishing of the $(m-1)$st finite difference on polynomials of
degree $<m-1$. These $m-s$ parameters inject, proving the
description by the dimension just found. It also holds for $s=0$
by interpolation. Taking $m=r+1,\ s=r,\ Q=1$ proves (3).
The strict sign there follows from the sign of the generalized
binomial $\binom{-i-1/2}h$.

## 3. A minor formula and a support bound

For an increasing finite set $I$ of nonnegative integers let
$V(I)=\prod_{i<j\in I}(j-i)$. For equal sizes $|I|=|J|=l$,
$$
 \nu\det H(\eta)_{I,J}
 =\nu(V(I)V(J))+l(2l-1)
       +\sum_{k<l}\big(w_k+2f(k)\big).                              \tag{13}
$$
In a finite truncation of (9), apply Cauchy–Binet with
atom indices $K=\{k_0<\cdots<k_{l-1}\}$. Each atom contributes
$2/c_k$ with denominators $2k+2i+1$ on each side. The two
Cauchy determinants have odd denominators and combined
numerator of valuation
$2l(l-1)+\nu(V(I)V(J))+2\nu V(K)$.
This follows directly from the Cauchy determinant formula by
extracting two from every difference on each side.
The determinant of integer binomial values
$\binom{k_i}j$ gives
$\nu V(K)\ge\sum_{j<l}f(j)$. Equality holds for the first $l$
indices. Since $w_k$ is strictly increasing, these indices
give the unique least valuation, which persists in the limit.
This proves (13), also for the empty minor.

As a consequence, for **every** nonzero pair supported on $J$
in §2 and $i<m$,
$$
 \nu(\eta v_i-u_i)\ \ge\
 \min_j\nu(v_j)+4s-1+w_s+4f(s)-w_i .                               \tag{14}
$$
Use $J_0=\{0,\ldots,s-1\}\subset J$. Eliminate the columns
$J_0$ from row $i$ by the equations on $S$. For each $j\in J\setminus J_0$
the new coefficient is, up to sign, the minor on $S\cup\{i\}$
and $J_0\cup\{j\}$ divided by the minor on $S,J_0$.
Each new Vandermonde factor is a product of $s$ consecutive
positive integers, so has valuation at least $f(s)$.
Subtract (13) at sizes $s+1$ and $s$, then multiply by
$c_i/4$ since $H(\eta)v=H_1(\eta v-u)$. This gives (14).

## 4. Exact values at the critical prefix

In (3), the term $h$ of $A(-i-1/2)$ has valuation
$2\nu\binom rh+w_{r-h}-w_h$. The least term is uniquely
$h=r$. Thus $\nu v_i=\nu\binom ri-w_r$. At $s=r$ the
elimination for (14) has just one remaining column, $j=r$.
The new column Vandermonde has valuation $f(r)$ and the
new row factor has valuation $f(2r-i)-f(r-i)$.
These equalities and $\nu v_r=-w_r$ prove (4).
In particular the last error has valuation $3w_r-1$,
giving (5) directly.

For $r\ge1$, (4) is strictly larger than
$\nu(\eta v_i)=\nu\binom ri-w_r-1$. For example,
$f(2r-i)-f(r-i)\ge f(r)$, $w_i\le w_r$ and
$\nu\binom ri\le f(r)$ suffice. Hence
$\nu(u_i)=\nu(v_i)-1$, and the multiplier $C$ of the theorem
gives
$$
  \nu(X_i)=1+\nu\binom ri,\qquad \nu(Y_i)=\nu\binom ri .
$$
Together with $f(a)=a+O(\log(a+1))$ these formulas prove the
dyadic assertions of (6) and §3 of [the theorem](proof.md).
