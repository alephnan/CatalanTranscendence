# Uniform signed asymptotics for bounded deletions

Keep the notation of the [pencil](proof.md) and the
[energy computation](energy.md). For $R\subset I$, $S\subset J$
with $|R|=|S|$ write
$$
        \Delta_{R,S}=\det H_{I\setminus R,J\setminus S}(G).
$$
Positions are kept in increasing order. The number of deletions
will be bounded by any fixed integer. Write $x_i=-i/n$ and
$y_j=-j/n$, and put
$$
      A(x)=U(x)-V(x)/2,\qquad B_1(y)=U(y)+V(y)/2.
$$

**Lemma 2.** Uniformly for such $R,S$ the determinant has the
following sign for all large $n$,
$$
   \operatorname{sgn}\Delta_{R,S}
     =(-1)^{\sum_{i\in I\setminus R,\,i<0}|i|
              +\sum_{j\in J\setminus S,\,j<0}|j|}.                  \tag{10}
$$
Its absolute log divided by $n^2$ tends to $-D$. More precisely,
$$
 \frac1n\log\left|
       \frac{\Delta_{R,S}}{\Delta_{\varnothing,\varnothing}}\right|
 =\sum_{i\in R} A(x_i)+\sum_{j\in S} B_1(y_j)+o(1).                 \tag{11}
$$
The ratio needs a finer estimate than subtracting the two
limits on scale $n^2$.

## 1. Positive weights

Let $I_0=I\setminus R$, $J_0=J\setminus S$, $m=|I_0|$
and let $\mathcal X,\mathcal Y$ be the two associated node lists.
The available particle sites are $t_\ell=(\ell+1/2)/n$,
$\ell=0,1,\ldots$. A configuration $Z$ is a set of $m$ such
sites. For a list $L$, write $V_d(L)=\prod_{u<v,\ u,v\in L}d(u,v)$,
using the chordal distance of the energy note. Set
$$
 \begin{aligned}
 p_\ell&=\frac{1}{2n^2c_\ell w(t_\ell)^2},\\
 W_{\mathcal X,\mathcal Y}(Z)
 &=\frac{V_d(\mathcal X)V_d(\mathcal Y)V_d(Z)^2}
         {\displaystyle\prod_{z\in Z}
           \left(\prod_{x\in\mathcal X}d(z,x)
                    \prod_{y\in\mathcal Y}d(z,y)\right)}
     \prod_{t_\ell\in Z}p_\ell
     \prod_{x\in\mathcal X}w(x)^{-1}
     \prod_{y\in\mathcal Y}w(y)^{-1}.
 \end{aligned}                                                       \tag{12}
$$
Let $\mathcal Z_{\mathcal X,\mathcal Y}$ be the sum of these
positive weights. By (8), Cauchy–Binet and the Cauchy determinant
formula, $\Delta_{R,S}$ is the same sum with each term given
the sign of
$$
     \prod_{z\in Z}
       \left(\prod_{x\in\mathcal X}(z-x)
                   \prod_{y\in\mathcal Y}(z-y)\right).              \tag{13}
$$
Indeed the two node Vandermondes have the same orientation.
Replacing ordinary distances by chordal distances in the
absolute terms leaves exactly the displayed $w$ factors.
One can first truncate the series to finitely many sites.
All sums are absolutely convergent by expansion of the two
finite determinants into permutations and the absolute entry
sums. Also $\sum p_\ell$ is bounded by a power of $n$ since
$c_\ell^{-1}=O(\sqrt{\ell+1})$ and $w(t_\ell)^2=1+t_\ell^2$.
On every fixed compact interval of sites,
$|\log p_\ell|=O(\log n)$ uniformly.

## 2. Concentration at the unique density

