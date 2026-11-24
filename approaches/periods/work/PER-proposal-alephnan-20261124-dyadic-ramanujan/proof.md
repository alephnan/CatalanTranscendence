# The same Ramanujan sum over the reals and the dyadics

Use $G=\sum_{m\ge0}(-1)^m/(2m+1)^2=L(2,\chi_{-4})$ for the real Catalan constant. Set
$$
 c_j=\frac{4^j}{(2j+1)\binom{2j}{j}},\quad
 T_N=\frac12\sum_{j=0}^{N-1}\frac{c_j}{2j+1},\quad
 \eta=-\frac12\sum_{j\ge0}c_j^2\quad\text{in }\mathbb Q_2 .
$$
Let $S(n)$ be the binary digit sum and $v_2(2)=1$. In his May 2013 note Frank Calegari specifies a $2$-adic Catalan value by the limit of a particular rational recurrence and asks whether the Ramanujan series evaluates to that very value. The answer with his printed initial conditions is yes. We use the explicit recurrence to fix the sign, independently of conventions for $2$-adic $L$-functions. [Calegari, *Catalan’s Constant and periods*, 4 May 2013](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/)

## 1. Reflection on the dyadic unit disc

For every $j\ge0$, $v_2(c_j)=2j-S(j)$ by Legendre's factorial valuation formula. Thus $f(z)=\sum_{j\ge0}c_j z^j$ has $2$-adic radius 4 and defines an analytic function on the closed unit disc. The recurrence $(2j+1)c_j=2j c_{j-1}$ for $j\ge1$, with $c_0=1$, gives
$$
 2z(1-z)f'(z)+(1-2z)f(z)=1.
$$
Under $z\mapsto1-z$, the left-hand operator changes sign. Hence $h(z)=f(z)+f(1-z)$ is analytic on the closed unit disc and solves the homogeneous equation. Its constant coefficient vanishes. Its remaining coefficients satisfy $(2j+1)h_j=2j h_{j-1}$, so they all vanish. Evaluating the Taylor identity at $z=-u$ gives, for every $k\ge0$,
$$
 \sum_{j\ge k}\binom jk c_j=-(-1)^k c_k.                                     \tag{1}
$$
Termwise translation is valid because $v_2(c_j)\to\infty$ while the binomial coefficients are integers.

The elementary beta integral gives a second transform, this time finite:
$$
 c_j=\int_0^1(1-t^2)^j\,dt=\sum_{k=0}^j\frac{(-1)^k\binom jk}{2k+1}.
$$
For the integral identity, integration by parts gives the same first-order recurrence and initial value as $c_j$. This rational identity can be used in any characteristic-zero completion. Multiply by $c_j$, sum over all $j$ in $\mathbb Q_2$, and reverse the summations using (1). Reversal is justified because every pair with given $j$ has valuation at least $2j-S(j)$, and each row has finitely many terms. Therefore
$$
 \sum_{j\ge0} c_j^2=-\sum_{k\ge0}\frac{c_k}{2k+1},\qquad T_N\longrightarrow\eta\quad\text{in }\mathbb Q_2 .
$$
Since $2j-S(j)$ increases strictly, the first omitted term determines the exact dyadic error at every $N\ge1$:
$$
 v_2(T_N-\eta)=2N-S(N)-1.
$$
The companion partial sum $-\frac12\sum_{j<N}c_j^2$ has error valuation $4N-2S(N)-1$. In particular the two finite sums need not be equal.

## 2. The normalization from the original recurrence

Use the precise two solutions in Calegari's 2013 post, denoted here by $u_n,v_n$:
$$
 n^2y_n=(4-32(n-1)^2)y_{n-1}-256(n-2)^2 y_{n-2}\quad(n\ge3),\qquad
 (u_1,u_2)=(1,-3),\quad(v_1,v_2)=(-2,14).
$$
We prove, for every $n\ge1$,
$$
 v_2(u_n/v_n-\eta)=8n-5-2S(n)-2S(n-1).                                 \tag{2}
