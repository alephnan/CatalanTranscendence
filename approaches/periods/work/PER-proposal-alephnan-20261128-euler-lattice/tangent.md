# Rounding along the first edge

**Corollary 7.** There is a positive Euler mixture on $[m,4m]$ for every sufficiently large $m$ whose primitive linear form satisfies $0<qG-p=O(m)$. Its mass is $\exp(o(m))$. The same reduced pair has a positive realization of polynomial mass on the cubic interval of [Theorem 5](polynomial-window.md).

Write $j=m+1$, $r=c_j/a_j$, $r'=c_{j+1}/a_{j+1}$ and let $B_m$ be the normalized centroid of [Theorem 4](centroid.md). With $s=100m$, prescribe the integers in the indicated order:
$$
 v=\langle s B_{m,2}\rangle,\qquad
 u=\left\langle s B_{m,1}+\frac{v-sB_{m,2}}{r}\right\rangle,\qquad
 g=\gcd(u,v),\quad (q,p)=(u/g,v/g).
$$
In fact $qG-p\sim (7G/6)s/g$ and $G-p/q\sim (7G/(6P))\lambda_m$. Thus an unbounded ratio $g/m$ on a subsequence would establish irrationality. The strict exponential threshold for the Roth test remains $\limsup\log g/(m\log2)>1/2$.

**Proof.** Write $\Delta=r-r'>0$ for all large $m$. Equation (6) of the centroid proof gives $\Delta\sim t_j/(2j)$, since its other terms are $O(j^{-2}\log j)$. Also $r\sim t_j\asymp j^{-1/2}$, so $r/(m\Delta)\to2$. For a normalized point $z=(x,y)$ use the coordinates obtained by translating $Z_m$ to the origin and applying the linear map $(x,y)\mapsto(x,(y-rx)/\Delta)$. The three consecutive cutoffs in this chart are exactly $(0,0)$, $(-1,0)$ and $(-1-h,h)$ with $h=a_{j+1}/a_j\to1/2$.

The prescribed point $z=(u,v)/s$ differs from the centroid in the chart by at most
$$
 \frac{1+1/r}{2s}\quad\text{horizontally},\qquad
 \frac{r}{2s\Delta}\quad\text{vertically}.
$$
The first bound tends to zero, and the second tends to $1/100$. At $h=1/2$, the centroid of the chart triangle is $(-5/6,1/6)$ and a vertical displacement of at most $1/50$ there keeps all three barycentric coefficients positive with a fixed margin. The same holds for our varying triangles when $m$ is sufficiently large, by continuity. Undoing the chart leaves the point at distance $\gg\Delta\asymp m^{-3/2}$ from the boundary of the original triangle. For example the affine map back has bounded norm and determinant $\Delta$, hence its least singular value is $\gg\Delta$. Theorems 2 and 5 now give the two exact positive realizations. Both ordinary normalized-coordinate rounding errors tend to zero, so the endpoint expansions in Theorem 4 give $G u-v\sim7Gs/6$, $u\sim sP/\lambda_m$. Division proves the claims.
