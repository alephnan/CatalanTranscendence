# Real and dyadic linear estimates for a common rational pair

## 1. Rate check and decision

Let $G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$ with
the nontrivial character modulo four. Write $c_k=4^{-k}\binom{2k}k$,
$\nu=\nu_2$, $|2|_2=1/2$ and
$$
   \eta=\frac12\sum_{k\ge0}\frac{1}{c_k(2k+1)^2}\quad\text{in }\mathbb Q_2.
$$
The same series in $\mathbb R$ gives $G$ as shown [below](forms.md).
Use natural logarithms. We study approximation to both numbers by
a common integer pair. This is a degree-one question motivated by
M3. No algebraic degree is excluded.

Suppose integer forms $X_r Z-Y_r$ with consecutive pairs independent
satisfy, up to $o(r)$ in each logarithm,
$$
      \log|X_r|\le\sigma r,\qquad
      \log|X_rG-Y_r|\le\lambda r,\qquad
      -\log|X_r\eta-Y_r|_2\ge b r.
$$
For a proposed input $(a,d)$ of height $H=\max(|a|,|d|)$ take
$r=\lfloor T\log H\rfloor$. If an odd divisor of $a$ and both
$X_r,X_{r+1}$ has log size at least $(\gamma-o(1))\log H$, the
threshold to exclude $|aG-d|\le H^\delta$ and
$|a\eta-d|_2\le H^{-\beta}$ together is
$$
      \max\{\sigma T+\delta,1+\lambda T\}
         < \min\{\beta,bT\}+\gamma .                                \tag{1}
$$
The unrestricted case takes $\gamma=0$.

Use the five parameters $(24,26,7,34,36)r$ and six representations
of the same rational pair. The odd-prime cost, after taking the best
representation separately at each prime, is below $50.99521$ per $r$.
The dyadic scale costs $86\log 2$, with exact local errors.
The resulting bounds and [primitive controls](checks.md) are

| $r$ | $\log X_r/r$ | $\log\lvert X_rG-Y_r\rvert/r$ | $-\log\lvert X_r\eta-Y_r\rvert_2/r$ |
| ---: | ---: | ---: | ---: |
| 2 | 133.159778 | 67.826072 | 142.441746 |
| 3 | 135.128662 | 69.596162 | 143.712515 |
| 4 | 137.378662 | 71.746079 | 144.694474 |
| 8 | 136.513346 | 70.729777 | 145.820838 |
| 16 | 140.230317 | 74.370868 | 146.384020 |
| asymptotic | $\le141.322+o(1)$ | $\le75.386+o(1)$ | $\ge146.947+o(1)$ |

These asymptotic inequalities hold both before and after removal of
the full content. Before this removal there is a useful guaranteed odd
divisor of $X_r$. For that assertion we use the specific integer scale
in [the prime proof](primes.md), retaining all the guaranteed factors.
Here is the rate decision for (1). The margins are exact for the
rounded constants above, as checked by [charts.py](charts.py).

| $T$ | $\delta$ | $\beta$ | $\gamma$ | right side minus left side |
| ---: | ---: | ---: | ---: | ---: |
| .01398 | .075 | 2.055 | 0 | .00042278 |
| .01361 | .10 | 2 | .027 | .00094521 |
| .00785 | .46 | 1.155 | .4396 | .00135385 |

## 2. Statements

**Theorem 1 (proved here).** Every integer pair $(a,d)$ of sufficiently
large height $H$ satisfies
$$
          |aG-d|>H^{.075}\qquad\text{or}\qquad
          |a\eta-d|_2>H^{-2.055}.                                  \tag{2}
$$

In particular, for every sufficiently large positive $a$ the integer
nearest to $aG$ satisfies the second inequality with $H=a$.

For the arithmetic refinement let $D(k)$ be the least common multiple
of $1,\ldots,k$ with $D(0)=1$. Put $L_r=D(27r)D(29r)$.

**Theorem 2 (proved here).** For all sufficiently large $H$ the
following assertions hold.

1. If $|aG-d|\le H^{.10}$ and $|a\eta-d|_2\le H^{-2}$, then
   $$
   \gcd(|a|,L_{\lfloor.01361\log H\rfloor})<H^{.027}.
   $$
