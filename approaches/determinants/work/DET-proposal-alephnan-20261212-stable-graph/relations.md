# Consequences for small common relations

Use [the theorem](proof.md) throughout. The first two sections apply directly, and the last two state implications with extra divisibility hypotheses to compare with the prefix method. All statements are for sufficiently large $N$. There is no assumption that the scale $N$ is prime.

## 1. Relations on entire arrays

Concatenate any finite list of integral pairs $(u,v)$ into vectors $U,V$ of length $M$. In each block require
$$
        (T^j u,T^j v)\in\mathcal K\quad (0\le j\le125),
        \qquad u_{n-125}=\cdots=u_{n-1}=0.
$$
Alternatively require shifts through $250$ and retain only labels below $n-250$ from that block. Subsets of the allowed labels can also be taken. In particular, no wraparound of the missing labels is allowed. Assume
$$
       \|V-GU\|_\infty\le e^{-\delta N},\qquad
       \|V\|_\infty\le e^{418N},\qquad \delta=1/16.
$$
The theorem gives $\Gamma_N\mid U_i$ at every retained position. For any integral $x$ with $x^{\mathsf T}V=0$, we have
$$
       \Gamma_N\mid x^{\mathsf T}U,\qquad
        G\,|x^{\mathsf T}U|\le |x|_1 e^{-\delta N}.
$$
Here $G>0$ by the alternating series and $|x|_1$ is the sum of absolute values. This gives $x^{\mathsf T}U=0$ for $|x|_1\le e^{\beta N}$ with any fixed $\beta<\delta+\gamma$. This implication goes from relations on $V$ to relations on $U$.

For $28.32\le b\le28.325$ let
$$
 W_b=\operatorname{span}_{\mathbb Q}\{x\in\mathbb Z^M:
       x^{\mathsf T}V=0,\ |x|_1\le e^{bN}\}.
$$
Then uniformly in this range,
$$
                       U,V\in W_b^\perp,\qquad \dim W_b^\perp\le15 .    \tag{S1}
$$
Indeed $28.325<\delta+\gamma$. If sixteen coordinate axes were independent modulo $W_b$, use the integer box on them with each coordinate between zero and $\lfloor e^{bN}/16\rfloor$. The map $x\mapsto x^{\mathsf T}V$ is injective on this box because a collision gives a difference in $W_b$. Its cardinality is $\exp((16b+o(1))N)$, whereas the integer values have magnitude at most $e^{(418+b)N}$, impossible since $15b\ge424.8$.

The dimension concerns two **concatenated** vectors. It gives no bound of fifteen on the number of independent pairs in the list. Any integral linear equation on $V$ of norm $\le e^{bN}$ also holds on every vector of $W_b^\perp$ by definition. This covers identities between supplied blocks, for example given shifts of such norms. Preservation of the underlying pair equations is a hypothesis.

Two consequences of [the adjacent-prime argument](proof.md) use only its first power of each additional prime. For $m=o(N)$, take
$$
     \Pi=\prod_{59N<2p<78N}p,\qquad
     \Pi_m=\prod_{59N<2p<69N-125-m}p,
$$
over primes. Their log rates per $N$ tend to $9.5,5$ respectively. By (R9) the first $m+1$ labels have the common divisor $\Gamma_N\Pi_m$. Hence on these prefixes the transfer of §1 holds through norm $e^{33.32N}$, giving a common dimension at most thirteen since $13\cdot33.32>418$.

For complete blocks satisfying the last-$125$ zero condition on $u$, take the Taylor coefficients at $-1$ of $u(t),v(t)$ through order $m$ instead of their initial labels. By (R8), $(1+t)^{p-125}\mid u(t)\bmod p$ for all primes of $\Pi$, so the integer Taylor coefficients of $u$ have divisor $\Gamma_N\Pi$. The common change of coordinates for the two polynomials increases the error and height by at most $e^{o(N)}$, since the absolute coefficients in each row are at most $\binom{n}{m}\le(en/m)^m$ for $1\le m=o(N)$, and the order-zero row has entries of absolute value one. Thus the same argument gives transfer through $e^{37.82N}$ and common dimension at most twelve for these concatenated Taylor coefficients.

## 2. Common denominators and products

For $M=e^{o(N)}$ there exists $b$ in the stated range with the following property. Let $d=\dim W_b^\perp>0$ and choose any $d$ coordinate axes independent modulo $W_b$. All remaining coordinates on $W_b^\perp$ are rational linear combinations of those chosen coordinates with one common positive denominator and integer numerators bounded, along with that denominator, by
$$
                      \exp((418-(d-1)\,28.32+o(1))N).                \tag{S2}
