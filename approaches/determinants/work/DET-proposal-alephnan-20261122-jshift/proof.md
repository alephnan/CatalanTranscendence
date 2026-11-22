# A uniform obstruction for the second positive determinant family

**Evidence: proved here, with author-session self-check only.** This is a
proposed proof for maintainer review, not an accepted project theorem or an
independent review. Its arithmetic input is Bertrand's postulate as specified
below. No assumption about the algebraic nature of Catalan's constant is used.

## Statement and normalization

For every integer $j\ge0$, put

$$
a_j=(2j+1)^{-2},\qquad
s_k=\sum_{j=0}^{k-1}(-1)^j a_j,\qquad
U_k(X)=(-1)^k(X-s_k),
$$

where $s_0=0$. Thus $U_0=X$ and $U_{j+1}=a_j-U_j$.
Define, over $\mathbb Q[X]$,

$$
H_k(X)=\begin{pmatrix}U_k&U_{k+1}\\U_{k+1}&U_{k+2}\end{pmatrix},
\qquad J=\operatorname{diag}(1,-1),\qquad
F_k(X)=\det(H_k(X)+JH_{k+2}(X)J).
$$

Let $P_k\in\mathbb Z[X]$ be the unique primitive positive-leading
polynomial proportional to $F_k$, and write $A_k>0$ for its leading
coefficient. The claims are:

1. For every $k\ge0$, $\deg F_k=\deg P_k=2$,
   $P_k=(A_k/4)F_k$, and $P_k(G)>0$.
2. For every $k\ge0$,
   $$
   F_k(G)>\frac1{(2k+5)^2(2k+9)^2}.
   $$
3. For every $k\ge5$ and every prime $k<p<2k$, the linear coefficient
   of $F_k$ has $p$-adic valuation $-2$, and $p^2\mid A_k$.
4. For every $k\ge5$,
   $$
   \|P_k\|_1|P_k(G)|>\frac1{576}.
   $$

Consequently this family, including every subsequence with indices tending
to infinity, cannot satisfy DET-0001's vanishing-score sufficient condition
for excluding **exact algebraic degree two**. No claim about other families,
irrationality, algebraicity, or transcendence follows from this obstruction.

## 1. Degree and exact coefficients

Set $u=U_k(X)$, $\varepsilon=(-1)^k$,
$a=a_k,b=a_{k+1},c=a_{k+2},d=a_{k+3}$,
$\delta=b-a$, and $\eta=d-c$. Repeated use of the recurrence gives

$$
H_k+JH_{k+2}J=
\begin{pmatrix}
2u+\delta & b-c\\
b-c & 2u+2\delta+\eta
\end{pmatrix}.
$$

The coefficient matrix of $X$ is exactly
$2\varepsilon I_2$, whose determinant is $4$. Expanding,

$$
F_k=4u^2+2(3\delta+\eta)u+
\delta(2\delta+\eta)-(b-c)^2.
$$

With $q=2(3\delta+\eta)$ and
$r=\delta(2\delta+\eta)-(b-c)^2$, the ascending rational coefficients are

$$
(4s_k^2-\varepsilon q s_k+r,\quad -8s_k+\varepsilon q,\quad 4).
$$

Clear denominators by their positive least common multiple $L_k$; divide
the resulting integer triple by its positive gcd $c_k$. The leading
coefficient is positive already. This defines $P_k=(L_k/c_k)F_k$ and
$A_k=4L_k/c_k$, proving the normalization in claim 1. The implementation
records $L_k,c_k,L_k/c_k$ separately so that content cancellation is visible.

For example,

$$
F_0=\frac{3950656}{2480625}-\frac{19744}{3675}X+4X^2,
\qquad
P_0=987664-3331800X+2480625X^2.
$$

## 2. Positivity and a quantitative lower bound

ENC-0001 supplies, for every $j\ge0$,

$$
u_j:=U_j(G)=\int_0^1\frac{x^{2j}(-\log x)}{1+x^2}\,dx
>\frac{a_j}{2}>0.
$$

The strict inequality follows because $1/(1+x^2)>1/2$ throughout
$(0,1)$, and $\int_0^1x^{2j}(-\log x)\,dx=a_j$.
The finite geometric remainder in ENC-0001 justifies the tail identity;
there is no exchange of an unjustified divergent series and integral here.

Writing $v(x)=(1,x^2)^\top$, one has

$$
H_k(G)=\int_0^1\frac{x^{2k}(-\log x)}{1+x^2}v(x)v(x)^\top\,dx.
$$

For any nonzero real vector $z$, the polynomial $z_1+z_2x^2$ is
nonzero on a subset of positive measure in $(0,1)$, so the corresponding
quadratic form is strictly positive. The same argument with the additional
positive factor $1-x^4$ proves

