# A direct count in the filtered left kernel

**Result.** For integer parameters with $b,q,g,w\ge0$, $2g<n$, $2w<H$, $|\kappa|\le g$, $h_D=h-\kappa\ge0$ and $h_P+w=h+\kappa+w\ge0$, and any odd prime $2\sqrt H<p\le n$, the corank of $p^2\widehat{\mathcal A}(x)\bmod p$ at every $x\in\mathbb Z$ is at least the maximum of the linear expressions in §§3–4 and zero. In [arithmetic.md](arithmetic.md) we use these only on the part of this range where the elementary pole count saves nothing.

The expressions adapt Sean Litsey’s [G239, §3][paper] family, with the finite choices as in [RowBetaAtoms][atoms], [RowBetaCombCutArithmetic][comb] and [BetaLawGain][gain]. The [preceding pole proof][previous] treats $p>2w$. We now keep enough complete powers of $1+t^p$ to handle a pole exceeding $(p-1)/2$. We give a linear-algebra proof here from [the moment reductions](../digits.md). The main steps are to characterize the entire row space before reduction of the moments, use one common space for all residue classes and prove the counts in general position. The last step eliminates any need to verify independence among particular reduced moment arrays.

## 1. Residue variables

Work over $\mathbb F_p$ with $s_p=(p-1)/2$ and $E=(1-t^2)^{s_p}$. Write $P,D$ for a combination of the two components of the split rows of [§2 of the proof](proof.md) with the same coefficients. Set
$$
 \sigma=\left\lceil (w-s_p)/p\right\rceil,\qquad
 \delta=s_p-w+\sigma p\in[0,p),\qquad
 Q=tPE(1+t^p)^\sigma .
$$
The pairs $Q,D$ obtained are **exactly** those satisfying
$$
 \begin{array}{lll}
 \operatorname{supp} Q\subset[A_0+1,H+p-1+\sigma p],&
        (1-t)^{h_P+w+s_p}(1+t)^\delta\mid Q,\\
 \operatorname{supp} D\subset[A_0+1,H-1],&
        (1-t)^{h_D}\mid D,\\
 Q\equiv(1+t^p)^\sigma\sqrt{1-t^{2p}}\,D\pmod{t^L}.
 \end{array} \tag{1}
$$
The square root denotes the formal series with constant term one, well-defined since $p$ is odd. Here $Q$ is polynomial since $1+t^p=(1+t)^p$ and $\delta\ge0$. Necessity follows from the growth of $P$ at infinity, its lower support, the endpoint factors and $E\sqrt{1-t^2}=\sqrt{1-t^{2p}}$. The $n$ split row pairs remain independent after reduction since their first components and the remaining second-component tails use monomial bases with unit endpoint factors at zero. Conversely, the first two lines alone give dimensions
$C-\kappa-A_0=n-g-\kappa$ and $C+\kappa-A_0-1=n-g+\kappa-1$.
The last line imposes $L-A_0-1=n-2g-1$ independent conditions. Indeed the indicated initial coefficients of $D$ can be prescribed successively using the unit constant coefficient of $(1-t)^{h_D}(1+t^p)^\sigma\sqrt{1-t^{2p}}$. This proves (1), even if the contact range after removing the common power is empty.

For an integer $a$ write $r_a=a\bmod p$ in $[0,p)$. Use the following quotients, in the indicated order.
$$
 (\alpha,\beta,\lambda,\eta,\tau,\chi,\omega)=
 \left\lfloor\frac1p(A_0+1,b,L,H,q,h_D,h_P+w+s_p)\right\rfloor .
$$
We have $\alpha\le\lambda$ by $A_0+1\le L$, and $\lambda-\tau-\beta\ge1$ by $p\le n$. Also $\eta-\chi\ge\lambda$ and $\eta+1+\sigma-\omega\ge\lambda$ since $H-h_D=L+g+\kappa$ and $H+p+\sigma p-h_P-w-s_p=L+g-\kappa+1+\delta\ge L$.

For $\ell=0,\ldots,p-1$ use $Q_\ell(y),D_\ell(y)$ as in [the first digit formula (10)](../digits.md), so $Q=\sum t^\ell Q_\ell(t^p)$ and likewise for $D$. Remove complete powers of degree $p$ at $1$ by writing
$$
 Q_\ell(y)=(1-y)^\omega R_\ell(y),\qquad
 D_\ell(y)=(1-y)^\chi S_\ell(y).
