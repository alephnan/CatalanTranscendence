# The exact dyadic remainder

Let $v=v_2$, $s_2(n)$ count the ones in the binary expansion of $n$, and $P_k(x)=\binom{x}{k}$. We prove, for every integer $n\ge1$,
\[
             v(r_n-\eta)=t_n:=6n-4s_2(n)-1 .                       \tag{1}
\]
Here $r_n$ and the sign of the dyadic target are defined in the [claim review](README.md).

## A weighted Volkenborn moment

On a polynomial $f$ let $Vf=\lim_{l\to\infty}2^{-l}\sum_{0\le j<2^l} f(j)$. The generating function for $V[(1+u)^x(1+v')^x]$ is $\log((1+u)(1+v'))/(u+v'+uv')$, by summing a geometric progression first. On the other hand, as a formal power series over $\mathbb Q$,
\[
 \int_0^1\frac{dt}{(1+ut)(1+v'(1-t))}
    =\frac{\log(1+u)+\log(1+v')}{u+v'+uv'} .
\]
Partial fractions prove the identity, with removable specializations interpreted formally. The elementary beta integral for $t^a(1-t)^b$ gives
\[
 V(P_aP_b)=(-1)^{a+b}\frac{a!\,b!}{(a+b+1)!}.
\]
In particular $I_k=V(P_k^2)$ has valuation $-s_2(k)$, including $k=0$.

Suppose $U(x)=\sum_{j\ge0}u_jx^j$ has odd constant in $\mathbb Z_2$, $v(u_1)\ge2$, and $v(u_j)\ge j$ for $j\ge2$. Then
\[
                  v\big(V(P_k^2 U)\big)=-s_2(k).                  \tag{2}
\]
Indeed $x^jP_k$ is an integral linear combination of $P_{k+i}$ for $0\le i\le j$, by $xP_b=bP_b+(b+1)P_{b+1}$. In absolute value at 2 the ratio $V(P_kP_{k+i})/I_k$ costs at most $\lceil i/2\rceil$ bits. Its denominator before cancellation is $(2k+2)\cdots(2k+i+1)$ and its numerator is $(k+1)\cdots(k+i)$. All even factors of the denominator occur as $2(k+1),\ldots,2(k+\lceil i/2\rceil)$. After dividing by $I_k$, the contribution of $j\ge1$ is therefore even and tends to zero 2-adically with $j$. The polynomial integrals can be taken termwise. For example the finite dyadic average of $P_b$ is $\binom{2^l-1}{b}/(b+1)$, uniformly bounded by $2^{\lfloor\log_2(b+1)\rfloor}$ in dyadic absolute value. The binomial-basis coefficients of an integer-valued polynomial are integral. This proves uniform convergence of the averaged series after multiplication by $u_j$, even with degree $2k+j$.

## Evaluation of the alternating derivative

Let $B=Q(-1)$ in the simultaneous construction and
\[
 C=\frac{2^{2n}(2n)!}{B},\qquad
 T(x)=\prod_{a=0}^{2n}(1+2x+2a)^{-1},\qquad h(x)=P_n(x)^2T(x).
\]
The Mellin product and the alternating-functional identities of the predecessor give
\[
                  \eta-r_n=-\frac C4\,V\{h(2x+1)-h(2x)\}.         \tag{3}
\]
For the signs, its partial fractions are $Ch(x)=B^{-1}\sum_{k=0}^{2n}c_k/(1+2x+2k)$. The alternating solution $Jf(x)+Jf(x+1)=f(x)$ at $x=0$, differentiated once and multiplied by $-1/2$, gives $\eta-r_n$. The identity $Jg(x+2)-Jg(x)=g(x+1)-g(x)$, summed from $x=0$ in steps of two and divided by $2^{l+1}$, gives $(Jg)'(0)=V(g(2x+1)-g(2x))/2$. The series expansions here have coefficient valuations growing at least linearly apart from a fixed initial polynomial, so the expansions and the differentiation have the convergence justified in the predecessor's dyadic proof. That proof also gives $v(B)=-2v(n!)$ as $2n$ is even. Thus $v(C)=6n-3s_2(n)$ by Legendre's formula.

Write $\mathcal A$ for series with coefficient of $x^j$ in $2^j\mathbb Z_2$ for every $j$. It is a ring. A member with odd constant has inverse there. A square of such a unit has its linear coefficient in $4\mathbb Z_2$. Each factor in $T(2x)$ or $T(2x+1)$ is a unit with its linear coefficient in $4\mathbb Z_2$.

First take $n=2k+1$. Dividing $P_n(2x+1)$ by $P_k(x)$ gives an odd-denominator product of $k+1$ odd linear factors in $2x$ and therefore a unit of $\mathcal A$. Dividing $P_n(2x)$ by $P_k(x)$ gives $2(x-k)$ times a unit of $\mathcal A$, by separating the even factors in the falling factorial. Consequently
\[
            h(2x+1)-h(2x)=P_k(x)^2 U(x),
\]
where $U$ satisfies all hypotheses of (2). In particular the squared even factor $4(x-k)^2$ belongs to $\mathcal A$ and has linear coefficient in $4\mathbb Z_2$, so this subtraction preserves those hypotheses. The valuation of the integral is $-s_2(k)=1-s_2(n)$.

For $n=2k$, $E(x)=P_n(2x)/P_k(x)$ is a unit of $\mathcal A$ by the same factorization. Telescoping the factors of $T$ gives
\[
 h(2x+1)-h(2x)=P_k(x)^2 E(x)^2T(2x)(R(x)-1),\quad
 R(x)=\left(\frac{2x+1}{2x-2k+1}\right)^2\frac{4x+1}{4x+4n+3}.
\]
The first, squared factor lies in $1+4\mathcal A$, since its square root lies in $1+2\mathcal A$. The second factor is $1-(4n+2)/(4x+4n+3)$. Its constant is $3\bmod4$ and its coefficient at $j\ge1$ has valuation at least $2j+1$. Therefore $(R-1)/2$ has odd constant and its coefficient at $j\ge1$ has valuation at least $\min(j+1,2j)$. Thus $E(x)^2T(2x)(R-1)/2$ satisfies (2). The valuation of the integral is $1-s_2(k)=1-s_2(n)$. Substitution in (3) proves (1) in both cases.

As $t_{n+1}-t_n=2+4v_2(n+1)>0$, the rationals are all distinct, and $v(r_m-r_n)=t_n$ for every $m>n$. Because $v(\eta)=-1$ and $t_n\ge1$, the reduced denominator of every $r_n$ has valuation exactly one.