2. If $D(\lfloor.212\log H\rfloor)D(\lfloor.228\log H\rfloor)$
   divides $a$, then
   $$
      |aG-d|>H^{.46}\qquad\text{or}\qquad
      |a\eta-d|_2>H^{-1.155}.
   $$

No primitivity restriction is imposed on the input pair. Neither
theorem gives the corresponding exclusion in one completion alone.

## 3. Construction and estimates

For absolute parameters $(a_0,b_0,m,d_0,e_0)=(24,26,7,34,36)r$
write $A=a_0-m$, $B=b_0-m$, $D=d_0-m$, $E=e_0-m$ and
$s=d_0+e_0-a_0-b_0-m$. Here $D$ with no argument denotes an
integer parameter. With $(z)_k=z(z+1)\cdots(z+k-1)$ set
$$
     R(k)=\frac{s!(k-m+1)_{a_0}(k+1)_{B}}
                {(k+1/2)_{D+1}(k+1/2)_{E+1}}.
$$
[The construction](forms.md) proves the two identities
$$
     xZ-y=\sum_{k\ge0}\frac{R(k)}{c_k},\qquad Z=G,\eta,                \tag{3}
$$
with the same explicitly given $x,y\in\mathbb Q$ in the respective
completions. In particular $x\ne0$ and, with $w(k)=k+\nu(k!)$,
$$
 \nu(\eta-y/x)=w(a_0)+w(b_0)+w(D)+w(E)-1.                           \tag{4}
$$
This is strictly increasing with $r$. It makes every two of the
coefficient pairs independent.

The same proof gives the Euler transformations of (3), at the
level of rational coefficients. By [the real bounds](real.md),
$$
   \log|x|\le(30.7143+o(1))r,\qquad
   \log|xG-y|\le(-35.2213+o(1))r.
$$
By [the odd-prime count](primes.md) there is a positive rational
multiplier $C_r$ giving an integer pair
$(X_r,Y_r)=\operatorname{sgn}(x) C_r(x,y)$ with
$$
 \nu(X_r)=1,\qquad
 \log C_r\le(86\log 2+50.99521+o(1))r,
 \qquad
 \log\gcd(X_r,L_r)\ge56r-o(r).                                     \tag{5}
$$
The last estimate uses the prime number theorem, which gives
$\log L_r=56r+o(r)$. Equations (4) and (5) give
$-\log|X_r\eta-Y_r|_2=(212\log 2+o(1))r$. The coefficient $Y_r$
is odd, since $\nu(\eta)=-1$. Thus removing any common divisor
only decreases the two real upper bounds and leaves this dyadic
error unchanged. This proves the rate assertions above.

## 4. Proof of both theorems

Use (5) without removing any content. For $T>0$ fixed and
$r=\lfloor T\log H\rfloor$, put
$$
      J=\text{odd part of }\gcd(|a|,L_r,X_r,X_{r+1}).
$$
Then $\log J\ge\log\gcd(|a|,L_r)-o(\log H)$. In fact (5) loses
$o(r)$ in log from $L_r$ at each index, using $L_r\mid L_{r+1}$,
and powers of two cost only $O(\log r)$.

By (4) choose $j=r$ or $r+1$ so that $N=aY_j-d X_j$ is a
nonzero integer. As $J$ is odd and divides $N$,
$$
 J\le |N|\,|N|_2,\qquad
 N=(aZ-d)X_j-a(X_j Z-Y_j)
$$
at both $Z=G,\eta$. Under both small-error bounds in §1, this gives
$$
 \frac{\log J}{\log H}
   \le\max\{\sigma T+\delta,1+\lambda T\}
                -\min\{\beta,bT\}+o(1).
$$
The first line of the margin table contradicts $J\ge1$, proving
(2). The second gives the first conclusion of Theorem 2. For
the third line, $27T<.212$ and $29T<.228$, so the hypothesis in
the second part of Theorem 2 gives $L_r\mid a$. Now
$\log J/\log H\ge56T-o(1)=.4396-o(1)$, which contradicts that
line. This proves Theorem 2.
