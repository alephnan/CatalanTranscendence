# Real endpoint and exterior-point Padé errors

Write $S(z)=\tfrac12\sum_{j\ge0}c_j z^j/(2j+1)$ as in the [dyadic calculation](gram.md). The first measure, on $(0,1)$, is
$$
 S(z)=\int\frac{d\mu(x)}{1-zx},\qquad
 d\mu(x)=\frac{\arccos\sqrt x}{4\sqrt x}\,dx.                           \tag{1}
$$
Indeed, $c_j=\int_0^1(1-v^2)^j\,dv$ and $1/(2j+1)=\int_0^1u^{2j}\,du$. The product variable $x=u^2(1-v^2)$ has conditional density $1/(2\sqrt{x(1-v^2)})$ for $0<x<1-v^2$. Integrating over $0<v<\sqrt{1-x}$ and dividing by two gives (1).

For the second germ $F(s)=S(2s-s^2)$ the measure on $(0,1/2)$ is
$$
 d\widetilde\mu(x)=\frac{-\log(1-2x)}{4\sqrt{1-2x}}\,dx.              \tag{2}
$$
To obtain it let $K(y)=\int_0^1(-\log u)/(1+y u^2)\,du$. For real $y=t^2\ge0$, $tK(t^2)=\int_0^t\arctan(v)\,dv/v$ by series near 0 and continuation. Set $s=2t^2/(1+t^2)$ and $\theta=2\arctan(t)$. The substitution $w=2\arctan(v)$ gives $2t K(t^2)=\int_0^\theta w/\sin(w)\,dw$. On the other hand summing $\sum c_j z^j=\arcsin(\sqrt z)/\sqrt{z(1-z)}$ and integrating in $\sqrt z$ gives $2\sin(\theta) S(\sin^2\theta)=\int_0^\theta w/\sin(w)\,dw$ near zero. Hence $F(s)=K(s/(2-s))/(2-s)$ by $\sin\theta=(2-s)t$. Thus
$$
 F(s)=\frac12\int_0^1\frac{-\log u}{1-s(1-u^2)/2}\,du .
$$
Taking $x=(1-u^2)/2$ gives (2). This substitution uses the same Euler transform as the project's high-power-forms investigation. Its Padé consequences here concern a single scalar germ. Differentiating $\int_0^1u^{a-1}(1-u^2)^j\,du=2^j j!/\prod_{k=0}^j(a+2k)$ at $a=1$ gives the moments $2m_j=2^{-j}c_j\sum_{k=0}^j1/(2k+1)$ for (2). [Ramanujan sum and integral, §3](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

## The error as a minimum

For either measure $L(f)=\int f\,d\mu$, its positivity on a full interval makes the monic orthogonal $q_n$ well defined. Its zeros lie in the open support interval: otherwise multiplying the factors of the interior sign changes gives a polynomial of degree less than $n$ whose product with $q_n$ has constant sign and nonzero integral. Let $M(y)=\int (y-x)^{-1}d\mu$ and $p_{n-1}(y)=L((q_n(y)-q_n(x))/(y-x))$. Subtracting from $q_n(y)M(y)$ gives $L(q_n(x)/(y-x))$. Expanding at infinity and using orthogonality shows that $yp_{n-1}(y)/q_n(y)$ with $y=1/z$ matches $F(z)=yM(y)$ through order $2n-1$. This is the unique rational approximant of type $(n-1,n)$ with that contact: after cross multiplication the difference numerator has degree at most $2n-1$. Multiplying the error for $M$ by $q_n(y)^2$ gives $L(q_n(x)^2/(y-x))$ because the discrepancy is an orthogonality pairing with a degree-$(n-1)$ polynomial. Specialization at $y=1$ is allowed, including at the endpoint in (1), because $d\mu/(1-x)$ is integrable. Consequently
$$
 G-R_n=\min_{\deg P\le n,\ P(1)=1}\int P(x)^2\,\frac{d\mu(x)}{1-x}>0.  \tag{3}
$$
Indeed the minimizer is $q_n(x)/q_n(1)$, as any variation is $(1-x)$ times a polynomial of degree at most $n-1$. This is the real Christoffel extremal formula for these Padé errors. [V. Totik, *Orthogonal Polynomials*, §6 on Markov functions](https://pages.cs.wisc.edu/~deboor/sat/papers/3/3.pdf)

For (1) the ratio of this new weight to $dx/\sqrt{x(1-x)}$ is $\arcsin(\sqrt{1-x})/(4\sqrt{1-x})$, between $1/4$ and $\pi/8$. The arcsine minimum is $\pi/(2n+1)$: the functions $1/\sqrt\pi$ and $\sqrt{2/\pi}\,T_j(2x-1)$, $1\le j\le n$, are an orthonormal basis, and Cauchy–Schwarz gives the minimum as the reciprocal of the sum of their squared values at 1, with equality attained. Thus
$$
 \frac{\pi}{4(2n+1)}\le G-R_n\le\frac{\pi^2}{8(2n+1)}.                 \tag{4}
$$

The leading constant is also exact. In $x=(1+\cos\theta)/2$, the normalized arcsine minimizer at $1$ is $D_n(\theta)/(2n+1)$, with $D_n=1+2\sum_{j=1}^n\cos(j\theta)$. The nonnegative kernels $D_n^2/(2n+1)$ have integral $\pi$ on $[0,\pi]$ by orthogonality, and tend uniformly to zero on $[\epsilon,\pi]$ for every $\epsilon>0$ by $D_n(\theta)=\sin((n+1/2)\theta)/\sin(\theta/2)$. The weight ratio in (4) is continuous at $x=1$ with value $1/4$. Using the arcsine minimizer as a trial in (3) therefore gives $\limsup (2n+1)(G-R_n)\le\pi/4$. The matching lower bound in (4) yields $G-R_n\sim\pi/(8n)$.

For (2) use $P(x)=T_n(4x-1)/T_n(3)$ in (3). Its numerator is bounded in absolute value by 1 on the support. This gives an upper bound $G/T_n(3)^2$. For a lower bound fix $0<\epsilon<1/4$. On $[\epsilon,1/2-\epsilon]$ the weight is bounded below by a positive multiple of Lebesgue measure. Send this interval affinely to $[-1,1]$; the observation point maps to $u_\epsilon=3/(1-4\epsilon)>1$. The degree-$j$ Legendre polynomial $L_j$, normalized by $L_j(1)=1$, has squared integral $2/(2j+1)$ and at $u>1$ satisfies $|L_j(u)|\le (u+\sqrt{u^2-1})^j$ by Laplace's integral formula. The same finite-dimensional Cauchy–Schwarz calculation therefore gives a lower bound of order at least $c_\epsilon(n+1)^{-2}(u_\epsilon+\sqrt{u_\epsilon^2-1})^{-2n}$. Taking $n$th roots and then $\epsilon\downarrow0$ gives
$$
 \lim_{n\to\infty}(G-R_n)^{1/n}=(3+\sqrt8)^{-2}.                         \tag{5}
$$
Here we used $T_n(u)=((u+\sqrt{u^2-1})^n+(u-\sqrt{u^2-1})^{n})/2$. [NIST DLMF, Table 18.3.1 and §14.12(ii), integral (14.12.7)](https://dlmf.nist.gov/14.12.E7)