$$
At a fixed residue the variables are $R_\ell,S_\ell$ and a scalar $a_\ell$, with the initial ranges
$$
 \operatorname{supp} R_\ell\subset [\alpha,\eta+1+\sigma-\omega],
 \qquad \operatorname{supp} S_\ell\subset [\alpha,\eta-\chi].
$$
Define $X_{\ell,J}$ by the right side of the first digit formula, for any needed $J$, and put
$$
 Z_{\ell,J}=\sum_{v=0}^\tau(-1)^v\binom\tau v X_{\ell,J+v}.
$$
The functional $X_{\ell,J}$ on $R_\ell,S_\ell$ is common to
all residues, with the fixed denominator $(1+y)^\sigma$ in
(10). Its reduced indices are valid even on the extended
supports since $\eta+1+\sigma<p$ and $2\sigma<p$ as in
[the Laurent transfer, §1](../laurent.md).

Impose the following fixed equations at every residue.
$$
 \begin{aligned}
 [y^u]\,(Q_\ell-(1+y)^\sigma\sqrt{1-y^2}\,D_\ell)&=0 &&(\alpha\le u<\lambda),\\
 Z_{\ell,J}&=a_\ell &&(\beta<J<\lambda-\tau).
 \end{aligned}
$$
The common solution space has dimension at least
$$
 \begin{aligned}
 d&=(\eta+2+\sigma-\omega-\alpha)+(\eta+1-\chi-\alpha)+1\\
  &\hspace{1cm}-(\lambda-\alpha)-(\lambda-\tau-\beta-1)\\
  &=5+2\eta-\alpha-2\lambda+\beta+\tau-\chi-\omega+\sigma .
 \end{aligned} \tag{2}
$$
In fact $1\le d\le9$. Replace all quotients by the corresponding fractions, including
$\sigma=-\lfloor(s_p-w)/p\rfloor$. This gives
$5-(1+2s_p)/p=4$. Restoring the floors contributes strictly
between $-4$ and $6$ by their coefficients. Thus the integer
$d$ is positive and below ten. Fix any $d$-dimensional subspace $V$ of this common solution space.

Now impose these optional linear equations on each $v_\ell=(R_\ell,S_\ell,a_\ell)\in V$.

| Labels | When imposed | Equations |
| --- | --- | --- |
| $a$ | $\ell<r_{A_0+1}$ | $[y^\alpha]Q_\ell=0$ |
| $b$ | $\ell\ge r_b$ | $Z_{\ell,\beta}=a_\ell$ |
| $l_1,l_2$ | $\ell<r_L$ | contact at $u=\lambda$ and $Z_{\ell,\lambda-\tau}=a_\ell$ |
| $h_1,h_2$ | $\ell\ge r_H$ | the upper coefficients at $\eta+1+\sigma-\omega,\eta-\chi$ of $R_\ell,S_\ell$ vanish |

These choices enforce precisely the support and contact restrictions in (1). For the lower coefficient of $D_\ell$ at label $a$, use contact at $u=\alpha$. If $\alpha=\lambda$, the inequality $\ell<r_{A_0+1}$ then implies $\ell<r_L$. The moment equations require $Z_{\ell,J}=a_\ell$ throughout $b\le pJ+\ell<L-p\tau$.

## 2. Four divisibility tests

Associate the labels $0,1,2,3$ to the four linear functionals
$$
 \varphi_0(v_\ell)=a_\ell,\quad
 \varphi_1(v_\ell)=R_\ell(1),\quad
 \varphi_2(v_\ell)=S_\ell(1),\quad
 \varphi_3(v_\ell)=R_\ell(-1).
$$
Set
$$
 (e_0,e_1,e_2,e_3)=(r_q,p-r_{h_P+w+s_p},p-r_{h_D},p-\delta).
$$
Require $\sum_{\ell=0}^{p-1}\varphi_j(v_\ell)t^\ell$ to vanish to order at least $p-e_j$ at $1$ for $j=0,1,2$ and at $-1$ for $j=3$.

For labels $1,2,3$ these are exactly the remaining endpoint divisibilities of (1). Indeed $t^p$ is congruent to the endpoint modulo the $p$th power of the corresponding linear factor, and $1-t^p$ is a unit at $-1$. For label $0$ this means $a_\ell=f(\ell)$ for a polynomial of degree less than $r_q$, with just the zero polynomial if $r_q=0$. To see this, the coefficient tests at $1$ are the sums $\sum_\ell \binom\ell i a_\ell=0$ for $0\le i<p-r_q$. All polynomial values as stated satisfy them by summing powers of degree less than $p-1$ over the field. They form a space of dimension $r_q$, the full solution dimension by divisibility.

