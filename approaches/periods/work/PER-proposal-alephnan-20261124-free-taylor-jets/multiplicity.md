# An endpoint multiplicity bound from a single Taylor condition

Fix a desired exponent $T>0$. Put $\gamma=\log(3+\sqrt8)$, $t=(T+2+\log4)/\gamma$, and $H_s=\sum_{j=1}^s1/j$. For every sufficiently large integer $s$ take
$$
 h=1,\qquad \lambda=\tfrac12\sqrt{s/H_s},\qquad
 k=\left\lfloor\frac{\lambda-t}{1+t(1+H_s)}\right\rfloor.
$$
For each such $s$ let $n\to\infty$. Consider **all** integer forms $P(y,X)$ of bidegree at most $(n,s)$ and coefficient height $\le e^n$ satisfying the **one** condition
$$
 P(u-1,f(u))=O(u^{\lfloor\lambda n\rfloor}).
$$
There are forms with $W(X)=P(0,X)\ne0$ for every sufficiently large $n$. Every allowed form satisfies, for all sufficiently large $n$,
$$
 |(\partial_y^i\partial_X^a P)(0,G)|\le e^{-Tn}\qquad(0\le i+a\le k).       \tag{3}
$$
In particular the number of derivative orders beyond the value grows as
$$
k\sim \frac{\sqrt{s}}{2t(\log s)^{3/2}}\qquad(s\to\infty).
$$
If $G$ had algebraic degree $d$ and primitive minimal polynomial $A$, set $T=d$. Then $A^{k+1}\mid W$ for every sufficiently large $n$ at each fixed eligible $s$. The ratio $(k+1)/s$ tends to zero. A contradiction would need independent control of repeated factors of $W$, or enough multiplicity to exceed its degree.

## Existence and free Taylor orders

[PR #46, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md) applies because $(2H_s\lambda^2+\lambda\log2)/(s+1-\lambda)\to 1/2$ and $1<\lambda<s+1$ for large $s$. It supplies the single Taylor contact with an integral nonzero endpoint.

For $1\le a\le k$, use only $b=0$ on the left of (2) in [the prime estimate](arithmetic.md), and put $x=t$. The definition of $k$ gives $(\lambda-t)/a\ge1+t(1+H_s)$. The available prime weight is therefore greater than $h+\log2+4tH_{s-a}$. It follows that all $J_a(u)=P^{[a]}(u-1,f(u))$ have order at least $\lfloor tn\rfloor$ at 0; $J_0$ already does by hypothesis. No derivative row has been added to the integer construction.

## From the Taylor point to real Catalan derivatives

Apply the conformal estimate of [PR #50, direct matching theorem](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md) to each $J_a$. For clarity, its disk sends $v$ to $u=8v/(1+v)^2$ and $x_0=3-\sqrt8$ to $u=1$. With $A(v)=x_0(1+v)^2/(1-x_0v)^2$, one has $|A(v)|\le1$, $|(u(v)-1)A(v)|\le1$ on the disk and $A(x_0)=1/4$. The maximum principle on $|v|\le\rho<1$, $x_0<\rho$, bounds $A(v)^n J_a(u(v))$ by $O_{s,\rho}(n e^n)(|v|/\rho)^{\lfloor tn\rfloor}$ there. On the circle of radius $1/n$ about $x_0$, division by $A(v)^n$ changes the exponential rate by $\log4$ and $|v|^{\lfloor tn\rfloor}$ has rate $-t\gamma$. Cauchy estimates for the fixed number of required derivatives, the nonzero derivative $u'(x_0)$, and then $\rho\uparrow1$ show that
$$
 \limsup_{n\to\infty}\frac1n\log |J_a^{(i)}(1)|\le 1+\log4-t\gamma=-T-1.
$$
Constants may depend on fixed $s,a,i,\rho$ but the bound is uniform over the forms.

To recover partial derivatives, for local analytic $H(y,X)$ the derivative of $H(u-1,f(u))$ equals $H_y(u-1,f(u))+f'(u)H_X(u-1,f(u))$. Inductively each evaluated $\partial_y^i\partial_X^a P$ is a linear combination, with fixed coefficients from the derivatives of $f$ at 1, of derivatives $J_{a+j}^{(l)}(1)$ with $j+l\le i$. Divided-derivative factorials depend only on $s$. This gives (3). Taking $T=d$ makes every $W^{[a]}(G)$ through $a=k$ zero under the algebraic hypothesis: these values have a fixed common clearing denominator in the ring of integers, and the other $d-1$ embeddings are $O_{s,G}(e^n)$ each. A nonzero norm has a fixed positive lower bound. Separability and Gauss's lemma yield the stated divisibility.

## Limitation of the explicit rule

The following bound concerns the particular prime-weight criterion (2) in [the arithmetic proof](arithmetic.md). It allows iteration in *both* directions of the derivative index, in any order. It does not upper-bound the actual vanishing orders or the possibilities of a different denominator estimate.

Start from $\tau_0=\lambda$ and $\tau_a=0$ for $1\le a\le s$. Allow any sequence of increases of $\tau_a$ for $a\ge1$ certified by (2), keeping $\tau_0$ fixed. For $h=1$ and the $\lambda$ above, no such sequence can show a fixed positive order $x n$ at an index $a\gg_x \lambda/\log s$. Thus iteration using this rule has the same order of growth in $s$ as the displayed single-step theorem.

Here are details. For $L=\log s$ sufficiently large set $C=64$, $K=128$, $\theta=1-K/L\in[1/2,1)$, $U_0=\lambda$ and $U_a=C\lambda/(L a^\theta)$ for $a\ge1$. In (2) move both sums to the left and divide by 4. At the trial height $x=U_a$ with all other coordinates bounded by $U_b$, the incoming sum is at most
$$
 \lambda/a+U_a\left(2L/K+6\right).
$$
In fact for $1\le b\le a/2$ one has
$$
 \sum_{b\le a/2}\frac{(a/b)^\theta-1}{a-b}
 \le 2 a^{\theta-1}\sum_{b\le a/2}b^{-\theta}\le 2+2/(1-\theta).
$$
For $a/2<b<a$ the mean-value theorem bounds each normalized summand by $4/a$. For $a\le s^{2/3}$ the outgoing sum from $b\ge2a$ alone is at least
$$
 (1-2^{-1/2})U_a\left(L/3-O(1)\right)
$$
by the harmonic sum. Since $\lambda/a\le L U_a/C$ and $1/C+2/K=1/32<(1-2^{-1/2})/3$, the outgoing sum exceeds the incoming one in this range for sufficiently large $s$. For $a>s^{2/3}$ even the incoming bound tends to zero uniformly: $a^{1-\theta}\le e^K$ and $\lambda=O(\sqrt s)$ give $O(e^K\lambda/a)=o(1)$. It is then less than $h/4$. In neither range can (2) certify $x=U_a$. Its left-minus-right is nonincreasing in $x$ and nondecreasing in other coordinates. Starting with zero at every $a\ge1$, an induction therefore bounds every update by $U_a$. Finally $U_a\le Ce^K\lambda/(a L)$ gives the claim for any fixed target.

[PR #50's grouped continuations](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/many-loops.md) give derivative orders of size $(s/\log s)^{1/8}$ in the same one-contact setting. Its separate direct-matching theorem imposes derivative equations in the lattice itself. The present exponent uses the arithmetic of the *single-contact* forms.
