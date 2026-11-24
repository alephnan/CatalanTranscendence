# The same integer polynomials at the dyadic Catalan endpoint

Define $b_r=4^r/((2r+1)\binom{2r}{r})$ and the convergent dyadic Ramanujan value
$$
 \gamma=\tfrac12\sum_{r\ge0}\frac{b_r}{2r+1}\in\mathbb Q_2 .
$$
The series also converges to the ordinary $G$ over the reals. Its dyadic value coincides with the limit of Calegari's original recurrence in the separately submitted Ramanujan calculation. Here the displayed dyadic series fixes the normalization; none of our proofs uses an identification between an algebraic conjugate of $G$ and $\gamma$. [PR #41, pinned dyadic equivalence](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md) · [Calegari's 2013 question and recurrence](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/)

### The connection and the two values of the companion

Retain $f(u)=F(u/(2-u))$, $y=u-1$ and $J(z)=(\arctan\sqrt z)/\sqrt z$. The following are identities of rational formal series at $u=0$, with $q=u(2-u)$:
$$
 f(u)=(1-u/2)\sum_{r\ge0}\frac{b_r}{2r+1}q^r,\qquad
 J(u/(2-u))=(1-u/2)(1-u)\sum_{r\ge0}b_r q^r.                     \tag{5}
$$
For real $x$ near zero, $x^2=u/(2-u)$, and $v=2\arctan x$ gives $\sin v=2x/(1+x^2)$, $\cos v=1-u$, and $q=\sin^2 v$. The Taylor series for $\arcsin z/(z\sqrt{1-z^2})$ is $\sum b_r z^{2r}$: differentiation of $\arcsin z$ gives the recursive coefficients $b_0=1$, $b_{r+1}/b_r=2(r+1)/(2r+3)$. Substituting $v=2\arctan x$ into $xF(x^2)=\int_0^x (\arctan t)/t\,dt$ gives half the integral of $v/\sin v$ from 0 to $2\arctan x$. Integration of the preceding power series in $\sin v$ proves the first identity. The second follows from the same series before integration. Taking $x\uparrow1$ gives the asserted real sum by monotone convergence for the nonnegative Ramanujan terms.

Over $\mathbb Q_2$, $v_2(b_r)=2r-S_2(r)$ where $S_2$ is the binary digit sum, by the factorial valuation in the central binomial coefficient. On the closed dyadic unit disk $|u|_2\le1$ the polynomial $q$ has Gauss norm at most 1 and $b_r\to0$, so both right sides converge as restricted power series. They specialize to $f(1)=\gamma$ and $J(1)=0$ at this place; over the reals the companion instead gives $\pi/4$. This is a specialization of two *different* convergent local germs.

For every fixed $a\le s$,
$$
 v_2([u^j]f(u)^a)\ge j-O_s(\log(j+2)).
