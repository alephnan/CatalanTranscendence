# The prime-five quadratic center is a golden-ratio dilogarithm

Let $\varphi=(1+\sqrt5)/2$ and $K=\mathbb Q(\sqrt5)$. For the Catalan germ $f(u)=\sum_{r\ge0}(-u/(2-u))^r/(2r+1)^2$, the value in the [quadratic-center test](quadratic-centers.md) at $p=5$ is exactly
$$
f(1-\sqrt5/2)=\frac{\varphi^3}{24}\big(\pi^2-18\log^2\varphi\big).
$$
Consequently a sequence of the proposed prime-five, degree-$m$ Taylor lifts with $m\to\infty$, $m=o(n)$ and $\log H=o(n)$, at either $\lambda=4/5$ or $19/24$, would prove both that $G$ is transcendental and that $\pi^2-18\log^2\varphi\notin K$. The second conclusion uses the actual value of the germ and the norm inequality proved in the quadratic-center test. We have no unconditional proof of this field exclusion. The displayed dilogarithm evaluation is classical. The implication for the Taylor-lift hypothesis is its application here. [Dilogarithm, equation (20)](https://mathworld.wolfram.com/Dilogarithm.html)

## Evaluation

Write $z=\varphi^{-1}$, $q=\varphi^{-3}=\sqrt5-2$, and $\ell=\log\varphi$. Direct algebra gives $1-z=z^2$, $1+z=\varphi$, $(1-z)/(1+z)=q$ and $-(1-\sqrt5/2)/(1+\sqrt5/2)=q^2$. For $0<t<1$ let
$$
D(t)=\sum_{r=0}^{\infty}\frac{t^{2r+1}}{(2r+1)^2}=\frac{\operatorname{Li}_2(t)-\operatorname{Li}_2(-t)}2.
$$
It follows that $f(1-\sqrt5/2)=D(q)/q$. For $v=(1-t)/(1+t)$ the derivative of $D(t)$ is $-\log v/(2t)$, and the derivative of $D(v)$ with respect to $v$ is $-\log t/(2v)$. Therefore $D(t)+D(v)+\tfrac12\log t\log v$ is constant on $(0,1)$. Its limit at $t=0$ is $D(1)=\pi^2/8$. The product of logarithms tends to zero since $\log v=O(t)$.

Put $A=\operatorname{Li}_2(z)$, $B=\operatorname{Li}_2(z^2)$, $C=\operatorname{Li}_2(-z)$. Reflection at $z$, the even-term identity, and the Landen transformation at $-z$ give, respectively,
$$
 A+B=\pi^2/6-2\ell^2,\qquad A+C=B/2,\qquad C+B=-\ell^2/2.
$$
The even-term identity follows from the defining series. The other two follow from $\operatorname{Li}_2'(u)=-\log(1-u)/u$ and their values at zero by continuity. Solving these three linear equations gives $D(z)=(A-C)/2=\pi^2/12-3\ell^2/4$. Substituting $t=z$, $v=q$ in the previous identity now gives $D(q)=\pi^2/24-3\ell^2/4$. [NIST DLMF, §25.12(i)](https://dlmf.nist.gov/25.12#i)

The element $\varphi^3/24$ is a nonzero member of $K$. Thus the displayed evaluation converts the field exclusion of $f(1-\sqrt5/2)$ into precisely the stated exclusion of the real combination of periods. The argument establishes a necessary consequence of a particular sufficient criterion for transcendence. It yields no implication from the transcendence of $G$ alone to the field exclusion.

The [rational replay](replay_period_obstructions.py) independently checks the two concrete degree inequalities and both representations of the golden-ratio value.
