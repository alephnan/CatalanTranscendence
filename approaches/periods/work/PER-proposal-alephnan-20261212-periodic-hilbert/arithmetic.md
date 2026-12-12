# Primitive normalization of the periodic pencil

Throughout we use [the notation of (1)–(5)](proof.md). The
external arithmetic input is the classical prime number theorem,
including the fixed reduced classes $1,3\bmod 4$. For the
[statement in §§8–9](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33)
(**source statement checked**), the function in §9 includes a
factor $\varphi(4)$. Thus the log-prime sum up to $x$ in
each class is asymptotic to $x/2$. It follows by step function
approximation that for bounded piecewise continuous $f$ on
a fixed positive compact interval $J$,
$$
 \frac1m \sum_{p/m\in J,\ p\equiv a\bmod4}\log p\, f(p/m)
       \longrightarrow \frac12\int_J f(x)\,dx.               \tag{A1}
$$
Summing gives the version for all primes. The usual
$\log\operatorname{lcm}(1,\ldots,N)=O(N)$ follows as well
by summing over prime powers.

## 1. Polynomial coefficients after reduction

For a monic rational polynomial $P$ let $v_p(P)$ denote the
minimum valuation of its coefficients. Its least integer
clearing factor has $p$-exponent $-v_p(P)\ge0$. Suppose
$P(X)=\det(XI+B)$ has size $n$ and $p^2B$ is $p$-integral.
Then
$$
 p^{2n}P(T/p^2)=\det(TI+p^2 B).                              \tag{A2}
$$
Suppose the reduction of $p^2B$ is block diagonal, with
some invertible blocks of total size $r$. The order of
vanishing at $T=0$ on the right modulo $p$ is at most $n-r$,
since each invertible block has nonzero constant term and all
other blocks contribute monic polynomials of total degree
$n-r$. Thus a coefficient of $P$ at degree $k\le n-r$ has
valuation $-2(n-k)$, and $-v_p(P)\ge2r$. This detects a
coefficient after all cancellation in the rational polynomial.

For (2) take the rational conjugate if $q\ne0$. All primes
used below are comparable to $n$ and eventually avoid the
fixed nonzero numerators and denominators of $q$. The factors
$d_k$ and $2(j-i)$ are $O(n)$, so each has valuation at
most $1$ for large $n$. Off-diagonal entries linking different
residues modulo $p$ vanish after scaling and reduction.
Thus (A2) applies to blocks indexed by one residue class each.

## 2. Two nonzero weights

Suppose $q\ne0$ and let $n/2\le p\le2n$. We first count
blocks on $0,\ldots,n-1$, at the actual shift $h$. Write
$k_0=(p-1)/2-h$, so that $0\le k_0<p$ eventually and
$d_{k_0}=p$. A block starting at $0\le u<\min(n,p)$ has
one or two indices.

* A singleton with $u>k_0$ has scaled diagonal entry
  $-w_{k_0}\ne0$ modulo $p$, since $k_0$ is the only pole
  below $u$.
* In a pair $u,u+p$ with $u\le k_0$ the first diagonal entry
  is zero modulo $p$. The cross product of the two scaled
  off-diagonal entries is $q/4\ne0$ modulo $p$, since the
  interval $[u,u+p)$ contains the single pole $k_0$ and the
  weight product before conjugation is $t$. Hence the pair
  is invertible.

Discard all other blocks. The count of retained **indices**
divided by $n$ is $f(p/n)+o(1)$ uniformly, where
$$
 f(x)=
 \begin{cases}
  3x-1 & 1/2\le x\le2/3,\\
  2-3x/2 & 2/3\le x\le1,\\
  1-x/2 & 1\le x\le2 .
 \end{cases}
$$
Indeed pairs start below $n-p$, singletons start at or above
$n-p$ and the cutoff $k_0$ is $p/2+O(h+1)$. Replacing the
indices by $I$ changes $o(n)$ indices. Discarding every block
touched by such a change loses $o(n)$ indices uniformly, since
the original block sizes are at most two. Unchanged blocks
retain exactly their entries. By (A1)–(A2) this proves
$$
 \liminf n^{-2}\log c_n\ge2\int_{1/2}^2 f(x)\,dx=5/4.       \tag{A3}
$$

## 3. One vanishing weight

Here $q=0$. For a positive rational $\alpha$ let $B_\alpha(V)$
have diagonal entries $V-\sum_{\ell<i}(\alpha+\ell)^{-2}$
and symmetric off-diagonal entries
$\sum_{i\le\ell<j}(\alpha+\ell)^{-1}/(j-i)$ for $i<j$.
Put $\alpha_r=(2h+1)/4+r$ for $r=0,1$ and let
$I_r=\{j:2j+r\in I\}$ have size $m_r=n/2+O(1)$. Directly
in (2) the cross entries vanish, and the parity blocks give
$$
 P_n(X)=16^{-n}
 \det B_{\alpha_0}(16X)_{I_0,I_0}
 \det B_{\alpha_1}(16X-\alpha_0^{-2})_{I_1,I_1}.           \tag{A4}
