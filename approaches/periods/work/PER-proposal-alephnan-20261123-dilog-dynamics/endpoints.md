# What a functional identity can say at the Catalan endpoint

Use $T,A_j,B_j,W_j$ from the [rank theorem](proof.md). A rank defect gives a functional identity up to logarithms and a complex integration constant. The following test controls what happens when the same identity is evaluated at two points. It also works at poles of rational arguments.

Define $\mathcal E=i\mathbb R\cup\{\infty,1,-1\}$ and put $\sigma(1)=1$, $\sigma(-1)=-1$ and $\sigma(w)=0$ on the imaginary axis and at infinity.

**Theorem 3 (signed endpoint count).** Let $x,y\in\mathbb P^1(\mathbb C)$ and let $R_1,\ldots,R_s$ be nonconstant rational functions with every $R_j(x),R_j(y)\in\mathcal E$. Then

$$
 \sum_{j=1}^{s}c_jW_j=0
 \quad\Longrightarrow\quad
 \sum_{j=1}^{s}c_j\{\sigma(R_j(y))-\sigma(R_j(x))\}=0
 \qquad(c_j\in\mathbb C).
 \tag{2}
$$

Equivalently, appending the row of differences of signs to the integer matrix $[W_j]$ preserves its rank. This gives an exact test before computing any dilogarithm values.

In particular take the finite alphabet $\{0,i,-i,1,-1\}$. The canonical endpoint values of $T$ are $0,i\pi^2/8,-i\pi^2/8,G,-G$, respectively, by the absolutely convergent series and the odd part of the Basel sum. Any constant-coefficient logarithmic reduction furnished by (1) has **zero net coefficient of $G$** between two such endpoints. This statement covers arbitrarily many rational arguments and any degrees. It concerns this particular two-endpoint elimination of the integration constant. The version with $\infty$ or arbitrary purely imaginary arguments is about the continuous regulator below; it requires no finite value of $T$ there.

## Proof

Use the single-valued Bloch–Wigner dilogarithm $D$. It extends continuously to the sphere, vanishes on the real line and at infinity, and obeys $D(\bar w)=-D(w)$. On a local branch away from $0,1,\infty$ its definition and differential are

$$
 D(w)=\operatorname{Im}\operatorname{Li}_2(w)+\log|w|\arg(1-w),\qquad
 dD(w)=\log|w|\,d\arg(1-w)-\log|1-w|\,d\arg w .
$$

The differential follows from $d\operatorname{Li}_2(w)=-\log(1-w)d\log w$. The added term cancels the monodromy of the imaginary part. The global extension and its symmetries are classical. [Zagier, *The Dilogarithm Function*, I §3 and II §1](https://www.maths.dur.ac.uk/users/herbert.gangl/zagier_dilog.pdf)

Put $V(w)=D(iw)-D(-iw)$. On the ordinary locus the two terms give

$$
 dV(R)=\log|B_R|\,d\arg A_R-\log|A_R|\,d\arg B_R. \tag{3}
$$

Factor $A_R=\alpha\prod_p(z-p)^{a(p)}$ and $B_R=\beta\prod_p(z-p)^{b(p)}$ over the finite points. In $\sum c_jdV(R_j)$ the coefficient of $\log|z-p|\,d\arg(z-q)$ is $-\sum c_jW_j(p,q)$. It vanishes by hypothesis. The factors $\alpha,\beta$ can still contribute $\sum_q \gamma_q\,d\arg(z-q)$, with constant $\gamma_q$. Integrating around a small positive circle about each finite $q$ gives $2\pi\gamma_q=0$, since the differentiated sum is globally single-valued. This step removes the contribution of constant factors which the divisors alone do not record.

Hence $\sum c_jV(R_j)$ is constant on the connected punctured sphere, and continuity extends the constancy to both endpoints. For $w\in i\mathbb R\cup\{\infty\}$ both dilogarithm arguments are real or infinite, so $V(w)=0$. At $w=1$, $|i|=1$ and the imaginary part of the series for $\operatorname{Li}_2(i)$ is $G$, so $V(1)=2G$ and $V(-1)=-2G$. Subtract the two constant values. The first alternating pair in the defining series gives $G\ge1-1/9>0$, so division by $2G$ proves (2). Finite-dimensional linear algebra yields the equivalent row test. The argument makes no arithmetic hypothesis on $G$.

## A mixed-argument identity that survives the rank test

Let $\omega=\exp(2\pi i/3)$. There is a genuine identity of germs

$$
 3\{T(z)+T(\omega z)+T(\omega^2 z)\}+T(z^3)=0. \tag{4}
$$

In the disk, summing the three series retains precisely powers divisible by $3$. For an odd exponent $3m$, $\chi_{-4}(3m)=-\chi_{-4}(m)$ and $(3m)^2=9m^2$. This gives (4) with integration constant zero. The three linear arguments have disjoint inverse images of $i,-i$. Their columns are independent. For $z^3$ the order at $0$ is $3$ and its signed $i,-i$ fibers are the negatives of the sum of the three signed fibers, giving the kernel vector $(3,3,3,1)$. Thus this four-function family has rank three even though $T(z)$ and $T(z^3)$ alone are independent. Absolute convergence also proves

$$
 T(\omega)+T(\bar\omega)=-4G/3 .
$$

Here $\omega,\bar\omega$ at $z=1$ are outside $\mathcal E$ and supply two unevaluated terms.

**First remaining obligation.** For a proposed identity escaping (2), determine a value outside $\mathcal E$ by an arithmetic result independent of the proposed identity, with the relevant coefficients and branch constants controlled. In (4) this would require independent information on $T(\omega)+T(\bar\omega)$. Recovering its value as a rational multiple of $G$ from the same cubic distribution leaves the original question intact. The signed count does not bound $|P(G)|$, exclude a numerical algebraic degree or determine the arithmetic nature of any such outside value.
