# Recovering the parameter and the forced solution

Use [the initial germs](proof.md#rate-check-and-theorem). This step treats $\theta$ as an algebraic Puiseux germ with **complex** coefficients. A meromorphic template for $T$ need not a priori carry that parameter. We compare the two systems that would result from different branches.

## The signed equation

For $v=\sqrt{1-t}$, initially positive, set $C=F(1-t)$, $\kappa=\pi^2/16$,
$$
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2,\qquad
 H=h(v)=\kappa F(v^2)-\frac v4\sum_{j\ge0}e_jv^{2j}.
$$
The recursions give
$$
 \mathcal L E=\mathcal L C=0,\qquad \mathcal L H=-1/(16v),\qquad
 \mathcal L=\frac d{dt}t(1-t)\frac d{dt}-\frac14.
$$
To identify $H$ at $t=0$, use $\sqrt{e_j}=\int_0^1(1-y^2)^j\,dy$ by integration by parts. Square and sum geometrically. In one integral set $y=\cos u$ and integrate the other by arctangent. Using the binomial integral for $F$ yields
$$
 h(v)=\tfrac14\int_0^{\pi/2}
       \frac{\arccos(v\sin u)}{\sqrt{1-v^2\sin^2u}}\,du
                 \qquad(0<v<1).
$$
The quotient is bounded by $\pi/2$ by concavity of sine. The limiting integral at $v=1$ is $\tfrac14\int_0^{\pi/2}u/\sin u\,du=g$, by parts using $\log\tan(u/2)$ and $-\int_0^1\log y/(1+y^2)\,dy=G$. There is an analytic particular solution $V$ with $V(0)=0$ by the regular recurrence. The second homogeneous solution has a logarithm there, so boundedness gives $H=gE+V$.

For $S=(E,iC)^{\mathsf t}$ the simple positive loops at $t=0,1$ from the positive interval have matrices
$$
 M_0=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
 M_1=\begin{pmatrix}1&-2\\0&1\end{pmatrix}
$$
by the opposite Gauss logarithms ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10)). On the $v$-sphere punctured at $0,\pm1,\infty$ the loops at $+1,0$ act by $M_0,M_1^2$ and fix $H$. A path to $-1$ through a half-turn near zero gives $H=2\kappa C-h(-v)$, with the second term regular at $-1$. The loop there moves $H$ by a nonzero homogeneous solution.

At $v=\infty$ take $s=1/v$, $\Theta=s\,d/ds$. Then
$$
             \mathcal L=-\tfrac14(1-\Theta)^2+\tfrac14 s^2\Theta^2,
             \qquad \mathcal L H=-s/16.                              \tag{P1}
$$
No formal Puiseux series satisfies this equation over an algebraically closed field of characteristic zero. The lowest exponent cannot be below one and the indicial factor vanishes at one. Over $\mathbb C$ the leading squared-log term is $s(\log s)^2/8$. Indeed the homogeneous series is $s$ times a unit and reduction of order integrates Laurent series twice, so at most two logarithms occur. Substitution at exponent one gives the coefficient. In particular the second difference under a local loop is nonzero. At $0,\pm1$ on the signed sphere that difference is zero, by the regular and single-log expressions above.

## Comparing two parameters

Suppose $\theta_1,\theta_2$ are nonconstant algebraic functions over $\mathbb C(x)$, $t_j=16\theta_j=1-v_j^2$, and $H_j$ solve the signed equations in $t_j$ with arbitrary homogeneous additions. We claim
$$
 \operatorname{trdeg}_{\mathbb C(x)}
           \mathbb C(x,H_1,H_1',H_2,H_2')<4\quad\Longrightarrow\quad
                     \theta_1=\theta_2 .                             \tag{P2}
$$
Here primes are derivatives in $x$. Work on a connected compact surface carrying the functions $x,v_j$ and $w_j=\sqrt{t_j}$. Remove all preimages of $0,1,\infty$ in the two $t_j$. Use the reference solutions above at a base point by chosen paths in each factor.

The monodromy on $(S,H)^{\mathsf t}$ for one factor has Zariski closure
$$
 \mathscr G=\left\{
  \begin{pmatrix}M&0\\b&1\end{pmatrix}:
  M\in\mathrm{SL}_2(\mathbb C),\ b\in\mathbb C^{1\times 2}\right\}.
$$
Indeed powers of the two loops fixing $H$ generate the two elementary subgroups in the closure. Removing the homogeneous part of the third loop gives a nonzero translation whose conjugates supply all translations. This works after any finite algebraic base change, since positive powers of these based loops lift. Changing a particular solution by a homogeneous addition conjugates the group to itself.

