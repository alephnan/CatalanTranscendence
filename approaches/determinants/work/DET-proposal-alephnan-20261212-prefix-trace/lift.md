# Exact reductions in the local graph

Assume the prime range (O1) of [the support proof](odd.md). Retain its notation, in particular $J=H-p$, $k=L-p>0$, $K=k+h$, $Q=tEP$ and $e=(p-1)/2$. We identify the projection of
$$
     \mathcal K_p=\{(u,v)\in\mathbb Z_p^{2n}:Bu+Av=0\}
$$
onto $u\bmod p$ exactly. Write
$$
     j_0=\max(J,b),\quad c=p-j_0-q,\quad
     a=\big(\min(A_0+1,k)-b\big)_+,\quad
     f=\big(\min(b,J)-k\big)_+ .                                   \tag{L1}
$$
Here $x_+=\max(x,0)$ and $f$ in this note counts missing labels. The coefficient vector $\phi=x^b(1-x)^q u$ is considered modulo $p$.

**Claim.** The reduction consists of all $u$ satisfying
$$
   \operatorname{supp}\phi\subset[j_0,p),\qquad
          \sum_{j=j_0}^{p-1}\frac{\phi_j}{j-l}=0
                         \quad(k\le l<\min(b,J)).                   \tag{L2}
$$
It has dimension $c-f$, and each individual coordinate in the interval
$$
              j_0-b\le s<p-b-q                                    \tag{L3}
$$
is nonzero on some vector in this reduction. The two negative Smith exponents $-2,-1$ have multiplicities
$$
                    n-c-a,\qquad a+f                              \tag{L4}
$$
respectively for $B$ and for $[B\ A]$. The joint matrix has all its other exponents zero. In particular the positive rational gcd $d_N$ of its full minors satisfies
$$
               -v_p(d_N)=2(n-c-a)+a+f .                             \tag{L5}
$$

## 1. First impose $Bu\in\mathbb Z_p^n$

We describe the reductions of this larger module. For $0\le l<J$ put
$$
          V_l=2 Q_{2p+l}-\tfrac32(D_*)_{p+l}
$$
as column vectors in the row labels. Throughout, $Q,D_*$ in coefficient expressions depend linearly on the given split row. The calculation in (O7) shows that
$$
       V_l\quad(0\le l<J),\qquad
       Q_l\quad(A_0<l<k)
$$
are jointly independent over $\mathbb F_p$. Indeed the proof there works for arbitrary $\beta,\zeta$ with the stated degree bounds and gives $\beta=0$, $\deg\zeta\le A_0$.

Any prescription of raw coefficients at labels $l<J$ or $p+l<L$ **within** $[b,L)$ can be met modulo $p$ after filtering. The central interval $[j_0,p)$ has length at least $q$ by (O1), so we can correct by $q$ consecutive central labels to impose the order $q$ at one. In detail, powers $x^u,\ldots,x^{u+q-1}$ span every residue modulo $(1-x)^q$ since $x$ is a unit there. Thus the image of $p^2 B\bmod p$ in (O4) is spanned by the displayed columns except for
$$
                    V_l,\qquad k\le l<\min(b,J).
$$
In fact the low labels give all $V_l$ for $b\le l<J$, and the labels $p+l$ with $l<b$ give $-V_l$ when present. For $A_0<l<k$ both labels are present and adding the columns gives $Q_l/2$. The kernel in (O8) has dimension $c+a$, since its central and paired coefficients are free before imposing the $q$ independent endpoint conditions at one.

If $Bu$ is integral, the [support proof](odd.md) leaves just the central coefficients modulo $p$. For an integral lift of the central coefficients alone, (A2) gives the reduction of $pB$ in the raw normalization. Adding $p$ times arbitrary coefficients in the filtered column space can change this reduction by any vector in the image just computed. This proves that the missing $V_l$ impose exactly (L2). More precisely, one can first lift the central polynomial inside the filtered space using the same central correction, then make the adjustment by $p$ times a filtered column. Conversely any other lift differs by precisely such an adjustment. This proves sufficiency for $Bu$ to be integral.

