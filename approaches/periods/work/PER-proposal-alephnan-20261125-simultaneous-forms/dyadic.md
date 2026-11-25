# An alternating sum over the dyadics

Write $v=v_2$, with $v(2)=1$, and $\Delta f(x)=f(x+1)-f(x)$. We use the Euler transformation
$$
 (Jf)(x)=\sum_{h\ge0}(-1)^h2^{-h-1}\Delta^h f(x).
$$
For polynomials the sum is finite and satisfies $(Jf)(x)+(Jf)(x+1)=f(x)$. The same identity holds for the convergent series used below, or by taking polynomial limits as justified in the estimates.

## The target in each weight

For $s\in\mathbb Z_2$ put $f_s(j)=(1+2j)^{-s}$ at integers $j\ge0$, by the binomial expansion, and let $\beta_2(s)=(Jf_s)(0)$. This is continuous in $s$. In fact the binomial coefficients of $-s$ are 2-adic integers and
$$
 \Delta^h f_s(0)=h!\sum_{l\ge h}\binom{-s}{l}2^l
                   \left\{\begin{matrix}l\\h\end{matrix}\right\},
$$
where the braces denote Stirling numbers of the second kind. Thus the term of order $h$ in $J$ has valuation at least $v(h!)-1$, uniformly in $s$. The inner and outer series are uniform limits of continuous functions.

At a nonpositive integer $s=-l$, applying $J$ to the formal exponential $e^{(2x+1)t}$ at $x=0$ gives $1/(2\cosh t)$, degree by degree from the finite differences. Hence $2\beta_2(-l)$ is the Euler number $E_l$ with generating series $\operatorname{sech}t$. The even Euler numbers are odd integers, by the coefficient recurrence for $\cosh t\cdot\operatorname{sech}t=1$ and $\sum_{j}\binom{2k}{2j}=2^{2k-1}$ for $k\ge1$. The odd Euler numbers vanish. The negative even and negative odd integers are dense in their respective parity classes. In particular
$$
 \beta_2(s)=0\quad(s\text{ odd}),\qquad
 v(\beta_2(s))=-1\quad(s\text{ even}).                              \tag{5}
$$
On even weights this also identifies the interpolation with the conductor-four value in Calegari's normalization, by his (4.2)–(4.4) and continuity. At weight two it is exactly the Ramanujan value $\eta$ of PR #41. Indeed the real Euler transform of the odd-square series is the Taylor germ
$\frac1{2-u}\sum_{j\ge0}(-u/(2-u))^j/(2j+1)^2$, evaluated at $u=1$. In degree $h$ its coefficient is $(-1)^h\Delta^h f_2(0)/2^{h+1}$ by the binomial formula. Equation (5) of the pinned continuation calculation identifies this germ's value at $u=1$ over $\mathbb Q_2$ with the Ramanujan series of #41. This fixes the sign for comparisons with recurrence conventions. [Calegari, IMRN 2005, §4](https://math.uchicago.edu/~fcale/papers/Beukers.pdf) · [Common Euler–Ramanujan germ, #46 at submitted head](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/dyadic.md)

## Local errors of the specialized rationals

For fixed $d\ge1$, each $1\le s\le d$, and $m=dn$ even, the approximants of the [real construction](construction.md) satisfy
$$
 v\!\left(\beta_2(s)-r_s\right)\ \ge\
 \begin{cases}
   m+v(m!)-O(\log(m+2))&s=1,\\
   m+v(m!)+d\,v(n!)-O_s(\log(m+2))&s\ge2 .
 \end{cases}                                                        \tag{6}
$$
An exact zero error is allowed and has infinite valuation. The leading lower bounds are $2dn$ bits at weight one and $3dn$ bits at all the higher weights, up to logarithmic errors. At odd weights the small quantity is the rational $r_s$ itself.

First, $v(B)=-d\,v(n!)$ at every even $m$. To see this put $P(x)=\prod_{r=0}^{n-1}(2x+2r+1)^d$. Then $(2^n n!)^dB=\sum_{k=0}^m\binom{m}{k}P(k)$. For $h\le m$ the binomial average of $(2k)^h$ equals
$$
 2^{-m}\sum_{k=0}^m\binom mk(2k)^h
 =\sum_{j=0}^h \left\{\begin{matrix}h\\j\end{matrix}\right\}
       m(m-1)\cdots(m-j+1)\,2^{h-j}.
$$
It is one at $h=0$ and an even integer for $h>0$ since $m$ is even. As a polynomial in $2k$, $P(k)$ has integral coefficients and odd constant term. The valuation of the original binomial sum is exactly $m$. This argument does require the parity hypothesis.

