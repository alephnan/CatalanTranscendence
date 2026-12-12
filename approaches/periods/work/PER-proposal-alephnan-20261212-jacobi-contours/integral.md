# Why the leading saddle survives finite combinations

We prove [(3)](proof.md). The integral has two conjugate
dominant singularities in its generating variable. A single
saddle approximation for each summand would leave open the
possibility that polynomial weights remove both singularities.
We test this by continuing a local integral until the coefficient
of $G$ and $\pi^2$ reappears as a residue.

## 1. Generating functions and paths

For $A\in\mathbb C[y]$, write $\bar A$ for coefficient conjugation,
and set
$$
 R=y-wV(y),\qquad
 H_A(t)=\tfrac12\left(\frac{A(t)}{t-i}+\frac{\bar A(t)}{t+i}\right).
$$
For small $w$ one has
$$
 \mathcal F_A(w)=\sum_{m\ge0}w^m\operatorname{Re}F(A P_m)
   =\sum_{s=i,-i}\int_1^s H_A(R)(\log R-\log s)\,dy.            \tag{11}
$$
In fact, conjugating the coefficients exchanges the two paths
for the conjugate integrals. Integrate by parts $m$ times using
the endpoint zeros of $V^m$, then sum the Taylor expansion
with increment $-wV(y)$. For the upper path the integrand as
a function of $R$ is regular at $i$, and the lower one is
regular at $-i$. This gives uniform convergence near $w=0$.

Write $A_j(n,y)=\sum_k n^k A_{jk}(y)$ and $D=w\,d/dw$.
The generating function of $L_n$ is
$$
          \sum_{j,k}D^k\left[w^{-j}\mathcal F_{A_{jk}}(w)\right]
                                                               \tag{12}
$$
with its finite negative powers removed.

Choose the upper path as $1\to z\to i$ with straight pieces,
and its conjugate for the lower path. This deformation is valid
in (11) near zero by holomorphy. For $\phi(y)=V(y)/y$ we have
$\phi'(z)=0$ and $\lambda=\phi(z)=V'(z)=3z^2-2z+1$. On each
piece $y=z+t(e-z)$ with $e=1,i$, $0\le t\le1$,
$$
    |\lambda|^2|y|^2-|V(y)|^2>\tfrac25 t^2\qquad(0<t\le1).
                                                               \tag{13}
$$
For reproducibility, take $z_0=(5786490531+6525757633i)10^{-10}$.
The negative real root is between $-0.657298106139$ and
$-0.657298106138$ by substitution. The cubic has only one
real root by its two stationary values. The root sum and
product give $|z-z_0|<2\cdot10^{-10}$.
At $z_0$ the coefficient of $t^2$ plus the negative parts
of the higher coefficients of the left side is greater than
$.403$ and $.915$ respectively, as checked with rational
arithmetic in [geometry()](replay.py). The error in coefficient
one-norm is below $.001$. Indeed each of the six linear factors
of $|V|^2$ has norm at most four and changes by at most
$4\cdot10^{-10}$, giving error at most
$6\cdot4^5\cdot4\cdot10^{-10}$. In the first term each
$\lambda$ factor has magnitude below six and changes by less
than $2\cdot10^{-9}$, and the two $y$ factors obey the previous
bounds. These estimates also give $1.052<|\lambda|<1.053$.
The true constant and linear terms in (13) vanish identically.

Put $c=1/\lambda$. For $|w|\le|c|$, away from
$(w,y)=(c,z),(\bar c,\bar z)$ on the paths, we have
$\operatorname{Re}(R/y)>0$. On the upper path this gives
$-\pi/2<\arg R<\pi$, excluding $-i$ and the log cut.
On the lower path it gives $-\pi<\arg R<\pi/2$. The removable
values cause no problem. Thus (11) extends across the whole
closed disk except possibly at $c,\bar c$.

## 2. Local branch

Near $w=c$ only a short piece of the upper path at $z$ needs
attention. Let $y_+,y_-$ be the two roots of $R=0$ tending to
$z$. They are analytic in $\sqrt{w-c}$ and exchange under a
turn about $c$, since the stationary point is simple and
$V(z)\ne0$. For $w=tc$, $t$ real tending to $1$ from below,
the roots lie on opposite sides of the oriented path. To see
this, put $a=-c\phi''(z)/2$. In the variable
$u=\sqrt a(y-z)$ the leading terms of $R/y$ are $1-t+t u^2$.
The two path rays satisfy $\operatorname{Re}u^2>0$ by the
strict quadratic estimate (13), and lie in opposite sectors
because $\operatorname{Re}((1-z)\overline{(i-z)})<0$.
The roots approach along the two imaginary directions.

Up to a single nonzero constant independent of $A$, the odd
part of (11) in $\sqrt{w-c}$ is
$$
              \Phi_A(w)=\int_{y_-}^{y_+} H_A(R)\,dy.           \tag{14}
$$
For clarity, take a local primitive $Q_y=H_A(R)$ holomorphic
in both variables near $(z,c)$. Integration by parts on the
short piece leaves analytic boundary terms and the integral
of $-Q R_y/R$. Deflect the path to one side of both roots.
The deflected integral is analytic and a single residue
$\pm2\pi i Q(y_\pm,w)$ is added. Taking the odd part gives
(14) times $\pm\pi i$ with a common orientation. This also
proves a convergent expansion in half-powers. The terms at
$\bar c$ are conjugate.

## 3. A noncancellation test at infinity

Suppose (12) has zero odd part. Then, as germs,
$$
               \sum_{j,k} D^k\left[w^{-j}\Phi_{A_{jk}}(w)\right]=0 .
                                                               \tag{15}