Use empirical measures with weight $1/n$ per point, including
after deletions. The node lists converge weakly to $\mu,\mu'$.
Probabilities on the configurations refer here to (12)
divided by $\mathcal Z_{\mathcal X,\mathcal Y}$. We claim
$$
 \begin{aligned}
 \log\mathcal Z_{\mathcal X,\mathcal Y}&=(-D+o(1))n^2,\\
 \Pr\{n^{-1}\textstyle\sum_{z\in Z}\delta_z\notin\mathcal N\}
    &\le \exp(-c_{\mathcal N} n^2)                                  \tag{14}
 \end{aligned}
$$
for every fixed weak neighborhood $\mathcal N$ of $\rho_*$
and some $c_{\mathcal N}>0$, for all sufficiently large $n$.
We use the weak topology of measures on the compactified line.

Here is a truncation detail used also below. For a list
of spacing at least $1/n$ and a moving evaluation point in
a fixed compact interval, omit any coincident point and
suppose the remaining distances are at least $1/(2n)$.
For large $T$ the number with $d<e^{-T}$ is
$O(ne^{-T}+1)$, and zero for $T>\log n+O(1)$.
Indeed such points are in a fixed compact interval where
the metrics are comparable. Integrating this count shows
that replacing $\log d$ by $\max(\log d,-T)$ changes
the potential with masses $1/n$ by
$O(e^{-T}+\log(n+2)/n)$. The omitted point in a truncated
sum would add $O(T/n)$. Thus potentials at these moving
points converge to the limiting potential whenever the
empirical measures converge to a measure with bounded local
density. The statement is uniform on a fixed compact set
of evaluation points satisfying the separation condition,
by subsequences and continuity of the truncated kernel.

For any sequence of configurations, take a weakly convergent
subsequence with limit $\rho$ of mass one. The spacing bounds
the density on finite intervals by one. In the logarithm of
the distance quotient in (12), divided by $n^2$, the mixed
terms converge by the preceding truncation argument at the
nodes. Node self-interactions converge the same way. For
particle self-interaction, truncation gives an upper estimate
even for unbounded sites, with the diagonal correction
$O(T/n)$ for fixed $T$. Then $T\to\infty$ gives limsup
at most $B(\rho)$ of (E1) for the whole quotient. This
includes $\rho$ with an atom at infinity. Summing weights
costs at most $(\sum p_\ell)^m$ times the supremum of the
distance quotient. By uniqueness in (E1) the supremum
restricted to configurations outside $\mathcal N$ loses a
strict amount on scale $n^2$. Otherwise a subsequence outside
an open neighborhood would limit to a second maximizer.

For the matching lower estimate, first truncate $\rho_*$
at a fixed $M>b$ and spread the remaining mass uniformly
on $[M,M+1]$. These compact densities are at most one and
their energies in (E1) tend to that of $\rho_*$. Indeed
the discarded tail has mass $O(M^{-1/2})$ and log moment
$O(M^{-1/2}\log M)$ by (E2), with the same bounds for
the replacement. For ordinary distances below one, integration
of the absolute log against any of the bounded densities
is uniformly bounded. For larger distances the log moments
bound all terms involving either tail. The mixed node terms
satisfy the same estimates. For a fixed such density take its
$m$ quantiles at $(j+1/2)/m$, $0\le j<m$. They have spacing
at least $1/m\ge1/n$. Replace each $x$ by
$(\lfloor nx\rfloor+1/2)/n$. The sites are distinct and
remain separated from all nodes. The empirical measures
converge to the chosen density, and compact truncation now
gives convergence in every term of the log distance quotient.
The other factors cost only $O(n\log n)$ in log. Sending
$M$ to infinity proves (14). All arguments allow arbitrary
sequences of bounded deletions, proving uniformity.

## 3. Filling every site that affects the sign

Fix a closed interval $F\subset(b,\infty)$ of positive length,
for example $[1,2]$. The strict inequalities $0<f<1$ in (E2)
mean that sufficiently close to $\rho_*$ in the weak topology,
there are both occupied and unoccupied sites of $F$ for all
large $n$. The count follows by continuity of the interval
mass at the limiting measure and the grid spacing.

