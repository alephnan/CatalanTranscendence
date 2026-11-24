# An extra common divisor in the graded prime window

Use the actual unshifted pencil for $G=\beta(2)=L(2,\chi_{-4})$ in Litsey v7, where $\chi_{-4}$ is the primitive odd character modulo four. At integer $N\ge1$, set
$$
(n,b,q,g,h)=(58,9,3,5,3)N,\quad L=n+b+q=70N,\quad C=L+g=75N,\quad H=C+h=78N.
$$
Write $\Delta_N(X)=\det(A^0_N+XL_N)$ and $Q_N(X)=(53N)!\,D_N\Delta_N(X)=\sum_j a_{N,j}X^j$ in the normalization of (3.5), using the actual $D_N$ in the proof of Proposition 3.4. The polynomial degree is at most $53N$. For a prime $\ell$ put $v_\ell(\ell)=1$, $v_\ell(0)=+\infty$. Negative lower bounds below can be replaced by zero. [Litsey v7, §§2–3](https://hexagonmath.org/pdf/2610.00187v7#page=8)

**Theorem (coefficientwise, every order).** Let $N\ge79$ and let $\ell$ be prime with $73N/49<\ell<59N/39$. Define
$$
d_N(\ell)=
\begin{cases}
49\ell-73N,&2\ell\le3N,\\
\max(0,59N-39\ell-1),&2\ell>3N.
\end{cases}
$$
Then for every $j\ge0$,
$$
v_\ell(a_{N,j})\ \ge\ v_\ell((53N)!)+2j+d_N(\ell). \tag{1}
$$
In particular **the extra divisor survives after taking out the $\ell^{2j}$ grading**, not just in the constant coefficient. This is a lower bound, not an exact valuation. The kernel argument itself only needs $\ell>53$ and $78N<\ell^2$ in the displayed window. The asymptotic statement concerns arbitrarily large $N$, including the prime indices in the project's conjugate test.

## 1. The two parts of the pencil have the same fine digit

Throughout the rank argument, $Y$ is an **indeterminate** and $K=\mathbb F_\ell(Y)$. Consider the reduction of
$$
B(Y)=\ell^2 A^0_N+Y L_N
$$
over $K$. Both matrices here have $\ell$-integral entries by Litsey v7, Lemma 3.2 and (2.3). We use $x$ for the row-polynomial variable, $z=x^\ell$ and $W(x)=(1-x^2)^{(\ell-1)/2}$. For row $r$ let $m=r-g$ and write
$$
 P_r=(1-x)^h x^{C-1}T_m(1/x),\qquad D_r=(1-x)^h x^{C-1}U_{m-1}(1/x).
$$
Here $T_{-m}=T_m$, $U_{-m-1}=-U_{m-1}$ and $U_{-1}=0$. For a row combination $c\in K^n$, use $P_c,D_c$ for its polynomials by linearity. Use raw column numbers $b\le j<L$, and recover the actual $n$ columns by applying $(1-S)^q$, with $S$ shifting $j$ forward by one.

Put $a(d)=[t^d]\,(1-t^2)^{-1/2}$ for $d\ge0$, zero otherwise, always using the series with constant term one. If $j=J\ell+r'$, $0\le r'<\ell$, the raw reduction for $B(Y)$ is
$$
 R_c(j)=\sum_u\left[
 (\alpha_{u,J}+4Y\varepsilon\,a(u-J-1))[x^{u\ell+r'}]\,(xWP_c)
 +\beta_{u,J}[x^{u\ell+r'}]D_c\right],\qquad \varepsilon=(-1)^{(\ell-1)/2}.\tag{2}
$$
On our support, $\alpha_{u,J}=M(u-1,J)$ and $\beta_{u,J}=-3Z(u,J)/2$ are the rational-part moments reduced modulo $\ell$. Only $14\le u\le52$ and $6\le J\le45$ enter the profile below. The $Y=0$ terms are Litsey v7, Lemma 3.2; extension of scalars to $K$ preserves the identity. [Digit formula and raw columns](https://hexagonmath.org/pdf/2610.00187v7#page=11)

For the $Y$ term, (2.3) gives the raw value $4\sum_i P_c[i]a(i-j)$. In characteristic $\ell$, the arcsine series $A(t)$ satisfies $A(t)=W(t)A(t^\ell)$. The constant terms agree and squaring proves the identity. Also $t^{\ell-1}W(t^{-1})=\varepsilon W(t)$. Write $i-j=s\ell+e$, $0\le e<\ell$. The sum pairs $W[e]a(s)$ with $P_c[i]$; the reflected coefficient $W[\ell-1-e]$ occurs in $[x^{(J+s+1)\ell+r'}]xWP_c$. This proves (2), with zero contributions for $s<0$. Thus **only the coarse constants**, not the fine-residue shape, change when the slope is added.

## 2. Thirty-nine row profiles and thirty-eight equations

Choose an integer $M$ below such that $2M<\ell$ and all rows $g+k\ell\pm t$ exist for $-3\le k\le35$, $1\le t\le M$. Define the difference vector
$$
 e_{k,t}=e_{g+k\ell+t}-e_{g+k\ell-t}.
$$
These $39M$ vectors have disjoint two-point supports. The following identities, also valid for negative $k$, explain the choice:
$$
 \begin{split}
 xW P_{e_{k,t}}&=(1-x)^h B_t(x)(z^{-1}-z)U_{k-1}(z^{-1}),\\
 D_{e_{k,t}}&=(1-x)^h B_t(x)T_k(z^{-1}),\qquad B_t(x)=2x^{C-1}U_{t-1}(1/x).
 \end{split}\tag{3}
$$
Indeed $T_{a+t}-T_{a-t}=2(X^2-1)U_{a-1}U_{t-1}$ and $U_{a+t-1}-U_{a-t-1}=2T_aU_{t-1}$. At $a=k\ell$, use $T_{k\ell}(X)=T_k(X^\ell)$ and $U_{k\ell-1}(X)=(X^2-1)^{(\ell-1)/2}U_{k-1}(X^\ell)$. After reversal and multiplication by $xW$, the extra factor is $x^{-\ell}(1-x^2)^\ell=z^{-1}-z$. These are the symmetric-row identities used in Litsey v7, (4.1) and Theorem 4.3; our choice of 39 centres and subsequent dimension count are different. [Chebyshev identities](https://hexagonmath.org/pdf/2610.00187v7#page=18)

The $B_t$ form a basis over $K$ for the polynomials supported in $[C-M,C)$ (half-open integer degree interval). Their lowest nonzero coefficients are $2^t$ in the distinct degrees $C-t$. Thus any such $T=\sum_t \gamma_tB_t$ can be used without changing the count of independent rows.

We choose $T$ so that
$$
 (1-x)^h T=(1-z)^2 x^{49\ell}V(x),
 \qquad \operatorname{supp} V\subset [l,u)\subset[0,\ell).\tag{4}
$$
For a profile $w=(w_k)_{-3\le k\le35}$ form $c=\sum_{k,t}w_k\gamma_t e_{k,t}$. In (2) its digit at every raw column $J\ell+r'$ is $V[r']$ times one linear functional of $w$ that depends on $J,Y$ only. Explicitly use the coarse Laurent polynomials
$$
 A_k(z)=z^{49}(1-z)^2(z^{-1}-z)U_{k-1}(z^{-1}),\quad
 B_k(z)=z^{49}(1-z)^2T_k(z^{-1}).
$$
The functional is obtained by dotting their coefficients with the two coarse coefficients in (2), then summing with weights $w_k$.

Take the coarse column difference $(1-S)^{2\ell}=(1-S^\ell)^2$. Its raw positions are $b\le j<L-2\ell$, and at each it still has factor $V[r']$, multiplying the second difference in $J$ of that functional. In both cases below, $5\ell+u\le b$ and $44\ell+l\ge L-2\ell$. Hence **only $J=6,\ldots,43$** can matter. The second difference accesses at most $J+2=45$. Taking these 38 homogeneous equations in 39 unknowns over $K$ yields a common nonzero $w(Y)$, independent of $r'$ and $V$. For every allowed $T$, the vector $c$ then annihilates all coarse-differenced columns. The map $T\mapsto c$ is injective, because at least one $w_k$ is nonzero and the row pairs are disjoint. This is an all-orders argument: fixing $Y=0$ would certify only a statement about the rational part.

## 3. Fit the fine cell on both sides of $3N/2$

Set $r=h-2\ell=q-2\ell$. All intervals below have integer endpoints. The following choices also show exactly where each unit lost to a boundary enters:

| Case | $M$ | $l$ | $u$ | Dimension of templates $T$ |
| --- | --- | --- | --- | --- |
| $2\ell\le3N$ | $5N-3\ell$ | $70N-46\ell$ | $\ell$ | $u-l-r=49\ell-73N$ |
| $2\ell>3N$ | $53N-35\ell-1$ | $22N-14\ell+1$ | $78N-51\ell$ | $u-l=56N-37\ell-1$ |

In the first row, let $T=x^{49\ell+l}F(x)$ with $\deg F<u-l-r$. Then $V=x^l(1-x)^rF$ satisfies (4). In the second row write $a=-r=2\ell-3N>0$ and take $T=(1-x)^a x^{49\ell+l}F(x)$ with $\deg F<u-l$. Now $V=x^l F$. Both use $(1-x)^{2\ell}=(1-z)^2$. In both cases $49\ell+l=C-M$ and $49\ell+u-r\le C$, which check both ends of the allowed support of $T$.

For the first row, $2M<\ell$ follows from $\ell>73N/49>10N/7$; the lowest original row is zero and the highest is $10N+32\ell\le n-1$ when $2\ell<3N$. Equality $2\ell=3N$ is impossible for a prime $\ell>53$. We have $5\ell+u=6\ell\le9N$ and $44\ell+l=L-2\ell$. In the second row the highest original row is $n-1$. The lowest is $32\ell-48N+1>0$ and $2M<\ell$ since $2\ell>3N$. Here $5\ell+u=78N-46\ell\le b$, and $44\ell+l-(L-2\ell)=32\ell-48N+1>0$. Substituting the two rational window endpoints likewise gives $0\le l<u\le\ell$ and $M\ge1$ when the claimed gain is positive. If the gain is zero the bound is just integrality of the scaled pencil.

On the left, $q=2\ell+r$ so applying the remaining $r$ fine differences to zero still gives zero in every original column. On the right, the original filtered sequence $b_c(k)=(1-S)^qR_c(b+k)$, $0\le k<n$, satisfies $(1-S)^a b_c=0$ wherever that expression is defined. Imposing its first $a$ entries equal to zero costs at most $a$ dimensions and forces the others to vanish by the recurrence, whose last coefficient is $(-1)^a$. The surviving dimension is at least $56N-37\ell-1-a=59N-39\ell-1$. This proves that $B(Y)$ has corank at least $d_N(\ell)$ over $K$. We have not asserted that the actual corank is equal to the constructed dimension.

## 4. From rank to a graded common divisor

For $P(Y)\in\mathbb Q[Y]$ put $v_\ell^*(P)=\min_i v_\ell([Y^i]P)$. This valuation is additive on products (reduce two polynomials with unit content modulo $\ell$) and extends to $\mathbb Q(Y)$. Its valuation ring has uniformizer $\ell$ and residue field $K$: divide any primitive integral numerator by any primitive integral denominator and reduce. In this ring a square integral matrix with residue corank $d$ has determinant valuation at least $d$. Lift row elimination over $K$ to invertible row operations, then factor $\ell$ from the $d$ zero-mod-$\ell$ rows. Thus
$$
 v_\ell^*\!\left(\det(\ell^2 A^0_N+Y L_N)\right)\ge d_N(\ell).
$$
Merely checking all $Y\in\mathbb F_\ell$ is not a substitute: $Y^\ell-Y$ vanishes at all those points but has unit coefficients.

The denominator in the proof of Litsey's Proposition 3.4 has exponent exactly $2n$ for $N<\ell\le2N$ with $78N<\ell^2$: its minimum there is $\min(2n,2n-0)$. In particular the corank savings already used in Theorem 4.10 (all at ratios $>16/7$) have **not** been counted here. Substituting $Y=\ell^2X$ in the last determinant and multiplying by $(53N)!D_N/\ell^{2n}$ proves (1). A full-rank specialization, e.g. $Y=0$, instead gives grade excess zero for the *scaled* determinant at that pair. At $Y=0$ a unit also shows that the ungraded content of $Q_N$ has exactly the factorial exponent. [Litsey v7, §3.6, (3.4)–(3.5) and Lemma 3.5](https://hexagonmath.org/pdf/2610.00187v7#page=14)

## 5. Size of the divisor and effect on the conjugate test

Let $E_N=\prod_{73N/49<\ell<59N/39}\ell^{d_N(\ell)}$ over primes. The continuous tent in (1) has slopes $49,-39$ and height $1/2$ at $3/2$. The $-1$ on the right costs $O(N)$ in the logarithm by the prime number theorem. Its weighted form, Litsey v7 (3.4), gives
$$
 \lim_{N\to\infty}\frac{\log E_N}{N^2}
 =\tfrac14\left(\tfrac32-\tfrac{73}{49}\right)+
   \tfrac14\left(\tfrac{59}{39}-\tfrac32\right)
 =\frac{11}{1911}=: \gamma.
$$
In particular the positive content of $Q_p$ is at least $E_p$ when $Q_p\ne0$. For all sufficiently large primes $p$, the integer polynomial $Q_p/E_p$ still has the source's $\ell^{2j}$ grading at **every** $p<\ell\le2p$. Inside the tent this is (1); outside, division is by a unit at the prime in question. Its nonzero scalar rescaling does not change degree or roots. Its supremum on Litsey's real interval $|x-G|\le e^{-\rho p}$ is at most $\exp[-(\eta+\gamma+o(1))p^2]$, with $\rho=278.376313578$ and $\eta=54.68745$ as in §8(d). No new irrationality-measure optimization is claimed.

**What this does and does not buy for degree two.** Write $C_p$ for the **full** positive content of $Q_p$ (not $E_p$). Using the exact eventual degree $53p$ from [the preceding top-coefficient proposal](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md), the remaining grading of $Q_p/E_p$ forces $\log|\mathrm{lc}(Q_p/E_p)|\ge (106+o(1))p^2$ by summing $2(53p)\log\ell$ over $p<\ell\le2p$. Hence the *original* leading coefficient has lower constant $106+\gamma$, not just $106$. In the absolute high-order test of that proposal, a fixed positive saving $\epsilon$ against the original $\eta$ therefore still requires
$$
\frac{\log(C_p/E_p)}{p^2}\ge
25.656275-\frac{\gamma}{2}+\frac{\epsilon}{2}+o(1)
$$
on the same primes. Equivalently the necessary constant for $\log C_p/p^2$ in the original normalization rises by $\gamma/2$. The proved divisor is not a bound on the remaining content or the signed value at the other conjugate. The normalized primitive polynomial itself has not changed. Exact degree two and transcendence remain open.
