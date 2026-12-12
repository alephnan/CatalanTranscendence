# Simultaneous relations on all column labels

Use the notation of [the theorem](proof.md), with $\nu=\nu_2$ and $N\ge16$. Let $U,V$ concatenate the complete column arrays of any finite collection of short pairs. For a position $i$ in these arrays write $j=j(i)$ for its original label in $[0,58N)$. Define
$$
\begin{aligned}
 D_{\max}&=\prod_{\substack{p\ \mathrm{prime}\\81N+3<2p<140N}}p,\qquad
 D[j]=\prod_{\substack{p\ \mathrm{prime}\\81N+3<2p\\p\le\max(69N-1-j,12N+j)}}p,\\
 s[j]&=\max(-1,s_0-j),\qquad
 w[j]=\frac{D_{\max}}{D[j]}\,2^{s_0-s[j]},
 \qquad s_0=\lceil127N/4\rceil-4K_0 .
\end{aligned}                                                       \tag{W1}
$$
Here $s_0\ge0$ in this size range. Both endpoints in (3) matter. By that support restriction, $D[j]\mid U_i$, including the suffix contribution $p\le12N+j$. By (G3), (G5), $\nu(V_i-\theta U_i)\ge s[j]$, using also $\nu\theta=-1$. Therefore the rescaled entries satisfy
$$
  D_{\max}\mid w[j] U_i,\qquad
       \nu\big(w[j](V_i-\theta U_i)\big)\ge s_0 .
$$
For every integral $x$ with $w[j(i)]\mid x_i$ at every position, the first argument of [§2](proof.md) gives
$$
  x^{\mathsf T}V=0,\qquad
  |x|_1<|G|D_{\max}2^{s_0+1}e^{\delta N}
             \quad\Longrightarrow\quad x^{\mathsf T}U=0 .             \tag{W2}
$$
No cancellation in these estimates depends on how many pairs were concatenated.

## 1. Number of independent directions

Take $\delta=1/16$, $\|V\|_\infty\le e^{418N}$, and $\beta=51.569$. For all sufficiently large $N$, (W2) applies with $|x|_1\le e^{\beta N}$, since
$$
       \beta<\delta+29.5+e_*,\qquad e_*=(127/4)\log2.
$$
Let $W_{\rm all}$ be the rational span of those $x$ with the divisibilities in (W2), $|x|_1\le e^{\beta N}$ and $x^{\mathsf T}V=0$. Then $U,V\in W_{\rm all}^\perp$ and
$$
                         \dim W_{\rm all}^\perp\le202.                \tag{W3}
$$
More precisely, for a bounded number of coordinate axes independent modulo $W_{\rm all}$, write $t_i=j(i)/N$ for the corresponding normalized labels. Then
$$
 \begin{aligned}
   &\sum_i a(t_i)\le418+\beta+o(1),\\
   &a(t)=\beta-29.5-e_*+|t-28.5|+(31.75-t)_+\log2.
 \end{aligned}                                                       \tag{W4}
$$
To prove this, the prime number theorem gives $\log D[j]/N=|j/N-28.5|+o(1)$ uniformly in $j$. The two upper endpoints in (W1) divided by $N$ have maximum $40.5+|j/N-28.5|+O(1/N)$. Even for an empty product this gives the assertion, since the error in the prime number theorem is uniformly $o(N)$ between $40N$ and $70N$. Consequently
$$
              \beta-\log w[j]/N=a(j/N)+o(1)
$$
uniformly, with minimum in the limit at $t=28.5$. On $d$ chosen axes as above, use multiples of $w[j(i)]$ between zero and $e^{\beta N}/d$. Their integer box maps injectively to $x^{\mathsf T}V$, since a collision gives a difference in $W_{\rm all}$. The log of the box size divided by $N$ is $\sum_i a(t_i)+o(1)$, while all values have absolute size at most $e^{(418+\beta)N}$. This proves (W4). Taking $d=203$ is impossible because
$$
         203(\beta-29.5-28.5\log2)>418+\beta .
$$
The bounds $0.693147<\log2<0.693148$ suffice for all comparisons here and in [the theorem](proof.md), by the series $2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)$ with geometric tail.

In particular, consider all positions in the first and last $m+1$ slots of each pair, with $m=o(N)$. In the quotient by $W_{\rm all}$ take $d_P$ independent prefix axes and extend them by $d_S$ independent suffix axes. Then
$$
                        50.5 d_P+29.5 d_S\le469.569
$$
for all sufficiently large $N$. In particular $d_P\le9$ and if the prefix span has dimension nine the suffix adds no new direction.

There is also a version with explicit short relations. Choose a set of axes maximal for the property of having no nonzero normal to $V$ supported on them meeting the weight and norm conditions of $W_{\rm all}$. The box argument needs only that property, so it gives the same bound of $202$. For every omitted position $i$, adjoining its axis gives such a normal with $x_i\ne0$. This gives a simultaneous expression for $V_i$ and $U_i$ in terms of the chosen positions, with a common denominator $|x_i|$ and signed numerator coefficients $\pm x_j$ from that relation. The denominator may depend on $i$.

## 2. Mixed prefix and suffix products

Here the two factors in (1) may use different labels. Take the first $m+1$ labels on the left and last $m+1$ on the right, $0\le m\le28N$. Define
$$
       D'_m=\prod_{\substack{p\ \mathrm{prime}\\81N+3<2p,\ p<70N-m}}p .
$$
By (3) we have $D_mD'_m\mid Q_J$. If $S_J=V_J=0$, then (5) gives
$$
         \nu Q_J\ge s_m-1-\nu(\theta(\theta-r))
$$
since $\nu\widetilde E\ge-1$ by integrality on the right. Assume $F(G)=0$. As in [§2](proof.md), $Q_J=0$ follows if
$$
         |J|_1<|\sigma| e^{2\delta N}D_mD'_m
                              2^{s_m-1-\nu(\theta(\theta-r))}.
$$
This gives a log norm per $N$ strictly above $80.1$ at $m=o(N)$ and $\delta=1/16$. The extra dyadic factor here uses only the prefix. The assumptions $S_J=V_J=0$ are exact.
