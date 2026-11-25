# Height and clearing at a general shape

Fix positive rational $n,b,q,h$ and rational $0\le g<n/2$. Take indices $N$ through multiples of the common denominator, writing for instance $n_N=nN$. To use prime indices, first multiply all five proportions by their common denominator and then take the index prime. All quadratic coefficients rescale by the square of the same factor. Write $L=n+b+q$, $C=L+g$, $H=C+h$, $A=b+q+2g$, and $d=n-g$. The rational pencil $\Delta_N(X)=\det(\mathcal A_N^0+X\mathcal L_N)$ is precisely the mixed-moment pencil of Litsey v7 §2 with these sizes. Its degree is at most $d_N$.

## Global coefficient length

Let $G_1(x)=x\log x$, $B(x,y)=G_1(x+y)-G_1(x)-G_1(y)$, and take $0\log0=0$. Define

$$
 I_a(v)=\tfrac12\int_0^v\{G_1(x)+G_1(x+2a)-2G_1(x+a)\}\,dx,\qquad
 J(L,h,g)=\int_0^g\{B(L+h+x,x)-B(h,x)\}\,dx .
$$

**Theorem 1, proved here.** Every such pencil satisfies

$$
 \limsup_{N\to\infty}N^{-2}\log\|\Delta_N\|_1\ \le\
 W=\tfrac12(d^2+g^2)\log2+I_h(d)+I_q(n)-gB(L,h)-J(L,h,g),             \tag{1}
$$

where the length is the sum of all absolute monomial coefficients. In particular the same $\Delta_N$ obeys $|\Delta_N(\alpha)|\le\exp((W+o(1))N^2)$ for every fixed conjugate $\alpha$, since $\max(1,|\alpha|)^{d_N}=\exp(O(N))$.

The weighted monic basis of #63 has row norm $w_{j,u}=\|(1-z)^u f_{j,u}\|_1$, coefficient Euclidean norm $v_{j,u}$ after weighting, and length $V_{j,u}=\|f_{j,u}\|_1$ before weighting. Equations (2)–(7) of that work are identities or bounds in the displayed integer sizes. Its one numerical hypothesis concerns the upper companion commutator. We verify it at every admissible shape. Set $u=h_N$ and $t=d/h>0$. Since $w\ge v$ and $V/v=\sqrt{\binom{j+2u}{2u}/\binom{2u}{u}}$, Stirling uniformly for $j<d_N$ gives

$$
 \limsup_N\max_{j<d_N}u^{-1}\log(V_{j,u}/w_{j,u})
 \le A(t)=\tfrac12\{(t+2)\log(t+2)-t\log t\}-2\log2 .
$$

The derivative of $A(t)-\log(1+t)$ is $\tfrac12\log(1+2/t)-1/(1+t)>0$. Indeed the average of $1/x$ on $[t,t+2]$ exceeds its midpoint value by strict convexity. The difference tends to $1-\log4<0$ at infinity. Consequently $\max(1,e^{A(t)})<1+t\le H/h$. Choose fixed constants $\max(1,e^{A(t)})<K<K'<H/h$. Eventually the $l$th commutator integral in #63 is bounded by $w_{j,u}K^{l+1}$, while its genuine companion Cauchy moment gains $\binom{H_N-1}{l}^{-1}\le (K')^{-l}$ for $1\le l<u$. The exponent separation used there is $H_N-h_N=C_N>L_N-1$, including $g=0$. The geometric sum and the $l=0$ term are bounded by shape-dependent constants.

The two upper Gram products thus contribute $I_h(d)+I_q(n)$. The Chebyshev triangular factors contribute $(d^2+g^2)\log(2)/2$. The $g_N$ pure Jacobi rows contribute the negative terms of (1) by their exact beta integrals, with no restriction on the ratios. Stirling with uniform $O(\log N)$ errors gives (1). At $(58,9,3,5,3)$ it recovers $W=911.78586199\ldots$. Convexity of $G_1$ and $B(x,y)\le(x+y)\log2$ give the convenient lower estimate on the *number appearing in this upper bound*,

$$
 W\ge\tfrac12(d^2+g^2)\log2-2gH\log2.                                  \tag{2}
$$

