# Exact coefficient growth by allowing two copies of a site

Use the [reflected form](reflection.md). We prove
$$
  \lim \frac{\log\|\Delta_n\|_1}{n^2}
       =\lim\frac{\log|\Delta_n(X)|}{n^2}
       =-\frac14\log 2\qquad(X\in\mathbb C\setminus\mathbb R
                               \text{ fixed}).                      \tag{C1}
$$
All limits run through $4\mid n$. In particular the upper
bound in [#163, (R1)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/analytic.md)
is sharp. We prove both directions and do not assume that bound.

## 1. A finite matrix comparison

On any $n$ distinct real sites $E$ of spacing at least one
let $D$ have diagonal zero and entries $(u_i/u_j)/(i-j)$
elsewhere, with arbitrary nonzero real $u_i$. Put
$M=D+D^{\mathsf T}$ and $Z=|\det(iI_n-M)|$, where $i$ outside
a subscript is the imaginary unit in this determinant.
We claim
$$
 \log Z=\log\max_{\substack{P,Q\subset E,\ |P|=|Q|\\P\cap Q=\varnothing}}
                   |\det D_{P,Q}|^2+O(n\log(n+2)).                  \tag{C2}
$$
An empty minor is one. The following argument controls
cancellation even when the ratios of the $u_i$ are very large.

First, for disjoint $P,Q,H$ with $|P|=|Q|$,
$$
 |\det D_{P\cup H,Q\cup H}|\le
                       (2n^2)^{|H|}|\det D_{P,Q}|.                  \tag{C3}
$$
The row and column weights from $H$ cancel, so take $u_i=1$.
The $P,Q$ block is an invertible Cauchy matrix. On the
remaining sites its Schur complement has off-diagonal entries
$$
        \frac{R(x)}{R(y)(x-y)},\qquad
        R(x)=\prod_{p\in P}(x-p)\bigg/\prod_{q\in Q}(x-q).
$$
Indeed as a function of $x$, subtracting the interpolant
supported on poles $Q$ leaves zeros on $P$, residue one at $y$
and decay at infinity. The diagonal entry after subtracting
$1/(x-y)$ and taking $x\to y$ is $R'(y)/R(y)$, because the
input diagonal is zero. Conjugating removes $R(x)/R(y)$.
Every entry is now bounded by $2n$, including the diagonal
by spacing. Expansion proves (C3).

Expand a principal minor $\det M_{S,S}$ by selecting rows
$A\subset S$ from $D$ and the other rows from $D^{\mathsf T}$,
then choosing the equally many columns $B\subset S$ paired with
$A$. The products, up to permutation signs, are
$$
             \det D_{A,B}\ \det D_{S\setminus B,S\setminus A}.
$$
With $P=A\setminus B$, $Q=B\setminus A$ and $q=|P|=|Q|$,
(C3) bounds this by $(2n^2)^{|S|-2q}|\det D_{P,Q}|^2$.
This already proves the upper estimate for $Z$ by the principal
minor expansion and at most exponentially many choices.

When $|S|=2r$ the terms with $q=r$ are precisely
$(-1)^r|\det D_{P,Q}|^2$ with $P\sqcup Q=S$ and $|P|=|Q|=r$.
The Laplace sign is the parity of the sum of all $2r$ positions.
Let $B_r$ be the sum of these squares over all ordered disjoint
pairs of size $r$, over all $S$. Every principal minor of $M$
has modulus at most $Z$. In fact for the real symmetric $M$
with eigenvalues $\lambda_j$, any minor of order $k$ is bounded
by the product of the $k$ largest $|\lambda_j|$, by taking
the norm of the $k$th compound after orthogonal diagonalization.
That product is at most $\prod_j\sqrt{1+\lambda_j^2}=Z$.

For fixed $P,Q$ of size $q<r$, the remaining $2(r-q)$
labels can be chosen in at most $n^{2(r-q)}$ ways and split
between $A\cap B$ and $S\setminus(A\cup B)$ in at most
$2^{2(r-q)}$ ways. Summing the bounds just proved gives
$$
       B_r\le 2^n Z+\sum_{q<r}(16 n^6)^{r-q}B_q .
$$
Since $B_0=1\le Z$, induction gives
$B_r\le 2^n Z(1+32n^6)^r$, proving (C2).

## 2. Configurations on the reflected side

Extend $W$ from (R5) to multisets of $n$ sites of multiplicities
at most two. In the Vandermonde omit pairs of equal sites,
counting other pairs with their multiplicities. For the matrix
(R6), disjoint $P,Q\subset E$ of equal size give
$$
       W(E)\,|\det D_{P,Q}|^2=W((E\setminus Q)\uplus P).            \tag{C4}
$$
Indeed, in the matrix of evaluations of the cardinal polynomials
$l_j$ weighted by $\sqrt{\omega_s}$, which is the identity,
replace the rows $Q$ by weighted derivative evaluations at $P$.
The determinant is the indicated minor up to sign. In the
monomial basis the new determinant has the confluent Vandermonde
factor, obtained by taking one difference quotient at each
double site. Squaring gives (C4).

For comparison of the resulting weights use (E1) with both
node measures reflected in zero. Denote them by $\bar\mu,\bar\mu'$
and their mean by
$$
       \bar\nu=\tfrac12 1_{[-1/2,0]}+1_{[0,3/4]} .
$$
Allow a particle density bounded by $m$ on $[0,\infty)$, for
$1\le m\le 2$. We record the optimizers $\rho_m$. The
calculation is included to choose a *single* set $E$ supporting
the needed configurations.

Choose $b_m>0$ from the balance
$\sum_j \alpha_j\sqrt{b_m-l_j}=0$ with the list
$$
 (l_j,\alpha_j)=(0,m-1/2),\quad (-1/2,-1/2),\quad
                           (3/4,1)\ \text{if }b_m>3/4 .              \tag{C5}
$$
The balance function is continuous, negative at zero, strictly
increasing in $b_m$ and positive for large input. Its zero
decreases continuously with $m$. In particular
$b_1=49/64$ and $b_2=1/16$.
Now $\sigma_m=m1_{[0,b_m]}dx-\bar\nu|_{(-\infty,b_m]}$
is the sum of the interval densities on $[l_j,b_m]$
in (C5). As in [the energy argument](energy.md), subtract
from $\sigma_m$ its sweep onto $(b_m,\infty)$ via $\omega_s$
there with $b=b_m$, giving a signed measure $\xi_m$ of mass zero.
Then $\rho_m=\bar\nu+\xi_m$ has density $m$ on $[0,b_m]$
and density $\bar\nu(x)+f_m(x)$ for $x>b_m$, where
$$
      f_m(x)=\frac2\pi\sum_j\alpha_j
             \arctan\sqrt{\frac{b_m-l_j}{x-b_m}} .
$$
This is (E2). Positivity follows from balance and the
negative weight being at the greatest length. By applying the
complementary-angle identity as in (E2), $f_m<\sum\alpha_j$.
When $b_m\ge3/4$, $\bar\nu$ vanishes past $b_m$ and
$\sum\alpha_j\le m$. When $b_m<3/4$, $\sum\alpha_j=m-1$.
Thus the density is feasible and has tail $O(x^{-3/2})$.

The ordinary potential $U_m$ of $\xi_m$ vanishes past $b_m$
and is nonnegative on $[0,b_m]$. To check the sign use (E3)
with $u=b_m-x$, $y_j=b_m-l_j$. In $\sum\alpha_j J(u,y_j)$
the square-root terms cancel. Divide each remaining term
before weighting by $2\sqrt{uy_j}$. The result as a function
of $t=\sqrt{u/y_j}$ is
$(1-t^2)\operatorname{atanh}(t)/t$ on $0<t<1$, decreasing by
the power series. It is zero at one and negative for $t>1$.
The negative weight is at the smallest $t$, strictly below
one for $0<u\le b_m$, so balance proves the stated sign.
The mass-zero comparison of (E1) now proves unique maximality.
At $m=2$, the lengths $1/16,9/16$ have weights $3/2,-1/2$.
The last formula of the energy note gives
$-E(\xi_2)=3\log(2)/16$. Adding the unchanged interval
cost $\log(2)/16$ gives maximum $-\log(2)/4$.

We need one further comparison,
$$
                 \rho_2(x)\le\rho_1(x)\qquad (x>3/4)
                                                                      \tag{C6}
$$
in density. This follows up to $b_1$ from $f_2<1$.
For $x>b_1$ differentiate in $m$ away from the single
change of list in (C5). The balance equation gives
$b_m'\sum\alpha_j/\sqrt{b_m-l_j}=-2\sqrt{b_m}$, whence
$$
       \frac{\partial f_m(x)}{\partial m}
           =\frac2\pi(\arctan y-y)<0,\qquad
                   y=\sqrt{b_m/(x-b_m)} .
$$
At the change of list the disappearing angle tends to zero.
This proves (C6).

## 3. A common set of cardinal nodes

Take quantiles $(j+1/2)/n$, $0\le j<n$, of $\rho_1$.
For each quantile location $x$ use the site $\lfloor nx\rfloor+1/2$
in $E$. Its scaled coordinate is the site divided by $n$.
The selected sites are distinct by the density bound, and
every site of scaled coordinate at most $b_1$ is selected.
All scaled sites in $E$ are $O(n^2)$ by the tail in §2.

We check (R7). Write $s'=s/n$, $j'=j/n$ for an unselected
site $s$ and a selected one $j$. In
$\sqrt{\omega_s}|l_j(s)|$ express ordinary distances by
chordal ones in the scaled coordinates. The result is
$$
 \sqrt{\frac{a_s}{a_j}}\frac{w(j')}{w(s')}
      \exp\left(n\big(U_1(s')-U_1(j')+o(1)\big)\right)               \tag{C7}
$$
as an upper bound, uniformly, using site subscripts also on
$a$. Indeed the distances to the other $n-1$ selected sites
occur in the numerator, those to the $2n$ nodes occur to power
$1/2$ in the denominator, and the resulting ratio at $s'$
is divided by its value at $j'$. Their scaled log difference
uses the chordal potential of $\rho_1-\bar\nu$, so constants
cancel. At $s'$ use upper truncation for the particle potential
as in [Lemma 2, §2](minors.md). The node distances are bounded
away from zero because $s'>b_1>3/4$. At $j'$ the node sum
has uniform truncation by half-grid spacing on compact sets
and bounded node support.

For clarity, lower truncation for the selected-site sum at
$j'$ also holds uniformly as $j'$ goes to infinity. A chordal
ball of radius $\delta$ has $\rho_1$ mass $O(\sqrt\delta)$
by bounded density on compact sets and the $x^{-3/2}$ tail in
the coordinate $1/x$. Its selected count is
$O(n\sqrt\delta+1)$, since it is a union of at most two
intervals on the line, and rounding extends each by at most
$1/n$ at each finite endpoint. Distinct selected sites have
chordal spacing at least a constant times $n^{-5}$ by the
size bound above. Integration of the count as in Lemma 2
bounds the truncated log error by
$O(e^{-T/2}+\log(n+2)/n)$ at cutoff $-T$. This proves (C7).
Since $U_1(s')=0$, $U_1(j')\ge0$, $a_j$ is bounded below
by a positive constant, and
$\sum_s a_s/w(s')^2$ grows at most polynomially, summing
the squared bound proves (R7).

## 4. Maximizing over the doubled sites

By (R5), (R8), (C2) and (C4), for fixed nonreal $X$,
$$
 \log|\Delta_n(X)|
   =\log\max_F \big(V_0(I)V_0(J)W(F)\big)+o(n^2),                   \tag{C8}
$$
where $F$ ranges over multisets of $n$ sites drawn from $E$
with multiplicities at most two. For bounded $X$ the upper
estimate is uniform. Indeed every such $F$ is obtained by deleting
its missing sites from $E$ and doubling the required others.

For any convergent subsequence of the scaled empirical measures
of $F$, the log weight in (C8) divided by $n^2$ converges to
the reflected (E1) at its limit. To verify this, rescaling the
ordinary distances costs only $O(n\log n)$ in total. There
are $n(n-1)$ node pairs, $n(n-1)$ ordered particle pairs
apart from at most $n$ omitted coincidences, and $2n^2$
mixed pairs in the denominator. The $a_s$ factors and the
residual powers of $w$ in passing to chordal distances also
cost $O(n\log n)$ since all selected coordinates are polynomially
bounded and each particle omits at most one coincident partner.
The truncated potential estimates in §3 apply with twice the
count bound. Mixed distances have the original half-grid
separation. This proves the convergence, including the
self-interactions, and every limiting density is bounded by
two.

To attain $\rho_2$, keep all sites through $3/4$ in scaled
coordinates and double a subset there with limiting density
$\rho_2-1$. Beyond $3/4$ take a subset with limiting density
$\rho_2$, possible by (C6). Here is one construction. For
a fixed subdivision of the compactified half-line into intervals
with $3/4$ a boundary, use in each interval the integer part of
$n$ times the desired mass, capped at the available count.
Weak convergence of $E$ and the domination just proved give
errors $o(n)$ for that subdivision. Use successive subdivisions
of mesh tending to zero in the compact metric, changing to each
only once the total relative error is small. Adjust $o(n)$
multiplicities to make the total exactly $n$, possible since
the available total is $2n$. The resulting empirical measures
converge weakly to $\rho_2$. This proves that (C8) has rate
$-\log(2)/4$. Finally $|\Delta_n(i)|\le\|\Delta_n\|_1
\le(n+1)\max_{|X|=1}|\Delta_n(X)|$ by coefficient extraction.
This proves (C1).