With $T$ the column shift, $(1-T)^q=(1-T^p)^\tau(1-T)^{r_q}$. The first factor gives the values $Z_{\ell,J}=f(\ell)$ on the required range and the remaining factor kills them by finite differences. Thus the assignments furnish elements of the left kernel of the scaled filtered matrix. The map is injective by (1), since when the resulting row is the zero combination both polynomials are zero and the equations force every $a_\ell=0$. Indeed $[b,L-p\tau)$ has length $n+r_q\ge p$.

The six optional equations and four functionals are ten fixed vectors of $V^*$ in this system, used identically at every residue where they occur. In proving a lower bound for the solution dimension we may assume that every subset of at most $d$ of these vectors is independent. To justify this, choose their coordinates as independent indeterminates over $\mathbb F_p$ in a fixed basis and work over the rational function field in these indeterminates. Every indicated subset is independent by a nonzero minor. The entire constraint matrix has polynomial entries in those coordinates. Specializing to the actual ten vectors cannot increase its rank, since every identically zero minor stays zero. All arguments below are dimension estimates in this generic system.

## 3. Restricting the row space

Order the four cuts $(r_b,r_{A_0+1},r_L,r_H)$ and add $0,p$ at the ends. Let $I_i$ be the five consecutive lengths and $D_i$ the sets of active optional labels on the corresponding left-closed, right-open intervals. The sets start at $\{a,l_1,l_2\}$ before all cuts. At the indicated cuts respectively add $b$, remove $a$, remove $l_1,l_2$, add $h_1,h_2$. Order tied cuts arbitrarily, as their intervening lengths are zero. In this section $D_i$ denotes a label set, distinct from the earlier polynomial. Write $\pi$ for the order of the three plus labels $0,1,2$ by increasing $e_j$, with prefixes $P_0=\varnothing,P_1,P_2,P_3$. Label $3$ is called minus.

For a set $X$ of labels put
$$
 r(X)=\min(|X|,d),\qquad m(X,Y)=r(X)+r(Y)-r(X\cup Y).
$$
Then $r(X)$ is the dimension of its span $[X]$ in the generic dual, and $m(X,Y)=\dim([X]\cap[Y])$.

For a subspace $W\subset V^*$ of dimension $r_0$ impose $W(v_\ell)=0$ for every $\ell$. In addition to the optional equations this costs $r_0-\dim(W\cap[D_i])$ dimensions at a residue in interval $i$. Put
$$
 c_i\le\dim(W\cap[D_i]),\quad f_j\le\dim(W\cap[P_j]),\quad
 u\le\dim(W\cap[\{3\}]),\qquad f_0=0.
$$
A lower bound for the solution dimension is
$$
 p(-4-r_0+f_3+u)+
 \sum_{i=0}^4 I_i\big((d-|D_i|)_++c_i\big)+
 \sum_{j=1}^3 e_{\pi_j}(1-f_j+f_{j-1})+e_3(1-u).
 \tag{3}
$$
Here $v_+=\max(v,0)$. To verify the estimate first take exact dimensions. The minus conditions cost at most $(1-u)(p-e_3)$. For the plus conditions, process the functionals in order $\pi$. The first $j$ images in $V^*/W$ have rank $r(P_j)-f_j$. A dependent functional adds no condition, as its required vanishing order is no larger than any preceding order. The number of newly independent functionals at step $j$ is at most $1-f_j+f_{j-1}$. Multiplying by $p-e_{\pi_j}$ and subtracting these costs gives (3). For lower estimates for $f_j$, the coefficients after collecting terms are $e_{\pi_{j+1}}-e_{\pi_j}$ for $j<3$ and $p-e_{\pi_3}$ for $j=3$. They are nonnegative, as are the coefficients on $c_i,u$.

The calculation in [arithmetic.py](arithmetic.py) uses $W=0$ with all parameters zero. For $d\ge4$ it also uses the following choices for every $X$ among subsets of the six optional labels and every $Y$ formed from a plus prefix, with or without minus.

* For $W=[X\cup Y]$ use $r_0=r(X\cup Y)$ and the exact intersections given by $m(X\cup Y,\cdot)$.
* Put $s=m(X,Y)$. For each $1\le r_0\le s$ take any $r_0$-dimensional subspace $W\subset[X]\cap[Y]$. With $F(t)=(t+r_0-s)_+$ use
$$
 \begin{aligned}
 c_i&=F\big(\min(s,(m(X,D_i)+r(Y)-d)_+)\big),\\
 f_j&=F(m(X,Y\cap P_j)),\qquad
 u=F(m(X,Y\cap\{3\})).
 \end{aligned}
