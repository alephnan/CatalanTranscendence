# A fixed analytic germ with many positive-density slopes

There is a single rational Taylor series $k$, independent of both $s$ and $n$, for which the [direct graph-factor test](many-slopes.md) detects
$$
 N(L)\asymp \frac{L}{\log L\,(\log\log L)^2},\qquad
 L=\frac{\tau}{2sh}\longrightarrow\infty
$$
distinct joint classes and hence as many distinct irreducible endpoint factors under the algebraicity hypothesis on $G$. With the original $Q=64$ and fixed algebraic degree $d$, this yields order $s/[(\log s)^4(\log\log s)^2]$ at all sufficiently large indices for each large profile, and $s/[(\log s)^3(\log\log s)^2]$ on its common unbounded subsequence.

Set $a=u(1-u)/64$ and
$$
 k(u)=\log(1+2a)+\sum_{m\ge1} b_m a^m/m .
$$
The labels $b_m$ below are positive integers of polynomial growth. The analytic radii, monodromy and row denominators are therefore those proved for the fixed germ in [the slope construction](many-slopes.md). In particular the power series in $a$ is holomorphic on $|a|<1$, through the simple logarithmic singularity of the separate summand at $a=-1/2$. The slope at an odd prime $p$ is $- (2+b_p)/32$.

## Assigning the labels

For any $m\ge1$ start with $N=\lfloor m/4\rfloor$. Decompose the successive nonnegative integers by ordinary quotient and remainder:
$$
\begin{aligned}
 N+1&=2^v(2B+1), & B&=2^v B_1+u_0, & 0\le u_0<2^v, &\quad \ell=2^v-1+u_0,\\
 B_1&=2^\ell B_2+t, &&&0\le t<2^\ell, &\quad k_0=2^\ell-1+t,\\
 B_2&=2^{k_0} B_3+j, &&&0\le j<2^{k_0}.&
\end{aligned}
$$
Use the pairing function $\pi(x,y)=(x+y)^2+x$ on nonnegative integers and set $b_m=1+\pi(\pi(\ell,t),j)$. It is injective on the triple $(\ell,t,j)$, because the interval $[z^2,z^2+z]$ for $z=x+y$ ends below $(z+1)^2$. Each level $k_0$ determines $\ell=\lfloor\log_2(k_0+1)\rfloor$ and $t=k_0+1-2^\ell$. Hence the pairs $(k_0,j)$ give distinct labels.

The index $k_0$ can be large even for small $N$. The label uses only $\ell,t,j$, which satisfy $\ell\le 2N$, $t\le N$, $j\le N$. Indeed $2^v\le N+1$, $u_0<2^v$, and all the successive quotients and their remainders are bounded by $N$. Thus $\pi(\ell,t)\le11(N+1)^2$ and $b_m\le156(N+1)^4$ for every $m$. This proves the claimed convergence and uniform analyticity at the relevant centers.

Fix $k_0\ge0$ and $0\le j<2^{k_0}$. These specify $\ell,t$ as above and then $v=\lfloor\log_2(\ell+1)\rfloor$, $u_0=\ell+1-2^v$. The displayed decompositions give exactly one value of $N$ modulo $2^{k_0+\ell+2v+1}$. In fact
$$
 N=2^v-1+2^{v+1}u_0+2^{2v+1}t+2^{2v+1+\ell}j
        +2^{2v+1+\ell+k_0} B_3 .
$$
For odd primes $p=4N+1$ or $4N+3$, the two possibilities fix $\chi=(-1\mid p)$ separately. Consequently each joint pair consisting of $\chi$ and the selected label is precisely one reduced class modulo $2^{k_0+\ell+2v+3}$, of prime density
$$
             \delta_{k_0}=1/C_{k_0},\qquad C_{k_0}=2^{k_0+\ell+2v+2}.
$$
Each fixed class has the required weighted prime asymptotic by the prime number theorem in fixed progressions. At every fixed profile the argument invokes only finitely many such classes before letting $n$ tend to infinity.

## Counting factors on the fixed germ

The direct return forces all $2\cdot2^{k_0}$ joint classes at level $k_0$ whenever $C_{k_0}<L$. These thresholds increase and $C_{k_0+1}/C_{k_0}\le16$, since $\ell$ and $v$ each increase by at most one at a step. Also
$$
 C_k\asymp 2^k(k+1)(1+\log(k+1))^2 .
$$
This follows from $2^\ell\le k+1<2^{\ell+1}$ and $2^v\le\ell+1<2^{v+1}$. For the largest $k$ with $C_k<L$ we have $L/16\le C_k<L$ and $k\asymp\log L$. The exact number of qualifying joint classes is $2(2^{k+1}-1)$. Substitution gives the asserted estimate for $N(L)$. Applying the norm argument in [the slope construction](many-slopes.md) gives distinct factors of degree $2d$, using the same fixed germ at every profile. Each finite collection is forced simultaneously, with all the index qualifications inherited from the swept-contact theorem.

For any fixed collection of distinct disjoint joint prime classes with positive densities $\delta_i$, the analogous direct census $N_0(x)=\#\{i:\delta_i x>1\}$ satisfies
$$
       \int_1^\infty N_0(x)\frac{dx}{x^2}=\sum_i\delta_i\le 1 .
$$
This follows by integrating each nonnegative indicator separately. In particular no such census can stay above a positive constant times $x/(\log x\,\log\log x)$ at all sufficiently large $x$. Also $N_0(x)=o(x)$ by first removing any finite set of classes, then bounding the remaining count divided by $x$ by the remaining density. These bounds concern the direct positive-density test on a fixed germ.

The [standalone integer replay](fixed_slope_blocks.py) verifies the label growth, all joint residues in a finite range, the exact cumulative counts on both sides of thresholds and the density total by levels. [Replay output](fixed-slope-output.txt)
