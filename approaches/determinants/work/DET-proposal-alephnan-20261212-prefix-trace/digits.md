# The first two digits in the odd-prime calculation

This is a self-contained calculation for [the support proof](odd.md). Keep its notation $H<2p$, $e=(p-1)/2$, $\varepsilon=(-1)^e$, $E=(1-t^2)^e$ and $E_j=[t^j]E$. All integer indices of the raw tables lie between zero and $H-1$. The formulas use the rational recurrences (M2) and the harmonic expression for $Z^0$ in [the moment note](moments.md). We only reduce expressions integral at the prime in question.

## 1. Boundary poles

Write $k^-_i=M^0(i,0)$, $k^+_j=M^0(0,j)$. For $0\le i,j<p$, the boundary values $k^-_i,k^+_j$ are integral at $p$, as is $k^+_p$. Indeed $(i+1)m_i=i m_{i-2}$, $m_0=2$, $m_{-1}=0$, so $m_i$ is integral below $p-1$, and the recurrences (M2) at these boundary indices use only unit divisors. For $1\le s<2p$,
$$
               p m_{s-1}\equiv2\varepsilon E_{s-p}\pmod p .         \tag{A1}
$$
In fact $m_{p-1}=2/(p c_{p-1})$, with $c_{p-1}\equiv E_{p-1}=\varepsilon$, where $c_j=[t^j]\,(1-t^2)^{-1/2}$. Apply the moment recurrence for $p<s<2p$, using $jE_j=(j-1)E_{j-2}$ on $1\le j<p$.

For $p\le s<2p$ define $R_{s-p}$ by
$$
           2\varepsilon R_{s-p}\equiv p k^-_s-m_{s-1}\pmod p .
$$
The right side is integral at $p$. At $s=p$ it equals $(p-1)k^-_{p-2}$ before reduction by (M2). For $s>p$ use the exact identity
$$
 s(p k^-_s-m_{s-1})
   =(s-1)(p k^-_{s-2}-m_{s-3})+p(m_{s-2}+m_{s-1}).
$$
It follows that $p^2 k^-_s\equiv2\varepsilon E_{s-p}$, and
$$
     jR_j=(j-1)R_{j-2}+E_{j-1}+E_j\quad(1\le j<p),\qquad
     R_0=\sum_{\substack{1\le j<p\\ j\text{ odd}}}1/j .
$$
For the initial value use $k^-_s=m_{s-1}\sum_{1\le j\le s,\ j\ {\rm odd}}1/j$ for positive odd $s$, immediate by induction from (M2), and $m_{p-3}\equiv-2\varepsilon$ by (A1) and $p m_{p-1}=(p-1)m_{p-3}$. On the plus boundary,
$$
       p^2 k^+_{p+s}\equiv2 E_{s-1}\qquad(1\le s<p).
$$
The starting case is $p k^+_{p+1}=(p-1)k^+_{p-1}+2/p$. For the remaining indices use the second line of (M2).

Recover the full table by
$$
 M^0(i,j)=\begin{cases}
  k^-_{i-j},& i\ge j,\\
  k^+_{j-i},&i<j
 \end{cases}
     \ -\sum_{a=0}^{\min(i,j)-1}\frac{m_{i-a-1}}{j-a}.
$$
After scaling by $p^2$, the only possible contributing denominator is $j-a=p$. For $j=p+l$ this subtracts $2\varepsilon E_{i-p-l}$ by (A1), and in the low columns only $k^-_{i-j}$ can contribute. The formula for $Z^0$ in (O3) follows from the lone multiple $p$ in the harmonic sums when the upper index is at least $p$. Off the diagonal only differences $\pm p$ can contribute, and on the diagonal the sign is negative. This proves (O3).

## 2. The central and paired columns

For $J=H-p\le j<p$ the raw column $B^0_j$ on any split row satisfies
$$
       p B^0_j\equiv-\sum_{l=0}^{J-1}
          \frac{2 Q_{2p+l}-\frac32(D_*)_{p+l}}{j-l}\pmod p ,
        \qquad Q=tEP .                                               \tag{A2}
$$
Indeed $|i-j|<p$ so both moment boundary values are integral. The subtracted sum of §1 after scaling by $p$ contributes
$-2\varepsilon\sum_{l=0}^{J-1} E_{i-l-p}/(j-l)$, by (A1). For the second table $pZ^0(i,j)$ reduces to $-1/(j-l)$ if $i=p+l$, and zero otherwise. The coefficient pairing gives (A2).

