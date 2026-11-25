# Arbitrary reindexing of the Catalan tails

Write $G=L(2,\chi_{-4})$ and

$$
T(b)=\sum_{k\ge0}\frac{(-1)^k}{(b+2k)^2},\qquad b=1,2,\ldots.
$$

For $b=2m+1$ the exact identity is $T(b)=(-1)^m(G-\sum_{k<m}(-1)^k/(2k+1)^2)$. Thus every positive odd cutoff gives an element of $\mathbb Q(G)$. If $G$ had degree $D<\infty$, a fixed transcendental $G$-function $H\in\mathbb Q[[t]]$ taking those values at infinitely many $t=1/n$ would violate Chudnovsky's specialization theorem for $1,H,\ldots,H^D$. These powers are rational-coefficient $G$-functions (the class is a ring) and are linearly independent over $\mathbb Q(t)$ by functional transcendence. At each matched integer all their values would lie in a vector space of dimension $D$ over $\mathbb Q$. Distinct positive integers $n$ are essential.

**Theorem 1.** Let $H\in\mathbb Q\{t\}$ be a nonconstant convergent power series at zero. Only finitely many positive integers $n$ in its domain admit **any** positive integer $b$ with $H(1/n)=T(b)$. The cutoff $b$ can depend arbitrarily on $n$. In particular the conclusion applies to arbitrary choices among the odd cutoffs and to an arbitrarily sparse set of reciprocal samples.

### Centering and the arithmetic of the inverse

Put $x=b-1>0$. The gamma integral and $1/(1+e^{-2u})=e^u/(2\cosh u)$ give

$$
T(x+1)=\frac12\int_0^\infty e^{-xu}u\,\operatorname{sech}u\,du
\ \sim\ A(x^{-2}),\qquad
A(y)=\frac12\sum_{j\ge0}(2j+1)E_{2j}y^{j+1}.
\tag{1}
$$

Here $\operatorname{sech}u=\sum_{j\ge0} E_{2j}u^{2j}/(2j)!$ near zero. Thus $A(y)=\tfrac12y-\tfrac32y^2+\tfrac{25}2y^3-\tfrac{427}2y^4+\cdots$ has rational coefficients. The all-orders remainder follows by Taylor expansion under the Laplace integral as in [the periodic-tail proof](profiles.md). The radius of $A$ is zero. Indeed $\operatorname{sech}u$ has poles at $\pm i\pi/2$, giving $\limsup |E_{2j}/(2j)!|^{1/(2j)}=2/\pi$. The factorial forces an infinite limsup for the roots of the coefficients of $A$. In particular the tangent of $A$ is invertible over $\mathbb Q$ while its ordinary series diverges.

The following observation explains why the cutoff can be chosen freely. Suppose $M_\nu$ are unbounded positive integers and $v_\nu$ have full asymptotic expansions $v_\nu\sim A(1/M_\nu)$ as $M_\nu\to\infty$, with $A\in y\mathbb Q[[y]]$, $a_1=A'(0)\ne0$. If the radius of $A$ is zero then no nonconstant $H\in\mathbb Q\{t\}$ can satisfy $H(1/n_\nu)=v_\nu$ with both $n_\nu,M_\nu\to\infty$.

To prove this, $H(0)=0$. Write $r=\operatorname{ord}_0 H\ge1$. The nonzero linear term of $A$ gives $M_\nu^{-1}\asymp n_\nu^{-r}$ in magnitude. Let $L=A^{[-1]}\in t\mathbb Q[[t]]$ be its formal compositional inverse. All-orders inversion gives

$$
M_\nu\ \sim\ \frac1{L(H(1/n_\nu))}
=P(n_\nu)+O(n_\nu^{-1}),\qquad P\in\mathbb Q[X],\quad\deg P=r.
\tag{2}
$$

In (2) the middle expression denotes a formal Laurent expansion evaluated asymptotically. For an explicit justification, truncate $L$ at degree $J$; composition at $v_\nu$ gives $M_\nu^{-1}+O(M_\nu^{-J-1})$ by the finite coefficient identities for $L\circ A$. Inverting this approximate reciprocal loses two powers of $M_\nu^{-1}$. Taking $J$ arbitrarily large, and using $M_\nu\asymp n_\nu^r$, gives every order of (2). The polynomial part has rational coefficients precisely because $H$ and $A$ do.

Choose an integer $D>0$ with $DP\in\mathbb Z[X]$. Then $M_\nu-P(n_\nu)\in D^{-1}\mathbb Z$, so (2) forces $M_\nu=P(n_\nu)$ for all sufficiently large $\nu$. Let $g(t)=1/P(1/t)$, convergent at zero and of order $r$. Equality on the unbounded subsequence and uniqueness of full Poincaré expansions imply the formal identity $H=A\circ g$. This is impossible. Write $g(t)=c t^r U(t)$ with $U(0)=1$, take a convergent $r$th root of $cU$, and use the inverse function theorem for the coordinate $u=t(cU(t))^{1/r}$. The identity would make $A(u^r)$ convergent, hence $A$ convergent.

