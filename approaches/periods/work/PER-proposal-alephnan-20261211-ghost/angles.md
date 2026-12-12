# The two extra angles

We prove the integral identity for $E$ in
[Theorem 1](proof.md#3-the-logarithm-and-the-endpoint).
Put $\rho=1/\sqrt2$, $\lambda=(1-i)/2$, $\eta=e^{i\pi/3}$.
For $\xi\in\{1,\eta,\bar\eta\}$ define
$$
 P_\xi(z)=2(1-\lambda\xi z)(1-\bar\lambda\xi/z)
          =2-2\xi w+\xi^2 .
$$
Then $C_1=P_1$ and $C_6^*=P_\eta P_{\bar\eta}$. With
$v=\pi/4-u$ on $z=e^{iu}$ we have
$$
 C_1=2|1-\rho e^{iv}|^2,\qquad
 C_6^*=4\prod_{\pm}|1-\rho e^{i(v\pm\pi/3)}|^2 .
$$
Let $I_j$ denote the integral in $du$ from $0$ to $\pi/4$ of
$\log C_1$ for $j=1$ and $\log C_6^*$ for $j=6$. Expanding the
logarithms by absolutely convergent series, set
$D_\gamma=\operatorname{Im}\operatorname{Li}_2(\rho e^{i\gamma})$.
Then
$$
 I_1=(\pi/4)\log2-2D_{\pi/4},\qquad
 I_6=(\pi/2)\log2-2(D_{7\pi/12}+D_{-\pi/12}).
$$
The two lower-limit sine series for $I_6$ cancel.

Here is a direct evaluation. Write
$\mathcal C(t)=\sum_{m\ge1}\sin(mt)/m^2$.
On intervals away from $2\pi\mathbb Z$ its derivative is
$-\log|2\sin(t/2)|$. Indeed the differentiated cosine series
converges locally uniformly by summation by parts, and the same
bound holds with a radial factor $r^m$ for $0<r<1$. Its sum
follows by letting $r$ tend to one in
$-\operatorname{Re}\log(1-re^{it})$.

For $v_\gamma=\rho e^{i\gamma}$ let
$\delta=-\arg(1-v_\gamma)$ using the principal argument. For
$0<|\gamma|<\pi$ we have
$$
 D_\gamma-\delta\log\rho
 =\tfrac12\big(\mathcal C(2\gamma)+\mathcal C(2\delta)
                          -\mathcal C(2\gamma+2\delta)\big).
$$
To verify this, vary $\rho$ between zero and one with $\gamma$
fixed. Differentiation of the dilogarithm gives
$dD_\gamma=\delta\, d\log\rho$. The differential of the right
side is $-\log\rho\,d\delta$ by
$\rho=\sin\delta/\sin(\gamma+\delta)$, from the triangle with
vertices $0,1,v_\gamma$. Both sides tend to zero as $\rho\to0$.

At $\rho=1/\sqrt2$ the three pairs $(\gamma,\delta)$ are
$(\pi/4,\pi/4)$, $(7\pi/12,\pi/6)$, $(-\pi/12,-\pi/6)$,
by direct substitution. Since $\mathcal C(\pi/2)=G$, the first
gives $D_{\pi/4}=G-(\pi/8)\log2$. The last two give
$$
 D_{7\pi/12}+D_{-\pi/12}
 =\tfrac12\big(2G-\mathcal C(\pi/6)-\mathcal C(5\pi/6)\big)=G/3.
$$
For the last equality sum $\mathcal C(t+2j\pi/3)$ over $j=0,1,2$.
The sine series leaves $\mathcal C(3t)/3$, so at $t=\pi/6$ the
two positive-angle terms sum to $4G/3$. We conclude that
$$
 I_1=(\pi/2)\log2-2G,\qquad I_6=(\pi/2)\log2-2G/3 .
$$