$$
Continue the roots and the integrals in (14) to a neighborhood
of infinity. The three roots of $R=0$ there are labeled by
their limits $1,i,-i$. We can arrange that our pair ends at
the labels $1,i$ in either order. Indeed the degree-three
rational map $y\mapsto y/V(y)$ has transitive continuation
on the three inverse branches, hence also on the three
unordered pairs by complementation. For transitivity, join
any two points of a regular fiber on the sphere avoiding the
preimages of the finitely many excluded values. Projection
of this path is a loop. We exclude also $0,\infty$ and all
collision values of $R=i,-i$. Along such paths the poles in
(14) are simple and disjoint from its endpoints. A partial
fraction integral continues as an algebraic part plus residues
times logs of endpoint differences.

For $s=1,i,-i$ let $C_{A,s}(w)$ be the sum of the residues
of $H_A(R)\,dy$ at the two possible poles tending to $s$,
one from each equation $R=i,-i$. These are meromorphic germs
in $1/w$ near infinity. Subtract the continuation of (15)
around infinity from itself. Dividing by a common nonzero
constant gives
$$
           \sum_{j,k}D^k\left[w^{-j}
            (C_{A_{jk},i}(w)-C_{A_{jk},1}(w))\right]=0.        \tag{16}
$$
In fact the root of $R=b$ near $s$, for $b=0,i,-i$, is
$s+(s-b)/(wV'(s))+O(w^{-2})$. Only differences at matching
labels vanish and all such differences have order one.
Therefore precisely their logarithms change by one common
turn. Earlier choices of logarithm contribute only terms
single-valued near infinity.

Now continue these residue germs to $w_0=1/\omega$. In $R=i$
one root is identically $i$, and the others solve
$$
                     1-w(y-1)(y+i)=0 .
$$
The constant root collides simply with one of the other two at
$w_0$, since $(y-1)(y+i)$ has derivative $3i-1$ there at
$y=i$. The other two are mutually distinct there. For $R=-i$
all roots are simple there, as follows by conjugating the
factorization. The quadratic discriminants $2i+4/w_0$ and
$-2i+4/w_0$ are nonzero and $w_0\ne1/\bar\omega$.
The residue at the constant root for $R=i$ is
$A(i)/(2(1-w\omega))$. That at its colliding partner has
opposite principal part, since their sum is an integral
around a fixed small circle divided by $2\pi i$. Thus near
$w_0$, with the same continuation for every $A$,
$$
 C_{A,i}-C_{A,1}
       =\frac{\eta A(i)}{2(1-w\omega)}+\text{a holomorphic germ},
                    \qquad \eta\in\{1,2\}.
$$
The second choice occurs if the pole from the label $1$
collides with the constant root. The factor $w^{-j}$ can be
replaced by $\omega^j$ in this principal part before applying
$D^k$. The largest $k$ with $\sum_j\omega^j A_{jk}(i)\ne0$
therefore gives a pole of order $k+1$ in (16). Such a $k$
exists exactly when $B\ne0$. This contradiction proves the
survival of a half-integer term for every family in the theorem.

## 4. From the branch to most coefficients

Let $\nu$ be the lowest half-integer (nonintegral) exponent
at $c$ in (12). It can be negative because of differentiation.
The local expansions give a constant $K\ne0$ with
$$
 L_n=n^{-\nu-1}|\lambda|^n
       \left(2\operatorname{Re}\big(K(\lambda/|\lambda|)^n\big)
                 +O(n^{-1})\right).
                                                               \tag{17}
$$
Here is a direct coefficient argument. Subtract finitely many
terms $(1-w/c)^{\nu+l}$ with the local coefficients and their
conjugate counterparts. On $|w|=|c|$ the remainder can be made
$C^m$ for any prescribed positive integer $m>\nu+2$ by taking
the first omitted exponent greater than $m$. Its coefficients
are $O(|c|^{-n}n^{-m})$ by integration by parts on the circle.
For exponent $\alpha$ in the finite sum the coefficient without
$c^{-n}$ has successive ratio $(n-\alpha)/(n+1)$. Multiplying
by $n^{\alpha+1}$ leaves successive ratio $1+O(n^{-2})$, so
the normalized coefficient tends to a nonzero limit with
relative error $O(1/n)$. This proves (17).

Finally $\xi=\lambda/\bar\lambda$ is algebraic and not a
root of unity. The cubic for $z$ is irreducible by the rational
root test. The value $\lambda=3z^2-2z+1$ is also of degree
three, since rationality would force $z$ to be of degree at
most two. Its real conjugate is greater than three and its
nonreal conjugates are distinct. An automorphism sending
$\lambda$ to the real one takes $\bar\lambda$ to a nonreal
one, so the image of $\xi$ has modulus greater than one.
For some constant $C>0$ this yields
$|\xi^h-1|\ge e^{-Ch}$ for all positive integers $h$.
Indeed clear a fixed integer denominator of $\xi$, take
the norm of the nonzero algebraic integer obtained after
raising to power $h$ and subtracting the denominator to
that power, and bound all other conjugates exponentially.

On a dyadic interval $(X/2,X]$, two indices where the leading
real part in (17) is below $X^{-1/2}$ in absolute value have
gap $h$ with $|\xi^h-1|=O(X^{-1/2})$, by squaring the unit
phases. Thus these indices are spaced by $\gg\log X$. At
all others (17) proves (3), including nonvanishing. Summing
the exceptional counts over dyadic intervals finishes the proof.