$$
Indeed $[X]\cap[D_i]$ meets $[Y]$ in dimension at least $m(X,D_i)+r(Y)-d$. For any label set $P$, $[X]\cap[Y\cap P]$ is already in the threefold intersection. Passing to $W$ loses at most $s-r_0$ dimensions in either case.

## 4. Restricting the three outputs

The second count implements the comb choices of [Litsey][comb]. Take $\epsilon=0$ or $1$. If $\epsilon=0$, restrict every $v_\ell$ to the kernel of the minus functional. If $\epsilon=1$, leave that functional unrestricted for now and charge $p-e_3$ conditions at the end. The new ambient dimension is $d'=d-1+\epsilon$, and the other nine functionals are in general position on it. Indeed for $\epsilon=0$ independence of up to $d'$ restrictions follows by adjoining the minus functional before restricting.

Map this space to three coordinates by the plus functionals. Let $S_D$ denote the image after imposing the linear forms in an optional set $D$. Generic ranks give
$$
 \dim S_D=(d'-|D|)_+-(d'-|D|-3)_+.
$$
The subtracted term is the dimension of the kernel of the coordinate map on the permitted inputs. Write $s_i=\dim S_{D_i}$ and $t_i=d-|D_i|-4$. The kernel dimension on interval $i$ is
$(t_i)_++\epsilon{\bf1}_{t_i\ge0}$.

Choose a fixed $j$-dimensional subspace $W$ of the three coordinates. Restrict outputs to $W$ and use lower bounds $c_i\le\dim(W\cap S_{D_i})$. Suppose that the plus vanishing conditions on these outputs cost at most $jp-\sum_{k=0}^2 w_k e_k$. Counting the preimages at every residue then gives the lower bound
$$
 \sum_i I_i\left((t_i)_++\epsilon{\bf1}_{t_i\ge0}+c_i-j-\epsilon\right)
 +\sum_{k=0}^2 w_k e_k+\epsilon e_3 .
 \tag{4}
$$
All three coordinates, with $j=3$, $c_i=s_i$ and all $w_k=1$, give one choice. For $\epsilon=1$ also use $j=0$, all $c_i,w_k=0$.

The other choices use a set $X$ of optional labels and $1\le r\le3$.

* If $|X|+r>9-d'$, take $T$ to consist of the last $r$ indices of $\pi$. By the formula for $\dim S_D$, the dimension of $S_{X^c}$ is greater than $3-r$, where the complement uses the six optional labels. Hence there is a line $W$ in $S_{X^c}$ supported on $T$. Use $j=1$ and $c_i={\bf1}_{X\cap D_i=\varnothing\ \mathrm{or}\ s_i=3}$. Indeed if $D_i\subseteq X^c$ its image contains $S_{X^c}$, and if $s_i=3$ the image is the full target. The coordinate polynomials are multiples of one polynomial and need at most $p-\min_{k\in T}e_k$ conditions. Use weight one only on the smallest bound in $T$.
* If $|X|+r>d'$, take $T$ to consist of the first $r$ indices of $\pi$. Now $\dim S_X<r$, so a nonzero functional supported on $T$ annihilates $S_X$. Take its kernel as a plane $W$. Use $j=2$ and
$c_i=s_i-{\bf1}_{s_i>0,\ X\not\subseteq D_i}$,
because $X\subseteq D_i$ implies $S_{D_i}\subseteq S_X$. Eliminate the coordinate of largest $e_k$ among nonzero coefficients of this functional. Its vanishing follows from the other coordinates in the relation. The remaining two cost at most $2p-\sum_{k=0}^2 e_k+\max_{k\in T}e_k$. Thus use weight one on all indices except the index of largest bound in $T$.

All arguments allow equal $e_k$ and the zero-dimensional input space when $d'=0$. In [the code](arithmetic.py) the first six bits denote $a,l_1,l_2,b,h_1,h_2$ and the next four denote $0,1,2,3$. The function `atoms` returns the weights in (3) and (4), placing any multiple of $p$ on the sum of the five lengths. In the second count the function $g(k)=(k-9+d')_+$ gives $s_i=g(9-|D_i|)-g(6-|D_i|)$. Duplicates can be discarded, since each test alone is a lower bound for the same corank.

[previous]: https://github.com/alephnan/CatalanTranscendence/blob/012dca35d4494bb8f1fdccff151c813dde9698ef/approaches/determinants/work/DET-proposal-alephnan-20261212-negative-end/corank.md
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[atoms]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaAtoms.lean
[comb]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/RowBetaCombCutArithmetic.lean
[gain]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Content/Generic/UR/BetaLawGain.lean