Take now $b\le l\le\min(A_0,k-1)$. For $s=i-l\ge0$ and $i<H$ one has
$$
\begin{aligned}
 p(M^0(i,l)+M^0(i,p+l))
  &\equiv -2(A_*)_s
   +2\varepsilon[t^{s-p}]\,(R+E\mathcal L)
     -4\varepsilon\sum_{u=1}^l E_{s+u-p}/u,\\
 p(Z^0(i,l)+Z^0(i,p+l))
  &\equiv -\mathcal L_s+\mathcal L_{s-p}
                  -2\sum_{u=1}^l\mathbf1_{s=p-u}/u\qquad(s>0).
\end{aligned}                                                        \tag{A3}
$$
Here $R=\sum_{j=0}^{p-1}R_j t^j$, $\mathcal L=\sum_{j=1}^{p-1}t^j/j$ and $(A_*)_j=1/(jE_{j-1})$ for odd $1\le j<p$, zero elsewhere. These are reductions of the entire scaled sums, including when individual terms have a further pole.

For the first line telescope both columns down to $l=0$. This gives the sum $p(k^-_s+M^0(s,p))$ less
$$
           \sum_{u=1}^l p m_{s+u-1}\left(\frac1u+\frac1{p+u}\right).
$$
The latter sum produces the last term of the first line by (A1). When $s<p$ the boundary terms are integral, and the denominator $p$ in $M^0(s,p)$ leaves $-m_{s-1}\equiv-2(A_*)_s$, with zero for $s=0$. When $s\ge p$, write
$$
 p(k^-_s+M^0(s,p))
     =p k^-_s-m_{s-1}+p k^-_{s-p}
                        -\sum_{a=1}^{p-1}p m_{s-a-1}/(p-a).
$$
The first two terms together give $2\varepsilon R_{s-p}$ and the last sum with its sign gives $2\varepsilon[t^{s-p}]E\mathcal L$.

For the harmonic line, if $i<p$ the answer is $-1/s$. If $i\ge p$ and $s\ne p$ it is $1/s$ in the residue field, since the two upper harmonic endpoints in $Z^0(i,p+l)$ then contain the same pole. At $i=p+l$, $Z^0(i,l)$ has principal term $1/p^2$ with integral remainder, because
$\mathcal H_{p+l}^{(1)}-1/p\equiv\mathcal H_l^{(1)}\pmod p$
by pairing the residues below $p$. This cancels the pole of $Z^0(i,i)$ and the reduction in (A3) is zero. These cases give the stated formula, as $p-l\le s<p$ is the case $i\ge p$ with $s<p$.

Multiplying (A3) by $g_l$ and summing over $l$ gives (O9) after including (O4) for the other contributions. No $s<0$ is needed in a row containing $P$ and no $s\le0$ is needed in one containing $D_*$.

## 3. Two finite differential identities

Write $\partial=t(1-t^2)d/dt$ and $\mathcal D=\partial-t^2$. We have
$$
 \mathcal D E=0,\qquad
 \mathcal D A_*=t-\varepsilon t^p,\qquad
 \mathcal D R=(1+t)E-1-t^p,\qquad
 R=\varepsilon A_*-t^{-p}\big(E\mathcal L-[E\mathcal L]_{<p}\big).
                                                                         \tag{A4}
$$
For $A_*$ the recurrence of $E_j$ gives the identity below degree $p$, and $(A_*)_{p-2}=-\varepsilon$ gives the last term. Put $B_*=(E\mathcal L-[E\mathcal L]_{<p})/t^p$. Then
$$
      \mathcal D(E\mathcal L)=(t-t^p)(1+t)E.
$$
For any polynomial of degree $<p$ its image under $\mathcal D$ has degree at most $p$, since the coefficient multiplier into $t^{p+1}$ is $-p$. Taking coefficients above degree $p$ in the last display gives $\mathcal D B_*=\varepsilon t+1-(1+t)E$, using the zero constant term on the left. Thus $\varepsilon A_*-B_*$ has the asserted differential equation for $R$. Through degree $p-1$ these equations are precisely the recurrence of §1 except for the initial value. That value agrees because
$$
   -(B_*)_0=\sum_{j=1}^{p-1} E_j/j
      =-\frac12\sum_{j=1}^e\frac1j
      =\sum_{\substack{1\le j<p\\ j\text{ odd}}}\frac1j.
$$
The middle identity follows by integrating the polynomial $((1-x)^e-1)/x$ over $[0,1]$ rationally using either its binomial expansion or the geometric sum in $1-x$, then reducing at $p$. This proves (A4).
