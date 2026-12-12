# A single denominator for the simultaneous relations

Work with the concatenated short pairs of [the theorem](proof.md), $\delta=1/16$ and $\|V\|_\infty\le e^{418N}$. In this note assume the total length $M$ of the concatenated vector is $e^{o(N)}$ as $N\to\infty$. We give a common denominator for expressing all coordinates through a bounded number of chosen positions. We may assume $V\ne0$, since $V=0$ gives $U=0$ eventually by the real error.

## 1. Statement

Take one of the following two settings.

* Prefix only, $m=o(N)$, with all weights $w_i=1$, $\beta=50.54$, $\beta'=50.545$, $d_{\max}=9$, $D=D_m$, $s=s_m$ and $M_w=1$.
* Entire arrays, with $w_i=w[j(i)]$ from [the simultaneous estimate](weighted.md), $\beta=51.569$, $\beta'=51.5695$, $d_{\max}=202$, $D=D_{\max}$, $s=s_0$ and $M_w=D_{\max}2^{s_0+1}$.

In both settings $w_i\mid M_w$, $D\mid w_i U_i$ and $\nu(w_i(V_i-\theta U_i))\ge s$. Put $\Gamma=\operatorname{diag}(w_i)\mathbb Z^M$. For $\beta\le b\le\beta'$ let
$$
        W_b=\operatorname{span}_{\mathbb Q}
             \{x\in\Gamma:x^{\mathsf T}V=0,\ |x|_1\le e^{bN}\}.
$$
For all large $N$, $U,V\in W_b^\perp$ and $\dim W_b^\perp\le d_{\max}$ throughout. This follows from the same counts as [§3](proof.md) and [(W3)](weighted.md), using monotonicity for the dimension and $\beta'<\delta+\lim N^{-1}\log(D\,2^s)$ for the implication. In the prefix setting $W_b$ may contain additional normals beyond the cutoff $50.5$ in §3. The inclusions of [the two tensor spaces](tensors.md) in $\operatorname{Sym}^2(W_b^\perp)$ still hold by using $xe_j^{\mathsf T}+e_j x^{\mathsf T}$, since $2e^{\beta' N}\le e^{79.1N}$ eventually.

There exists $b$ in this interval such that, writing $d=\dim W_b^\perp$, the following holds. Choose any $d$ coordinate directions independent modulo $W_b$, with index set $I$. Put
$$
        C_I=418-(d-1)\beta+\sum_{i\in I}\frac{\log w_i}{N}.
$$
Then each of $U_j,V_j$ for $j\notin I$ is expressed by the same rational linear combination of $U_i,V_i$ respectively, $i\in I$. All combinations have a **single common positive denominator** and integer numerators bounded, along with that denominator, by
$$
                          M_w\,e^{(C_I+o(1))N}.                      \tag{H1}
$$
For prefix dimension $d=9$, this is $e^{(13.68+o(1))N}$. If $U,V$ are linearly independent, the estimate improves by replacing $C_I$ with
$$
           C_I+\beta-\delta-\frac{\log(D\,2^s)}N .                   \tag{H2}
$$

In the setting of entire arrays, the entropy bound (W4) applies with the same $a(t)$ since independence persists modulo $W_\beta$. At least nine independent prefix axes of labels $o(N)$ imply $d\le15$, and at least eight imply $d\le36$. Indeed the prefix contributions tend to $50.569$ each, and all others are bounded below asymptotically by $51.569-29.5-28.5\log2$. These are upper bounds on $d$. No lower bound on the number of independent prefix axes is assumed in (H1).

In this same setting every integral linear relation $x^{\mathsf T}V=0$ of norm $|x|_1\le e^{0.06N}$ holds on **every** element of $W_b^\perp$. Indeed $M_w x\in\Gamma$ and $0.06+\lim N^{-1}\log M_w=0.06+29.5+e_*<\beta$. In particular, if two of the concatenated blocks of $V$ are related by an integer matrix whose rows have norms $e^{o(N)}$, the same block relation holds on $W_b^\perp$. This observation requires the relation on the supplied blocks.

## 2. Finding a stable space and bounding its covolume

