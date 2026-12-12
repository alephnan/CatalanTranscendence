# Euler derivatives of a trace series

## Rate check

We ask whether determinants of arbitrarily many derivatives of a
single series can retain its Taylor denominator rate, and how much
of that estimate can be used in a linear form in Catalan's constant
$G=L(2,\chi_{-4})$. For odd $K\ge3$ let $U=Z_K(-x)$ be the
[trace series](inputs.md) with $U(1)=G$. Write $D=x\,d/dx$,
$J_N=\{0\}\cup\{2,\ldots,N\}$ and
$$
 E_N(x)=\det\left[\frac{(D+1/2)^{j+k} U(x)}{j!k!}\right]_{j,k\in J_N},
 \qquad N\ge1.
 \tag{1}
$$
The gap removes the first derivative constant. We show
$E_N(1)=\alpha_NG+\beta_N$ with rational coefficients and
$\alpha_N\ne0$ at every size.

For the source let $Q_N(M)$ be the least positive integer clearing
the Taylor coefficients through degree $M$ at zero. The budget to
match is $4/K$ for $\log Q_N(M)/M$, the rate for $U$.
[The ordinary powers comparison](../PER-proposal-alephnan-20261211-trace-series/proof.md)
(§2, unreviewed) gives $4H_N/K$ for $U^N$, with $H_N$ the harmonic
sum. Here are rounded $\log Q_4(M)/M$ from [exact reduced denominators](output.txt).

| $K$ | $M=50$ | $M=80$ | $M=110$ | limit |
| --- | ---: | ---: | ---: | ---: |
| 3 | 1.097471 | 1.181295 | 1.192020 | 1.333333 |
| 5 | 0.490577 | 0.617749 | 0.653216 | 0.800000 |
| 7 | 0.329499 | 0.447699 | 0.463903 | 0.571429 |

The budget holds even for the **joint** denominator of all sizes.
At the source the first occupied coefficient grows with log rate
$\log\lambda>0$ per $N^2$. At the other end [Theorem 4](real.md)
shows that the logarithms of the absolute values of $\alpha_N$,
$\beta_N$ and $E_N(1)$ each have the asymptotic expression
$$
 -(\log 2)N^2-2N\log N+O_K(N).
$$
The least positive pair denominator $q_N$ therefore satisfies
$\log q_N\ge N^2\log2+2N\log N-O_K(N)$.
For $K=3$ and $N=(p-1)p^{a-1}-1$, $p=23509$, $a\ge1$,
[Theorem 3](target.md) shows that the prime $p$ alone costs at least
$N^2-1+2v_p(N!)$ powers in $q_N$, with excess $O(\log N)$ by
[the Schur complement (8)](target.md). This gives log cost per $N^2$
of $\log 23509+o(1)$, with $\log 23509\approx10.065139$ against
the analytic gain $\log 2\approx0.693147$. The first three cases are as follows.

| $a$ | $N$ | exact $-v_p(\alpha_N)$ |
| --- | ---: | ---: |
| 1 | 23507 | 552579048 |
| 2 | 552649571 | 305421548326531054 |
| 3 | 12992238788147 | 168798268728231428253039764 |

The extraction test uses the primitive pair
$(A_N,B_N)=(q_N/g_N)(\alpha_N,\beta_N)$ where
$g_N=\gcd(q_N\alpha_N,q_N\beta_N)>0$ when $\alpha_N\ne0$.
To exclude hypothetical exact algebraic degree $d\ge2$ it suffices
on an unbounded subsequence with $\alpha_N\ne0$ to prove
$$
 \log |(q_N/g_N)E_N(1)|+(d-1)\log(|A_N|+|B_N|)\longrightarrow-\infty.
 \tag{2}
$$
Indeed the product over all conjugates, multiplied by the leading
coefficient of the minimal primitive polynomial, is a nonzero
integer. Each other factor is bounded by a fixed multiple of the
displayed norm. For general $K$ the [all-prime bound (9)](target.md)
gives $\log q_N\le N^2\log R_K+2N\log N+O(N)$ by the prime number
theorem. The loss from clearing at $p=23509$ alone in the cases above
exceeds the analytic gain by about $9.372$ per $N^2$, before removing
common numerator content.

**Decision after removing content.** In fact [Theorem 4](real.md)
gives $\beta_N/\alpha_N=(\pi/8)\log N+O_K(1)$. Therefore the
left side of (2) is
$$
 d\left(\log|A_N|+\log\log N+\log(\pi/8)\right)+o_{K,d}(1)
 \ \longrightarrow\ +\infty.