$$
For $d=15$ the leading exponent is $21.52$. If $V=0$ then $W_b^\perp=0$, so we can suppose $V\ne0$.

To see this, partition the range of $b$ into sixteen equal intervals. By (S1) and monotonicity, one interval $[b,b+\epsilon]$ satisfies $W=W_b=W_{b+\epsilon}$. The number $\epsilon>0$ is fixed. Put $L=\mathbb Z^M\cap V^\perp$. Its Euclidean covolume is $\|V\|_2/\gcd_i V_i$ by projecting $\mathbb Z^M$ on the line of $V$ and using a basis of $L$ followed by a lift of a basis of the projection. Project $L$ orthogonally to $W^\perp$ to get a lattice of rank $d-1$, since the projection is rational and $W\subset V^\perp$. Every nonzero vector of this lattice has norm at least $e^{28.32N}$ eventually. Otherwise take a lift to $L$ and express its component in $W$ in a basis from the defining generators of $W_b$. Subtracting a combination with coefficients rounded to the nearest integers gives a vector of $L$ outside $W$ with $\ell^1$ norm at most
$$
               \sqrt M e^{28.32N}+\tfrac M2 e^{bN}
                             <e^{(b+\epsilon)N},
$$
a contradiction.

Disjoint balls of radius $e^{28.32N}/2$ in the span of the projected lattice give its covolume at least $c_d e^{(d-1)28.32N}$ with fixed $c_d>0$, also valid for rank zero. This covolume times that of $L\cap W$ equals the covolume of $L$ by the same projection argument. Thus the covolume of $L\cap W$ satisfies (S2). Every maximal minor of an integral basis matrix of $L\cap W$ as rows is bounded by its covolume by the Gram determinant formula. The minor on the complement of the chosen axes is nonzero by independence modulo $W$, since a nonzero vector in $W$ supported on the axes would give a dependence. Cramer's rule with its absolute value as common denominator proves (S2).

For any two concatenations as in §1, allowing repetitions and different lengths, fix $r,\sigma\in\mathbb Q$ with $\sigma\ne0$, $F(X)=X^2-rX+\sigma$. Let $J$ be an integral matrix of the corresponding size and $|J|_1$ the sum of its absolute entries. Put
$$
 \begin{aligned}
 Q_J&=U^{\mathsf T}J\widetilde U,\qquad V_J=V^{\mathsf T}J\widetilde V,
       \qquad T_J=V_J-\sigma Q_J,\\
 S_J&=rQ_J-U^{\mathsf T}J\widetilde V-V^{\mathsf T}J\widetilde U,\\
 (V-XU)^{\mathsf T}J(\widetilde V-X\widetilde U)
                &=Q_J F(X)+S_J X+T_J .                               \tag{S3}
 \end{aligned}
$$
Suppose $F(G)=0$ and $S_J=0$. Then $|T_J|\le |J|_1 e^{-2\delta N}$. If $\Gamma_N^2\mid V_J$, then $\Gamma_N^2\mid\operatorname{den}(\sigma) T_J$ as well because it divides $Q_J$. Consequently
$$
       |J|_1\le e^{56.64N},\quad \Gamma_N^2\mid V_J
                                  \quad\Longrightarrow\quad T_J=0,   \tag{S4}
$$
since $56.64<2(\delta+\gamma)$. The denominator is positive in lowest terms. For $V_J=0$ this forces $Q_J=0$.

## 3. Comparison assuming an additional arithmetic profile

Here and in §4 assume in addition, for a fixed $\theta\in\mathbb Q_2$ with $\nu_2(\theta)=-1$ and a fixed constant $C_0>0$, that each retained coordinate of original label $j$ satisfies
$$
 \begin{aligned}
  &D[j]\mid U_i,\qquad
  D[j]=\prod_{\substack{p\ {\rm prime},\ 81N+3<2p\\
                           p\le\max(69N-1-j,12N+j)}}p,\\
  &\nu_2(V_i-\theta U_i)\ge 31.75N-j-C_0\log N.                      \tag{S5}
 \end{aligned}
$$
These are explicit hypotheses motivated by the [prefix-trace manuscript](scope.md). We derive all comparisons below directly from (S5) and §1. None of the primes in $D[j]$ occurs in $\Gamma_N$.

For labels $0\le j\le m=o(N)$ define
$$
 D=\Gamma_N\Pi_m\prod_{\substack{p\ \mathrm{prime}\\81N+3<2p,\ p<69N-m}}p,
 \qquad s=\lfloor31.75N-m-C_0\log N\rfloor.