Put
$$
 F(x)=\frac{M(x+1/2)}{2B}
 = C\binom{x}{n}^{\!d}T(x),\quad
 C=\frac{(-1)^m 2^m m!}{B},\quad
 T(x)=\prod_{k=0}^m(1+2x+2k)^{-1}.                                \tag{7}
$$
In $T(x)=\sum_{j\ge0}t_jx^j$, $v(t_j)\ge j$ by the geometric series for each factor. Write $r=s-1$. By partial fractions, translating $f_s$ by $k$ in $J$ and using $Jf(x+1)=f(x)-Jf(x)$ for each translation gives
$$
 \beta_2(s)-r_s=
   \frac{(-1)^r}{2^r r!}(JF)^{(r)}(0).                              \tag{8}
$$
Indeed the partial fractions of $F$ at integer arguments are $B^{-1}\sum c_k/(2x+2k+1)$. The finite terms produced by the translations sum to $A_s/B$, as also follows by polynomial division defining $D$. Commutation with these fixed derivatives is justified by the following estimates.

For weight one, take $C/(n!)^d$ outside the expression in (7). What remains is an integer polynomial of degree $m$ times $T(x)$. If $g$ is an integer polynomial of degree $K$, the coefficients of $\Delta^h g$ are multiples of $h!$, by the Stirling identity for monomials after expanding $(x+j)^l$. Thus the coefficients of $Jg$ have valuation at least $-1-\lfloor\log_2(K+1)\rfloor$, since $v(h!)-h=-s_2(h)$, where $s_2$ is binary digit sum. Apply this bound to each polynomial before the factor $t_j$, of degree $m+j$. The loss $O(\log(m+j+2))$ is absorbed by $v(t_j)\ge j$ except for $O(\log(m+2))$ bits. The resulting series of polynomials converges coefficientwise and in a neighborhood of the closed unit disk. For example any fixed radius $1<\rho<2$ is admissible in the Gauss norm since the $j$th term is bounded by $2^{-j}\rho^{m+j}$ times a polynomial in $m+j+2$, for fixed $m$. This proves the first line in (6), since $v(C/(n!)^d)=m+v(m!)$. The same convergence permits termwise fixed differentiation.

The improvement for higher weights uses integer-valued polynomials, those mapping $\mathbb Z$ to $\mathbb Z_2$. For an integer-valued polynomial $g$ of degree $K$, its binomial-basis coefficients $\Delta^h g(0)$ belong to $\mathbb Z_2$. Its normalized $b$th derivative $g^{(b)}/b!$ is integer-valued after multiplication by $2^{b\lfloor\log_2(\max(K,1))\rfloor}$. Indeed
$\binom{x+z}{h}=\sum_{i=0}^h\binom{x}{h-i}\binom zi$, and for $i>0$ the coefficient of $z^b$ in
$\binom zi=(-1)^{i-1}(z/i)\prod_{l=1}^{i-1}(1-z/l)$
has at most the stated dyadic denominator.

The Volkenborn average $V(g)=\lim_{t\to\infty}2^{-t}\sum_{j<2^t}g(j)$, with $j\ge0$, loses at most $\lfloor\log_2(K+1)\rfloor$ bits on an integer-valued polynomial of degree $K$. Indeed $V(\binom{x}{h})=(-1)^h/(h+1)$ by summing the binomial coefficients first. The functional equation for $J$ gives, for every polynomial $g$ and $r\ge1$,
$$
 \frac{(Jg)^{(r)}(0)}{r!}=
 \frac{1}{2r}V\big(h(2x+1)-h(2x)\big),\qquad
 h=g^{(r-1)}/(r-1)! .                                                \tag{9}
$$
For $r=1$, telescope $Jg(2^{t+1})-Jg(0)$, divide by $2^{t+1}$ and take the limit. For larger $r$, $J$ commutes with differentiation on polynomials. The affine substitutions preserve integral values on integers.

Now use (9) with $g=x^j\binom{x}{n}^d$, which is already integer-valued and has degree $m+j$. After multiplication by $t_j$ the lower bound is
$j-O_r(\log(m+j+2))$. The minimum over $j\ge0$ is at least $-O_r(\log(m+2))$, and the bound tends to infinity with $j$ for fixed $m$. Combine (7), (8) and $v(C)=m+v(m!)+d\,v(n!)$. The derivative removes the much larger denominator loss from using the undifferentiated $J$ on an integer-valued binomial polynomial.
