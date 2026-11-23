# What a zero of P at G does to the Apéry sequence

Write $\phi=(1+\sqrt5)/2$ and $\lambda=\phi^5=(11+5\sqrt5)/2$. Let $G=L(2,\chi_{-4})$, where the primitive odd character has values $1,-1$ at $1,3\bmod4$. Zudilin's recurrence has two rational solutions $u,v$, initialized by $(u_0,u_1)=(1,7/4)$ and $(v_0,v_1)=(0,13/8)$. Write $r_n=Gu_n-v_n$. For $n\ge1$ every solution satisfies

$$
w_{n+1}=\alpha(n)w_n+\beta(n)w_{n-1},\qquad
\alpha(x)=\frac{q(x)}{D(x)},\quad
\beta(x)=\frac{(2x-1)^2(2x)^2h(x+1)}{D(x)},
$$

where $h(x)=20x^2-8x+1$, $D(x)=(2x+1)^2(2x+2)^2h(x)$ and
$q(x)=3520x^6+5632x^5+2064x^4-384x^3-156x^2+16x+7$.
The source inputs are the recurrence and $v_n/u_n\to G$. The integral scale below requires a separate check. [Zudilin v3, (2)–(4), Theorem 1, (8) and Lemma 5](https://arxiv.org/pdf/math/0201024)

## 1. The signed product from adjacent approximants

Define $W_n=u_nv_{n+1}-u_{n+1}v_n$. At zero $W_0=13/8$. At every $n\ge1$ the recurrence gives $W_n=-\beta(n)W_{n-1}$. Substituting the ratio of successive terms in the following expression proves it at all $n\ge0$.

$$
W_n=\frac{(-1)^nh(n+1)}{8(2n+1)^2(n+1)^2},\qquad
(-1)^n n^2 W_n\longrightarrow\frac58 .
$$

Both solutions have positive terms for $n\ge1$. Put $x_n=u_n/u_{n-1}$. Then $x_{n+1}=\alpha(n)+\beta(n)/x_n$, where $\alpha(n)\to11$ and $\beta(n)\to1$. Eventually $x_n\ge5$, since $\alpha(n)>5$ and $\beta(n)>0$. The same recurrence now bounds $x_n$ above. Since $\lambda=11+1/\lambda$, the limsup of $|x_{n+1}-\lambda|$ is at most $1/(5\lambda)$ times the limsup of $|x_n-\lambda|$. Thus $x_n\to\lambda$.

The consecutive increments of $v_n/u_n$ are $W_n/(u_nu_{n+1})$. Telescoping to the source limit and multiplying by $u_n^2/W_n$ gives

$$
\frac{u_n r_n}{W_n}
=\sum_{j\ge0}\frac{W_{n+j}}{W_n}\frac{u_n^2}{u_{n+j}u_{n+j+1}}
\ \longrightarrow\
\sum_{j\ge0}\frac{(-1)^j}{\lambda^{2j+1}}
=\frac1{\lambda+\lambda^{-1}}=\frac1{5\sqrt5}.
$$

For fixed $j$ both ratios have the displayed limits. Uniformly in $j\ge0$ and large $n$, the explicit determinant bounds $|W_{n+j}/W_n|$ by an absolute constant, since $|W_n|\asymp(n+1)^{-2}$. The ratio bound $x_n\ge5$ gives a majorant $C5^{-2j-1}$. In particular

$$
u_n r_n\sim\frac{(-1)^n}{8\sqrt5\,n^2}.
\tag{1}
$$

This argument gives the quadratic constant directly from the recurrence.

## 2. Normalization of the integral and both leading constants

Let $I_n$ be the unscaled integral in Zudilin's (6). With the initial values above the identity is $r_n=(-1)^n I_n/8$. The printed factor $1/4$ would give $r_0=2G$. Yadav already records the $1/8$ correction and the resulting recessive asymptotic. Here are checks of the scale at zero and for every index. [Zudilin v3, Theorem 3 and §3](https://arxiv.org/pdf/math/0201024) · [Yadav, March 2026, §§3.2–3.3](https://rxiverse.org/pdf/2603.0043v1.pdf)

At zero, substitute $x=t^2$, $y=1-s^2$, integrate in $s$, and set $t=\sin\theta$. This gives

$$
I_0=4\int_0^{\pi/2}\frac{\theta}{\sin\theta}\,d\theta
=-8\int_0^{\pi/4}\log\tan v\,dv=8G.
$$

The boundary term in the integration by parts vanishes. For the last equality put $z=\tan v$. Integrating $(-\log z)/(1+z^2)$ yields the defining alternating odd-square series by the finite geometric remainder.

For all $n\ge0$ put $b=n+1/2$ and $c=n+1$. Expanding $(1-xy)^{-n-1}$ under the nonnegative integral and integrating both beta factors yields

$$
 I_n=\mathrm B(b,c)^2\,
 {}_3F_2\!\left(\begin{matrix}c,b,c\\ b+c,b+c\end{matrix}\,;1\right).
$$

In the transformation printed in Zudilin §3 take $a=3n+1$, the three equal parameters $n+1/2$, and the last $n+1$. Its excess condition is $1+a-(n+1/2)-(n+1)=n+1/2>0$. Multiplying the gamma factor of the transformation by $\mathrm B(b,c)^2$ gives

$$
\frac{\Gamma(3n+2)\Gamma(n+1/2)^3\Gamma(n+1)^2}
{\Gamma(2n+3/2)^3\Gamma(2n+1)}.
$$

This is exactly the unsigned prefactor of the same $\,{}_6F_5(-1)$ in (8), including the $n!$ there. Thus the source's $F_n$ in (8) equals $(-1)^n I_n$. Lemma 5 and the definitions immediately following it give $F_n=8r_n$. The factor is fixed at every index.

Write $I_n=\int_{[0,1]^2} f(x,y)^n g(x,y)\,dx\,dy$, where

$$
 f=\frac{xy(1-x)(1-y)}{1-xy},\qquad
 g=\frac1{\sqrt{x}\sqrt{1-y}(1-xy)}.
$$

The integral of $g$ is finite by the evaluation of $I_0$. The phase $f$ extends by zero to the boundary, including $(1,1)$ since $(1-x)(1-y)/(1-xy)\le\min(1-x,1-y)$. Its critical equations in the interior are $1-2x+x^2y=1-2y+y^2x=0$. Subtraction gives $x=y$ and then the unique interior solution is $s=\phi^{-1}$. At $(s,s)$, $f=\phi^{-5}$ and $g=\phi^{5/2}$. The negative Hessian of $\log f$ has diagonal $s^{-2}+s^{-4}-1$ and off-diagonal $-s^{-2}$. Its eigenvalues are $\sqrt5\,\phi^2$ and $\phi^5$.

Outside a small fixed ball about $(s,s)$ the contribution is bounded by $I_0(\phi^{-5}-\epsilon)^n$ for some $\epsilon>0$. Inside the ball, scaling displacements by $\sqrt n$ gives a Gaussian integral. Taylor's theorem and the positive Hessian eigenvalues give an integrable majorant $C\exp(-c|v|^2)$ in the scaled coordinates. The leading factor for $I_n$ is $2\pi g(s,s)/(n\sqrt{\sqrt5\,\phi^7})$. Dividing by eight and using (1) gives

$$
 r_n\sim B\,\frac{(-1)^n\lambda^{-n}}n,\qquad
 u_n\sim A\,\frac{\lambda^n}n,\qquad
 B=\frac{\pi}{4\,5^{1/4}\phi},\qquad A=\frac{\phi}{2\pi\,5^{1/4}} .
\tag{2}
$$

The corrected integral also recovers $v_n/u_n\to G$ directly. Its absolute value is bounded by $I_0\phi^{-5n}/8$, while the positive $u_n$ grow by the ratio argument, which uses only the recurrence.

## 3. Every polynomial degree and multiplicity

For a real polynomial $P$ of exact degree $d\ge1$ form $s_n(P)=u_n^d P(v_n/u_n)$ and $S_P(z)=\sum_{n\ge0}s_n(P)z^n$. These are termwise products of rational sequences when $P\in\mathbb Q[X]$. Let $m$ be the multiplicity of $G$ as a root, with $m=0$ when $P(G)\ne0$. Set

$$
 \sigma=(-1)^m\lambda^{d-2m},\qquad
 K=\frac{(-1)^mP^{(m)}(G)}{m!}\,A^{d-m}B^m .
$$

**Proved here.** For each such $P$, $s_n(P)\sim K\,\sigma^n/n^d$. Indeed, Taylor expansion at $G$ with $v_n/u_n=G-r_n/u_n$ gives the term $(-1)^mP^{(m)}(G)u_n^{d-m}r_n^m/m!$. All higher terms have an extra factor $O(|r_n/u_n|)$. Formula (2) gives the conclusion and $K\ne0$.

The radius of $S_P$ is $\lambda^{2m-d}$. In particular $P(G)=0$ if and only if the radius is strictly greater than $\lambda^{-d}$. More precisely, with $\Theta=t\,d/dt$,

$$
 \Theta^{d-1}\big[S_P(t/\sigma)\big]\sim
 K\log\frac1{1-t}\qquad(t\uparrow1).
\tag{3}
$$

After $\Theta^{d-1}$ the $n$th coefficient is $(K+o(1))/n$. Subtract $K\sum_{n\ge1}t^n/n$ and bound the difference on the tail by $\epsilon\sum_{n\ge1}t^n/n$ after a sufficiently large index. The finite initial segment is bounded at $1$. This proves the radial assertion without a hypothesis about continuation on the rest of the circle.

In fact $S_P$ is transcendental over $\mathbb C(z)$ for every real $P$ of positive degree. If it were algebraic, each derivative would be algebraic by implicit differentiation of its minimal polynomial in characteristic zero. An algebraic function $y(t)$ cannot diverge at the logarithmic rate in (3). To see this, write a polynomial relation as $\sum_k(1-t)^k b_k(y)=0$ and divide by the lowest occurring power of $1-t$. Every higher term tends to zero since $(1-t)|y|^j\to0$ for every fixed $j$. The remaining nonzero polynomial $b_k(y)$ cannot tend to zero as $|y|\to\infty$.

For a primitive irreducible quadratic $P=a+bX+cX^2$ over $\mathbb Z$, $c>0$, the hypothesis $P(G)=0$ gives $m=1$ and

$$
 s_n(P)\sim-\frac{P'(G)}{8\sqrt5}\frac{(-1)^n}{n^2}.
\tag{4}
$$

Its radius would be exactly one and the logarithm in (3) occurs on approach to $z=-1$. If $P(G)\ne0$ the corresponding radius is $\lambda^{-2}$ and the logarithm occurs on approach to $z=\lambda^{-2}$. The arithmetic question is which radius occurs for each integer polynomial. The transcendence conclusion in this section concerns the generating function.

**An algebraic control.** The unit-radius case can occur for rational sequences with a known quadratic limit. Take $\mu=-1/\lambda$, $L_n=\lambda^n+\mu^n\in\mathbb Z$, $U_n=L_n/(n+1)$ and $V_n=L_{n+1}/(n+1)$. Then $V_n/U_n\to\lambda$. For $P_*(X)=X^2-11X-1$ its termwise expression is exactly
$$
 (V_n-\lambda U_n)(V_n-\mu U_n)
 =-\frac{(\lambda-\mu)^2(\lambda\mu)^n}{(n+1)^2}
 =-\frac{125(-1)^n}{(n+1)^2}.
$$
This comparison realizes the logarithmic derivative behavior with an algebraic limiting number and explains the need for information beyond the analytic asymptotic.