$$
Thus $D\mid U_i$ and $\nu_2(V_i-\theta U_i)\ge s$. For $x^{\mathsf T}V=0$ with integral $x$ this gives $D\,2^{s+1}\mid x^{\mathsf T}U$. The transfer in §1 now holds for $|x|_1\le e^{83.83N}$, since
$$
           \delta+\gamma+5+28.5+31.75\log2>83.83.
$$
Hence the prefix space defined as $W_b^\perp$ with $b=83.83$ has dimension at most **five** by the same box argument with six axes, since $5b>418$.

The dimension bound of five also holds uniformly for $0\le m\le N/10$ with the lower cutoff $b=83.61$. Indeed the same formulas for $\Pi_m,D,s$ apply. With $t=m/N$ the limit expression for $\delta+N^{-1}\log(D2^{s+1})$, up to a uniform $o(1)$, becomes
$
       \delta+\gamma+5+28.5+31.75\log2-(1.5+\log2)t>83.61.
$
The loss is $t/2$ in the rate of $\Pi_m$, $t$ in the other odd product and $t\log2$ at two. Now $5b=418.05$.

### Complete arrays and corrections on the low labels

For this paragraph use **complete** blocks of length $n$ with the last $c=125$ entries of each $u$ zero and shifts through $c$ preserved. We give a common space of dimension at most **nine** containing both $U,V$ under (S5). Apply the block diagonal matrix $P$ of multiplication by $(1+t)^c$ truncated at $t^n$ to both arrays, giving $U^*,V^*$. Both $P$ and $P^{-1}$ have integral entries and maximum row $\ell^1$ norms $e^{o(N)}$, by the binomial expansions with fixed $c$. In particular, $U^*$ satisfies (R10) blockwise. A position is low if its label $j$ is below $10N+c$.

