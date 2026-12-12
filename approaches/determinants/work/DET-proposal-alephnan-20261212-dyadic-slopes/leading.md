# The leading coefficient at all primes and at infinity

Use the [general grid](proof.md#2-the-general-grid) with $B=2a$,
$n=C+a\ge1$. Write $I^-,J^-$ for the negative labels, still
in increasing order, and use
$$
 V_m=\prod_{i=0}^{m-1}i!,\qquad
 \chi_m=\prod_{i=0}^{m-1}c_i.
$$
We compute the full leading coefficient of the raw determinant.

**Product formula.** For every split,
$$
 \det H_1=
  4^n V(I^-)V(J^-)\,V_a^2
     \frac{V_{a+1}^2}{V_{2a}}\,
     \frac{V_{C+a}^2}{V_C V_{C+2a}}\,
     \frac{\chi_{a+1}^2\chi_{C+a}}{\chi_C^2}>0.                      \tag{19}
$$
In particular the sign $\epsilon_n$ in the primitive normalization
is $+1$. The quotient by $V(I)V(J)$ is independent of the
partition, since the cross factors with the common nonnegative
labels account for all negative labels once. The same independence
holds for the whole raw determinant by (7) and Cauchy–Binet.
For the adjacent halves in §1 of the main proof,
$V(I^-)V(J^-)=V_a^2$.

## 1. Removing the positive block

By (3), the nonnegative block of $H_1/4$ has diagonal $1/c_i$
and zeros elsewhere. Its entry across a negative label $-k$
and a nonnegative $i$ is $k c_k/(k+i)$. Between $-k$ and
$-l$ it is $(l c_l-k c_k)/(l-k)$. The two negative labels
here must be distinct.

For $k\ge1$,
$$
     \sum_{i\ge0}\frac{c_i}{k+i}
        =\int_0^1 x^{k-1}(1-x)^{-1/2}\,dx=\frac1{k c_k}.
$$
The first equality follows by monotone convergence of the
binomial series, and the second by parts starting at $k=1$.
Subtracting at $k,l$ and dividing by $l-k$ therefore gives
$$
 \frac{l c_l-k c_k}{l-k}=
    k c_k l c_l\sum_{i\ge0}\frac{c_i}{(k+i)(l+i)} .
$$
Taking the Schur complement of the nonnegative block removes
precisely the terms with $i<C$. Thus, with $k$ running through
the magnitudes of $I^-$ and $l$ those of $J^-$,
$$
 \det H_1=4^n\chi_C^{-1}
      \left(\prod_{j=1}^{2a}j c_j\right)
        \det\left(\sum_{i\ge C}\frac{c_i}{(k+i)(l+i)}\right)_{k,l}.
                                                                    \tag{20}
$$
For $C=0$ there was no block to remove, so the same formula
applies. For $a=0$ the last determinant is one and (19) is
already the diagonal product. Below take $a\ge1$.

## 2. Evaluating the tail

Use the monic rising factorial $(x)_r=x(x+1)\cdots(x+r-1)$,
including $(x)_0=1$. The column and row label magnitudes
together give $\prod_{j=1}^{2a}(i+j)=(i+1)_{2a}$.
As in the evaluation determinant after (7), the last determinant
of (20) equals
$$
        V(I^-)V(J^-)\det\left(
           \sum_{i\ge C} R_d(i-C) S_e(i-C)
                         \frac{c_i}{(i+1)_{2a}}\right)_{d,e=0}^{a-1}
                                                                    \tag{21}
$$
for any monic polynomial bases $R_d,S_e$ of degrees $d,e$.
Indeed the two evaluation determinants after clearing the
label denominators contribute the two Vandermondes.
Ordering both sets of magnitudes decreasing instead of increasing
reverses each Vandermonde by the same sign. Translation and
unit triangular basis changes have determinant one. All moments
in (21) converge absolutely, since the maximum degree is $2a-2$.

Put $A=C+1/2$, $L=C+2a$, $b=L-A=2a-1/2$.
For $t=i-C$ one has
$$
 \frac{c_i}{(i+1)_{2a}}
     =\frac{\Gamma(A+t)}{\sqrt\pi\,\Gamma(L+1+t)} .
$$
Choose $R_d(t)=(A+t)_d$ and $S_e(t)=t(t-1)\cdots(t-e+1)$.
The entry of (21) inside the determinant is
$$
 \frac{e!\,\Gamma(A+d+e)\Gamma(b-d-e)}
      {\sqrt\pi\,\Gamma(L)\Gamma(b+1-d)}.                          \tag{22}
$$
Indeed insert the beta integral for
$\Gamma(A+t+d)/\Gamma(L+1+t)$ and use
$\sum_{t\ge0}S_e(t)x^t=e!x^e/(1-x)^{e+1}$.
The remaining integral has parameters $A+d+e,b-d-e>0$,
so all operations are valid. The beta identities here also
follow by integration by parts from
$\int_0^1 dx/\sqrt{x(1-x)}=\pi$.

Extract $\Gamma(A+d)/(\sqrt\pi\,\Gamma(L)(b-d))$ from row $d$
and $(-1)^e e!$ from column $e$. The remaining entry is
$(A+d)_e/(1-b+d)_e$. Its determinant is
$$
                V_a\prod_{i=0}^{a-1}
                    \frac{(1-L)_i}{(1-b+i)_{a-1}}.
$$
For a verification, set $x=A+d$, $v=1-L$ and multiply the
evaluation row by $(x+v)_{a-1}$. The resulting column
polynomials are $(x)_e(x+v+e)_{a-1-e}$ of degree at most $a-1$.
Their evaluation determinant is a constant times the Vandermonde
of the evaluation points. At $x=-j$, $0\le j<a$, the matrix is
lower triangular with diagonal $(-1)^j j!(v)_{a-1-j}$.
This identifies the constant. No half-integral row denominator
vanishes at the desired points.

Combining the factors, using
$(-1)^i(1-L)_i=\Gamma(L)/\Gamma(L-i)$, the moment determinant
in (21) becomes
$$
       V_a^2 \prod_{i=0}^{a-1}
       \frac{\Gamma(C+1/2+i)\Gamma(a+1/2-i)}
            {\sqrt\pi\,\Gamma(L-i)\Gamma(2a+1/2-i)} .              \tag{23}
$$
The denominator $(b-i)(1-b+i)_{a-1}$ contributes a sign
$(-1)^{a-1}$ per row, whose product is one. Substituting
$\Gamma(k+1/2)/\sqrt\pi=k!c_k$ in (23), the factorial part
from the $C$-dependent factors is $V_{C+a}^2/(V_C V_{C+2a})$.
The other factorials with the $(2a)!$ from (20) give
$V_{a+1}^2/V_{2a}$. Collecting the $c_k$ proves (19).

## 3. Arithmetic and real scales

For any prime $p$ the ordinary valuation $\nu_p$ of (19) is
explicit by addition and subtraction, using
$$
 \begin{aligned}
 f_p(k)&=\sum_{j\ge1}\lfloor k/p^j\rfloor,\\
 \nu_p(V_m)&=\sum_{k<m}f_p(k),\\
 \nu_p(\chi_m)&=\sum_{k<m}
     \big(f_p(2k)-2f_p(k)-2k\mathbf1_{p=2}\big).
 \end{aligned}
$$
For the split factors just sum $\nu_p$ of the pairwise
differences. This computes a single raw coefficient.
At odd primes the minimum over all coefficients can be smaller.

For the signed grid $C=3a$ with adjacent halves, one obtains
$$
 \lim_{4\mid n,\ n\to\infty}\frac{\log\det H_1}{n^2}
       =\frac{60\log2-9\log3-25\log5}{32}
       =-0.26670711\ldots.                                         \tag{24}
$$
Indeed $\log\chi_m=O(m\log(m+2))$ by the elementary bounds on
$c_k$ in §2 of the main proof. Also
$\log V_m=\sum_{j=1}^{m-1}(m-j)\log j
=\tfrac12 m^2\log m-\tfrac34 m^2+O(m\log(m+2))$
by integral comparison. Up to $O(n\log(n+2))$, the log of
(19) is
$$
          6\log V_a-\log V_{2a}+2\log V_{4a}
                           -\log V_{3a}-\log V_{5a}.
$$
The common quadratic terms cancel, giving (24).
