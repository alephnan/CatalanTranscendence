# The missing direction at index 101 and prime 151

Here only, $p=151$, $n=5858$, $d=5353$, $g=505$. Write $B(Y)=p^2A^0_{101}+YL_{101}$ and $A+YE=B(Y)\bmod p$ in the **original** basis of [Litsey v7, (2.1)–(2.4)](https://hexagonmath.org/pdf/2610.00187v7#page=9). All kernel-polynomial coefficients below are in $k=\mathbb F_{151}$. The indeterminate $Y$ must not be replaced by a field element in a generic-rank assertion.

## 1. A certificate of generic corank 29

One nonsingular $5829$-minor of $A$ gives rank **at least** 5829 over $k(Y)$. Its row/column pivots and their hashes are reproducible from the published digit formula ([rank routine](field.py), [output](generic.json)).

For the other inequality there are **29 explicit polynomial row vectors**:
* At this pair the $r=1$ templates from $(K,c,s)=(39,49,6),(39,50,7)$ in the [six-cell lemma](cells.md) have dimensions 26 and 2. No terminal recurrence conditions are needed. For each of the two $38\times39$ affine coarse pencils we supply its [signed maximal-minor profile, in increasing powers of $Y$](profiles.json). Both have exact degree 35. [The checker](profiles.py) reconstructs by exact interpolation (degree a priori at most 38), multiplies each polynomial profile by its coarse pencil coefficient-by-coefficient, and checks its nonzero specialization at 2. The resulting 28 row vectors follow from the stated templates. They are independent over $k(Y)$; [the specialization test](lifts.json) also finds rank 28 at $Y=2$.
* The [small tail certificate](missing-tail.json) encodes a degree-70 row polynomial $w(Y)=\sum_{i=0}^{70}w_iY^i$, in the same original row coordinates. Its normalization and recovery algorithm follow below. The [direct verifier](missing.py) checks $w_0 A=0$, $w_i A+w_{i-1}E=0$ for $1\le i\le70$, and $w_{70}E=0$: **421,776** scalar entries, not a survey of specializations. It then appends $w(2)$ to the two template families at 2 and finds rank **29** ([output](missing.json)). Since the coarse kernels at 2 are both one-dimensional and their cofactor vectors nonzero, the specialized profiles used in the rank check differ from the polynomial profiles only by nonzero scalars. The evaluation proves independence of the polynomial vectors, not their kernel identities.

This proves the generic rank is **exactly 5829**, hence corank 29. Two equal ranks at two field arguments, on their own, would not prove this. The analytical template bound is 28 here and is *not* an exact formula in general.

## 2. Reconstructing the degree-70 vector and proving minimality

Permute the pivot rows and columns first. Block the matrix into a leading $r_0=5829$ and remaining $q_0=29$ coordinates. Set $X=A_{11}^{-1}A_{12}$ and $Z=A_{21}A_{11}^{-1}$. The checker verifies both defining linear systems and $A_{22}=Z A_{12}$. Subtract the first block columns times $X$ from the second; subtract $Z$ times the first block rows from the second, and normalize the first block of rows on the left by $A_{11}^{-1}$. The resulting pencil is
$$
\begin{pmatrix} I+YH &YV\\YW&YD\end{pmatrix},
\quad H=A_{11}^{-1} E_{11},\quad
T=E_{12}-E_{11}X,\quad V=A_{11}^{-1}T,\quad
W=E_{21}-ZE_{11},\quad D=E_{22}-E_{21}X-ZT.
$$
Here $D=0$ entrywise. For the *transposed* pencil use $A_{11}^t,E_{11}^t$ and exchange $T,W$ for $W^t,T^t$; its column subtraction uses $X'=Z^t$. We write $H',V'$ for its $H,V$.

To reconstruct the new **left** row, first use the transposed **reversed** pencil (parameter $\lambda=1/Y$, multiply by $\lambda$). The saved tail gives $t_0,\ldots,t_{70}\in k^{29}$: 138 nonzero field elements in all. Set $u_{70}=0$, and in decreasing $i$ put $u_{i-1}=-H'u_i-V't_i$. The checker verifies $H'u_0+V't_0=0$. Undo the column subtraction via $(u_i-X't_i,t_i)$, undo the original row permutation, and reverse coefficient order. This gives $w_i$ as an ordinary row, with ascending coefficient-array digest in [missing.json](missing.json). Gaussian elimination then checks the original identities and independence in §1; trusting the procedure that *found* the tail is unnecessary. To derive it anew, build the columns of $S_i=(-H')^iV'$. A pivot in level 69 not seen in levels $0,\ldots,68$ identifies its input coordinate $j$. Level 70 adds no rank, so express $-S_{70}e_j$ in the pivot columns of $[S_0,\ldots,S_{69}]$. The coefficients of this relation and $t_{70}=e_j$ are precisely the saved tail.

**Why 70?** The following calculation also gives the right minimal degrees and a second proof of the generic rank. Write $R_i=\operatorname{rank}[V,HV,\ldots,H^iV]$ and $R_{-1}=0$. The [block calculation](generic.py) adds independent remainders of the new frontier until it stops, carrying a pivot minor for its basis. At step $i$ the span is exactly the displayed Krylov span: $H$ of the preceding older layers has already been included, so it suffices to apply $H$ to the last independent remainders. For a terminal basis $P$ the verifier checks its unit-lower-triangular row minor, $WP=0$ and
$$
 \operatorname{rank}[A_{11}P\mid E_{11}P\mid T]=\dim P.
$$
The last equality separately certifies that $\mathrm{span}(P)$ is $H$-invariant and contains $V$. Thus $W(I+YH)^{-1}V=0$ as a rational-function matrix (expand at $Y=0$). Together with $D=0$ this makes the Schur complement identically zero. Both ordinary and transposed reductions passed the direct checks:

| side | $g_i=R_i-R_{i-1}$ | stabilized dimension | independent augmented rank check |
|---|---|---:|---|
| right | $29$ for $0\le i<35$; $15$ for $35\le i<71$; $0$ thereafter | 1555 | $5829\times3139$, rank 1555 |
| left (transpose) | $29$ for $0\le i<35$; $1$ for $35\le i<70$; $0$ thereafter | 1050 | $5829\times2129$, rank 1050 |

Here is a short derivation of the claimed **minimal polynomial basis degrees** without requiring a canonical-form package. Reverse the normalized pencil to $[\lambda I+H,V; W,0]$. For a kernel column $(u,t)$ of degree $\le k_0$, the coefficients $t_i\in k^{q_0}$ determine $u_{k_0}=0$ and $u_{i-1}=-Hu_i-Vt_i$ for $i\ge1$. The constant equation is $\sum_{i=0}^{k_0}(-H)^iVt_i=0$. All the lower-row equations hold because $WH^iV=0$. Therefore this filtered solution space has dimension $D_{k_0}=q_0(k_0+1)-R_{k_0}$.

Its degree-$k_0$ coefficient image has dimension $D_{k_0}-D_{k_0-1}$; these images are nested because multiplying by $\lambda$ shifts a lower-degree solution. A complement to the previous image supplies $g_{k_0-1}-g_{k_0}$ independent new leading directions at degree $k_0$ (set $g_{-1}=q_0$, $D_{-1}=0$). Lifting successive complements gives polynomial generators: subtract multiples to cancel the highest coefficient and induct on degree. Their leading vectors are independent, so they are a basis and the degrees are minimal. Reversing polynomial coefficients *at each fixed degree bound* preserves the filtered dimensions for $A+YE$; the constant coordinate changes do also. Thus the left minimal degrees are **35 (28 times), 70 (once)**; the right minimal degrees are **35 (14 times), 71 (15 times)**. In particular, an independent 29th left direction of degree at most 69 does not exist, even though 28 independent degree-35 directions do. The 28 explicit degree-35 rows form a basis of that first coefficient-degree space. In a minimal basis any combination involving the degree-70 generator has degree at least 70; at degree 70 its multiplier must be constant, since independent leading vectors preclude cancellation. The explicit 29th row is independent of the other 28, so together the displayed rows form a minimal polynomial basis. These statements are for this finite pencil alone.

## 3. Exact local content, roots and three unit residue classes

Let $F(Y)=p^{-29}\det B(Y)$. The generic rank gives $F\in\mathbb Z_{(p)}[Y]$ by the Gauss-valuation argument. To determine its reduction, first at $Y=0$, build $p^2 A^0_{101}$ modulo $p^2=22801$ directly from the rational power moments. Unit-pivot elimination leaves a $29\times29$ corner divisible by $p$; its entries after division are determined modulo $p$. Its determinant is 111 modulo 151. The signed product of the unit pivots is 52, so $\overline F(0)=34$. These numbers use both row and column permutations for the sign. [Residual entries](residual-constant.csv)

For the **leading** coefficient, [#17 §1, identity (1)](https://github.com/alephnan/CatalanTranscendence/blob/6c66caf16f1586aa0cc2f39444b4c2717f05b5e0/approaches/determinants/work/DET-proposal-alephnan-20261123-conjugate-minors/proof.md) expresses $[X^d]\Delta_{101}$ as $u_{101}\det [S;E_b]$, with $u_{101}$ a product of signed powers of 2 and 3. The $d\times n$ slope block $S$ has Toeplitz coefficients $[t^{16N+i-j}]\,(1-t)^{6N}/\sqrt{1-t^2}$, and $E_b$ comprises $g$ double finite-difference harmonic rows. Since $[Y^d]\det B=p^{2g}[X^d]\Delta_{101}$, stack $S$ above $p^2 E_b$; **do not** scale the upper rows. The stack's signed unit-pivot product is 67, its divided residual determinant is 46, and $u_{101}\equiv66$. Thus $[Y^d]\overline F=66\cdot67\cdot46\equiv15$. This proves exact degree $d$, without an eventual-in-$N$ assumption. [Leading residual entries](residual-leading.csv) · [All matrix digests and reduction values](local.json)

For clarity about lifting, the determinant over the local ring equals, up to the two permutation signs, the product of the unit pivots times the determinant of the exact Schur corner. Working modulo $p^2$ determines every corner entry modulo $p^2$ throughout because only units are inverted. A corner divisible entrywise by $p$ with invertible divided reduction has determinant valuation exactly its dimension. We never divide a determinant known only modulo $p^2$ by $p^{29}$.

Since $v_p(5353!)=35$ and $v_p(D_{101})=2n$, the original coefficients satisfy
$$
 v_p(a_{101,j})\ge64+2j\quad(0\le j\le5353),
 \qquad\text{equality at }j=0,5353.
$$
In particular the exact exponent of this prime in the ordinary coefficient gcd is **64**. The scaled polynomial $F$ has unit constant and highest coefficients and is integral everywhere else. A root of positive valuation would leave the constant term uniquely smallest; a root of negative valuation would leave the top term uniquely smallest. Thus every root of $F$ in $\overline{\mathbb Q}_p$ has valuation zero, and **every root of $Q_{101}$ has valuation $-2$**.

To refine this on the valuation-$-2$ boundary we also formed the **full** $B(y)$ modulo $p^2$ at three nonzero residues. The unscaled slope entries came directly from the binomial arcsine coefficients in (2.3), not from the leading stack. Unit-pivot and divided-residual products give
$$
\overline F(1)=108,\qquad \overline F(2)=149,\qquad \overline F(-1)=59.
$$
Consequently, over any finite extension with $v(p)=1$, $v(Q_{101}(x))=64$ whenever $p^2x$ reduces to $1,2$ or $-1$. No root lies in these three residue classes. We do not claim that every other class contains a root. None of these local conclusions says $Q_{101}(G)=0$ or excludes a quadratic relation for $G$.

**Arithmetic and adversarial controls.** [moments.py](moments.py) implements both rational moment families, the complete row and column filters, the Chebyshev basis change and the separate top stack. [local.py](local.py) compares every one of 3364 entries in each of the constant, slope and leading matrices at $(1,17)$ with exact rational reconstruction, checks four toy Smith decompositions against scalar rational determinants, and compares *every* original entry modulo 151 at all four specializations with #25's separate digit generator. Pure scalar arithmetic also checks the two saved CSV determinants. For the large replay NumPy uses CPU binary32/binary64 as **exact bounded integer accumulators**, not approximate linear algebra: short rank blocks sum at most $96\cdot150^2$ with a residue $<151$; long mod-$p$ products at most $5858\cdot150^2$; mod-$p^2$ products at most $5858\cdot22800^2$ (less than $2^{53}$). The latter two are binary64; binary32 is used only within its $2^{24}$ exact range. For the boundary recurrences the mutually exclusive denominators have 32-bit products below $22801^2$, coefficient filters have $(303+1)22800^2<2^{40}$ per integer lane and the leading convolution fits in signed 64-bit. No SVD, random choice, rank tolerance, or assumption on an untested field value enters the proof.
