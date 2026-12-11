# One dyadic limit for both real signs

Write $\nu(2)=1$ for the extended dyadic valuation. Conjugation preserves it in $\mathbb Q_2(\sqrt3)$ since $3$ is not a square modulo eight. For $j\ge0$ let $s_2(j)$ count binary ones. With the notation in [(5)](descent.md) put
$$
             \rho=-\tfrac14\sum_{j\ge0}e_j\in\mathbb Q_2 .
$$
Indeed $\nu(e_j)=4j-2s_2(j)$ by the factorial valuation formula.

**Proposition.** For $n=4k+r$, $0\le r\le3$, the following hold for both choices of $s$:
$$
 \begin{aligned}
 \nu(a_n)&=-n/2+2s_2(n)+\delta_r,\qquad (\delta_0,\delta_1,\delta_2,\delta_3)=(0,-1,1,0),\\
 \nu(b_n/a_n-\rho)&=8k-4s_2(k)-
       \begin{cases}2&r=0,1,\\4&r=2,3.\end{cases}
 \end{aligned}                                                    \tag{11}
$$
Here $r$ indexes residues only.

## Recurrence

Set $U_n=(n!)^2 a_n$ and $c_n=10n(n-1)+3-(2n-1)s$. Then
$$
 U_n=c_n U_{n-1}+2(n-1)^4 U_{n-2},\qquad \nu(c_n)=1/2 .
$$
Both components of $c_n$ are odd, so its norm is $2$ modulo $4$. For every odd $n$,
$$
          K_n=c_{n+1}c_n+2n^4\qquad\text{satisfies }\nu(K_n)=4 .
$$
Its rational component is $16$ modulo $32$ and its $s$ component is zero modulo $32$, by substitution of the sixteen odd residues.

Inductively the valuations of $U_{4k},\ldots,U_{4k+4}$ are $6k$ plus $0,1/2,4,9/2,6$ respectively. Start at $U_0=1,U_1=c_1$. For the step from $4k$ to $4k+1$ the second term has relative valuation at least $1+8-3/2$. For the following step use
$$
              U_{n+1}=K_n U_{n-1}+2(n-1)^4 c_{n+1} U_{n-2}
$$
with $n=4k+1$. The first term wins at relative valuation $4$ (at $k=0$ the second term is absent). At $4k+3$ the two terms of the original recurrence have relative valuations $9/2,11/2$. Finally use the two-step formula with $n=4k+3$ where the valuations are $8,6$. Subtracting $2(n-s_2(n))$ proves the first formula in (11).

In the notation $z_n=b_n/a_n$, the four increments $z_{n+1}-z_n$ for $4k\le n<4k+4$ have valuations $L_k=8k-4s_2(k)$ plus
$$
                         -1,\quad-4,\quad-3,\quad-4
$$
by [(3)](proof.md). To handle the tie, set $j=4k+1$. The quotient $(z_{j+3}-z_j)/(z_{j+1}-z_j)$ equals $K_{j+2} U_{j+1}/U_{j+3}$ by the recurrence for the factorial-scaled pairs. Its valuation is $2$. Hence $z_{4k+4}-z_{4k+r}$ has valuation $L_k-2$ for $r=0,1$, and $L_k-4$ for $r=2,3$. Since $L_{k+1}-L_k\ge4$, passage to the limit preserves each of these valuations.

## Identification of the limit

It remains to identify the dyadic limit. Let $h_2(u)=W(u)$ in the notation of the descent, with no $\kappa E$ term. Its series converges at $|u|_2<4$. In $\mathbb Q_2[[t]]$ one has
$$
                h_2(\sqrt{1-t})=\rho E(t)+V(t).
$$
Indeed the left side has constant $\rho$ and solves the same inhomogeneous equation by the convergent series near $t=0$. The analytic solution with given constant is unique. This is a local identity and uses no comparison of the arithmetic natures of the real and dyadic values.

Now in [(7)](descent.md) replace all four occurrences of $h$ by $h_2$, including those in $J$. The Taylor series of the resulting $D_s Y_s$ equals $\rho A_s-B_s$. This follows from (6) with $g$ replaced by $\rho$ and $\kappa$ by zero, using $\lambda^2-i\lambda=1$. It is analytic on $|x|_2<\sqrt2$. In fact $x=uQ/P$ has an analytic inverse there with $|u|_2=|x|_2$. After scaling $u$ and $x$ by a common element of absolute value $\sqrt2$ this is reversion of a series with integral coefficients and unit linear term. Then $|p|_2<1$, $|w|_2<1/2$, $|v|_2=1$, and in $J(v)$ the argument is $p^2$ with $1+v=2/(1+p^2)$. Also $|1-s|_2=1/\sqrt2$. Every denominator in this representation is therefore nonzero on the open disk, and all the series converge. The first line of (11) now gives $b_n/a_n\to\rho$, proving the proposition.

For any fixed rational slope the projection $L_r$ in (2) loses at most a constant in valuation by writing the components via the element and its conjugate. It fixes the common limit $\rho\in\mathbb Q_2$. From (11), $\nu(x_j-\rho)\ge 2j-4\log_2(j+2)-O_r(1)$ for all $j$. The lower bound is increasing for $j\ge1$, so for **all** $n'>n\ge1$ we have
$$
               \nu(x_{n'}-x_n)\ge 2n-O_r(\log(n+2)).                   \tag{12}
$$
In particular this bound is uniform even when the gap grows with $n$.