Apply the observation to (1) with the integer $M=(b-1)^2$. If $b$ stays bounded along an infinite subsequence, one fixed value $T(b)$ would occur infinitely often, forcing $H$ to be constant by analyticity. Otherwise pass to $b\to\infty$ and apply (2). This proves Theorem 1. For real-valued samples the same conclusion holds for coefficients in an imaginary quadratic field: equality at infinitely many positive reals makes all Taylor coefficients real, hence rational in that field. Algebraic coefficients in general need a separate argument.

If $H(1/n)=r(1/n)+s(1/n)T(b)$ with fixed rational $r,s\in\mathbb Q(t)$ and $s\ne0$, then $(H-r)/s$ is a germ with rational Laurent coefficients. At unbounded cutoffs it tends to zero and hence has no pole. Theorem 1 applies if this germ is nonconstant. In particular a transcendental $H$ cannot be obtained by that normalization. Passing to one sign gives the same obstruction for the unsigned differences $G-\sum_{k<m}(-1)^k/(2k+1)^2$. The argument bounds the number of sample indices for each fixed germ. It gives no bound uniform over changing germs.

### A uniform lower bound and a sharp example

Suppose $H(0)=0$ and $H(t)=h_rt^r+\cdots$ with $h_r>0$. Write
$1/L(H(t))=P(1/t)+c_\ell t^\ell+\cdots$ with $c_\ell\ne0$ and $\ell\ge1$. Such an $\ell$ exists: if the polynomial part were the whole series, $A(1/P(1/t))=H(t)$ would give the convergence contradiction above. For every sufficiently large positive integer $n$ and **every** positive integer $b$ one has

$$
|T(b)-H(1/n)|\gg_H n^{-(2r+\ell)}.
\tag{3}
$$

Unless $(b-1)^2=P(n)$ the bound improves to $\gg_H n^{-2r}$. To prove this, for real $M\ge0$ put $W(M)=T(1+\sqrt M)$. It is positive and strictly decreasing to zero by (1), and differentiation gives $W'(M)\sim-1/(2M^2)$ as $M\to\infty$. Thus there is a unique positive $M_*(n)$ with $W(M_*)=H(1/n)$, and the same inverse expansion gives $M_* =P(n)+c_\ell n^{-\ell}+o(n^{-\ell})$ and $M_*\asymp n^r$. If $M=(b-1)^2=P(n)$, then $|M-M_*|\asymp n^{-\ell}$. Otherwise $|M-M_*|\ge 1/(2D)$ for all large $n$ by the fixed denominator of $P$. For $M_*/2\le M\le2M_*$ the mean value theorem and the derivative estimate give (3). Outside that interval monotonicity and $W(M)\sim1/(2M)$ give the stronger bound $\gg_H n^{-r}$. A negative leading coefficient of $H$ already gives separation $\gg_H n^{-r}$ by positivity of the tail.

For $H(t)=t^2/(2(1+3t^2))$ one finds $r=2$, $P(n)=n^2$, $\ell=2$, and $c_\ell=16$. At the optimal square $b=n+1$ equation (1) gives
$T(n+1)-H(1/n)=8n^{-6}+O(n^{-8})$. Thus the exponent in (3) can be attained at infinitely many odd cutoffs, taking even $n$.

### One explicit exclusion, including the small cutoffs

For the simple test $H(t)=t/2$ there is no match at **any** positive integer $n$ with an odd positive $b$. Let $v=(b-1)^2$. For $u>0$,

$$
1-\frac{u^2}{2}+\frac{5u^4}{24}-\frac{61u^6}{720}
<\operatorname{sech}u
<1-\frac{u^2}{2}+\frac{5u^4}{24}.
$$

To verify the upper bound multiply by $\cosh u$. At even degree $2j\ge6$ the $5/24$ term exceeds the absolute value of the $-1/2$ term, and all nonconstant coefficients below degree six vanish. For the lower bound multiply by $\cosh u$ again. At $2j\ge8$ the $-61/720$ term dominates the $5/24$ term, and the $-1/2$ term dominates the constant polynomial's contribution. All intervening coefficients vanish. Integrating yields

$$
\frac1{2v}\left(1-\frac3v+\frac{25}{v^2}-\frac{427}{v^3}\right)
<T(b)<
\frac1{2v}\left(1-\frac3v+\frac{25}{v^2}\right).
$$

For $v\ge36$ these bounds give $v+2<1/(2T(b))<v+3$. After clearing positive denominators the two checks are $v^2-19v-50>0$ and $16v^2-352v-1281>0$, respectively. Both are positive and increasing at and beyond 36. The integers $b=1,3,5$ remain. The [finite replay](replay.py) uses rational alternating-series bounds to enclose $1/(2T(b))$ strictly between the adjacent integers $(0,1)$, $(5,6)$ and $(18,19)$, respectively.