For position $i$ with label $j$ define
$$
 \begin{aligned}
 D_*&=\prod_{81N+3<2p,\ p\le59N}p,\qquad
 D_i'=\gcd\big(\{D_*\}\cup\{D[k]:\max(0,j-c)\le k\le j\}\big),\\
 s_*&=\lfloor 2.75N/\log 2\rfloor,\quad
 s_i=\min(s_*,\max(-1,\lfloor31.75N-j-C_0\log N\rfloor)),\\
 w_i&=\frac{D_*}{D_i'} 2^{s_*-s_i}.
 \end{aligned}
$$
Products are over primes. The prime sets of $\Gamma_N,\Pi,D_*$ are disjoint. By §1 and (S5) the coordinates entering $(PU)_i$ have divisor $\Gamma_N D_i'$, and the corresponding entries of $V-\theta U$ have valuation at least $s_i$, using integrality for the bound $-1$. Consequently
$$
   \Gamma_N D_*\mid w_i U^*_i,\qquad
   \nu_2\big(w_i(V^*_i-\theta U^*_i)\big)\ge s_* .
$$

Uniformly with $t=j/N$, the prime number theorem on the scaled endpoints gives
$$
  \log D_i'/N=\min(18.5,|t-28.5|)+o(1),\qquad
  s_i\log2/N=\min(2.75,(31.75-t)_+\log2)+o(1).
$$
For the first formula the upper endpoint in $D[k]$ is $40.5N+|j-28.5N|+O(c+1)$ on the specified labels $k$, also covering a possibly empty product. The prime number theorem error is uniformly $o(N)$ on any compact interval of positive endpoints divided by $N$. The displayed minima sum to at least $2.25$ since the corresponding unclipped terms sum to at least $3.25\log 2$, by their piecewise linear slopes. On low positions both terms achieve their respective caps up to $o(1)$. Thus
$$
        \log w_i/N\le19+o(1),\qquad
        \log w_i/N=o(1)\quad\text{on low positions}.                 \tag{S6}
$$

Define a lattice $\Lambda$ of integer coefficient vectors $x$ by the requirements
$$
        w_i\mid x_i\quad\text{for every }i,\qquad
        \Pi^2\mid x^{\mathsf T}Z
$$
for every concatenation $Z$ of the same length of transformed first vectors of the integral shift family in (R10), without the size or (S5) conditions on $Z$. The lattice contains $\Pi^2 D_*2^{s_*+1}\mathbb Z^M$. Put
$$
     W=\operatorname{span}_{\mathbb Q}\{x\in\Lambda:
                  x^{\mathsf T}V^*=0,\ |x|_1\le e^{68.57N}\}.
$$
For each generating $x$, the integer $x^{\mathsf T} U^*$ has divisor $\Gamma_N\Pi^2 D_* 2^{s_*+1}$ by the definition of $\Lambda$ and the dyadic estimate. The log rate of this divisor is $\gamma+19+18.5+2.75=\gamma+40.25$. Since
$$
            G|x^{\mathsf T}U^*|\le \exp((68.57-\delta+o(1))N),
             \qquad 68.57<\delta+\gamma+40.25 ,
$$
we get $U^*,V^*\in W^\perp$.

Suppose $\dim W^\perp\ge10$. Select ten coordinate axes independent modulo $W$, taking low axes first. If fewer than ten low axes are chosen, take enough to span all low directions modulo $W$ before extending by higher axes. The selected higher axes are then independent modulo $W$ plus the entire low coordinate space.

On each selected axis take an integer parameter $k_i$ from zero to $\lfloor e^{49.56N}\rfloor$. Start with the vector supported on the chosen axes with entries
$$
             \Pi^2 w_i k_i\quad\text{on low axes},\qquad
                    w_i k_i\quad\text{on higher axes}.
$$
For each block with selected higher axes, add a correction on **all** of its low positions, depending deterministically only on the higher parameters. Indeed, by (R10), for each $p\mid\Pi$ the higher entries act on that block of every $Z$ as a fixed linear combination of its low positions modulo $p^2$. At each low position $i$ choose the correcting coefficient congruent to the negative of the corresponding coefficient for every such $p$, and zero modulo $w_i$. The Chinese remainder theorem applies since $w_i$ is coprime to $\Pi$. Take the least nonnegative solution below $\Pi^2 w_i$. This construction puts the whole vector in $\Lambda$.

Each resulting vector has $\ell^1$ norm at most $e^{(68.56+o(1))N}$ by (S6), since $49.56+19=68.56$ and the corrections use $O(N)$ positions in at most ten blocks. The map to the integer $x^{\mathsf T}V^*$ is injective on this box of parameters. In a collision the difference would be in $W$, by the norm slack. Modulo all low coordinates and $W$ this forces equal higher parameters. The corrections are then identical. Independence of the selected low axes modulo $W$ forces all remaining parameters equal as well. This is impossible, since
$$
            10\cdot49.56=495.6>418+68.57 ,
$$
where $\|V^*\|_\infty\le e^{(418+o(1))N}$. This proves the dimension bound.

Apply $P^{-1}$ to $W^\perp$ to obtain the common space for $U,V$. For any unscaled integral relation on $V$ of norm at most $e^{28.31N}$, apply $\Pi^2 D_*2^{s_*+1}P^{-\mathsf T}$ to its coefficient vector. This produces a defining relation of $W$ for large $N$ since the scalar factor puts it in $\Lambda$, the transpose of $P^{-1}$ has maximum column norm $e^{o(N)}$, and $28.31+40.25<68.57$. Hence the original relation holds on every vector of the common space.

## 4. Prefix products under (S5)

Use the prefix notation $D,s$ on both sides with $m=o(N)$. Suppose $S_J=0$ and write $E=V-\theta U$ and $\widetilde E=\widetilde V-\theta\widetilde U$. Then
$$
 (r-2\theta)Q_J=U^{\mathsf T}J\widetilde E+E^{\mathsf T}J\widetilde U,
 \qquad Q_J F(\theta)+T_J=E^{\mathsf T}J\widetilde E .
$$
If $r\ne2\theta$ this yields $\nu_2(Q_J)\ge s-O(1)$, hence $\nu_2(T_J)\ge s-O(1)$. When $F(G)=0$ and $D^2\mid V_J$, we conclude $T_J=0$ for $|J|_1\le e^{145.66N}$, because a nonzero $\operatorname{den}(\sigma) T_J$ is divisible by $D^2$ and also by $2^{s-O(1)}$, while $2(\delta+\gamma+5+28.5)+31.75\log2>145.66$. If additionally $F(\theta)\ne0$, then $\nu_2(Q_J)\ge2s-\nu_2(F(\theta))$ follows.

When $V_J=0$ exactly and $r\ne\theta$, the second displayed equality gives $\nu_2(Q_J)\ge2s-\nu_2(\theta(\theta-r))$. Under $F(G)=0$, we obtain $Q_J=0$ for $|J|_1\le e^{167.66N}$ since $T_J=-\sigma Q_J$, $D^2\mid Q_J$, and $2(\delta+\gamma+5+28.5+31.75\log2)>167.66$. All comparisons here use $0.693147<\log2<0.693148$, for instance by truncating $2\sum_{k\ge0}3^{-2k-1}/(2k+1)$ after ten terms and bounding the geometric tail.

An application to degree exclusion would need suitable nonzero $Q_J$ or a violation of the indicated valuation bound at unbounded indices for every proposed quadratic under its respective hypotheses. Such an application remains open.