$$
S:=H_k(G)-H_{k+2}(G)\quad\text{is positive definite}.
$$

Therefore, with $M=H_k(G)+JH_{k+2}(G)J$,

$$
M=S+H_{k+2}(G)+JH_{k+2}(G)J
 =S+\operatorname{diag}(2u_{k+2},2u_{k+4}).
$$

For a positive diagonal matrix $D=\operatorname{diag}(d_1,d_2)$ and
a positive definite symmetric $S$, expansion gives

$$
\det(D+S)=d_1d_2+d_1S_{22}+d_2S_{11}+\det S>d_1d_2.
$$

Applying this identity proves, for every $k\ge0$,

$$
F_k(G)>4u_{k+2}u_{k+4}>a_{k+2}a_{k+4}
=\frac1{(2k+5)^2(2k+9)^2}.
$$

In particular, every normalized evaluation is nonzero. This is an
all-index argument; the finite sign certificates are a separate check.

## 3. The prime-denominator argument and its exceptional boundary

Use $v_p$ for the exponent of $p$ in a nonzero rational number.
Fix $k\ge5$ and a prime $k<p<2k$. Such a prime exists by Bertrand's
postulate. It is odd and at least 7.

The odd bases in $s_k$ are $1,3,\ldots,2k-1$. Exactly one is divisible
by $p$: the base $p$ itself. Its summand is $\pm p^{-2}$; every
other summand is $p$-integral. Thus $v_p(s_k)=-2$.

Each base occurring in $a,b,c,d$ is odd and satisfies

$$
p<2k+1\le 2k+7<3(k+1)\le3p.
$$

There is no odd multiple of $p$ strictly between $p$ and $3p$.
All four bases are consequently coprime to $p$, so $q$ is
$p$-integral. Since $p\nmid8$, the linear coefficient
$B_k=-8s_k+\varepsilon q$ has valuation exactly $-2$.

The linear coefficient of $P_k=(A_k/4)F_k$ is an integer. Since
$p\nmid4$, its valuation is $v_p(A_k)-2\ge0$. Hence
$p^2\mid A_k$, and in particular $A_k\ge p^2>k^2$.
This reasons directly about the primitive leading coefficient **after**
content cancellation; denominator clearing alone is not being mistaken for
primitive height.

The threshold matters. At $k=4,p=5$, the base $2k+7=15$ is divisible
by $p$. The nonintegral terms in $B_4$ combine as
$-8/25+2/225=-14/45$, while the other terms are 5-integral. Therefore
$v_5(B_4)=-1$, not $-2$. The all-index arithmetic claim is deliberately
restricted to $k\ge5$; the saved finite evidence includes $k=4$.

## 4. The normalized score cannot approach zero

For $k\ge5$, $\|P_k\|_1\ge A_k$ and the preceding bounds yield

$$
\begin{aligned}
\|P_k\|_1|P_k(G)|
&\ge \frac{A_k^2}{4}F_k(G)\\
&>\frac{k^4}{4(2k+5)^2(2k+9)^2}\\
&>\frac1{576}.
\end{aligned}
$$

The last step uses $2k+5\le3k$ and $2k+9<4k$ for $k\ge5$.
The remaining five indices have strictly positive scores by section 2.
Together, a positive tail lower bound and a finite set of positive scores
preclude any sequence of members of this family with score tending to zero.
Multiplying a primitive witness by a nonzero integer only multiplies its
score by the square of that integer's absolute value, so it cannot help.

DET-0001 would require fixed-degree integer witnesses with nonzero values
and score tending to zero for target degree two. We have checked degree and
nonvanishing, and proved that its last requirement fails for this family.
That suffices to stop this route; it is not an algebraic relation for $G$
or an exclusion of degree two.

## Source and verification scope

- ENC-0001 and DET-0001/0002: [track notes](../../README.md) and
  [enclosure proof](../../../enclosures/README.md), pinned at
  `4e055b2307af540269a929af59a4357740319a2b`. Their inherited project evidence
  is described in the [claim review](README.md).
- **Source statement checked:** P. Erdős, *Beweis eines Satzes von
  Tschebyschef* (1932), section 5, pp. 197-198,
  [primary PDF](https://users.renyi.hu/~p_erdos/1932-01.pdf), consulted
  2026-11-22. The invoked statement is: for every integer $n>1$, a prime
  satisfies $n<p<2n$. No theorem number is printed for this statement;
  section 5 is its locator. This package invokes that established theorem;
  it does not supply a new formal proof of it.
- Finite tests check the matrix expansion, normalization, valuations and
  rational enclosures. The general proof above, not the test range,
  establishes the infinite-index conclusion. No Lean build, axiom audit,
  independent review, or separate novelty search was performed.
