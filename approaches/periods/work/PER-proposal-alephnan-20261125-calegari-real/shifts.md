# Acceleration by shifts of the same recurrence

Let $E y_n=y_{n+1}$. A fixed operator $P$ has the form $\sum_{j=0}^d p_j(n)E^j$ with $d<\infty$ and $p_j\in\mathbb Q(n)$. All claims concern sufficiently large integers, beyond the finitely many poles. Apply the **same** operator to both solutions from [the real connection proof](real.md).

**Theorem.** Suppose $P$ does not annihilate both solutions of (1). Then $(Pv)_n\ne0$ eventually and $(Pu)_n/(Pv)_n\to G$. Its signed error $G-(Pu)_n/(Pv)_n$ is asymptotic either to $\pi^3/(8\log n)$ or to $c\,n^{-k}$ for a nonzero real $c$ and a positive integer $k$. Every $k$ occurs with a rational polynomial-coefficient first-order operator. These operators can simultaneously retain $8n-O_k(\log n)$ bits of dyadic approximation on $n=2^a$. Thus every fixed rational-function shift has zero exponential real convergence rate.

## Constant coefficients

For nonzero $P\in\mathbb Q[E]$ there is a more precise formula. Set $r=\operatorname{ord}_{T=-16}P(T)$. With $r$ fixed,
$$
 \frac{1}{G-(Pu)_n/(Pv)_n}
 =\frac8{\pi^3}\left(\log n+\gamma+6\log2-2
        -2\sum_{j=1}^r\frac1{2j+1}
        +O_P\!\left(\frac{\log n}{n}\right)\right).                 \tag{9}
$$
In $z=-16x$ the shift multiplies a generating function by $P(-16/z)$, up to a finite Laurent polynomial in nonpositive powers coming from the initial terms. This multiplier vanishes to order exactly $r$ at $z=1$. Equations (5)–(6) therefore give the ratio of the same leading logarithmic and fractional-power terms with exponent $\alpha=r+1/2$. Their common nonzero multiplier cancels. The constant inside the parentheses becomes $4\log2-\psi(-r-1/2)$. The digamma recurrence gives (9), including the case $r=0$.

## Rational-function coefficients

For any solution $y$ of (1) put $Y_n=n^2(-16)^{-n}y_n$. Then
$$
 Y_{n+1}=\left(2-\frac1{4n^2}\right)Y_n-Y_{n-1}.
 \tag{10}
$$
Define $f_n=n^2(-16)^{-n}(u_n-Gv_n)$, $g_n=n^2(-16)^{-n}v_n$, and $T_n=-g_n/f_n$. By (5)–(7), the pure solution $f_n$ has a complete asymptotic expansion
$$
 f_n\sim-\frac{\pi^{3/2}}{32}\sqrt n
       \left(1+\sum_{j\ge1}d_j n^{-j}\right),\qquad d_j\in\mathbb Q.
$$
Here and below a complete asymptotic series means an expansion valid to every **fixed** finite order. Rationality follows by applying (6) to the analytic power series multiplying $\sqrt{1-z}$ in (5). Its $f_k$ are rational, ratios of successive $\Gamma(-k-1/2)$ are rational, and the gamma-ratio expansion at rational shifts has rational coefficients. In particular $\rho_n=f_{n+1}/f_n$ has a full expansion $\sum_{j\ge0}r_j n^{-j}$ with $r_0=1$, $r_1=1/2$. We have $d_1=0$ since the first correction $3/(8n)$ of $d_n(1/2)$ in (6) cancels the $-3/(8n)$ from $k=1$. Thus $r_2=-1/8$. The determinant (8) gives the exact difference and its leading behavior
$$
               T_{n+1}-T_n=\frac1{128 f_n f_{n+1}}
                        \sim \frac8{\pi^3 n}.                         \tag{11}
