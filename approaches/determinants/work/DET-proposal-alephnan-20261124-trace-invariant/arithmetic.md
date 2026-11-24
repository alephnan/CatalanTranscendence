# Denominators before and after primitive normalization

Use [the two positive pencils](construction.md) with fixed $r\in\mathbb Q$ and the parity $e$ selected there. All primes below exclude the fixed denominator of $r$. Write $v_p$ for the normalized additive valuation, and call the input to $w_k=s^2-rs$ the prefix at mask index $k$.

## 1. First singular prefix and the triangular boundary

For odd primes $p>7$, let $m$ be the first index at which the prefix has negative $p$-valuation. It has valuation exactly $-2$ there, and $w_m$ has valuation $-4$. The formulas are
$$
 m_{\rm fold}=\left\lceil\frac{p+1-2e}{4}\right\rceil,\qquad
 m_{\rm compact}=\left\lceil\frac{p+1}{4}\right\rceil-e.
$$
For the folded tail an odd denominator $p$ enters $s_j$ precisely at $j=(p+1)/2$. Its signed residue is $\chi=(-1)^{(p-1)/2}$ after scaling by $p^2$. For the compressed case the polynomial $(1-h(y)^j)/(1+y)$ has degree $2j-1$. At the first crossing $j=\lceil(p+1)/4\rceil$, its coefficient of $y^{(p-1)/2}$ is $-2^{-j}$ if $p\equiv3\bmod4$, and $(j+1)2^{-j}$ if $p\equiv1\bmod4$, by dividing the top two coefficients of $1-2^{-j}(y^2-y)^j$ by $1+y$. In the latter case $j+1\equiv7/4\bmod p$. Both coefficients are units. All other denominator bases in this prefix are prime to $p$.

Set $n=m+1$ and $W=(w_{i+j})_{i,j<n}$. In the full matrix all denominators have $p$-valuation at worst $-4$ (all base odd integers are less than $3p$ here). The reduction of $U=p^4 W$ is zero above the anti-diagonal and a fixed unit on the anti-diagonal. Reversing columns makes it triangular and invertible. Since $D_n(Z)=p^{-4n}\det(U-p^4Z\mathbf1\mathbf1^{\mathsf T})$, the primitive slope $A_n$ satisfies
$$
 v_p(A_n)\ge4.
$$
Indeed the constant coefficient of the scaled polynomial is a unit and its linear coefficient is a multiple of $p^4$. Its linear coefficient after division by $p^4$ relative to the constant term is $-\mathbf1^{\mathsf T} U^{-1}\mathbf1$. In the folded case the reduced matrix is exactly $(1_{i+j\ge m})$: only the base $p$ can occur, and $\chi^2=1$. Its last column is $\mathbf1$, so the displayed inverse pairing is 1 modulo $p$ and $v_p(A_n)=4$. This argument concerns the rational root in lowest terms; common factors of the raw determinant have already been canceled.

## 2. A folded prime window and a rational auxiliary determinant

Here $W$ is the **folded** moment matrix. Consider $m=m_{\rm fold}\le n-1$, $g=n-1-m$, and primes satisfying $3p>8n+4$. These assumptions ensure only the odd base $p$ can occur anywhere in the prefixes. Write
$$
 s_{2k+e}=p^{-2}\chi I_k+F_k,\qquad I_k=1_{k\ge m},\quad F_k\in\mathbb Z_{(p)}.
$$
Put $c_0=8m+2e+1-2p\in\{1,3,5,7\}$. Define for positive odd $c_0$,
$$
 J_l(c_0)=\frac1{(4l+c_0)^2}-\frac1{(4l+c_0+2)^2}
 -\frac1{(4l+c_0+4)^2}+\frac1{(4l+c_0+6)^2},\qquad
 L_g(c_0)=\det(J_{i+j}(c_0))_{0\le i,j<g},