The closure of the paired monodromy projects onto both copies of $\mathscr G$. For instance, lift sufficiently high powers of each cusp loop along paths avoiding the finitely many extra critical values. Both components are then unipotent or identity, so all complex powers of the paired matrix belong to the closure by polynomial dependence on the exponent. This gives the same projected generators. A nontrivial projection kernel would contain all translations in the other factor. Indeed it is normal there, and a nonidentity homogeneous part has nonzero commutator with some translation. Such independent translations and surjectivity on the first factor allow both solution values and derivatives to vary freely at a common ordinary unramified point, since both homogeneous Wronskians are nonzero. Any polynomial relation persists on the orbit by continuation and Zariski closure. Varying the ordinary point forces the coefficients of the relation to vanish. This contradicts the hypothesis of (P2).

Thus the closure is the graph of an isomorphism. The translation groups correspond because each is the unique minimal nontrivial normal subgroup. The graph on translations is linear over $\mathbb C$ by addition and Zariski closure of integer multiples. Write this comparison as $b_2=b_1U$ on translations, $U\in\mathrm{GL}_2(\mathbb C)$. Conjugating translations shows that corresponding homogeneous matrices satisfy $M_2=U^{-1}M_1U$ (subscripts now indicate systems). Changing the second particular solution by a homogeneous addition makes the two lifts of $-I$ with zero translation correspond, since $-I-I$ is invertible. Their centralizers are the homogeneous groups, so $b_2=b_1U$ holds on all corresponding pairs in these bases.

### The marked cusp

The system singularities coincide on the common surface since precisely those points have nonidentity local homogeneous monodromy. The homogeneous matrix of a positive local loop above a cusp is
$$
 M=I+4eJu^{\mathsf t}u,\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
Here $u$ is a primitive integer row, determined up to sign, and $2e$ is the local degree of $t$. The latter is even by adjoining both square roots. Squaring the two generators and the inverse of their product gives $u=(1,0),(0,1),(1,\pm1)$ respectively. Paths conjugate by integral determinant-one matrices congruent to $I$ modulo 2. In particular the rows above infinity have both entries odd.

Every primitive row with two odd entries occurs up to sign. In the $t$-plane the two generators add even multiples of one coordinate to the other. Reduce the larger absolute value by subtracting the nearest even multiple of the smaller. Equality of the new absolute values forces both to be one by primitivity, and either sign can then be changed. Each path to infinity lifts from the base point after avoiding the finitely many extra critical values, with the endpoint allowed to vary.

The lower left row of the squared matrix difference from the identity is $D_*=b(M-I)$. By (P1) it marks exactly the points over infinity. At such a point $D_*=\delta_*e^2u$ with $|\delta_*|$ a common positive constant. Indeed the signed $v$-sphere has a single pole $v=\infty$ with $t$ of local degree two. On its simple loop $D_*$ is a nonzero multiple of the primitive row. Path conjugation preserves the primitive normalization since the homogeneous matrices are unimodular. An added homogeneous solution contributes zero to $D_*$ and taking the $e$th power of a unipotent with cube-zero difference multiplies its second difference by $e^2$.

The matrix $U$ sends the first system's marked row lines to the second's. Three distinct rational lines with rational images imply $U=c_0 B$ with $B\in\mathrm{GL}_2(\mathbb Q)$ by projective uniqueness. At a marked point write $u_1B=\pm\lambda u_2$ with $\lambda>0$. From $B^{-1}J=JB^{\mathsf t}/\det B$ and $D_{*,2}=D_{*,1}U$,
$$
             e_2/e_1=\lambda^2/\det B,\qquad
             (e_2/e_1)^2=|c_0|\lambda.
$$
Thus $\det B>0$ and $\lambda^3=|c_0|(\det B)^2$ is constant. The matrix $B_*=B/\lambda$ permutes all primitive rows of two odd entries. It and its inverse are integral by taking differences of images of $(1,1),(1,3),(3,1)$, all even in both positions. So $B_*\in\mathrm{SL}_2(\mathbb Z)$ and modulo 2 it is the identity or the transposition.

### Recovering the Legendre variable

The ratio $\tau(t)=iF(1-t)/F(t)$ is an inverse to the universal Legendre covering by the upper half-plane ([Calegari, Dimitrov and Tang, Example 5.1.12](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=44)). On the universal cover of the punctured common surface, the second-to-first ratios for $B_*^{-1}S_1$ and $S_2$ are half-plane maps with identical projective monodromy.

They coincide. In disk coordinates $j,k$ the common monodromy preserves the nonnegative function
$$
        \log\frac{|1-\overline j k|^2}{(1-|j|^2)(1-|k|^2)}.
$$
It is subharmonic by differentiation, since the cross term is bounded in modulus by twice the product of the two hyperbolic derivatives using $|1-\overline j k|^2\ge(1-|j|^2)(1-|k|^2)$. At any common puncture move the parabolic to translation by $c>0$. Both half-plane maps have form $(c/2\pi i)\log s+O(1)$ in a local parameter $s$. Their exponentials with multiplier $2\pi i/c$ are bounded with winding one, so extend with simple zeros. Hence the displayed function tends to zero at every puncture. By the maximum principle on the compact surface it vanishes everywhere.

