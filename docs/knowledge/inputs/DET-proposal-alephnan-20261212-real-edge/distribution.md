# A positive proportion of exponentially close zeros

Keep the [real-side measures and potentials](energy.md). Extend
(E1) to probability densities $0\le\rho\le1$ on $[-3/4,\infty)$.
Write $m(\rho)=\int_{-3/4}^0\rho(x)\,dx$ and
$$
           F(s)=\max_\rho\big(B(\rho)-s\,m(\rho)\big).
$$
Let $\rho_s$ be the unique maximizer.

**Theorem 4 (proved here, rung none).** For some $\delta>0$
and every fixed $\gamma-\delta<s<\gamma$,
$$
 \lim_{4\mid n,\,n\to\infty}\frac1n
   \#\{z\text{ a zero of }\Delta_n:0<G-z\le e^{-sn}\}
         =m(\rho_s)>0,                                              \tag{28}
$$
counting multiplicity. Eventually there is no zero in
$[G,G+e^{-sn}]$.

## 1. The variational transition

Existence follows by compactification as in [Lemma 2](minors.md).
More explicitly, allow mass at infinity, where any atom gives
energy $-\infty$. The finite density cap is weakly closed by
interval counts. Truncation gives upper semicontinuity of the
self-energy, the node cross term is continuous, and $m$ is
continuous since no finite point has mass. Strict concavity
follows from the strict mass-zero energy inequality in (E1).
For this comparison any two finite-energy probability measures
have finite mutual energy. Indeed for the regularized kernels
$-\log((1-t\,v\cdot v')/2)$ in that proof, positivity of all
series coefficients gives Cauchy–Schwarz. The self-integrals
are bounded as $t\uparrow1$, so Fatou gives the claim.

Compactness and uniqueness give weak continuity of $\rho_s$
in $s$. Comparing the objective at neighboring maximizers then
gives $F'(s)=-m(\rho_s)$. For $s\ge\gamma$, (E5)–(E6) give
$\rho_s=\rho_*$ and $F(s)=-D$. Indeed in the comparison to
$\rho_*$ the extra linear term on $[-3/4,0]$ integrates
$2U-s\le0$. For $s<\gamma$ transfer a small mass from
$[1,2]$, proportionally to $\rho_*$ there, to a uniform
density on a fixed subinterval of $(-3/4,0)$ with $2U>s$.
This respects the cap and gives a strict gain to first order,
with finite quadratic remainder. Thus $m(\rho_s)>0$.

## 2. Adding diagonal entries

Let $L_0$ retain just the common diagonal of $L=[X]H$,
let $t=e^{-sn}$ and put $A_n(t)=\det(H(G)+tL_0)$.
For all $s$ in a sufficiently small closed neighborhood
of $\gamma$ we have, uniformly,
$$
 \operatorname{sgn} A_n(t)=(-1)^a,\qquad
    n^{-2}\log|A_n(t)|=F(s)+o(1).                                   \tag{29}
$$

In (12)–(13) allow additional particle sites $-j/n$ for
$j\in K$. At a usual site the matrix contribution is the
outer product of the two Cauchy columns $1/(z-x_i)$,
$1/(z-y_j)$ with weight $1/(2n^2 c_\ell)$. At the new site
$-j/n$ use the two coordinate columns for label $j$ with
weight $4t/c_j$. This is exactly the added diagonal.
In the ordinary distance formula omit the two vanishing
denominators for each new site, by multiplying the approaching
columns by $z+j/n$ before passing to the limit.
In (13) its other factors have positive product, by equal
positions of $j$ in the lists. The change to chordal distance
costs bounded additional factors per new site. The only new
term on the $n^2$ scale is $-s$ times the mass on $[-3/4,0]$.

Consequently (14) for the absolute sum holds with rate $F(s)$
and concentration at $\rho_s$. Indeed the grid still gives
the density cap and the omitted terms in truncated sums
cost $O(T/n)$ at fixed cutoff. For the lower estimate round
the compact quantiles to the combined ordered grid. One may
first use the uniform mesh $-3/4+(j+1/2)/n$, $j\ge0$, and
move its negative sites right by $1/(2n)$, obtaining exactly
the available grid. Spacing stays at least $1/(2n)$.
The proof applies along any sequence $s_n\to s$ with this
limiting maximizer and rate.

The fixed weak neighborhood of $\rho_*$ for the swap (15)
still works after shrinking it if necessary. Indeed swap
only an ordinary particle in $[1,2]$ into a missing ordinary
site below $1/2$. The new-site count is unchanged and the log
ratio proof applies verbatim to the combined grid with omitted
coincidences, as neither changed site is a new site.
By continuity all nearby maximizers belong to this neighborhood.
Concentration and the same polynomial preimage count yield (29),
also along convergent sequences, proving uniformity.
Replacing $t$ by $it$ leaves the same upper bound by absolute
values.

## 3. Restoring the full pencil

Use $P,T$ from the [diagonal similarity](roots.md).
Since $S^{-1}H(G)^{-1}L_0 S$ has zero columns outside the
common block, $A_n(t)=\Delta_n(G)\det(I+tP)$.
The matrix $P$ is real symmetric. Thus
$|\det(I+itP)|\ge2^{-n/2}|\det(I+tP)|$ by the individual
eigenvalue factors, and the imaginary argument has the
same rate in (29). Moreover $\|(I+itP)^{-1}\|\le1$.
By (19), for $|s-\gamma|<0.05$ the norm $t\|T-P\|$
is exponentially small. Factoring out $I+itP$ changes the
determinant by a relative $o(1)$, since
$|\det(I+E)-1|\le(1+\|E\|)^n-1$. Therefore
$$
             n^{-2}\log|\Delta_n(G+i e^{-sn})|\longrightarrow F(s)
                                                                         \tag{30}
$$
on an open interval around $\gamma$.

Choose $\delta>0$ with $2\delta<0.05$ and (29) valid for
$|s-\gamma|\le2\delta$. Since $\|P\|\le\exp((\gamma+o(1))n)$,
(29) implies $I+tP$ has no zero determinant for
$0\le t\le e^{-(\gamma-2\delta)n}$. Thus its inverse has
norm at most two for $0\le t\le e^{-(\gamma-\delta)n}$ for
large $n$, by the bound on negative eigenvalues. The same
perturbation argument excludes zeros to the right.

Finally, by [real-rootedness](reflection.md), the left sides
of (30) are convex functions of $s$. Their derivatives converge
to $F'(s)$ by upper and lower difference quotients. Their
negative derivatives are
$$
           \frac1n\sum_z\frac1{1+e^{2sn}(G-z)^2}.
$$
At $s+\epsilon$ this sum is at most the proportion within
distance $e^{-sn}$ plus $e^{-2\epsilon n}$. At $s-\epsilon$
it is at least that proportion minus $e^{-2\epsilon n}$.
Letting $\epsilon\downarrow0$ proves (28).