Suppose $Z$ misses some site $s<1/2$ and take an occupied
$t\in F$. Replace $t$ by $s$ to form $\widehat Z$.
For configurations converging weakly to $\rho_*$, (12)
and the truncation estimate in §2 give, uniformly in the sites,
$$
 \frac1n\log\frac{W_{\mathcal X,\mathcal Y}(\widehat Z)}
                      {W_{\mathcal X,\mathcal Y}(Z)}
    =2(U(s)-U(t))+o(1)>0.02                                         \tag{15}
$$
eventually. In detail, the changed particle Vandermonde
gives twice the chordal potential difference for the particles
other than $t$. The changed node denominators subtract twice
the corresponding difference for $\nu$. Their combination
uses the mass-zero measure $\xi$ and the constants relating
the chordal and ordinary potentials cancel. The $p_\ell$
terms have negligible log divided by $n$. Finally (E5)
gives a strict gap. By contradiction along sequences converging
to $\rho_*$, a fixed weak neighborhood suffices for (15)
at all large $n$.

For every configuration in this neighborhood missing at least
one such site, choose the first missing $s$ and the first available
occupied $t\in F$. Each image has at most $O(n^2)$ preimages,
by specifying the two sites. The probability of a missing
site is therefore exponentially small in $n$, using (14) for
the complement of the neighborhood. With every $s<1/2$ filled,
a label $-j<0$ changes the sign of exactly $j$ factors in
(13). The signed determinant consequently equals the sign
in (10) times $\mathcal Z_{\mathcal X,\mathcal Y}$
times $1+O(e^{-c n})$ for some $c>0$. This proves (10) and
the absolute log limit. With no deletions the exponent in (10)
is $1+\cdots+2a=a(2a+1)$, proving (4).

## 4. The cost of one further deletion

Remove $x\in\mathcal X$ and $y\in\mathcal Y$ from the lists,
giving $\mathcal X',\mathcal Y'$. For a configuration $Y$
of $m-1$ particles and any unoccupied site $t\in F$, the exact
ratio for adding the nodes and particle is
$$
 \frac{W_{\mathcal X,\mathcal Y}(Y\cup\{t\})}
      {W_{\mathcal X',\mathcal Y'}(Y)}
 =
 \frac{p_{\ell(t)}}{w(x)w(y)}
 \frac{\displaystyle
   \prod_{p\in\mathcal X'}d(x,p)
   \prod_{q\in\mathcal Y'}d(y,q)
   \prod_{z\in Y}d(t,z)^2}
 {\displaystyle
   \prod_{p\in\mathcal X}d(t,p)
   \prod_{q\in\mathcal Y}d(t,q)
   \prod_{z\in Y}d(x,z)d(y,z)} .                                    \tag{16}
$$
Here $t=t_{\ell(t)}$. With convergence of the empirical
measures to $\rho_*$ the log ratio divided by $n$ equals
$$
 2U(t)-A(x)-B_1(y)+o(1)=-A(x)-B_1(y)+o(1).
$$
Indeed the three potentials use $2(\rho_*-\nu)$,
$\mu-\rho_*$ and $\mu'-\rho_*$ respectively. The chordal
constants cancel because these measures sum to zero. All
evaluation points are in compact intervals and §2 applies
uniformly.

For any fixed positive tolerance the ratio estimate holds on
a fixed sufficiently small neighborhood at all large $n$,
whether the larger or smaller configuration is in it. The two
empirical measures differ by $1/n$ at a single site. To bound
the ratio of the two sums from below, take smaller configurations
in the neighborhood and insert their first empty site in $F$.
Each image has $O(n)$ preimages. To bound the ratio from above,
take larger configurations in the neighborhood and remove
their first occupied site in $F$, again with $O(n)$ preimages.
By (14) each restricted sum is $1-o(1)$ times its own total,
so no comparison of exceptional sets between the two ensembles
is needed. Letting the tolerance decrease to zero proves the
same log ratio estimate for the sums. Section 3 transfers it
to the absolute determinants, and telescoping a bounded
number of deletions gives (11).
