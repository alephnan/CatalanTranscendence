# The real conductor-four rank test

## Rate check

Take the two rational Taylor germs $1,K$ defined below, in the single coordinate $z$ with $u=4z/(1+4z^2)$. For the basic CDT holonomy theorem, a positive denominator requires
$\log|\varphi'(0)|>\tau$. The least ordinary lcm row sums for this tuple are $0,2$, hence $\tau=3/2$. Every holomorphic disk map based at zero making $K$ meromorphic omits $\pm i/2$. Its derivative has modulus at most $C_*=\pi F(1/2)^2/2$. Exact intervals give
$$
2.188439615226<C_*<2.188439615227,\qquad
0.716811214<\tfrac32-\log C_*<0.716811215.
$$
Thus the theorem cannot be applied to this rank-two tuple even if the hypothesized mixed rational relation holds. The deficit is in the strict positivity hypothesis, before estimating the integral in the numerator. The sharp arithmetic and geometric controls below audit this instance of the reflected Legendre approach on main. [CDT Theorem 2.1](https://arxiv.org/html/2510.04156v1#S2.SS1) · [Prior reflected package, archival](../PER-proposal-alephnan-20261128-reflected-legendre/README.md)

## The real branch

Put $g=G/2,\ \kappa=\pi^2/16,\ t=1+16x=w^2,\ u=\sqrt{1-t}$, and $F(t)={}_2F_1(1/2,1/2;1;t)$. Take the positive roots on $-1/16<x<0$. The published definitions are $A=wF(u^2)$, $C=wF(w^2)$, and
$$
D=-\frac{w^2}{4}\sum_{j\ge0}\beta_j^2 w^{2j},\qquad
\beta_j=\int_0^1(1-y^2)^j\,dy=\frac{4^j}{(2j+1)\binom{2j}j}.
$$
Write $\mathcal L=x(1+16x)^2\partial_x^2+(1+16x)^2\partial_x-4$. The homogeneous solutions are $A,C$. The solutions $B,D$ both have forcing $1+16x$, with $B(0)=0,\ B'(0)=1$. Substitution of the series verifies the equations. At the starting cusp $w=1$ the homogeneous solution $A$ is finite and $C$ diverges logarithmically. At $w=0$ the solution $C$ is analytic and $A$ contains $-2C\log w/\pi$. These expansions also follow from the zero-balanced Gauss continuation. [CDT v1 §5.2](https://arxiv.org/html/2510.04156v1#S5.SS2) · [Gauss continuation](https://dlmf.nist.gov/15.8.E10)

Summing the two integrals defining $\beta_j^2$ gives a geometric kernel. Substitute $y=\cos\theta$ in one integral and evaluate the other using the antiderivative of $1/(1-a+as^2)$ at $a=w^2\sin^2\theta$. Adding the Euler integral for $C$ gives
$$
D+\kappa C=\frac w4\int_0^{\pi/2}
\frac{\arccos(w\sin\theta)}{\sqrt{1-w^2\sin^2\theta}}\,d\theta .
$$
The geometric sum has nonnegative terms. The last integrand without $w/4$ is at most $\pi/2$, by the chord bound for sine. Its limit at $w=1$ gives $\tfrac14\int_0^{\pi/2}\theta/\sin\theta\,d\theta=g$. Integration by parts converts the integral to $-2\int_0^{\pi/4}\log\tan y\,dy=2G$, by $s=\tan y$ and the odd-square series. Subtracting $B$ leaves a bounded homogeneous solution at $w=1$, hence
$$
                  H=B+gA=D+\kappa C .
$$
The sign of $gA$ in $D$ is positive for these definitions. Equation (5.10) of v1 prints a negative sign. A separate calculation at $w=7/8$ using rational series tails gives $0.45798279<(D+\kappa C-B)/A<0.45798280$. The pair of starting and ending regular solution planes in the three-dimensional space $\mathcal L Y=c(1+16x)$ intersects along $\mathbb C H$ in the uniformizer $w$. A mixed rational relation for $g,\kappa$ need not make $H(1)=g$ rational. The reflected forcing supplies the additional solution below. [Calegari-real derivation, archival](../PER-proposal-alephnan-20261125-calegari-real/real.md) · [Interior control](replay.py)

### Independent coefficient solutions

For $n\ge3$, $A_n=[x^n]A$ and $B_n=[x^n]B$ both satisfy
$$
 n^2Y_n=(4-32(n-1)^2)Y_{n-1}-256(n-2)^2Y_{n-2}.
$$
Their first two positive-index pairs are $(A_1,A_2)=(4,-28)$ and $(B_1,B_2)=(1,-3)$. The consecutive determinant at $n=2$ is 16. Multiplication by $256(n-2)^2/n^2$ at each step gives
$$
 B_nA_{n-1}-B_{n-1}A_n=\frac{64\,256^{n-2}}{n^2(n-1)^2}\quad(n\ge2).
$$
They are independent solutions of the coefficient recurrence. For $s=-16x$, the leading nonanalytic terms of $A,H$ at $s=1$ are $(1-s)^{1/2}\log(1/(1-s))/\pi$ and $\kappa(1-s)^{1/2}$. Their convergent local power-log expansions extend into a disk slit at the only dominant singularity, by the ODE and regularity at $s=0$. The coefficient of the logarithmic term is asymptotic to $\log n$ times that of $(1-s)^{1/2}$, by differentiating the binomial coefficient in its exponent. Standard singularity transfer therefore gives
$$
 G-\frac{-2B_n}{A_n}=\frac{2[x^n]H}{A_n}\sim\frac{\pi^3}{8\log n}.
$$
This real approximation rate involves one constant. The independent mixed period input enters below. [Singularity transfer](https://doi.org/10.1137/0403019) · [Prior recurrence analysis](../PER-proposal-alephnan-20261125-calegari-real/real.md)

## One mixed germ

Set
$$
u=\frac{4z}{1+4z^2},\qquad w=\frac{1-4z^2}{1+4z^2},\qquad
x=-u^2/16,\qquad x'=-1/16-x,\qquad J=(w/u)D(x').
$$
At the center $z=0$, $w=1$. The real path $0<z<1/2$ reaches $w=0,u=1$. In the $z$-Taylor series $A(x),B(x)$ are even and $J$ is odd. Let integers $a,b,c$ with $bc\ne0$ be fixed. All three starting series in $K=aA(x)+bB(x)+cJ$ are rational. Evaluating the connection at $x'$ gives $J=(w/u)B(x')+g C(x)-\kappa A(x)$. Hence
$$
 K=bD(x)+c(w/u)B(x')+(b\kappa+cg)C(x)+(a-bg-c\kappa)A(x).
$$
Exactly the last summand carries a logarithm at $z=1/2$. Every hypothetical relation $a=bg+c\kappa$ therefore supplies the desired regularity on this branch. At $z=-1/2$ the odd column changes sign and the residual coefficient of $A$ under that relation is $2c\kappa$. Nonmixed rational relations reduce to rationality of $G$ or of $\pi^2$. Only identifying all hypothetical relations with the mixed case uses the released real irrationality statement. The result for $b,c\ne0$ is independent of it. [Prior construction, equation (3)](../PER-proposal-alephnan-20261128-reflected-legendre/construction.md) · [Released statement, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/introduction.tex)

Our $K$ is $w f_a$ in the prior package, with its coefficient of the reflected odd column equal to our $c$, and its other forcing coefficient equal to our $b$. This rational factor specifies the normalization of the coefficients in the following test.

## The two parity rows

Write $h=u/4=z/(1+4z^2)$. The inverse satisfies $z=h(1+4z^2)$, so substitution is an invertible integral triangular transformation of both finite parity prefixes. Let $D_o(N)$ be the lcm of all positive odd integers through $N$, with empty lcm 1. Through degree $N$ the reduced prefix denominator of $J$ is exactly $D_o(N)^2$. For $B(x(z))$ its odd part is exactly $D_o(\lfloor N/2\rfloor)^2$.

Indeed $J=-h\sqrt{1-16h^2}\sum_{j\ge0}16^j\beta_j^2h^{2j}$, with integral square-root coefficients. The finite sum $\beta_j=\sum_{k=0}^j(-1)^k\binom jk/(2k+1)$ gives the upper denominator. At every odd prime power $q=p^e,\ d=(q-1)/2$, only $k=d$ in $\beta_d$ has denominator divisible by $q$. It follows that
$$
 q^2[z^q]J\equiv-1,\qquad q^2[z^{q+2}]J\equiv4\pmod p.
$$
For the second residue, $q\beta_{d+1}\equiv(-1)^d(d+1)\equiv(-1)^d/2\pmod p$. The square-root term $-8h^2$ and the new hypergeometric term contribute $8-4=4$. Here $16^d\equiv1\pmod p$. The parameter change at offset two adds a multiple of $q$ to the scaled residue.

For the even column put $P=A/(1+16x)$. The inhomogeneous equation gives
$$
 (xA^2(B/A)')'=P,\qquad
 P=(1+16x)^{-1/2}F(-16x).
$$
The series $P,A,A^{-1}$ are integral at zero by their binomial expansions, with $A(0)=1$. The two integrations clear all coefficients through degree $n$ using $\operatorname{lcm}(1,\ldots,n)^2$. At degree $q$ the only double division by $q$ uses the index $q$ in each integration. Hence $q^2[x^q]B\equiv[x^{q-1}]P\pmod p$. This last coefficient is a convolution over $j+l=q-1$ of $4^l\binom{2l}l\binom{2j}j^2$. A surviving term requires every base-$p$ digit of both $j,l$ to be at most $(p-1)/2$, by the binomial carry criterion. Thus $j=l=d$. Since $\binom{q-1}d\equiv(-1)^d\pmod p$, the residue equals $\chi_{-4}(q)=(-1)^d$. Substitution $x=-h^2$ contributes a minus sign. All earlier coefficients have $p$-denominator exponent at most $2(e-1)$, giving the asserted even prefix and the surviving residue $-\chi_{-4}(q)$.

The following alignment tests if a rational combination of the two sign rows could remove their shifted double poles. Set $U_n=[z^{2n}]B(x(z))$, $V_n=[z^n]J$. For every odd prime $p$, writing $\chi=\chi_{-4}(p)$, one obtains

| Index $n$ | $p^2U_n\bmod p$ | $p^2V_n\bmod p$ |
|---|---:|---:|
| $p$ | $-\chi$ | $-1$ |
| $p+1$ | $4\chi$ | $0$ |
| $p+2$ | $-4\chi$ | $4$ |

Through $x^{p+2}$ the only double pole of $B/A$ occurs at its $p$-th coefficient since $p+2<2p$. Multiply its leading residue by $A(x(z))=1-4z^2+4z^4+O(z^6)$ and use $x(z)^p\equiv-z^{2p}(1+O(z^{2p}))\pmod p$. The last two rows have determinant $16\chi$, a unit at every odd $p$. Any fixed nonzero rational combination survives on at least one of the two shifted rows for all sufficiently large $p$. This is a coefficient test. Analytic assertions for $K$ use the original columns.

For $K$, its coefficient at $p+2$ has scaled residue $4c$. Neither a fixed scalar nor an integration factor $n^k$ can remove this pole at all large odd primes. In an ordinary CDT row $\prod_j\operatorname{lcm}(1,\ldots,\lfloor b_j n\rfloor+O(1))$, each factor supplies at most one $p$ there and widths $b_j<1$ supply none eventually. Two widths at least one are necessary and $(1,1)$ suffices. The prime number theorem gives the respective exponential rates 1 and 2 per $z$-degree for the even and odd prefix denominators. For $N=16,32,64$ the computed odd-prefix log denominators divided by $N$ are $1.339427\ldots,1.821118\ldots,1.818073\ldots$. [Exact residue and prefix checks](replay.py)

## The analytic ceiling

At $z=\pm i/2$, $x$ has a double pole and $w/u\to\mp i$. With $s=1/x$ and $\theta=s\,d/ds$, the equation for each particular solution becomes
$$
 \theta^2Y-\frac{4s}{(s+16)^2}Y=\frac1{s+16}.
$$
The homogeneous indicial root is zero twice. A homogeneous unit $1+O(s)$ follows by power-series recursion. Reduction of order supplies a second solution with at most a single logarithm. Dividing a particular solution by that unit and integrating twice gives a convergent power-log expansion with leading term $(\log s)^2/32$. Equivalently the coefficient of the squared logarithm at order zero must solve $2d=1/16$. All other branches have the same leading coefficient because their differences are homogeneous. The equation for $D(x')$ gives the same leading term, since $x'=-x-1/16$. Thus for $K$ the leading $(\log x)^2$ coefficient is $(b\mp ic)/32$, nonzero for real $b,c$ as above. This proves independence of $1,K$ over $\mathbb Q(z)$. Finite ramification multiplies the leading squared-log coefficient by a nonzero square. Every holomorphic disk map on which the germ pulls back meromorphically must omit both points.

The affine map $y=1/2+i\varphi$ therefore omits $0,1$. Lift it to the Legendre covering of the twice-punctured plane, choosing $\tau(1/2)=i$. Its inverse is $\tau(y)=iF(1-y)/F(y)$. Abel's identity and the logarithm at $y=0$ give $W(F(y),F(1-y))=-1/(\pi y(1-y))$. Hence $|\tau'(1/2)|=4/(\pi F(1/2)^2)$. Schwarz's lemma for a disk map to the upper half-plane taking zero to $i$ bounds the lift derivative by 2. This proves the stated ceiling. Positive rational Gauss partial sums and a Machin enclosure for $\pi$ certify its numerical value. The upper bound describes the two omitted values and may exceed the true supremum for $K$. [Legendre covering, Example 5.1.12](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=44)

**Remaining obligation.** An M2 proof still needs a rational-relation-dependent family with enough independent meromorphic germs and a favorable arithmetic holonomy bound. The broader claims on nonlinear germs and additional rows in archived #99 have their own review status. The present calculation addresses the explicit pair in this coordinate. Excluding one rational slope leaves the others open. Even M2 would be compatible with algebraic irrational values of $G$.