$$
To see this, raise the first identity of (5) to the $a$th power. A product of $a$ coefficients with indices summing to $r$ has valuation at least $2r-O_s(\log(r+2))$. The polynomial $q^r=u^r(2-u)^r$ has coefficient at order $j'$ of valuation at least $2r-j'$ for $r\le j'\le2r$. Their sum is at least $j'-O_s(\log(j'+2))$. The factor $(1-u/2)^a$ changes the bound by a constant depending on $s$. The coefficient estimates in [Theorem 1](forms.md) follow. More generally, since $(u-1)^i$ is an integral polynomial of degree at most $n$, any Taylor coefficient of the integral form $R(u)$ at an index $r\ge M$ has valuation at least $r-n-O_s(\log(r+2))$. Translation $u=1+y$ multiplies individual terms only by the integers $\binom{r}{j}$. It follows for *every* $j\ge0$, uniformly, that
$$
 v_2([y^j]R(1+y))\ge M-n-O_s(\log(n+2)).                        \tag{6}
$$
Here $M/n$ stays fixed above 1. Orders below $M$ vanish at the Taylor origin; the sum converges dyadically after translation. In particular the very same $W=P(0,X)$ satisfies this bound at $\gamma$. This uses the integer normalization of $P$. Removing the content of $W$ may change the dyadic bound and is not done in (6).

### Linear contact under an algebraic hypothesis at the dyadic place

Suppose **only for this paragraph and the rest of the section** that $\gamma$ is algebraic of exact degree $e$, with a fixed embedding of $K=\mathbb Q(\gamma)$ into $\mathbb Q_2$. Write
$$
 A(y)=\frac{1-y}{\sqrt{1-y^2}},\quad T(y)=\tfrac12\int_0^y\frac{\arcsin v}{1-v^2}\,dv,\quad
 B(y)=A(y)(\gamma+T(y)).
$$
These are formal power series with the square root equal to 1 at zero. Indeed $D=(1-y^2)\partial_y+1$ annihilates $A$, and solving the companion equation with initial value 0 gives $J=A\arcsin(y)/2$. Solving $Df=J$ with initial value $\gamma$ then gives $B$. Uniqueness for the ordinary ODE at zero proves that the Taylor series of the dyadic continuation of $f(1+y)$ is $B(y)$.

For any fixed $b>0$ satisfying
$$
 e h+\big(2eH_s+(e-1)\log2\big)b < (\lambda-1)\log2,                \tag{7}
$$
**all** the short forms of Theorem 1 satisfy $\operatorname{ord}_{y=0}P(y,B(y))>\lfloor bn\rfloor$ for all sufficiently large $n$. The assertion and its uniformity concern normalized Taylor coefficients, rather than derivatives with factorial denominators lost in a bound.

Here are coefficient details. The coefficients of $A(y)$ are bounded at infinity by 1 termwise, with dyadic denominators dividing $2^r$ in degree $r$ and no odd denominators. For $T$, use $\arcsin y=\sum_{i\ge0}\binom{2i}i y^{2i+1}/(4^i(2i+1))$. In degree $m=2r+2$, the integral divides its coefficient by $2m$ after summing over $i\le r$. Individual terms have odd denominator dividing $L_o(m)^2$, and dyadic denominator dividing $2^{m+O(\log(m+2))}$. Their complex absolute values give a polynomial bound on the coefficients. For a product contributing to $[y^j]B^a$ with $a\le s$, order the indices from the $T$ factors; the $i$th largest is at most $j/i$. Powers of $A$ contribute only their dyadic powers to the denominator. A single constant integer clears the algebraic denominators of all $\gamma^a$ for $a\le s$. Consequently the coefficient $S_j=[y^j]P(y,B(y))$ can be made an algebraic integer by multiplying by a positive integer $d_j$ with
$$
 v_2(d_j)\ge j,\qquad
 \log d_j\le (\log2+2H_s)j+o(n)
$$
uniformly for $0\le j\le b n$. For instance take the fixed clearing integer, an additional $2^{j+O_s(\log(n+2))}$ with a sufficiently large nonnegative exponent correction, and $\prod_{i\le s}L_o(\lfloor j/i\rfloor)^2$. Uniformity of the PNT error on this initial range follows by splitting off a fixed finite prefix. At each archimedean embedding, $|S_j|\le e^{hn+o(n)}$ uniformly in this range: the finite powers of $A,T$ have polynomial coefficient growth and at most $n+1$ rows of $P$ contribute.

If nonzero, the integer norm of $d_j S_j$ has absolute value at most $\exp(ehn+e(\log2+2H_s)j+o(n))$. The prescribed dyadic embedding and (6) make that norm divisible by $2^{M-n+j-O_s(\log n)}$, all other local factors being integral. For (7) these bounds are incompatible throughout the range. This proves the contact assertion.

The hypothetical local branch is one curve. Even many vanishing Taylor coefficients along this curve do not imply that all partial derivatives of $P$ vanish at $(0,\gamma)$. If $G$ and $\gamma$ are algebraic conjugates, both this contact and the separate mixed derivatives in [Theorem 2](multiplicity.md) apply, including at conjugate endpoints by applying embeddings to the rational equations. These conclusions supply no contradiction. In particular (7) gives $eb<(\lambda-1)\log2/(2H_s)<\lambda$; merely adding these conjugate conditions does not overdetermine the original underdetermined system for arbitrarily large $s$ with fixed $\lambda,e$.