$$
This settles the test regardless of $g_N$, since $|A_N|\ge1$.
It also stops direct small linear forms from these specialized
determinants. The same obstruction holds for $K=o(\log\log N)$ by
[the corollary to Theorem 4](real.md). There is no assertion for
combinations across sizes or more rapid variation of $K$.

For numerical controls, [the replay](replay.py) verifies the
odd projection in [Theorem 4, (9)–(11)](real.md) by rational
moments for $1\le m\le16$. It computes the following rounded
terms by the exact products in (9), with $m=\lfloor N/2\rfloor$.
The middle column is the growing part of $8\beta_N/\alpha_N$.
The last column, multiplied by $M_K^2$, bounds the correction
subtracted from that part. The comparison is asymptotic for fixed
$K$ and makes no claim on the sign of the ratio at these sizes.

| $N$ | $\sum_{\ell<m}a_\ell^2$ | $4m^2a_{m-1}^2/(2m+1)$ |
| --- | ---: | ---: |
| 16, 17 | 9.828062 | 6.101180 |
| 64, 65 | 14.108548 | 6.235040 |
| 256, 257 | 18.445240 | 6.270973 |

## 1. Support and denominator theorem

**Theorem 1 (proved here).** For fixed odd $K\ge3$, write
$s=(K-1)/2$, $b_N=Ns+\binom N2$ and
$d(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$.
The order of $E_N$ at zero is $S_N\ge b_N$, with
$S_N=N^2/2+O_K(N)$. For $m\ge0$,
$$
 Q_N(b_N+m)\mid
 \left[2^{N-1}N!(N-1)!\,
 d\left(\frac{2m+K+2N-2}{K}\right)\right]^2.
 \tag{3}
$$
For every fixed nonempty subset $\mathcal I$ of the positive integers,
finite or infinite,
$$
 \lim_{M\to\infty}\frac1M\log
 \operatorname{lcm}_{N\in\mathcal I} Q_N(M)=4/K.
 \tag{4}
$$

**Support.** Let $U(x)=\sum u_n x^n$ and put $t_i=n_i+1/2$.
Apply Cauchy–Binet to the sum of rank-one matrices in (1).
The alternating determinant on degrees $J_N$ is the ordinary
Vandermonde times $e_{N-1}(t_1,\ldots,t_N)$, the elementary
symmetric polynomial. This follows by adjoining a variable and
extracting its degree-one coefficient in the Vandermonde of size
$N+1$, up to a sign immaterial after squaring. Thus
$$
 E_N(x)=\sum_{0\le n_1<\cdots<n_N}
 \left[
  \frac{\prod_{i<j}(n_j-n_i)}{\prod_{j=0}^{N-1}j!}
  \frac{e_{N-1}(t_1,\ldots,t_N)}{N!}
 \right]^2 \prod_{i=1}^N (u_{n_i}x^{n_i}).
 \tag{5}
$$
This is coefficientwise finite. The first quotient is a positive
integer by the binomial polynomial basis.

List the nonzero support indices as $m_1<m_2<\cdots$. The
[trace input](inputs.md) gives $m_1=s$ and eventual full support.
There is a unique term of least degree $S_N=\sum_{i\le N}m_i$
and its symmetric factor is positive. This proves the order claim.
In fact, with $\lambda>1$ from that input,
$$
 \log |[x^{S_N}]E_N| = N^2\log\lambda+O_K(N\log(N+1)).
 \tag{6}
$$
Indeed the product of the $|u_{m_i}|$ has this log estimate since
$m_i=i+O_K(1)$. The first quotient in (5) has log between zero and
$\sum_{i<j}O_K(1/(j-i))$, by comparison with consecutive integers.
The second has absolute log $O_K(N\log(N+1))$, using
$2^{1-N}\le e_{N-1}\le N(m_N+1)^{N-1}$.

**All prime powers.** In a contributing term through degree $b_N+m$,
the lower bounds on the first $N-1$ indices give
$n_N\le s+N-1+m$. The second quotient in (5) costs at most
$2^{N-1}N!$ before squaring. For the remaining factors consider
an odd prime power $q=p^a$ with $a\ge1$. Let $h_r$ count the
$n_i$ in residue $r$ modulo $q$. The contribution of this level
to the $p$-valuation of the first quotient is
$$
 \sum_r\binom{h_r}2-L_q(N),\qquad
 L_q(N)=\sum_{j=0}^{N-1}\lfloor j/q\rfloor.
$$
This is nonnegative, since the sum is minimized by balanced counts,
as obtained on consecutive integers.

By [the coefficient bound (1)](inputs.md), the product of the $u_{n_i}$
costs at most two powers of $p$ per index satisfying both
$q\mid 2n_i+1$ and $Kq\le 2n_i+1$ at this level. The first condition
picks out one residue with count $h$. If any index contributes,
$q\le(2m+K+2N-2)/K$. Removing one index from this residue gives
$\sum_r\binom{h_r}2-(h-1)\ge L_q(N-1)$.
Hence after the squared Vandermonde the net loss is at most
$$
 2(1+L_q(N)-L_q(N-1))=2(1+\lfloor(N-1)/q\rfloor).
$$
Summing over levels gives the squared lcm and $(N-1)!^2$ in (3).
All $u_n$ are integral at 2.

For the joint upper bound, $b_N\le M$ implies $N\le\sqrt{2M}+1$
and $2(M-b_N)+K+2N-2\le2M+1$. The factorial and dyadic
parts of (3) divide those of the maximal allowed size and cost
$O(\sqrt M\log(M+2))$ in the log. The prime number theorem in
[Selberg (1949), (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf)
(**source statement checked**) gives
$\sum_{p\le t}\log p\sim t$, hence $\log d(t)\sim t$ since higher
prime powers contribute $O(\sqrt t\log t)$. This proves the upper
bound in (4).

**Sharpness.** Fix any $N\in\mathcal I$, with $S_0=0$. For all
large primes $p$ the first $u_n$ with negative $p$-valuation is at
$P=(Kp-1)/2$ and has valuation $-2$. The first possible contribution
to a denominator in (5) is at $P+S_{N-1}$. At this index the only
term involving any $n_i\ge P$ is given by $m_1,\ldots,m_{N-1},P$.
For $p>N$, $p>2m_{N-1}+1$ (omit the latter for $N=1$) and
$p\nmid 2K(2K+3)$ the Vandermonde and the factorials are units
and the symmetric factor reduces to $\prod_{i<N}(m_i+1/2)\ne0$.
Thus the exponent in the reduced denominator of the prefix there
is exactly
$$
 \max\left(0,2-\sum_{i<N} v_p(\operatorname{num} u_{m_i})\right).
$$
Here the numerator is in lowest terms. This accounts for the
[small exceptions in the replay](output.txt). Only finitely many
primes are exceptions for fixed $N$. Summing $2\log p$ up to
$(2(M-S_{N-1})+1)/K$ outside this finite set proves (4).

## 2. Uniform analytic estimates

**Theorem 2 (proved here).** There is a constant $C_K>1$ independent
of $N$ such that
$$
 |E_N(x)|\le C_K^N
 \big(2\cos(\tfrac12\arg x)\big)^{-N^2}
 \quad(x\ne0,\ |\arg x|\le\pi/2).
 \tag{7}
$$
At $x=1$, $|\alpha_N|+|\beta_N|\le C_K^N 2^{-N^2}$, with
$\alpha_N\ne0$ for all $N$. In particular, on the full
closed disk $|x-1|\le1$ and for all $m\ge0$,
$$
 \sup |E_N(x)|\le C_K^N 2^{-N^2/2},\qquad
 |[y^m]E_N(1+y)|\le C_K^N 2^{-N^2/2}.
 \tag{8}
$$
The second estimate is Cauchy's inequality, using the cut in
[the trace input](inputs.md). Below $C_K$ may be increased between
bounds.

**Integral representation.** Put $x=e^w$. In the strip
$|\Im w|<\pi$,
$$
 U(e^w)=\int_{\mathbb R}F(t)e^{-itw}\,dt,\qquad
 F(t)=\frac{1}{2\sin(\pi i t)}\int y^{-it}\,d\omega(y),\qquad
 |F(t)|\le C_K\operatorname{sech}(\pi t).
 \tag{9}
$$
Indeed for $0<c<1/2$ the Fourier transform with sign $+$ of
$e^{cu}/(1+e^u)$ equals $\pi/\sin(\pi(c+it))$ by the beta integral
after $r=e^u$. Apply Fourier inversion for real $u=w+\log y$ and
integrate against $\omega$ in [equation (2)](inputs.md). This
gives (9) for real $w$ with $it$ replaced by $c+it$ throughout.
For $0<c\le1/4$ the absolute negative moments justify the integrations.
Near $t=0$ one can subtract 1 inside the $y$-integral by zero total
mass. The integrand difference is bounded by
$|c+it||\log y|\max(1,y^{-1/4})$, integrable after factoring
out $|c+it|$. Thus passage to $c=0$ is dominated, with exponential
decay at infinity. This also proves the stated bound with a removable
value at zero. Analytic continuation gives the strip and permits
all fixed derivative orders inside it.

**An ordinary moment determinant.** Write $\Delta$ for the
Vandermonde. For $a>|\theta|$, $b=\pi/a$, $c=b\theta/2$, one has
$$
 \frac1{N!}\int_{\mathbb R^N}
 \left(\frac{\Delta(t)}{\prod_{j=0}^{N-1}j!}\right)^2
 \prod_{\ell=1}^N e^{\theta t_\ell}\operatorname{sech}(at_\ell)\,dt_\ell
 =(b\sec c)^N\left(\frac b{2\cos c}\right)^{N(N-1)}.
 \tag{10}
$$
Expanding both determinants and permuting variables gives the
determinant of the first $N$ rows and columns starting at index 0
of the coefficient matrix of
$\int e^{(z+z'+\theta)t}\operatorname{sech}(at)\,dt$.
This generating function equals $b\sec(c+b(z+z')/2)$ by the
same beta integral with $r=e^{2at}$. Use the expansion
$$
 \sec(c+u+v)=
 \frac{\cos c}{\cos(c+u)\cos(c+v)}
 \sum_{j\ge0}\left(
 \frac{\sin u\sin v}{\cos(c+u)\cos(c+v)}\right)^j.
$$
It follows by summing the geometric series. With $u=bz/2$,
$v=bz'/2$, each factor
$\sec(c+u)(\sin u/\cos(c+u))^j$ starts in degree $j$ with
coefficient $\sec c\,(b/(2\cos c))^j$. Taking the determinant
of this triangular factorization proves (10).

**The gapped determinant.** With $\theta=\Im w$, equation (9)
and the same expansion under integration give (1) as a multiple
integral with factor $1/N!$ and measure
$\prod F(t_\ell)e^{-it_\ell w}\,dt_\ell$. Its squared determinant
factor is that of (5) with nodes $z_\ell=1/2-it_\ell$.
The absolute Vandermonde is $|\Delta(t)|$. The extra factor obeys
$$
 \frac{|e_{N-1}(z)|}{N!}
 \le\frac{\prod_\ell(1+|z_\ell|)}{N!}
 \le C^N\exp\left(\sum_\ell |t_\ell|/(4N)\right)
 \tag{11}
$$
by $1+|z_\ell|\le4N e^{|t_\ell|/(4N)}$ and $N!\ge(N/e)^N$.
After squaring, the product with the absolute densities is bounded
by $C_K^N$ times the weight in (10) with $a=\pi-1/(2N)$.
Uniformly for $|\theta|\le\pi/2$,
$\log(b/(2\cos c))=-\log(2\cos(\theta/2))+O(1/N)$,
proving (7).

[The specialized determinant](target.md) proves rationality, and
[Theorem 4](real.md) gives the stronger coefficient estimates,
including the sign and relative size.

## 3. How much of the gain reaches the source?

The disk of (8) touches zero. A direct estimate on a small disk
**centered** at zero gives a useful comparison with (6). For
$\Lambda=12^3$ and $|x|\le 1/(4\Lambda^2)$,
$$
 |E_N(x)|\le C_K^N(2/3)^{N^2}.
 \tag{12}
$$
Indeed $|u_n x^n|\le C_K 4^{-n}$ by the trace formula. Bound the
symmetric factor in (5) as in (11) using $n_i$ in place of
$|t_i|$. It suffices to sum the squared first quotient of (5)
against $\prod q^{n_i}$ for $q=e^{1/(2N)}/4$.
This sum equals $q^{N(N-1)/2}(1-q)^{-N^2}$. To see this, the
binomial polynomial basis and Cauchy–Binet give the determinant
on indices $0,\ldots,N-1$ of the coefficient matrix of
$$
 \sum_{n\ge0} q^n (1+u)^n(1+v)^n
 =\frac1{1-q}\frac1{(1-hu)(1-hv)-q uv/(1-q)^2},
 \qquad h=\frac q{1-q}.
$$
Expansion in the last product term gives a triangular factorization
with diagonal weights $(1-q)^{-1}(q/(1-q)^2)^j$. Taking their
product and using $q=1/4+O(1/N)$ proves (12).

Consequently Cauchy's estimate at zero through degree $\gamma N^2$
has exponential gain $\log(3/2)-\gamma\log(4\Lambda^2)$ per $N^2$,
positive only for $\gamma<0.024882$ (rounded threshold).
All coefficients in this positive range vanish. Equation (6)
gives actual growth $\log\lambda>0$ at the first occupied degree.
Thus transferring (8) to an estimate at zero by this disk would
give no useful nonzero small coefficients. The sign and ratio argument of
[Theorem 4](real.md) independently rules out (2) for the individual
specializations.