$$
The sign of the correction follows already from the diagonal
entry at original index $1$, which is $X-d_0^{-2}$. More
generally the odd diagonal subtracts exactly one initial
term before reaching the progression $\alpha_1$.
Both factors use the **same** variable. For $p\asymp n$
the substitutions preserve minimum coefficient valuation
because each is invertible over the $p$-integral rationals.
These valuations add under products, as seen by removing the
minimum powers of $p$ and multiplying the two nonzero
reductions in $\mathbb F_p[X]$. The constant $16^{-n}$ is
a unit. Thus both blocks contribute in full.

Consider either block of size $m=m_r$ with $\alpha=\alpha_r$.
We count on $0,\ldots,m-1$ and discard the $o(m)$ affected
blocks when passing to $I_r$, as before. For $m/3\le p\le4m$
the full blocks modulo $p$ have size at most three. Choose
$\theta\in\{1/4,3/4\}$ with $p\theta\equiv\alpha\bmod1$.
The first pole is $u_0=p\theta-\alpha\in[0,p)$ for large $m$.
For a starting residue $0\le u<\min(m,p)$ let
$e=\mathbf 1_{u>u_0}$ and
$$
 H_j^{(a)}(\theta)=\sum_{\ell=0}^{j-1}(\theta+\ell)^{-a}.
$$
The scaled constant block of $p^2 B_\alpha(0)$ on the indices
$u+jp$ reduces to the following matrix modulo $p$,
$$
 D_{jj}=-H_{j+e}^{(2)}(\theta),\qquad
 D_{jk}=\frac{H_{j+e}^{(1)}(\theta)-H_{k+e}^{(1)}(\theta)}{j-k}
 \quad (j\ne k).                                         \tag{A5}
$$
Indeed the prefix strictly before $u+jp$ contains $j+e$
poles with denominators $p(\theta+\ell)$ in succession.
Off-diagonal differences have an additional divisor
$(j-k)p$.

The exact determinants of (A5) over $\mathbb Q$ are given
below, also computed in [the replay](replay.py). This finite
check certifies all block states used here.

| $\theta$ | $e$ | size 1 | size 2 | size 3 |
|---|---|---:|---:|---:|
| $1/4$ | 0 | 0 | $-16$ | $9344/25$ |
| $1/4$ | 1 | $-16$ | $1328/5$ | $-225888896/50625$ |
| $3/4$ | 0 | 0 | $-16/9$ | $27008/3969$ |
| $3/4$ | 1 | $-16/9$ | $1936/567$ | $-1428994432/211789809$ |

Beyond a fixed prime bound the only singular blocks are thus
singletons with $e=0$. Their number divided by $m$ is
$Z_\theta(x)+o(1)$ uniformly for $x=p/m$, with
$$
 Z_\theta(x)=[\min(1,\theta x)-(1-x)_+]_+ .
$$
This counts $u$ from $\max(0,m-p)$ through
$\min(m-1,u_0)$, using $h=o(m)$. The two prime classes
give the two $\theta$ values in one order or the other.
For either,
$$
 2\int_{1/3}^4 (1-Z_\theta(x))\,dx
   =\frac1\theta+\frac{\theta}{1+\theta}-\frac23 ,
$$
by cutting at $1/(1+\theta),1,1/\theta$. Their average is
$81/35$. By (A1)–(A2) each parity block contributes at least
$(81/35-o(1))m^2$ to the log clearing cost. Equation (A4)
therefore gives
$$
 \liminf n^{-2}\log c_n\ge81/70 .                           \tag{A6}
$$

## 4. Passage to primitive polynomials in the slope variable

An integer clearing all rational entries in (2) after the
conjugation can be taken as a fixed multiple of
$\operatorname{lcm}(1,\ldots,2(h+r_{n-1})+1)^2$.
Its log is $O(n)$, so $\log c_n=O(n^2)$. Each entry has
coefficient length $O_q(1+\log(n+1))$, giving
$\log\|P_n\|_1=O_q(n\log(n+1))$ by monicity and determinant
expansion.

The coefficients of the affine substitution in (4) and
of its inverse are bounded in absolute value by constants
depending only on $q$. Each substitution has an integer
clearing denominator of log $O_q(h+1)$ by the same lcm
bound. Applying the first to $c_nP_n$ and clearing to the
$n$th power yields a nonzero integral multiple of $Q_n$.
Using the inverse on $Q_n$ gives the reverse comparison.
Thus $|\log C_n-\log c_n|=O_q(n(h+1))=o(n^2)$.
Finally the leading coefficient of $Q_n$ is $C_n|A_h|^n$
and the length upper bound after substitution is
$C_n\exp(O_q(n\log(n+1)))$. This proves all remaining
assertions of Theorem 1.
