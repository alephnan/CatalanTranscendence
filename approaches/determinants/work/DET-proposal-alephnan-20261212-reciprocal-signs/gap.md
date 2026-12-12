# An integral gap estimate and the column bounds

Use the notation of [the moment calculation](moments.md), and extend $\nu$ to vectors, polynomials and integral power series by the minimum coefficient valuation.

## 1. A primitive gap estimate

Let $D\ge1$ and $\ell\ge2$ be integers, $W(t)=(1-2t)^w(1+2t)^k$ with $w,k$ nonnegative integers. Assume $D+\ell+w+k+\deg F\le cN$ for a fixed $c$, where $F$ is any nonzero polynomial over $\mathbb Q_2$. Then
$$
 \nu F\ \ge\
 \min\left\{\min_{D\le j<D+\ell}\nu[t^j] WH_2F,\
             \min_{j\ge\ell-1}\nu[t^j] F\right\}
     -O_c(\log(N+2)).                                                \tag{G1}
$$
Empty minima are $+\infty$. The bound also applies to zero $F$ with the extended valuation convention.

**Proof.** Divide by $2^{\nu F}$, so $F$ is integral and primitive. Suppose the two minima on the right are at least an integer $T>3+\log_2(4cN+4)$. Write
$$
 d=1-4t^2,\qquad P=[WH_2 F]_{<D},\qquad R=dW'/W+4t.
$$
Here $R$ is an integral polynomial of degree at most one. Modulo two $P=F$ as polynomials, since $WH_2$ reduces to one, the gap covers degrees $D,\ldots,D+\ell-1$ and the tail of $F$ vanishes. In particular $P$ is primitive. The polynomial
$$
      d(P'F-PF')-RPF
$$
is zero modulo $2^T$. Through degree $D+\ell-2$, replace $P$ by $WH_2 F$ and use the logarithmic derivative of $WH_2$. In higher degrees every term uses a coefficient of $F$ at an index at least $\ell-1$, since $\deg P\le D-1$.

Put $B_*=WF$. By differentiating, the numerator of $(dP^2/B_*^2)'$ over denominator $W^2 F^3$ is twice $P$ times this polynomial. To make integration precise, take an indeterminate $y$ and the discrete valuation ring $\mathcal O=\mathbb Z_2[y]_{(2)}$ with residue field $\mathbb F_2(y)$. Substitute $t=y+z$. The derivative lies in $2^T\mathcal O[[z]]$ since $B_*(y)$ is a unit. All nonconstant coefficients of the quotient through degree $4cN+4$ are divisible by eight, division by the index costing at most $\log_2(4cN+4)$ powers. Clear the denominator, whose degree and the numerator degree are both within this cutoff, and translate back. Thus
$$
     dP^2\equiv \lambda B_*^2\pmod8
     \quad\text{in }\mathcal O[t],\qquad
     \lambda=d(y)P(y)^2/B_*(y)^2.
$$
Since $P=B_*+2Q$ with integral $Q$, $\lambda=1+4a$ for $a\in\mathcal O$. Substitution and division by four imply in $\mathbb F_2(y)(t)$ that
$$
     (Q/B_*)^2+Q/B_*=t^2+\bar a
$$
with the fractions reduced modulo two. Adding $t$ to the unknown gives an Artin–Schreier equation with right side $t+\bar a$. This has a simple pole at infinity, whereas every pole on the left has even order. This contradiction proves (G1).

## 2. The two column estimates

Take $u,v\in\mathbb Z_2^n$ satisfying $Bu+Av=0$. Suppose $0\le d_0\le48N$ and the first $d_0$ entries of both vectors vanish. Define
$$
 I=173N/4+d_0/4,\qquad S_*=127N/4+3d_0/4,\qquad T_*=85N/4+d_0/4.
$$
Then the polynomials of (M5) satisfy
$$
    \nu X\ge S_*-O(\log(N+2)),\qquad
    \nu Y\ge T_*-O(\log(N+2)).                                      \tag{G2}
$$
In particular, for every column label $0\le j<n$ and every $A_0<k<L$,
$$
 \begin{aligned}
 \nu(v_j-\theta u_j)&\ge S_*-j-O(\log(N+2)),\\
 \nu V_k(u)&\ge k-195N/4+d_0/4-O(\log(N+2)).
 \end{aligned}                                                       \tag{G3}