On the support in (L2), division by $x^b(1-x)^q$ identifies the free $u$ slots with (L3), which has length $c$. If $f>0$, then $k<b$ gives $p>61N$ and $c>f$, since $J<17N$ and $f\le8N$. The $f$ conditions in (L2) on the slot $u_s$ have entries
$$
    \sum_{i=0}^q \frac{(-1)^i\binom qi}{b+s+i-l}
                 =\frac{q!}{(b+s-l)_{q+1}},\qquad
                 (z)_m=\prod_{j=0}^{m-1}(z+j),
$$
by partial fractions. All denominators are units since $j_0\le b+s$ and $b+s+q<p$. Every $f$-column minor is a unit. To check this, let $l_{\max}=\min(b,J)-1$ and $z=b+s-l_{\max}$. Multiply each column by $(z)_{q+f}/q!$ and take the rows in descending $l$. This gives the polynomials
$$
               (z)_i (z+q+1+i)_{f-1-i},\qquad 0\le i<f.
$$
They form a basis of the polynomials of degree $<f$, since evaluation at $0,-1,\ldots,1-f$ is triangular with nonzero diagonal by $q+f<p$. Evaluation at any $f$ distinct slot values is invertible. Thus the dimension is $c-f$ and any individual allowed slot can be prescribed. This is immediate if $f=0$.

For $B$ the multiplicities in (L4) now follow by Smith reduction. Indeed the rank of $p^2B\bmod p$ is $n-c-a$, and the codimension of the reductions of integral-output inputs is the total number of negative exponents $n-c+f$. All exponents are at least $-2$ if finite. Appending $A$ leaves both counts unchanged, since it is integral at $p$.

## 2. Exact lifting

Let $\mathcal D=\{w\in\mathbb Z_p^n:p^2 B w\equiv0\bmod p\}$. We prove
$$
                   p B\mathcal D+A\mathbb Z_p^n=\mathbb Z_p^n .      \tag{L6}
$$
It is enough to prove spanning modulo $p$, since a determinant unit lifts. The space on the left modulo $p$ contains the image of $p^2B$ by using $w\in p\mathbb Z_p^n$. It also contains all the missing $V_l$, using the central columns and the surjectivity of the $f$ conditions just proved. Thus it contains every $V_l$. Moreover for $b\le l\le\min(A_0,k-1)$ it contains the paired-column reduction of (A3) with the row weights $P,-3D_*/2$. Indeed we can complete $x^l+x^{p+l}$ to a filtered column by central corrections. Its leading reduction is zero by (O4), so the completed vector belongs to $\mathcal D$. The corrections after scaling by $p$ are combinations of the $V_l$ by (A2).

Suppose a linear combination of rows over $\mathbb F_p$ kills the left side of (L6). Denote its polynomials by $(P,D_*)$. We have
$$
 P=t^{C-1}(1-t)^h Y(1/t),\qquad \deg Y<53N,\qquad
 D_*\equiv Q=t E P\bmod t^L ,
$$
where the coefficients of $Y$ are the reversed upper multipliers. Also $(1-t)^h$ divides $D_*$. If $P=0$, all low coefficients of $D_*$ vanish and $V_l=0$ for $k\le l<J$ kills the remaining coefficients. Then the row combination is zero by the split basis. Assume $P\ne0$.

Vanishing on the slope columns gives a polynomial $Y_0$ with
$$
       W Y=Y_0+O(t^{69N}),\qquad
       W=(1-t)^{6N}E,\qquad \deg Y_0<11N.                            \tag{L7}
$$
Indeed the columns extract, up to $4(-1)^h$, coefficients $69N-1-j$ with $0\le j<58N$ by (M1). Here $Y_0\ne0$ since $\deg Y<53N$ and $W(0)=1$. The polynomial
$$
    (1-t^2)(Y_0'Y-Y_0Y')-\big(t-6N(1+t)\big)Y_0Y
$$
has order at least $69N-1$ by (L7), and degree at most $64N-1$. Its vanishing gives $Y_0/Y=W C_0(t^p)$ for a rational function $C_0$, using $W'/W$ and the kernel of differentiation in characteristic $p$. The orders of $Y_0/Y$ at $1,-1$ are congruent modulo $p$ to $e+6N,e$, respectively. Both representatives lie strictly above $\deg Y_0$ and below $p$. Thus $Y$ is divisible by
$$
      \frac{(1-t^2)^{e+1}}{(1-t)^{6N}} .
