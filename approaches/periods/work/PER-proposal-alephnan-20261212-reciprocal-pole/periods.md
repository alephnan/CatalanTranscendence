# The constants of the two integrals

Use the [notations in §2](proof.md#2-the-two-kernels-and-the-logarithms).

## The Catalan period

Put $w=3\tan^2 u$ and use $2\operatorname{atanh}(\tan u)
=\log\tan(\pi/4+u)$. Then
$$
 g(1)=\int_0^{\pi/6}\log\tan(\pi/4+u)\,du
      =-\int_{\pi/12}^{\pi/4}\log\tan v\,dv .
$$
On $0<b\le\pi/4$,
$$
 -\int_0^b\log\tan v\,dv
       =\sum_{k\ge1,\ k\ {\rm odd}}\frac{\sin(2kb)}{k^2}.
$$
To verify this, integrate the logarithm of
$|(1+r e^{2iv})/(1-r e^{2iv})|$ by its series and take $r\uparrow1$.
For $r\ge1/2$ the absolute integrand is bounded by a constant
plus $|\log\sin v|$. At $b=\pi/4$ the sum gives $G$.
At $\pi/12$ the sine on odd indices is
$\chi_{-4}(k)/2$ plus $3\chi_{-4}(k/3)/2$ on multiples of three.
The sum there is $2G/3$, proving $g(1)=G/3$.

## A rational combination giving $-\pi^2/6$

Define the real functions
$$
 \mathcal L(z)=-\int_0^z\frac{\log|1-y|}{y}\,dy,\qquad
 \mathcal R(z)=\mathcal L(z)+\tfrac12\log|z|\log|1-z|.
$$
Use the continuous values at $0,1$ and set
$B=\mathcal R(1)=\pi^2/6$ by the Basel sum.
Put $x=(w+3)/4$, $t=3/4$.
For $c=-3$ the unweighted kernel integral is
$\int_t^1\log(x/t)\,dx/x=\tfrac12\log^2 t$.
At each other $c$ put $s=4/(3+c)$. Direct integration gives
$$
 \begin{split}
 \int_t^1\log\left(\frac{1-sx}{1-st}\right)\frac{dx}{x}
 &=\mathcal L(st)-\mathcal L(s)+\log t\log|1-st|\\
 &=\mathcal R(st)-\mathcal R(s)+
 \tfrac12\left(\log|s|\log\left|\frac{1-s}{1-st}\right|
                        +\log t\log|1-st|\right).
 \end{split}
$$
Even for $s=4$ the ratio is positive on the entire segment.
The logarithmic products, including the $c=-3$ term,
cancel after weighting by $m_c$.
For a direct check, the last three columns are prime exponents
in the order $2,3,5$. Use $(-2,1,0)$ for $t$.

| $c$ | $m_c$ | $s$ | Exponents of $s$ | Exponents of $(1-s)/(1-st)$ | Exponents of $1-st$ |
| ---: | ---: | ---: | --- | --- | --- |
| −9 | 14 | $-2/3$ | $(1,-1,0)$ | $(1,-2,1)$ | $(-1,1,0)$ |
| −2 | 5 | $4$ | $(2,0,0)$ | $(-1,1,0)$ | $(1,0,0)$ |
| −4 | −10 | $-4$ | $(2,0,0)$ | $(-2,0,1)$ | $(2,0,0)$ |
| 6 | −7 | $4/9$ | $(2,-2,0)$ | $(-1,-1,1)$ | $(1,-1,0)$ |
| 5 | 10 | $1/2$ | $(-1,0,0)$ | $(2,0,-1)$ | $(-3,0,1)$ |
| −5 | −10 | $-2$ | $(1,0,0)$ | $(1,1,-1)$ | $(-1,0,1)$ |

Use the elementary rules
$$
 \begin{array}{ll}
 \mathcal R(z)=-\mathcal R(z/(z-1)),& z<0,\\
 \mathcal R(z)=2B-\mathcal R(1/z),& z>1,\\
 \mathcal R(z)=B-\mathcal R(1-z),& 1/2\le z<1.
 \end{array}
$$
Each follows by differentiation and the value at $0$ or $1$.
Denote $\mathcal R(z)$ by $[z]$. Reducing the sum gives
$$
 h(1)=-5B-16[1/3]+4[2/5]-5[1/4]+10[1/5]+7[4/9]+10[3/8].
$$
For $0<a,b<1$ put
$$
 f(a,b)=[a]+[b]-[ab]
       -[a(1-b)/(1-ab)]-[b(1-a)/(1-ab)].
$$
The identity $f=0$ follows on differentiating, using
$2\,d[z]=\log z\,d\log(1-z)-\log(1-z)\,d\log z$
and $1-a(1-b)/(1-ab)=(1-a)/(1-ab)$ with its transpose.
The constant is zero by $a\downarrow0$.
Finally add
$$
 -f(1/5,1/2)+f(1/4,2/5)+f(1/3,1/3)
 +7f(1/3,1/2)-8f(3/8,4/9)+2f(2/5,1/2)
$$
to $h(1)$ and apply reflection as above.
The surviving value is $-B$.
