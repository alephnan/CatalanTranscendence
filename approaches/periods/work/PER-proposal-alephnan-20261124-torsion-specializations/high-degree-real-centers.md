# Field exclusion at real integral units of unbounded degree

For every prime $p$ and every contact ratio $\lambda\ge9019/9428$, there are real algebraic units $u_d<0$ of unbounded degree tending to zero, with $u_d\equiv1$ at a prime above $p$, such that
$$
 f(u_d)\notin K_d=\mathbb Q(u_d),\qquad
 \dim_{K_d}\operatorname{span}_{K_d}\{1,f(u_d),f'(u_d),\ldots\}=3 .
$$
At each sufficiently large degree these are actual field exclusions required by the one-place norm test for a subexponential-height Taylor diagonal. The arithmetic conclusions are unconditional. The first construction proves the result already for $\lambda\ge1$. The second brings the contact ratio below one.

## The arithmetic and norm tests

Write $D=[\mathbb Q(u):\mathbb Q]$, $\beta=1-2/u$, and $C=8+\log2916$. Suppose $u<0$ is an algebraic unit and $\operatorname{Re}u_i>1$ at every other embedding. Then $\beta$ is integral with distinguished real conjugate $\beta>1$ and $|1-2/u_i|<1$ at all other embeddings. The equality $\mathbb Q(u)=\mathbb Q(\beta)$ follows by inverting the fractional linear map. The same normalized height calculation as in the quadratic case gives
$$
 V=\frac{\log\beta}{D}-C .
$$
Indeed the absolute logarithmic height of $(1,\beta)$ is exactly its local contribution at this real place. For $V>0$ the theorem of David, Hirata-Kohno and Kawashima gives linear independence of $1,\Phi_1(1/2,1/\beta),f(u)$ over $\mathbb Q(u)$. The Euler differential system then gives the claimed derivative rank. [Theorem, conventions and derivative reduction](real-field-exclusion.md)

Let $x=3-\sqrt8$, $v=(1-\sqrt{1-u/2})/(1+\sqrt{1-u/2})$ and $\mathcal L_\lambda(u)=\lambda\log(1/|v|)+\log|x(1+v)^2/(1-xv)^2|$. As $u\to0$,
$$
\mathcal L_\lambda(u)=-\lambda\log|u|+\lambda\log8+\log x+o(1).
\tag{1}
$$
The one-place norm margin for a putative $f(u)\in K$ is
$$
\Gamma=\mathcal L_\lambda(u)-\sum_{u_i\ne u}\log^+|u_i-1|.
\tag{2}
$$
For completeness, suppose that $P(y,X)$ is an integral polynomial of bidegree at most $(n,m)$, centered height $H$, and Taylor contact $\lfloor\lambda n\rfloor$ on the actual germ at $u=0$, where $y=u-1$. Suppose its endpoint specialization modulo $p$ has degree $m$, with least irreducible factor degree tending to infinity. Fix $u$ and a prime there with $u\equiv1$. If $f(u)\in K$, then $P(u-1,f(u))\ne0$ eventually: an integral value would otherwise give a residue root of degree at most $D$, and at a nonintegral value the leading term is uniquely dominant. Clear the fixed denominator of $f(u)$ to the power $m$. The resulting nonzero integral norm has absolute value at least one. The analytic estimate at $u$ gains $n\mathcal L_\lambda(u)$ and the coefficient estimate at each other embedding costs $n\log^+|u_i-1|$, with the fixed-value factors contributing $e^{O_u(m+\log(n+1))}$. This gives $D\log H\ge n\Gamma-O_u(m+\log(n+1))$. The norm counts the embeddings separately, including conjugate pairs. Thus $\Gamma>0$ makes $f(u)\notin K$ a necessary arithmetic consequence of a subexponential-height diagonal with $m=o(n)$. Degree $D$ is fixed before $n$ tends to infinity. [Conformal Taylor estimate and quadratic-center norm test, PR 55](https://github.com/alephnan/CatalanTranscendence/pull/55)

## A fixed-coefficient family for each prime

Choose an integer $B$ divisible by $p$ with $\log B>2C$. For odd $d\ge1$ put
$$
 F_d(U)=1+U(B-U)^d .
$$
On $|U|=1$ the second term has magnitude greater than one. Rouché gives exactly one root inside, and it lies in $(-1,0)$ by the intermediate value theorem. Write this root $u_d$. For every other root $u_i$ one has $|B-u_i|=|u_i|^{-1/d}<1$, so $\operatorname{Re}u_i>B-1$. The polynomial is monic up to sign and has constant term $1$. Any proper monic integer factor missing $u_d$ would have constant term of absolute value greater than one, while that constant term must divide $1$. Thus the polynomial is irreducible, $D=d+1$, and $u_d$ is an algebraic unit. As $F_d(1)=(B-1)^d+1$ is divisible by $p$, the character $\mathbb Z[u_d]\to\mathbb F_p$ sending $u_d$ to $1$ extends by lying over to a prime of the full ring of integers.

Here $|u_d|=(B+|u_d|)^{-d}<B^{-d}$ and $\beta>2B^d$, so $V>0$ for every such $d$. Moreover $-\log|u_d|=d\log B+o(1)$. Every other centered conjugate satisfies $|u_i-1|>1$. Evaluating the monic polynomial up to sign at $1$ gives
$$
\sum_{u_i\ne u_d}\log^+|u_i-1|=\log\big((B-1)^d+1\big)-\log(1+|u_d|).
$$
Together with (1) this makes $\Gamma=d(\lambda\log B-\log(B-1))+\lambda\log8+\log x+o(1)$. In particular the margin is positive for all sufficiently large odd $d$ whenever $\lambda\ge1$.

## Separating the other roots into two disks

Choose $A=4\,346\,237$, let $B_d=pA^d$ and take, for all sufficiently large $d$,
$$
Q_d(U)=1+U(2-U)^{d-1}(B_d-U).
$$
The second term dominates one on $|U|=1$. On $|U-2|=A^{-1}$ its magnitude is at least $(2-A^{-1})A^{-(d-1)}(B_d-2-A^{-1})>1$. On $|U-B_d|=1$ its magnitude is at least $(B_d-1)(B_d-3)^{d-1}>1$. The three disks are disjoint, and Rouché gives one root inside the first, $d-1$ in the second and one in the third. The first root $u_d$ is real and negative since $Q_d(-1)<0<Q_d(0)$. The other roots have real part greater than one. The same unit and constant-term arguments prove irreducibility and $D=d+1$. This time $Q_d(1)=B_d$, giving the required prime at every $d$.

Write $U_d=|u_d|$. The equality $U_d(2+U_d)^{d-1}(B_d+U_d)=1$ gives $U_d\le 2^{1-d}/B_d$ and
$$
 -\log U_d=d\log(2A)+\log(p/2)+o(1).
$$
Consequently $\log\beta/D\to\log(2A)>C$, giving the claimed field exclusion. The roots in the second disk each contribute at most $\log(1+1/A)$ to (2), and the last root contributes at most $\log B_d$. Therefore
$$
\liminf_{d\to\infty}\frac{\Gamma}{d}\ge \lambda\log(2A)-\log(A+1).
$$
This is positive whenever $\lambda>\log(A+1)/\log(2A)$, in particular at $\lambda=9019/9428$. The requisite strict comparisons are $2A>2916e^8$ and $(2A)^{9019}>(A+1)^{9428}$. The same Taylor bound with terms through order $44$ in the linked proof is strictly below $8\,692\,474$ after multiplying by $2916$. The second comparison is between integer powers.

## Scope of the threshold

For every degree-$D$ unit $u$ as in the arithmetic test, the product formula and $|u_i|\le2\max(1,|u_i-1|)$ imply
$$
\sum_{u_i\ne u}\log^+|u_i-1|\ge-\log|u|-(D-1)\log2 .
$$
Consider any such family with $D\to\infty$, $u\to0^-$ and $V>0$. Then $-\log|u|\ge DC-O(1)$, since $\log\beta=-\log|u|+\log(2+|u|)$. For $0<\lambda<1$, equation (1) gives
$$
 \limsup_{D\to\infty}\frac{\Gamma}{D}\le \log2-(1-\lambda)C .
$$
Hence for $\lambda<1-\log2/C=0.95661856\ldots$ this particular Lerch criterion cannot give a positive one-place field test on such a unit family. The second construction has threshold $0.95661857979\ldots$. These bounds compare the two stated criteria. They impose no restriction on other analytic methods or on the small-prime, lower-contact questions.
