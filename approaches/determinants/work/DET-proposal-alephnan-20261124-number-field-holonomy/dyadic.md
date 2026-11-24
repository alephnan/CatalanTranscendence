# Dyadic interpolation and a number-field norm

Use $w=1-s,\ a_n,b_n,r_n$ as in the [real calculation](real.md).
Normalize $v_2(2)=1$ and let $S(j)$ be the number of ones in the
binary expansion of the nonnegative integer $j$. Define explicitly in
$\mathbb Q_2$
$$
 \eta=-\frac12\sum_{j\ge0} e_j,\qquad
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2 .
$$
In $x$-coordinates this is $2D(0)$, evaluated by its convergent
dyadic series at $1+16x=1$. Thus $\eta=-G_2$ if $G_2$ is defined
by the **printed equation (5.11)** of CDT. All claims below use the
explicit series; they require no identification of a normalization of
a Kubota–Leopoldt value. Calegari's 2013 account uses $G_2$ for the
limit of the original quotient with the opposite quotient sign to the
one suggested by that printed formula. [CDT, §5.2](https://arxiv.org/html/2510.04156v1#S5.SS2) · [Calegari's 2013 account](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/)

## 1. Exact valuations

For $n\ge1$,
$$
 v_2(a_n)=-3n+2S(n),\qquad
 v_2(r_n-\eta)=1+E_n-v_2(a_n),
$$
where
$$
 E_{2k}=4k-6-2S(k-1)\quad(k\ge1),\qquad
 E_{2k+1}=4k-2S(k)-1+v_2(k+1)\quad(k\ge0).
$$
In particular $v_2(r_n-\eta)=5n+O(\log(n+1))$.

For the first equality write $A=(1-s)F(2s-s^2)$.
Legendre's formula gives $v_2\binom{2j}j=S(j)$.
In $[s^n]F(2s-s^2)$, $j\in[\lceil n/2\rceil,n]$ contributes
a term of valuation
$$
 -n-2j+2S(j)+v_2\binom j{n-j}.
$$
Its difference from the $j=n$ value is nonnegative since
$S(n)-S(j)\le n-j$. If $n-j\ge2$, at least one increment of
the integer from $j$ to $n$ involves a carry, giving strictness.
If $j=n-1$, equality in the digit bound requires $j$ even, and
then $\binom j1$ is even. Thus $j=n$ is the unique lowest term.
Multiplication by $1-s$ leaves it lowest since
$3+2S(n-1)-2S(n)\ge1$.

Now $v_2(e_j)=4j-2S(j)$, so
$\mathcal D(s)=-\tfrac14\sum_{j\ge0}e_j(1-s)^{2j+2}$ is analytic for
$|s|_2<4$ and termwise translation and differentiation are valid there.
It solves the inhomogeneous ODE and takes value $\eta/2$ at $s=0$.
The homogeneous analytic solution there is determined by its constant
term: the coefficient of $f_{n+1}$ in the recurrence is
$-2(n+1)^2$. Hence $\mathcal D=B+\eta A/2$. For $n=2k$ the first
nonzero term of $[s^n]\mathcal D$ is $j=k-1$; later $e_j$ have
strictly larger valuation and the first binomial coefficient is 1.
This gives $E_{2k}$. For $n=2k+1$ one has
$$
 v_2\binom{2j+2}{2k+1}=1+v_2(j+1)+v_2\binom jk ,
$$
by factorial valuations. For $j\ge k$ the function
$4j-2S(j)+v_2(j+1)$ is strictly increasing: its increment is
$2+v_2(j+1)+v_2(j+2)$. The first term again dominates. Finally
$r_n-\eta=-2[s^n]\mathcal D/a_n$.

## 2. Norm obstruction and the quadratic boundary

Suppose $G$ is algebraic of degree $d\ge2$, and let $M$ be its
minimal polynomial over $\mathbb Q$. Set $e=1$ if $M(\eta)=0$ in
$\mathbb Q_2$ and $e=0$ otherwise. Write
$$
 N_n=\operatorname{Norm}_{\mathbb Q(G)/\mathbb Q}
         (b_n+G a_n/2),\qquad T_n=|N_n|_\infty\,|N_n|_2 .
$$
No integrality hypothesis on $G$ is needed. The rational approximants
cannot equal a conjugate of a number of exact degree at least two, so
$N_n\ne0$. Applying the real estimates to all $d$ embeddings counted
with multiplicity gives
$$
 |N_n|_\infty\asymp_M 2^{-n}n^{1-2d}.
$$
The distinguished factor has size comparable with $2^{-n}/n$.
Each other one is $(a_n/2)(\alpha-r_n)$ for a fixed $\alpha\ne G$,
of size comparable with $n^{-2}$.

Over $\overline{\mathbb Q}_2$ the separable polynomial $M$ has at
most one root equal to $\eta$. That factor, if present, has valuation
$E_n$. Every remaining factor has valuation
$v_2(a_n)-1+v_2(\alpha-\eta)$ for all sufficiently large $n$, by
ultrametricity. This accounts for all roots even at nonsplit or ramified
primes. Thus
$$
 \lim_{n\to\infty}\frac{\log T_n}{n}=(3d-5e-1)\log2.
$$
For $d=2,e=1$ the leading exponential cancels. The digit formulas
and $S(k)-S(k-1)=1-v_2(k)$ give, more precisely,
$$
 T_{2k}\asymp_M (2k)^{-3}\,2^{2v_2(k)},\qquad
 T_{2k+1}\asymp_M (2k+1)^{-3}\,2^{-v_2(k+1)}.
$$
Both tend to zero. For a rational number $N\ne0$,
$|N|_\infty|N|_2$ is its absolute odd numerator divided by its
positive odd denominator, in reduced form. A contradiction from this
smallness would therefore require enough control over that denominator
or more local information. [Odd-prime constraints](odd.md) force it
to grow along a set of bounded gaps and at the prime cutoffs. For all
other $(d,e)$ with $d\ge2$, $T_n$ grows exponentially. This is
a statement about these two local factors; it places no bound on
unaccounted odd numerators.