$$
The pure equations are exactly $V_k(u)=0$ for $L\le k<C$.

**Proof.** Set $s=\nu X$, $t_0'=\nu Y$ and choose a sufficiently large integer $K=\lceil c_1\log_2(N+2)\rceil$ to dominate the loss in (G1), the two entry losses in (M5) and constant rounding errors. All gaps used below have length bounded below by a positive multiple of $N$ for large $N$. Smaller $N$ can be included by increasing the implied constants in (G2), using the entry estimates and $\nu\theta=-1$.

Suppose
$$
     \min(s-S_*,t_0'-T_*)<-4K .
$$
We have $S_*-T_*=2I-76N$, $C-I=S_*-d_0$ and $I-A_0=T_*$.

* If the minimum is $s-S_*$, use (M5) for $\lceil I+K\rceil\le i<C$. Its first right-hand term has valuation at least $s+2K$, and the second has valuation at least $2i-6N-2-O(\log(N+2))\ge s+2K$ for large $N$. Apply (G1) with $F=t^{-d_0}X$, $W=(1-2t)^{6N}$, $D=\lceil I+K\rceil-6N-d_0>0$ and $\ell=C-\lceil I+K\rceil$. At every index $j\ge\ell-1$ of $F$, the coefficient valuation is at least $j+d_0-1\ge S_*-K-3>s+2K$. This contradicts (G1).
* If the minimum is $t_0'-T_*$, solve (M5) for the coefficients of $H_2 Y$ over $A_0\le i\le\lfloor I-K\rfloor$. The term coming from $g_* X$ has valuation at least $t_0'+2K$. The other term has valuation at least $70N-2-O(\log(N+2))$, also sufficient. Here $F=Y$, $W=1$, $D=L-2-\lfloor I-K\rfloor>0$ and $\ell=\lfloor I-K\rfloor-A_0+1$. At $j\ge\ell-1$ the coefficient valuation is at least $j-O(\log(N+2))\ge T_*-K-1-O(\log(N+2))>t_0'+2K$. Again (G1) contradicts the assumption.

This proves (G2) and (G3), uniformly in the common prefix.

**Explicit version.** At every $N\ge16$ one can take the two losses in (G2) to be $4K$ each, where
$$
       B_0=\lceil\log_2(2H+2)\rceil,\qquad K=2B_0+10 .                 \tag{G5}
$$
Indeed the binary digit bound $s_2(j)\le\log_2(j+1)$ gives
$\nu S(i,j)\ge i+1-2B_0$ for $i,j<H$. For a summand with index $a$ use $H+a+2\le(2H+2)2^{a/2}$, by induction on $a$, for both logarithmic losses. The factor $\omega$ is integral since the terms $m_{2k}/(2k+2)$ have valuation $2k-s_2(k)-\nu(k+1)\ge0$. Thus $\nu V_k\ge-1-2B_0$ by the harmonic formula. Both instances of (G1) admit $c=160$, so a primitive polynomial cannot have both minima at least $B_0+7$. For $N\ge16$ one has $B_0\le N$ and $K\le3N$. The two gap lengths exceed two, and the second terms in the two applications above have valuations at least $2i-6N-1-2B_0$ and $70N-1-2B_0$, respectively. These exceed $S_*+2K$ and $T_*+2K$ on the respective ranges. The two tails have valuations at least $S_*-K-3$ and $T_*-K-2-2B_0$. With these explicit bounds the contradiction in each case holds as soon as the minimum deficit is below $-4K$.

## 3. The slope kernel

If $Af=0$ with $0\ne f\in\mathbb Z_2^n$ and first nonzero coordinate $f_e$, then $e<16N$ and
$$
              \nu f_{e+j}\ge53N-j-O(\log(N+2))\quad (0\le j<n-e).    \tag{G4}
$$
Indeed the slopes of (M4) cover every coefficient label from $16N$ to $69N-1$, so $e\ge16N$ is impossible by the constant coefficient of $g_*$. Apply (G1) to $(t^{-e}f)(2t)$ with $D=16N-e$, $\ell=53N$ and $W=(1-2t)^{6N}$. The gap vanishes and all tail coefficients have valuation at least $\ell-1$. In particular the absolute value of the first nonzero entry of any nonzero integral vector in the slope kernel is at least $2^{53N-O(\log(N+2))}$.