The matrices congruent to $I$ modulo 2 in $\mathrm{SL}_2(\mathbb Z)$ are generated by the two elementary monodromies and $-I$. Use nearest-even-multiple reduction of the first column with opposite parities, then clear the remaining even off-diagonal entry. Thus $B_*^{-1}$ acts either by deck transformations or by these and $\tau\mapsto-1/\tau$, which exchanges $t$ and $1-t$. We obtain $t_2=t_1$ or $t_2=1-t_1$.

The second alternative gives independent forcings $1/v_1$ and $\pm1/w_1$. On the conic $w^2+v^2=1$ both $h(v)$ and $h(w)$ are fixed by the regular loops at $v=1,w=1$. Their homogeneous parts are opposite elementary matrices. The loops at $v=-1,w=-1$ move one particular solution at a time, the other being regular at its own zero argument. Thus the two independent translation groups act also after finite algebraic base change. As above this contradicts dependence of the two pairs. This proves (P2).

## Differential fields

Write $\mathcal A=A(\theta)$ and take $v=\sqrt{1-16\theta}$. The twisted solution $Y=Y_0(\theta)=vH$ satisfies an equation over $k=\mathbb C(x,\theta)$ since $v'/v$ and the twisted forcing belong to $k$. For $z=t/16$ the equation is
$$
 z(1-16z)^2Y_0''+(1-16z)^2Y_0'+4Y_0=-(1-16z).
$$
Let $\mathscr P$ adjoin to $F_*=k(Y,Y')$ the two homogeneous solutions $vS$ and their derivatives. It is a Picard–Vessiot field for the linear system obtained by adjoining a constant component one. Its group is $\mathscr G$. The homogeneous Wronskian belongs to $k$ by Abel's identity and the previous monodromy computation after adjoining $v$ gives the full subgroup. Its action varies the value-derivative pair of $Y$ freely and the two homogeneous columns subject only to the determinant. The ordinary-point orbit argument therefore proves that $\mathscr P$ is purely transcendental over $F_*$ by eliminating one homogeneous entry, and that $Y,Y',\mathcal A,\mathcal A'$ are algebraically independent over $k$.

Suppose $T$ is transcendental over $\mathbb C(x)$ and algebraic over $F_*$. The subgroup fixing $Y$ is the homogeneous $\mathrm{SL}_2$, maximal since adding any nonzero translation generates all. By [Singer, Theorem 1.3.9](https://singer.math.ncsu.edu/papers/LMSlectures.pdf#page=13) any element of $F_*\setminus k$ thus generates $F_*$ differentially over $k$. The monic minimal polynomial of $T$ over $F_*$ stays irreducible over $\mathscr P$ and some coefficient lies outside $k$. For $D_*=k\langle T\rangle$ the extension $\mathscr P D_*/D_*$ is Picard–Vessiot for the same system. All fields can be realized in meromorphic germs at a nearby ordinary point, so constants remain $\mathbb C$. Every differential automorphism over $D_*$ preserves $\mathscr P$ and fixes the minimal polynomial's coefficients by uniqueness. It therefore fixes $Y$, giving $Y\in D_*$ by the same correspondence. Angle brackets adjoin all derivatives.

The given Taylor series $T$ is convergent near zero by local inversion of the distinguished template. Transport $Y$ to a conjugate $\theta_2$ of $\theta$ over $\mathbb C(x)\langle T\rangle$. The derivation extends uniquely across algebraic extensions. On dividing the two solutions by the respective $v_j$ we have the signed equations, and $T$ is algebraic over each value-derivative pair together with algebraic functions. Since $T$ is transcendental, the joint transcendence degree of the pairs is at most three. By (P2) the conjugates of $\theta$ are all equal. Thus $\theta$ and $Y$ belong to $\mathbb C(x)\langle T\rangle$.

In particular $\theta$ is meromorphic at zero and hence Taylor since its order is positive. For every automorphism of $\mathbb C/K$ the coefficientwise conjugate of $\theta$ is again a convergent algebraic germ. The conjugate of $Y$ is $Y_0$ of that germ by its $K$-coefficient expansion. The same argument with the common $T$ gives equality of the two parameters by (P2). Thus $\theta\in xK[[x]]$. Finally both rational differential expressions descend to $K$ by cross multiplying and solving the linear system on their finitely many monomials in the $K$-series. A kernel basis over $K$ gives a solution with nonzero denominator since one exists over $\mathbb C$. Consequently
$$
                        \theta,Y\in K(x)\langle T\rangle.            \tag{P3}
$$
These expressions are meromorphic under every local template since differentiation in $x$ becomes $(1/\phi_\lambda')d/d\xi$.