$$
with $L_0=1$. This is a positive rational determinant: its entries are moments of $x^{4l+c_0-1}(-\log x)(1-x^2)(1-x^4)\,dx$ on $(0,1)$. In addition suppose $8g+c_0+6<p$. Then
$$
 p\nmid\operatorname{num}L_g(c_0)\quad\Longrightarrow\quad v_p(A_n)=4 .
 \tag{1}
$$

To prove this, expand
$$
 U_{ij}=p^4w_{i+j}=I_k+\chi p^2 I_k(2F_k-r)+O(p^4),\qquad k=i+j ,
$$
where the error is integral after division by $p^4$. Make a unimodular change of basis leaving indices $0,\ldots,m$ unchanged and replacing the last $g$ vectors by $e_{m+i+1}-e_{m+i}$ for $0\le i<g$. The leading mask becomes a block of size $m+1$ equal to the invertible step matrix, with zeros elsewhere. All cross-block entries are multiples of $p^2$. In the bottom-right block every index used is at least $m$, so divide its entries by $p^2$ and reduce. The result is the Hankel matrix of $2\chi\Delta^2F_{2m+i+j}$, where $\Delta$ is the forward difference in $k$. The prefix identity
$$
 s_{2k+2+e}-s_{2k+e}=(-1)^e\big((4k+2e+1)^{-2}-(4k+2e+3)^{-2}\big)
$$
reduces this second difference to $(-1)^{e+1}J_{i+j}(c_0)$ modulo $p$. The denominator condition above makes the rational model legal. If $p$ misses the numerator of $L_g$, the bottom-right block has the form $p^2 B$, with $B$ invertible over $\mathbb Z_{(p)}$. Eliminating it from the top block changes that block only by $O(p^2)$. The vector $\mathbf1$ in the rank-one perturbation has transformed to ones above and zeros below. Thus its inverse pairing modulo $p$ is the one for the step block, namely 1, exactly as on the boundary. Rescaling by $p^4$ yields (1). There is no assertion in (1) when the auxiliary minor vanishes modulo $p$.

## 3. A density-one obstruction for the primitive folded slopes

For every fixed rational $r$ there is a positive constant $c_1$ such that
$$
 \log A_n\ \ge\ c_1\frac{\sqrt n}{\log\log n}
$$
on a set of natural density one. In particular $|P_n(Y)|\to\infty$ on this set, by the folded Christoffel estimate. This does not control a possible sparse successful subsequence or the compressed pencil.

Fix $X\to\infty$, $X\le n\le2X$ and $H=\lfloor\sqrt X/\log\log X\rfloor$. For primes $4n-H<p\le4n-8$ we have $0\le g=O(H)$, and all window assumptions hold for large $X$. A rational minor $L_g(c_0)$ has reduced numerator of logarithm $O((g+1)^2)$, uniformly for the four values of $c_0$. Indeed each entry has absolute value bounded by 4 and denominator dividing $\operatorname{lcm}(1,\ldots,8g+13)^2$. This common multiple has logarithm $O(g+1)$ by the prime number theorem in its prime-power form $\log\operatorname{lcm}(1,\ldots,k)\sim k$. Clearing the whole matrix by it and applying Hadamard gives the bound; the determinant is nonzero by positivity. Thus at most $O((g+1)^2/\log X)$ primes $\asymp X$ divide that numerator. For given $p,e,g$ the index $n=m_{\rm fold}(p,e)+1+g$ is unique. Summing in $g,c_0$ bounds the total number of bad pairs $(n,p)$ by $O(H^3/\log X)$. At most $O(H^2)=o(X)$ indices lose a fixed positive fraction of $H/\log X$ primes to this exception.

