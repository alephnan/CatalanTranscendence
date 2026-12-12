# Exact correction of simultaneous powers

Use the rational sequences in [(2)–(7)](endpoints.md). Fix
integers $d\ge1$ and $N\ge h\ge1$. Write $e_i$ for the
coordinate vectors in $\mathbb Q^{d+1}$, indexed from zero.
For $h\le j\le N$ put
$$
  W_j=2^{\lfloor\log_2(F_h(h+1)^4/(F_j(j+1)^4))\rfloor},\qquad
  T=W_N,\qquad \epsilon=(h+1)^3 F_h.                                \tag{8}
$$
Here $T$ is a size parameter, distinct from the step polynomials
$T_j$ of (2). These data use only integer comparisons of
rational numbers. We have $W_h=1$. For $j>h$ the ratio
$W_j/W_{j-1}$ is an integer power of two from 4 to 512.
Indeed $160<F_{j-1}/F_j\le729/2$ by the ratio in §1 of the
endpoint proof. The ratio before dyadic rounding therefore
lies between $160/2^4$ and $729/2$. Rounding changes this by
a factor strictly between $1/2$ and 2.

Define rows $v_{j,s}$ for $0\le s\le d$ as follows.
At $h$ take $v_{h,0}=(R_h^i)_{i=0}^d$ and
$v_{h,s}=B_h^{-s}e_s$ for $s\ge1$. For $j>h$ take
$$
   (v_{j,s})_i
     =W_j[Z^s](R_j+b_j Z)^i
     =W_j\binom is R_j^{i-s}b_j^s\quad(i\ge s),                     \tag{9}
$$
and use zero for $i<s$. The $s=0$ row approximates powers
of $G$ with common factor $W_j$. The other $d$ rows correct
individual coordinates in order.

## 1. The full lattice

Let $\Gamma_{d,h,N}$ be the additive lattice generated over
$\mathbb Z$ by these rows. Then
$$
   \boxed{\displaystyle
      \Gamma_{d,h,N}=\bigoplus_{i=0}^d B_N^{-i}\mathbb Z e_i,\qquad
      [\Gamma_{d,h,N}:\mathbb Z^{d+1}]=B_N^{d(d+1)/2}.}               \tag{10}
$$
Indeed $B_{j-1}R_j$ is integral for $j\ge1$ by (2). This gives
containment in the displayed lattice and equality at $N=h$,
since one can subtract the other coordinates from $v_{h,0}$.

Induct from $j-1$ to $j>h$. Write $J=J_j=B_j/B_{j-1}$. In
coordinate $i$, multiplication by $B_j^i$ identifies the
quotient of the proposed lattice at $j$ by the one at $j-1$
with $\mathbb Z/J^i\mathbb Z$. In these coordinates
$$
     B_j^i(v_{j,s})_i
        =W_j\binom is(B_jR_j)^{i-s}(B_j b_j)^s\quad(i\ge s).
$$
We have $J\mid B_jR_j$. Also $\gcd(W_j B_j b_j,J)=1$ since
$J$ is odd and each prime of $J$ reaches its new denominator
exponent at $b_j$. Thus $J^s v_{j,s}$ belongs to the old lattice,
the row for $s=0$ is already there and the diagonal at $i=s$
is invertible modulo $J^s$. Starting at $s=1$ and going up to
$d$ gives the full quotient, with independent coefficient
classes modulo $J^s$. For $J=1$ all these classes are trivial.
This proves (10).

To reduce any vector in $\Gamma_{d,h,j}$ to $\Gamma_{d,h,j-1}$,
one can therefore subtract any integer multiple of $v_{j,0}$
and then subtract $z_{j,s}v_{j,s}$ in order of increasing
$s\ge1$. Take a centered integer in each prescribed class.
This uses only rational arithmetic.

The ordinary common denominator of **all** the rows is
$B_N^d$ by (10), while the logarithm of the lattice index is
$(33/5+o(1))d(d+1)N$ by (7), uniformly in $d,h$.

## 2. Uniform analytic cost of the corrections

Let $\mathcal S_{d,h,N}$ consist of **all** rational vectors
$a=\sum_{j=h}^N\sum_{s=0}^d z_{j,s}v_{j,s}$ with integer
digits satisfying
$$
 \begin{aligned}
   |z_{j,0}|&\le256 &&(h\le j\le N),\\
   2|z_{j,s}|&\le J_j^s &&(h<j\le N,\ 1\le s\le d),\\
   |z_{h,s}|&\le4096\epsilon B_h^s &&(1\le s\le d).
 \end{aligned}                                                       \tag{11}
$$
For $A,E>0$ write
$$
 \mathcal B_d(A,E)=
  \{a\in\mathbb R^{d+1}: |a_0|\le A,\quad
                  |a_i-a_0G^i|\le E\ (1\le i\le d)\}.
$$
We claim
$$
 \boxed{\quad
    \Gamma_{d,h,N}\cap\mathcal B_d(T,\epsilon)
         \ \subseteq\ \mathcal S_{d,h,N}
         \ \subseteq\ \Gamma_{d,h,N}\cap\mathcal B_d(512T,8192\epsilon).
       \quad}                                                        \tag{12}
$$
In particular the constants do not depend on the degree.

For the outer bound first omit the rows $v_{h,s}$ with $s\ge1$.
For $x,y\in[0,r]$, $r<1$, we use
$$
         |x^i-y^i|\le i r^{i-1}|x-y|\le |x-y|/(1-r)
           \quad(i\ge1)
$$
by summing the first $i$ terms of the geometric series.
Extend the weight formula in (8) to all $j\ge h$ for the
following estimates. The rows with $s=0$ together contribute
at most
$$
 \frac{256}{1-23/25}\sum_{j\ge h}W_j F_j
      \ \le\ 3200 F_h(1+(h+1)/3)\ \le\ 700\epsilon
$$
to $|a_i-a_0G^i|$, using (1). For $j>h$, $J_j\mid L_j$.
By (3) and the binomial theorem, the other rows at $j$
contribute at most
$$
 \frac{W_j}2\big((R_j+L_jb_j)^i-R_j^i\big)
                 \le 50 W_j L_j b_j .
$$
In (3) one has the intermediate bound
$L_j b_j\le j^2 F_{j-1}/6$ directly from (2). Hence
$$
  \sum_{j>h} W_j L_j b_j
     \le \frac{729}{12}F_h(h+1)^4\sum_{j>h}(j+1)^{-2}\le\frac{729}{12}\epsilon .
$$
Both estimates of sums use the decreasing integral bound.
The total error so far is less than $3800\epsilon$. The omitted
rows add at most $4096\epsilon$ per coordinate. The leading
coordinate has magnitude at most $256\sum_{j=h}^N W_j\le512T$,
proving the outer bound.

For the inner bound start with the vector on the left of (12)
as the residual. At $j=N,N-1,\ldots,h+1$, choose $z_{j,0}$
nearest to the first coordinate of the residual divided by
$W_j$, then correct the other coordinates as in §1. The new
leading coordinate has magnitude at most $W_j/2$. Together
with the initial bound $T$, the weight ratios prove that
$|z_{j,0}|\le256$ throughout, including the final integer
$z_{h,0}$ that clears the first coordinate. This also applies
if $N=h$, when the original leading coordinate has magnitude
at most one. The remaining vector is in $\Gamma_{d,h,h}$
with first coordinate zero. By the same error calculation
its other entries have magnitude at most $(1+3800)\epsilon$.
The rows $B_h^{-s}e_s$ therefore represent it within (11).
This proves (12).