$$
In particular $v_n\ne0$, the limit of these quotients is exactly $\eta$, and the valuation at $n=40000$ is 319965, as anticipated by Calegari's numerical example.

Let $\mathcal L=x(1+16x)^2\partial_x^2+(1+16x)^2\partial_x-4$. Use the following elliptic series from Calegari, Dimitrov and Tang §5.2, with $t=1+16x$:
$$
 A(x)=t^{1/2}\sum_{j\ge0}\binom{2j}{j}^2(-x)^j,\quad
 D(x)=-\frac14\sum_{j\ge0} c_j^2 t^{j+1}.
$$
Then $\mathcal LA=0$ and $\mathcal LD=t$. For the latter one may check term by term using
$\mathcal L=16t^2((t-1)\partial_t^2+\partial_t)-4$ and
$(2j+1)^2 c_j^2=4j^2 c_{j-1}^2$. The former is the hypergeometric equation for $t^{1/2}\,{}_2F_1(1/2,1/2;1;1-t)$. Let $B(x)$ solve $\mathcal LB=t$ and $B(0)=0$. Coefficient comparison gives $u_n=[x^n]B$ and $v_n=-[x^n]A/2$ for $n\ge1$, including the two initial values. Since the differential recurrence has nonzero leading multiplier $n^2$, the power-series solution with prescribed constant is unique. The series for $D$ converges near $x=0$ over $\mathbb Q_2$. Its value there is $\eta/2$ and $A(0)=1$, whence $D=B+\eta A/2$. In particular $\eta$ is the negative of the quantity denoted $G_2$ **if defined by the printed sign of (5.11)** in arXiv:2510.04156v1. Equation (2) instead uses exactly the 2013 quotient $u_n/v_n$. [Calegari, Dimitrov and Tang v1, (5.9)–(5.11)](https://arxiv.org/html/2510.04156v1#S5.SS2)

For $k\ge1$, $v_2(16^k\binom{1/2}{k})=2k+S(k)$. In the convolution for $[x^n]A$, the summand with $k=0$ has valuation $2S(n)$. Each summand with $k\ge1$ has valuation $2k+S(k)+2S(n-k)>2S(n)$, by $S(n)\le S(k)+S(n-k)$ and $S(k)<2k$. Thus $v_2([x^n]A)=2S(n)$. In $[x^n]D$ the coefficient of $t^{j+1}$ first contributes for $j=n-1$, with binomial factor 1. All later terms of the translated series have strictly larger valuation. Consequently
$$
 v_2([x^n]D)=4n-2+(4(n-1)-2S(n-1)).
$$
Using $u_n/v_n-\eta=-2[x^n]D/[x^n]A$ proves (2).

## 3. The real value

For $0\le z<1$, summing the finite-integral representation of $c_j$ under the integral yields
$$
 f(z)=\int_0^1\frac{dt}{1-z+zt^2}
     =\frac{\arcsin\sqrt z}{\sqrt{z(1-z)}} ,
$$
with the limit at zero. By nonnegativity and monotone convergence,
$$
 \lim_{N\to\infty}2T_N=\int_0^1 f(y^2)\,dy
 =\int_0^{\pi/2}\frac{\theta}{\sin\theta}\,d\theta
 =-2\int_0^{\pi/4}\log(\tan u)\,du=2G.
$$
The third step integrates by parts with $(\log\tan(\theta/2))'=1/\sin\theta$. For the last step set $t=\tan u$, expand $(1+t^2)^{-1}$ on $(0,1)$ and integrate against $-\log t$. The integrated remainder of the finite geometric sum tends to zero. Stirling's formula gives $c_j\sim\sqrt\pi/(2\sqrt j)$ and comparison with the tail of $\sum j^{-3/2}$ gives $G-T_N\sim\sqrt\pi/(4\sqrt N)$.

The reflection used in §1 has genuinely different behavior on the real interval. Here $f(z)+f(1-z)=\pi/(2\sqrt{z(1-z)})$ for $0<z<1$. The homogeneous solution that is singular at both endpoints survives over the reals. The dyadic Taylor series is regular at both endpoints.

## 4. The exact exponential height of these cutoffs

Write $U_N/V_N=T_N$ in lowest terms with $V_N>0$ and $H_N=\max(|U_N|,V_N)=V_N$ for $N\ge1$, since $0<T_N<G<1$. Then
$$
 \lim_{N\to\infty}\frac{\log H_N}{N}=4.                              \tag{3}
$$
The proof uses both the primitive reduction and prime bands. Since $v_2(c_0)=0$ and all later terms have positive valuation, $v_2(T_N)=-1$, so $v_2(V_N)=1$. For an odd $p$, let $r=\lfloor\log_p(2N)\rfloor$. In a summand indexed by $j<N$, write $h=v_p(2j+1)$. In the valuation sum
$$
 v_p\binom{2j}j=\sum_{a\ge1}\big(\lfloor2j/p^a\rfloor-2\lfloor j/p^a\rfloor\big),
$$
each summand is 0 or 1. It vanishes for $a>r$ and for $a\le h$ since $j\equiv(p^a-1)/2\bmod p^a$. Hence $2h+v_p\binom{2j}j\le r+h\le2r$. In particular $\operatorname{den}_{\mathrm{odd}}(T_N)$ divides the odd part of $\operatorname{lcm}(1,\ldots,2N)^2$. The prime number theorem in the Chebyshev form $\log\operatorname{lcm}(1,\ldots,y)=y+o(y)$ gives $\limsup\log H_N/N\le4$. [NIST DLMF §27.2](https://dlmf.nist.gov/27.2)

For the reverse bound fix $0<\epsilon<1$. For sufficiently large $N$ and any prime $\epsilon N<p\le 2N-1$, one has $p^2>2N$. Only terms with $2j+1=p(2k+1)$ can survive in $p^2T_N$ modulo $p$. Indeed all other terms have at most one factor of $p$ in their denominator. For the surviving indices $j=pk+(p-1)/2$ we have
$$
 \binom{2j}j\equiv\binom{2k}{k}\binom{p-1}{(p-1)/2}
 \equiv \binom{2k}k\,\chi_{-4}(p)\pmod p,\qquad 4^j\equiv4^k\pmod p.
$$
Here the first congruence follows by extracting the coefficient of $X^{pk+(p-1)/2}$ from $(1+X)^{2kp+p-1}$ in $\mathbb F_p[X]$; the remaining base digits are less than $p$. The second uses the elementary binomial congruence for row $p-1$. It follows that
$$
 p^2 T_N\equiv \chi_{-4}(p)\, T_K\pmod p,\qquad
 K=\#\{k\ge0:p(2k+1)\le 2N-1\}.                                    \tag{4}
$$
We have $1\le K\le 1+1/\epsilon$. These finitely many rational numbers $T_K$ are positive. Once $N$ is sufficiently large as a function of $\epsilon$, every such prime avoids all their numerators and denominators. Hence $v_p(V_N)=2$ for every prime in that entire band. The prime number theorem yields $\liminf \log H_N/N\ge 2(2-\epsilon)$, and then $\epsilon\downarrow0$ proves (3).

For example consider the exact two-place product for the forms $X-GY,Y$ at the real place and $X-\eta Y,Y$ at 2, on the primitive pair $(U_N,V_N)$. It equals
$$
 V_N^2 |V_N|_2^2\, |T_N-G|_\infty |T_N-\eta|_2
 =\exp\big((8-2\log 2+o(1))N\big).
$$
Thus these cutoffs miss the small-product input to the two-place subspace theorem along every subsequence. The calculation is unconditional. The exact identity between two dyadic limits does not identify $\eta$ as an algebraic conjugate of $G$ under a hypothetical algebraicity assumption. Determining whether $G$ satisfies any nonzero polynomial in $\mathbb Z[X]$ remains open. [Schlickewei’s subspace theorem, statement in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