$$
[DLMF (5.11.13) and (5.11.17), gamma ratios](https://dlmf.nist.gov/5.11#iii)

The formal series of $\rho_n$ does not equal the Laurent expansion of any rational function at infinity. Otherwise the shift $r(x)=\rho_{x-1}$ of that rational function would satisfy the rational identity
$$
                 r(x+1)+1/r(x)=2-1/(4x^2).                           \tag{12}
$$
Indeed (10) forces (12) to every order at infinity, and a rational function vanishing to every order is zero. Write $r$ as a reduced quotient of complex polynomials. It tends to one and its numbers of finite zeros and poles are equal, counted with multiplicity. For $a\ne0$ the right side is regular, hence a zero at $a$ is equivalent to a pole of exactly the same multiplicity at $a+1$. This matches all zeros except possibly at zero and all poles except possibly at one. Equality of the two counts pairs the remaining multiplicities as well. Consequently the coefficient of $1/x$ in $r(x)$, the sum of the pole positions minus the sum of the zero positions with multiplicity, equals the number of zeros. This contradicts $r(x)=1+1/(2x)+O(x^{-2})$.

Multiplication of $(P y)_n$ by $n^2(-16)^{-n}$ replaces its shift coefficients by $p_j(n)(-16)^j n^2/(n+j)^2$ in the $Y$ coordinates. Iterating (10) reduces the resulting operator to $A(n)+B(n)E$ with $A,B\in\mathbb Q(n)$. The two solutions have nonzero determinant, so $A=B=0$ is precisely the excluded case. When $B=0$, the quotient agrees with $u_n/v_n$ for all large $n$. When $B\ne0$, the preceding nonrationality shows that for some integer $\ell$ and nonzero $b\in\mathbb Q$,
$$
                       A(n)/B(n)+\rho_n\sim b\,n^{-\ell}.
$$
This gives a nonvanishing transformed defect for all sufficiently large $n$. The transformed quotient of $-g$ by $f$ is
$$
 \frac{-(Ag_n+Bg_{n+1})}{Af_n+Bf_{n+1}}
        =T_n+\frac{\rho_n}{A(n)/B(n)+\rho_n}(T_{n+1}-T_n).          \tag{13}
$$
When $\ell\le1$, the second term is $O(1)$ and (2) gives the logarithmic law. When $\ell\ge2$, it is asymptotic to $8n^{\ell-1}/(\pi^3 b)$ and dominates $T_n$. In both cases the expression in (13) is eventually nonzero and equals $1/(G-(Pu)_n/(Pv)_n)$. This proves the classification.

## A construction for every power and its dyadic precision

Fix $k\ge1$, choose any odd integer $h\ne r_{k+1}$, and define
$$
 \begin{split}
 H_k(n)&=h+\sum_{j=0}^k r_j n^{k+1-j},\\
 (P_k y)_n&=n^{k+1}(n+1)^2y_{n+1}+16n^2 H_k(n)y_n .
 \end{split}                                                       \tag{14}
$$
A common integer clears all fixed rational coefficients. In the normalized coordinates of (10), the ratio $A/B$ in (13) is $-H_k(n)/n^{k+1}$. Thus $b=r_{k+1}-h\ne0$, $\ell=k+1$, and the real error is asymptotic to $\pi^3(r_{k+1}-h)/(8n^k)$.

For the dyadic calculation use $v_2(2)=1$ and let $s_2(n)$ count binary digits equal to one. Write $\eta=\lim u_n/v_n$ in $\mathbb Q_2$. We give the facts needed to fix the sign and normalization. In the original $x$ coordinate the series $F(-16x)$ has coefficient $(-1)^n\binom{2n}{n}^2$ of valuation $2s_2(n)$. For $i\ge1$ the coefficient of $x^i$ in $\sqrt{1+16x}$ has valuation $2i+s_2(i)$. Since $s_2(n)\le s_2(i)+s_2(n-i)$, all nonconstant terms of the square root have strictly higher valuation in their contribution to $[x^n]A$. It follows that $v_2(v_n)=2s_2(n)-1$. Substituting in (8) and using $s_2(n-1)=s_2(n)-1+v_2(n)$ yields
$$
 v_2(u_{n+1}/v_{n+1}-u_n/v_n)
       =8n-5-2s_2(n)-2s_2(n-1).
$$
The right side increases at each step by $4+2v_2(n)+2v_2(n+1)$. Hence the limit exists and has precisely this error valuation at $n$. In particular $\delta_n=u_n-\eta v_n$ has valuation $8n-6-2s_2(n-1)$. This recovers the dyadic formula of PR 41, whose §§1–3 identify the value with the stated dyadic Ramanujan series. [Pinned predecessor, exact recurrence precision](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

Set $n=2^a$. For all sufficiently large $a$ the rational $H_k(2^a)$ is a dyadic unit since it tends dyadically to the odd $h$. The two terms of $(P_k v)_n$ have valuations $(k+1)a+3$ and $2a+5$, respectively. In $(P_k\delta)_n$ the two valuations are $8n+(k+1)a$ and $8n-2$, using $s_2(n-1)=a$ and $s_2(n)=1$. The minima in both pairs are strict for large $a$. Thus
$$
 v_2\!\left(\frac{(P_k u)_n}{(P_k v)_n}-\eta\right)
   =
   \begin{cases}
     8n-2a-5,&k=1,\\
     8n-2a-7,&k\ge2.
   \end{cases}                                                       \tag{15}
$$
For example $k=1$, $h=1$ gives, after cancelling $n^2$, the explicit operator $(n+1)^2 E+16n^2+8n+16$ with signed real error asymptotic to $-9\pi^3/(64n)$.

## Primitive linear forms

For the ratios (14) at $n=2^a$, write $p/q$ in lowest terms with $q>0$. Then
$$
           \liminf_{a\to\infty}\frac{\log |qG-p|}{2^a}
                        \ge 4\log2-2>0.                              \tag{16}
$$
Indeed let $j=n+\lceil\sqrt n\rceil$. Formula (15) and the original precision give $v_2(u_j/v_j-\eta)>v_2(p/q-\eta)=8n-O_k(\log n)$. The two rational slopes are distinct. For $c_j/d_j=u_j/v_j$ in lowest terms the nonzero integer $p d_j-qc_j$ is divisible by $2^{8n-O_k(\log n)}$. Both real slopes tend to $G$ so its absolute size is $O(qd_j)$.

The published denominator-type bound for $B$ gives $\operatorname{lcm}(1,\ldots,j)^2 u_j\in\mathbb Z$. Also $v_j\in\mathbb Z$ by the coefficient formula for $A$ and division by two established above. By (5)–(7), $|v_j|\le\exp((4\log2+o(1))j)$. The prime number theorem yields $d_j\le\exp((4\log2+2+o(1))j)$. Hence $\liminf(\log q)/n\ge4\log2-2$, and the real power law in (14) implies (16). This conclusion uses the denominator bound in §5.2 and the prime number theorem in addition to the preceding elementary dyadic calculation. The two-place approximants give explicit convergence of every fixed polynomial order, while their primitive real linear forms along this dyadic subsequence grow exponentially. [Calegari, Dimitrov and Tang, §5.2, denominator type following (5.9)](https://arxiv.org/html/2510.04156v1#S5.SS2) · [Calegari 2005, (4.11)](https://math.uchicago.edu/~fcale/papers/Beukers.pdf)