Partition $[\beta,\beta']$ into $d_{\max}+1$ equal intervals. At the endpoints of some interval $[b,b+\epsilon]$ the spans agree by the dimension bound. Fix such an interval and write $W=W_b$. We use rational spaces also for their real extensions. The number $\epsilon>0$ is bounded below independently of $N$.

Let $F$ be the matrix with the single row $V^{\mathsf T}$, or, for the improvement (H2), the two independent rows $U^{\mathsf T},V^{\mathsf T}$. Write $k$ for its row count. Set $L=\Gamma\cap\ker F$ and $L_W=\Gamma\cap W$. The projection of $L$ orthogonally to $W^\perp$ is a lattice of rank $d-k$ since the projection is rational and $W\subseteq\ker F$. Every nonzero vector of the projected lattice has Euclidean norm at least $e^{\beta N}$ for large $N$. Indeed if $y\in L$ has smaller nonzero projection, express its component in $W$ in a basis of defining generators of $W_b$. Subtract the combination with coefficients rounded to the nearest integers. This gives a vector of $\Gamma$ annihilating $V$ with nonzero projection and $\ell^1$ norm at most
$$
              \sqrt M\,e^{\beta N}+\tfrac12 M e^{bN}
                         <e^{(b+\epsilon)N},
$$
contradicting $W_b=W_{b+\epsilon}$. This step uses $\log M=o(N)$.

Denote Euclidean lattice covolume by $\det$. Disjoint open balls of radius $e^{\beta N}/2$ about projected lattice points give a lower bound $c_{d-k} e^{(d-k)\beta N}$ for its covolume, with $c_{d-k}>0$ depending only on the bounded rank and $c_0=1$. Orthogonal projection multiplies the kernel and image covolumes to give the original lattice covolume, by using a basis of the kernel followed by lifts of an image basis. Thus
$$
    \det L_W\le c_{d-k}^{-1} e^{-(d-k)\beta N}\det L,\qquad
    \det L=\frac{\sqrt{\det(FF^{\mathsf T})}}{[\mathbb Z^k:F\Gamma]}
                         \prod_{i=1}^M w_i.                           \tag{H3}
$$
The second identity follows by projecting $\Gamma$ orthogonally to $(\ker F)^\perp$, where the volume multiplier of $F$ is $\sqrt{\det(FF^{\mathsf T})}$.

For $k=1$, the numerator is at most $\sqrt M e^{418N}$ and the index is at least one. For $k=2$, the numerator is $\|U\wedge V\|_2=\|U\wedge(V-GU)\|_2\ll M e^{(418-\delta)N}$. The index is the gcd of the two-column minors of $F\operatorname{diag}(w_i)$ by Smith reduction. Each minor is divisible by $D$ and has dyadic valuation at least $s$ by subtracting $\theta$ times the first row from the second over $\mathbb Q_2$. Thus the index is at least $D2^s$.

## 3. The common coordinates

Take a basis of $L_W$ as the rows of $Y$ and divide its $i$-th column by $w_i$, obtaining the integer matrix $Z$. For any $d$-element set $I$, let $D_I$ be the determinant of $Z$ on the complementary columns. By the Gram determinant formula for $Y$ and (H3),
$$
       |D_I|\le\frac{\det L_W}{\prod_{i\notin I}w_i}
                     \le e^{(C_I+o(1))N},
$$
with the replacement (H2) available as stated. The errors are uniform over the choices at that index, bounded using $\log M$ and the fixed rank bound.

Independence of the chosen directions modulo $W$ means exactly $D_I\ne0$. Indeed a vector of $W$ supported on $I$ would be a row combination zero on the complementary columns. Both vectors with entries $w_iU_i$ and $w_iV_i$ lie in the kernel of $Z$. Cramer's rule expresses the remaining scaled entries through positions in $I$, with denominator $D_I$ and numerators given up to sign by $D_{I-i+j}$ when solving position $j\notin I$ using position $i\in I$. Here $I-i+j$ replaces $i$ by $j$. For the unscaled entries use common denominator $M_w|D_I|$. The corresponding absolute numerator is
$$
             |D_{I-i+j}|\,M_w w_i/w_j\le M_w e^{(C_I+o(1))N}
$$
since the change in $C_I$ is $\log(w_j/w_i)/N$. These are integers because $w_j\mid M_w$. This proves (H1) jointly for all positions and both vectors.