Independently, the integer-endpoint corollary of Zaccagnini's main theorem gives
$\pi(k)-\pi(k-H)\sim H/\log k$ for all but $o(X)$ integers $4X\le k\le8X$. Its unconditional range includes $H\ge(4X)^{1/6}$, which holds here. Restricting to $k=4n$ discards no more than $o(X)$ exceptional indices, and deleting the top eight integers costs at most eight primes. Consequently all but $o(X)$ of these $n$ have $\gg H/\log X$ good primes. Each contributes four powers of a prime $\asymp X$ to $A_n$ in lowest terms, giving $\log A_n\gg H$. The dyadic statement implies natural density one by summing intervals and absorbing the initial segment. [A. Zaccagnini, *Primes in almost all short intervals*, Acta Arith. 84 (1998), main theorem and integer corollary, pp. 225–226](https://matwbn.icm.edu.pl/ksiazki/aa/aa84/aa8432.pdf)

## 4. An all-index obstruction for row and column clearing

For either pencil let positive integer row and column multipliers clear every entry under a hypothetical fixed rational value of $Y$. Alternatively allow rational multipliers that clear the coefficients of the affine matrix as a polynomial matrix in $Z$. If $C_n$ is the absolute value of their total product, then
$$
 \liminf_{n\to\infty} n^{-2}\log C_n\ge16 .
$$
In the hypothetical case disregard the finitely many primes dividing the denominators of $r,Y$. At the first crossing $m=p/4+O(1)$ proved in §1, each entry of the anti-diagonal $i+j=m$ requires four powers. The anti-diagonal gives a matching of $L(m)=\max(0,\min(m+1,2n-1-m))$ entries with distinct rows and columns. With positive integer multipliers all unpaired valuations are nonnegative. With coefficientwise rational clearing complete the matching to a permutation: each of the remaining pairs has total multiplier valuation nonnegative because the coefficient of $Z$ is $-1$. Thus $v_p(C_n)\ge4L(m)$. In the rational-multiplier case the coefficient of $Z$ also implies $v_p(C_n)\ge0$ at every prime. Summing over primes by the prime number theorem in the form $\sum_{p\le x}\log p\sim x$ gives a lower exponent of
$$
 16\int_0^2\min(s,2-s)\,ds=16 .
$$
The uniform $O(1)$ changes in $m$, and the finitely many ignored primes, contribute $o(n^2)$ in this lower sum. Since the raw determinant has real exponent $-\log4$ (folded) or $\log(9/256)$ (compressed), the integerized absolute value grows exponentially on the $n^2$ scale in either case. This barrier permits determinant-level common factors or more general integral changes of basis to improve the result. Rational multipliers devised solely for a specialized $Y$ that exploit positive valuations in unmatched entries are outside the coefficientwise assertion.

## 5. Unfolded ordinary prefixes

For $h(y)=-y$ and $w_k=v_{k+e}$, the first crossing occurs at $m=(p+1)/2-e$. Again the reduced mask is $1_{i+j\ge m}$ when the largest odd base is less than $3p$. In the proof of (1) replace the window conditions by $3p>4n+4$ and $4g+c_0+2<p$, and now put $c_0=4m+2e+1-2p=3-2e$. All operations through selection of the second forward difference are identical. The increment is $s_{k+1+e}-s_{k+e}=(-1)^{k+e}/(2k+2e+1)^2$. Therefore after the bottom-block division the residual matrix modulo $p$, apart from a constant unit and conjugation by $\operatorname{diag}((-1)^i)$, is the rational Hankel matrix of
$$
 J_l^*(c_0)=(2l+c_0)^{-2}+(2l+c_0+2)^{-2}.
$$
This is positive definite from the moments $x^{2l+c_0-1}(1+x^2)(-\log x)\,dx$. Its determinant has the same $O((g+1)^2)$ log-numerator bound. In §3 use $2n-H<p\le2n-8$ and integer endpoints $2n$ instead of $4n$. For each fixed trace this gives $\log A_n\gg\sqrt n/\log\log n$ on a density-one set for the unfolded pencil also. The two density-one sets may be intersected. The gap estimate of [the real analysis](construction.md) then gives density-one divergence of its primitive values. The all-index row/column argument in §4 also applies with $m=p/2+O(1)$, giving lower exponent 8 versus raw determinant exponent $-\log2$.