Indeed $gB(L,h)\le g(L+h)\log2$ and $J\le[g(L+h)+g^2]\log2$. [Pinned #63 proof and exact Gram and Jacobi identities](https://github.com/alephnan/CatalanTranscendence/blob/a4a3c9d430eb24e580ad58548a143f025f839468/approaches/determinants/work/DET-proposal-alephnan-20261125-prime-norm/weighted-height.md)

## Odd and dyadic clearing

Write $[z]_+=\max(0,z)$. For $0\le\theta\le H/2$ put

$$
 F(\theta)=2n-[\min(\theta,[L-\theta]_+,A)-\max(b,H-2\theta)-q]_+.
$$

For $H/2<\theta\le H$ let $t=[L-\theta]_+$, $u=H-\theta$ and put

$$
 T=[\min(A,t)-b]_+,\quad S=[\min(\theta,L)-\max(b,u)]_+,\quad
 R=[n+q-T-S]_+,\quad E=[\min(b,u)-t]_+ ,
$$

$$
 F(\theta)=\min(2n,n+R,2R+T+E).
$$

Set $F=0$ beyond $H$. These are the source odd-prime pole counts of Litsey v7 §3.4 in units of $N$. The source constructs a common integer-value clearing from exponents $\min(NF(\ell/N),2n_N-\nu_N^*(\ell))$ at odd primes $\sqrt{H_N}<\ell\le H_N$, up to rounding. Here $\nu_N^*$ is a proved lower bound on the corank of the reduced rational part. The choice $\nu_N^*=0$ is always valid. Small odd primes contribute $o(N^2)$ with the source's crude clearing. Multiplication by $d_N!$ clears polynomial coefficients and also costs $o(N^2)$. [Pinned general pole formulas and common-denominator construction](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex)

**Lemma 2, proved here.** Even granting $\nu_N^*(\ell)=n_N$ at every odd prime, the resulting exponents obey the following integral lower bound in units of $N^2$,

$$
 \int_0^H\min(n,F(\theta))\,d\theta
 \ \ge\ \frac{nH}{2}+\int_0^{H/2}\min(n,u)\,du
 \ \ge\ nH-\frac{n^2}{2}.                                             \tag{3}
$$

This is a bound for what the *specified two estimates* can subtract from the clearing. Additional valuations or removal of integer polynomial content are independent operations.

For the first half the subtracted term is at most $A-b-q=2g$, so $F\ge2(n-g)>n$. On the other half it suffices to prove $2R+T+E\ge\min(n,u)$. If $S=0$, then $T\le n+q$ and $R=n+q-T$, hence $2R+T\ge n$. If $S>0$ and $\theta<L$, then $\theta>\max(b,u)$ and $R=[t-b+\max(b,u)-T]_+$. For $t\ge b$, $u\ge t$ and $T\le t-b$, so $R\ge u$. For $t<b$, $T=0$ and $R+E=u$. If $S>0$ and $\theta\ge L$, $t=T=0$ and $R=\max(b,u)-b$, $E=\min(b,u)$, again giving $R+E=u$. Integrate and apply the weighted prime number theorem. The piecewise expression in the middle of (3) is $nH/2+H^2/8$ when $H\le2n$, and $nH-n^2/2$ otherwise. It has slope at least $n/2$ in $H$.

**Lemma 3, proved here.** A sharper choice for the source's dyadic clearing exponent per $N^2$, before multiplication by $\log2$, is

$$
 \lambda_2=\frac{(n+H-b)^2}{8}-\frac{n^2}{2}
            -2\left[\frac{n+H-b}{4}-n\right]_+^2 .                     \tag{4}
$$

In particular the actual proved upper clearing cost grows only linearly in $H-b$ on $H-b>3n$, where it equals $n(H-b)-3n^2/2$. In the source quadratic form set $s=n-m-\ell$ and $m_*=(n+H-b)/4$. Up to the constant $-(n+H-b)^2/8+n^2/2$ it is exactly $2(m-m_*)^2+s(C-n+m)+s^2/2$. The minimum for fixed $m$ is at $s=0$, since $C\ge n$. The minimum on $0\le m\le n$ is at $\min(m_*,n)$. This improves the original choice whenever $m_*>n$. The source $O(N\log N)$ remainder absorbs integer rounding. Thus $\int_0^H F+\lambda_2\log2$ gives a valid all-shape upper clearing rate without corank savings. [Litsey v7 §3, dyadic valuation and weighted prime number theorem](https://hexagonmath.org/pdf/2610.00187v7#page=14)

## Transport of the published real estimate

For $n=58,\ g=5$, take $b=9+B,\ q=3+Q,\ h=3+J_0$ with $B,Q,J_0\ge0$. The absolute double Andréief integral at the distinguished value $G=\beta(2)$ obeys

$$
 \limsup N^{-2}\log \mathcal I_N^{\rm abs}
 \le -D_*+58J_0\log2-58 B(B,Q),\qquad D_*=6447.4755\ldots .          \tag{5}
$$

In (5) the two-argument $B$ denotes the entropy function above. To see why v7 supplies this stronger input than a bound on the signed integral alone, set its number of prescribed columns to zero. Section 6 bounds the absolute integrand on the first configurations. Sections 6–7, Proposition 6.2 and the last proof in §7 give the same uniform bound on the other configurations. The finite base measures and factorials cost $o(N^2)$. At the changed shape the row functions acquire the common factor $t^{(B+Q)N}(1-t)^{J_0N}$, and the columns acquire $s^{BN}(1-s)^{QN}$. The row factor has modulus at most $2^{J_0N}$ for $-1\le t\le1$, and the column factor at most $\exp(-NB(B,Q))$ on $[0,1]$, also when one increment vanishes. The integral has the same dimension and row functions apart from these factors. This proves (5) at $G$ without claiming a transported neighborhood estimate. [Pinned real energy estimates, including the configuration bound](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec7.tex) · [Litsey v7 Theorem 5.1 and its constants](https://hexagonmath.org/pdf/2610.00187v7#page=27)

Suppose one combines (5), (1) and v7's pole/corank construction for the quadratic resultant. Grant maximal corank everywhere and waive the entire dyadic cost. The resulting logarithmic upper-bound coefficient is still **greater than 38** at every shape in this cone. At its vertex, by (2)–(3) it is at least

$$
 2(58\cdot78/2+78^2/8)+(1417-780)\log2-D_*>38 .
$$

On increasing $B+Q$ by $v$ and $J_0$ by $w$ from the vertex, (3) increases its contribution after doubling by at least $58(v+w)$. The loss in (2) is at most $10(v+w)\log2$ and $B(B,Q)\le v\log2$. Consequently the increase of this lower estimate is at least $(58-68\log2)v+(58+48\log2)w\ge0$. All rate coefficients scale by the square of a common rescaling of the proportions. A sharper treatment of real decay at the varied weights can improve (5). The [sign-sector bound](sector.md) separately limits even arbitrary pointwise refinements.
