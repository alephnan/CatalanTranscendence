# Contact and the dyadic cost on the single pencil

Apply [the common formulas](../digits.md) at $\lambda=0$ to the rows $(P_i,D_i)$ of [the proof, §2](proof.md), writing $D_i$ for the row’s $D_*$ component. The hypotheses hold since $2w=18N<H=70N$ and $L=65N<H$. Each $P_i$ vanishes to order at least $A_0$ at zero with growth at most $t^{H-1}$ at infinity. Polynomial division at the only possible pole $-1$ uses integer coefficients. The Taylor expansion at zero giving $D_i$ has only dyadic denominators, with support in $[A_0+1,H-1]$.

For $b\le j<L$ the contact $tP_i/\sqrt{1-t^2}\equiv D_i\bmod t^L$ makes $C_j=0$ in (3). Taking $q$ forward differences of $F_j(x)$ with signs $(-1)^v\binom qv$ at $j=b,\ldots,b+n-1$ recovers exactly $\widehat{\mathcal A}(x)$ on the split rows, with rational coefficients and the slope in the proof. For (11), both $Q=tP_i E$ and $D_i$ are supported above $A_0$, so $U_\ell=0$ for $\ell\le A_0$.

We now apply (P4) to the raw columns at an arbitrary integer $x$.

Write $d_0=n-g-\kappa$ for the number of first-range rows. There $P_i=t^i(1-t)^{h_P+w}/(1+t)^w$ for $A_0\le i<A_0+d_0=C-\kappa$.
Expand each such raw row into terms of three types.

* The $S$ term has entries of valuation at least $i-O(\log(H+2))$.
* The discrepancy multiplied by $4x-S(0,0)$ has valuation at least $j-i-h_P-O(1)$ in column $j$, using $v_2(c_{(a-j)/2})\ge j-a$ for $a\ge j$. Indeed the polynomial part of $P_i$ has integral coefficients and degree at most $i+h_P$. A negative degree bound forces that part to vanish.
* The other terms are linear combinations of fixed row vectors $V_r$,
  $0\le r<L$, with multipliers $[t^r]D_i$. Indeed contact changes
  the $S(0,1)$ term to $-S(0,1)[t^j]D_i$. The map extending the
  coefficients of $D_i$ at $L$ uses the same integer matrix for all
  these rows. Thus $V_r$ consists of the row supported at $j=r$
  with entry $-S(0,1)$ and a combination of $Z^0$ rows with
  coefficients in $\tfrac12\mathbb Z$. Each entry has valuation
  at least $-O(\log(H+2))$. The scalar $[t^r]D_i$ has valuation
  at least $i-r$ by contact and the same bound on $c$.

Second-range rows use only $Z^0$ with half-integral coefficients
and cost $O(\log(H+2))$ per row. In a raw minor with at most two
deletions let $a$ rows use the second type in the expansion. When
expanding by these rows the $a$ selected columns have distinct
indices $j\ge b$. The $a$ row indices are bounded in sum by the
sum of the $a$ largest indices below $C-\kappa$. Hence the second
type gives at least
$$
 ab+\binom a2-a(C-\kappa)+\binom{a+1}2-a h_P-O(n)
  =a^2+(b-H)a-O(n).
$$
The remaining first-range rows contribute the sum of their indices
$i$ minus the sum of the indices $r$ selected in the third type,
up to $O(n\log(H+2))$. Repeated $r$ makes the determinant zero.
There are $d_0-a$ remaining first-range rows up to two omissions,
and at most $d_0-a$ distinct indices $0\le r<L$. Using the lowest
$i$ and highest $r$, the contribution is therefore at least
$$
 (d_0-a)A_0+\binom{d_0-a}2-(d_0-a)L+\binom{d_0-a+1}2
       -O(n\log(H+2))
$$
on the fixed design of the proof, where $H=O(n)$. For the full
minor bound we minimize the resulting quadratic over real $a$.
The valuation is at least
$$
 \begin{aligned}
 &a^2+(b-H)a+(d_0-a)^2+(A_0-L)(d_0-a)-O(n\log(H+2))\\
 &\qquad\ge d_0(g-\kappa)-\frac{(n+H-b-2\kappa)^2}{8}
                      -O(n\log(H+2)).
 \end{aligned} \tag{5}
$$