$$
Write $R_0$ for the polynomial quotient. Its degree is at most $59N-p-2$, so the assumption $P\ne0$ requires $p\le59N-2$. Since $WY=(1-t^{2p})R_0$, (L7) gives $\deg R_0<11N$ as well.

Reversing the powers now gives
$$
  Q=(1-t^{2p})S,\qquad S=\frac{R_1}{(1-t)^h},\qquad
  R_1=-\varepsilon t^{81N-p-1}R_0(1/t).
$$
In particular $R_1$ is supported in $[\max(k,A_0+1),81N-p)$, below degree $p$ by (O1). For all $j\ge p$, the coefficient $S_j$ is a single polynomial $B_*(j)$ of degree below $h$, by expanding the binomial series of $(1-t)^{-h}$. This uses $h<p$. For $l<k$, $S_l=0$, so $Q_{2p+l}=B_*(l)$ and $(D_*)_{p+l}=Q_{p+l}=B_*(l)$. Hence $V_l=0$ gives $B_*(l)=0$. As $k\ge11N>h$ and $k<p$, $B_*=0$ identically. Therefore $S$ is a polynomial, with degree at most $J-1$ after division by $(1-t)^h$.

Using $V_l=0$ also for $k\le l<J$, we obtain
$$
      P=t^{-1}(1-t^2)^{e+1}S,\quad D_*=(1-\tfrac43 t^p)S,\quad
      \operatorname{supp} S\subset[\max(k,A_0+1),J).
$$
Indeed $Q_{2p+l}=-S_l$, and below degree $L$ the contact already gives $S$. It follows that $(1-t)^h$ divides $S$, since $1-\tfrac43$ is a unit. Thus nonzero $S$ requires $J-1\ge A_0+1+h$, or $p\le53N-2$.

## 3. Elimination by the paired columns

For $b\le l\le\min(A_0,k-1)$ the paired reduction on this row is exactly
$$
                     -\tfrac12\sum_{s=k}^{J-1}\frac{S_s}{s-l}.       \tag{L8}
$$
To check it, let $F_0=(1-t^2)^{e+1}$ and $j=s-l$, so $1\le j<p$. In (O9) use $g=t^l$, $\beta=\zeta=0$. Since $P=t^{-1}F_0 S$ and $t^{p+1}F_0(1/t)=-\varepsilon F_0(t)$, the first pairing is $-\varepsilon\sum_s S_s[t^{p+s}] F_0\mathcal M$. The coefficient multiplying $S_s$ in that pairing is
$$
       2\varepsilon (F_0 A_*)_{p+j}-2(F_0 R)_j-2/j .
$$
Here $F_0 E=1-t^{2p}$ and $\deg g_-<l$. For $\mathcal D$ of (A4), $t(F_0 Z)'=E\mathcal D Z$ for any polynomial $Z$. Thus
$$
       j(F_0 A_*)_{p+j}=-\varepsilon E_j,\qquad
       j(F_0 R)_j=1-E_j
$$
by (A4) and $(1+t)E^2=(1-t^{2p})/(1-t)$. This gives $-4/j$ for the first pairing. The second pairing, including $-3/2$, adds $7/(2j)$ because $\mathcal Z_s=-1/j$ and $\mathcal Z_{p+s}=1/j$. This proves (L8).

There are at least $8N$ labels $l$ since $p\le53N-2$, while $J-k=8N$. The resulting Cauchy matrix has full column rank over $\mathbb F_p$, since both lists have distinct residues and $0\le l<k\le s<J<p$. Thus $S=0$, contrary to $P\ne0$. This proves (L6).

For each lift $u$ of an allowed residue with $Bu$ integral, solve $pBw+Av=-Bu$ by (L6). Then $(u+pw,v)\in\mathcal K_p$, preserving the prescribed residue of $u$. This proves (L2)–(L3) on the actual graph. By (L6) the image of $[B\ A]$ contains $\mathbb Z_p^n$, so every Smith exponent is nonpositive and (L5) follows from (L4).

The same reductions are attained by the ordinary integral kernel. Indeed clear a common denominator of the rational matrix and put this integer matrix in Smith form over $\mathbb Z$. The zero columns in Smith coordinates give bases of both the integer kernel and the $\mathbb Z_p$ kernel, since nonzero diagonal entries act injectively over either ring. Reducing integer coefficients in that basis attains every local residue.
