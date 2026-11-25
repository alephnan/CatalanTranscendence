# The high-contact lifts also approximate the 2-adic zeta value at two

Use $f(u)=F(u/(2-u))$, $F(z)=\sum_{k\ge0}(-z)^k/(2k+1)^2$ as rational germs at zero. For any integral $P(y,X)$ of bidegree at most $(n,m)$ write $W(X)=P(0,X)$. Matching to order $M$ means $P(u-1,f(u))=O(u^M)$. When $M/n\to\lambda>1$ and $m=o(n)$, every such polynomial satisfies
$$
 v_2(W(\eta))\ge (\lambda-1-o(1))n,\qquad
 \eta=\zeta_2(2)=-\tfrac12\sum_{j\ge0}c_j^2,\quad
 c_j=\frac{4^j}{(2j+1)\binom{2j}j}.                                      \tag{1}
$$
Normalize $v_2(2)=1$ and set $v_2(0)=+\infty$. There is no height assumption in (1). Here $\zeta_2$ has the Kubota–Leopoldt normalization used by Beukers.

## Two exact identifications of the endpoint

Define $R(s)=\tfrac12\sum_{j\ge0}c_j s^j/(2j+1)$. The real integral calculation for the [quadratic substitution in PR #47](https://github.com/alephnan/CatalanTranscendence/blob/03ceef0f58a62748cd5ae4c030f3c2f564af6f3d/approaches/periods/work/PER-proposal-alephnan-20261124-ramanujan-pade/real.md) already gives the following identity of rational germs.
$$
                             f(u)=(2-u)R(u(2-u)).                           \tag{2}
$$
Indeed $(2rR(r^2))'=\sum c_j r^{2j}=\arcsin r/(r\sqrt{1-r^2})$. The last identity follows by summing $c_j=\int_0^1(1-t^2)^j\,dt$, first at small positive real $r$. For $r=2w/(1+w^2)$, $\arcsin r=2\arctan w$ near zero. The chain rule gives $d(2rR(r^2))/dw=2\arctan(w)/w$, also the derivative of $2wF(w^2)$. The two primitives vanish at zero. Set $u=2w^2/(1+w^2)$ to obtain (2) in $\mathbb Q[[u]]$.

With $s_2(j)$ denoting the binary digit sum, $v_2(c_j)=2j-s_2(j)$ by the factorial formula. Thus the right side of (2) converges on every closed dyadic disk $|u|_2\le R_0<2$. In particular its value at $u=1$ equals $R(1)$, which [PR #41, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md) proves equals the displayed $\eta$, with the sign of Calegari's 2013 recurrence. Its 2-adic valuation is $-1$. On $|y|_2\le1$ one also gets $f(1+y)=(1-y)R(1-y^2)$, so $f'_2(1)=-\eta$. The complex derivative of the real germ is $f'(1)=\pi/4-G$, by differentiation of $wF(w^2)$.

For an independent normalization, put $h_s(t)=(1+2t)^s$ by the binomial series for $s\in\mathbb Z_2$ and nonnegative integers $t$. For $j\ge1$ the coefficient of $u^j$ in $\sum_{t\ge0}(-u/(2-u))^t h_s(t)$ is
$$
                   (-1)^j2^{-j}\Delta^{j-1}h_s(1),
$$
where $\Delta h(t)=h(t+1)-h(t)$. The constant coefficient is 1. For $a<j-1$, $\Delta^{j-1}t^a=0$; for all $a$, its value at $t=1$ is divisible by $(j-1)!$, by expanding integer powers in falling factorials. In $h_s(t)=\sum_{a\ge0}\binom sa 2^a t^a$, all the binomial coefficients are 2-integral. Each displayed coefficient therefore has valuation at least $v_2((j-1)!)-1$ uniformly in $s$. It is continuous in $s$, as are the individual $h_s(t)$. The full sum at $u=1$ consequently converges uniformly and continuously in $s$.

At even integers $s=k\ge0$, the series in $u$ terminates by the difference formula. Its value at 1 is $E_k/2$, where $1/\cosh x=\sum E_k x^k/k!$. Indeed the exponential generating function in $k$ before specialization is the rational expression $e^x/(1+(u/(2-u))e^{2x})$, whose specialization is $1/(2\cosh x)$. Equivalently $E_k/2=L(-k,\chi_{-4})$ by the negative-integer Dirichlet formula. In the Washington convention, the standard interpolation gives $\zeta_2(-k)=L(-k,\chi_{-4})$ for these even $k$: the Teichmüller twist at $1-(k+1)$ is $\omega^{-(k+1)}=\chi_{-4}$ on odd integers, and this character already vanishes on evens. Let $k=2^j-2$ tend to $-2$ in $\mathbb Z_2$. Continuity on both sides gives $f_2(1)=\zeta_2(2)$. Beukers specifies this zeta normalization and the irrationality theorem, including the distinction from the identically vanishing odd-character $L$-function in that convention. [Beukers, introduction and §13](https://webspace.science.uu.nl/~beuke106/padicL.pdf) · [Calegari, Theorem 4.2](https://www.math.uchicago.edu/~fcale/papers/Beukers.pdf)

## The dyadic gain and the simultaneous requirement

Let $0<\epsilon\le1/2$ and take the coefficient Gauss norm in $u$ with real radius $R_0=2^{1-\epsilon}$. From (2), $2^{s_2(j)}\le j+1$ gives
$$
 \|f\|_{R_0}\le 2R_0\sup_{j\ge0}(j+1)2^{-2\epsilon j}
       \le \frac4{1-2^{-2\epsilon}}\le\frac4\epsilon.
$$
Here $(j+1)t^j\le\sum_{i=0}^j t^i$ for $0<t<1$, and $1-2^{-2\epsilon}\ge\epsilon$ on this interval by concavity. For $E=P(u-1,f(u))$, integral centered coefficients imply $\|E\|_{R_0}\le R_0^n(4/\epsilon)^m$. The first $M$ coefficients vanish, so $|E(1)|_2\le R_0^{-M}\|E\|_{R_0}$. If $D=M-n\ge2m>0$, choosing $\epsilon=m/D$ gives the finite bound
$$
                v_2(W(\eta))\ge D-m-m\log_2(4D/m).                         \tag{3}
$$
This proves (1) because $(m/n)\log(n/m)\to0$. For $m=0$, use any fixed $\epsilon$ and let $\epsilon\downarrow0$.

For an exact endpoint $W=d_n S_j$ with $d_n\ne0$ and $S_j=1+X^{t}+X^{2t}$, the three summands at $\eta$ have distinct valuations. Thus $v_2(d_n)=v_2(W(\eta))+2t$. The same lower bound (1) on $v_2(d_n)$ holds for a nonzero constant endpoint. In particular exact monic $S_j$ is impossible for all sufficiently large indices in this regime, even with one extra interior $X$-degree. More generally for an exactly monic integral endpoint of degree $k$, $v_2(W(\eta))=-k$. Combining the divisor of $d_n$ with the [real endpoint estimate](cyclotomic.md) and $S_j(G)\ge1$ gives
$$
 \liminf n^{-1}\log H(P)\ge L_\lambda+(\lambda-1)\log2,\qquad
 L_\lambda=\lambda\log(3+\sqrt8)-\log4.                                    \tag{4}
$$
This applies to the scalar and fixed-exact-shape constructions, with $m=o(n)$. At $\lambda=19/12$ the right side exceeds $1.80$.

For arbitrary prescribed-residue endpoints with primitive part irreducible of unbounded degree, suppose that $m=o(n)$ and $\log H(P)=o(n)$, at any fixed $\lambda>1$. Then (1) implies that $\eta$ must be transcendental. To see this, assume $\eta$ algebraic of degree $d$ and choose a positive integer $b$ with $b\eta$ an algebraic integer. Since the primitive endpoint degree eventually exceeds $d$, $W(\eta)\ne0$. The nonzero integer norm of $b^m W(\eta)$ has ordinary absolute value at most
$$
 ((m+1)H(P))^d b^{md}\prod_{\sigma:\mathbb Q(\eta)\hookrightarrow\mathbb C}
                          \max(1,|\sigma\eta|)^m.
$$
Since $\mathbb Q(\eta)$ embeds in $\mathbb Q_2$ at the chosen place, that norm's $v_2$ is at least $v_2(b^mW(\eta))$, all remaining local integral valuations being nonnegative. Thus $v_2(W(\eta))\le d\log_2((m+1)H(P))+O_\eta(m)=o(n)$, contradicting (1). The same argument applies whenever $W(\eta)\ne0$ would follow from algebraicity of $\eta$. In particular the [uncut profile](all-degrees.md) allows at most a one-degree loss modulo 5 and rules out each rational factor of degrees $2,\ldots,2t-1$. The established irrationality of $\eta$ rules out its being the root of a linear factor. The proof also works with $m$ fixed before $n\to\infty$ along the profile and then unbounded $m$, when the height rates $h_{m+1}\to0$: choose $2t>d$ and $d h_{m+1}<(\lambda-1)\log2$. Consequently these successful high-contact hypotheses would force transcendence of both the real $G$ and the separate dyadic $\zeta_2(2)$ at $19/12$. The lower-contact ratios below one have no positive dyadic gain in this argument.

[Exact series and normalization checks](replay_dyadic_endpoint.py)
