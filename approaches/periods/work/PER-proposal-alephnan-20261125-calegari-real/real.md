# The real connection and the reciprocal error

Use $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$. Let $u_1=1,u_2=-3$ and $v_1=-2,v_2=14$. Both sequences satisfy
$$
 n^2 y_n=(4-32(n-1)^2)y_{n-1}-256(n-2)^2y_{n-2}\qquad(n\ge3).
 \tag{1}
$$
Write $\gamma$ for Euler's constant and $\log$ for the natural logarithm. We prove
$$
 \frac{1}{G-u_n/v_n}
 =\frac8{\pi^3}\left(\log n+\gamma+6\log2-2-\frac1{768n^2}
                   +O\!\left(\frac{\log n}{n^3}\right)\right).
 \tag{2}
$$
Every $v_n$ is nonzero and $u_n/v_n$ strictly increases to $G$. Calegari gave the recurrence, reported numerical values for the two leading constants of (2), and asked about convergence at the real place. [Calegari, 4 May 2013](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/)

## The value of the bounded solution

Let $t=1+16x$, $z=-16x=1-t$ and $F(z)={}_2F_1(1/2,1/2;1;z)$. On $0<t<1$ take positive square roots. Use
$$
 A(x)=\sqrt t\, F(z),\qquad C(x)=\sqrt t\,F(t),\qquad
 D(x)=-\frac t4\sum_{j\ge0} c_j^2 t^j,\quad
 c_j=\int_0^1(1-y^2)^j\,dy=\frac{4^j(j!)^2}{(2j+1)!}.
$$
Write $B$ for the solution at $x=0$ of $\mathcal L B=t$ with $B(0)=0$, where $\mathcal L=x(1+16x)^2\partial_x^2+(1+16x)^2\partial_x-4$. The hypergeometric equation gives $\mathcal L A=\mathcal L C=0$. In the $t$ coordinate the operator is $16(t-1)t^2\partial_t^2+16t^2\partial_t-4$. From $c_{j+1}/c_j=(2j+2)/(2j+3)$ one gets $\mathcal LD=t$. At $x=0$ the coefficient recurrences give $A(0)=1$, $[x^n]A=-2v_n$ and $[x^n]B=u_n$ for $n\ge1$. In particular $A'(0)=4$, $B'(0)=1$. These are the normalizations in (5.9) and its following sentence in arXiv:2510.04156v1. [Calegari, Dimitrov and Tang, §5.2, (5.9)–(5.11), v1](https://arxiv.org/html/2510.04156v1#S5.SS2)

For $0<t<1$, sum the two integrals for $c_j^2$ by the geometric series. Substitute $y=\cos\theta$ in one integral. The other is the elementary integral of $1/(1-a+av^2)$ on $[0,1]$, with $a=t\sin^2\theta$. Euler's integral for $F$ then gives
$$
 \begin{aligned}
 D(x)&=-\frac{\sqrt t}{4}\int_0^{\pi/2}
       \frac{\arcsin(\sqrt t\sin\theta)}{\sqrt{1-t\sin^2\theta}}\,d\theta,\\[2mm]
 R(x):=D(x)+\frac{\pi^2}{16}C(x)
     &=\frac{\sqrt t}{4}\int_0^{\pi/2}
       \frac{\arccos(\sqrt t\sin\theta)}{\sqrt{1-t\sin^2\theta}}\,d\theta.
 \end{aligned}
 \tag{3}
$$
All interchanges above follow from positivity. For $0\le y<1$, $\arccos y/\sqrt{1-y^2}\le\pi/2$, by the chord bound for $\sin$ on $[0,\pi/2]$. Dominated convergence in (3), followed by $\phi=\pi/2-\theta$, gives
$$
 R(0^-)=\frac14\int_0^{\pi/2}\frac{\phi}{\sin\phi}\,d\phi=\frac G2 .
$$
Indeed integration by parts against $\log\tan(\phi/2)$ reduces the integral to $-2\int_0^{\pi/4}\log\tan y\,dy=2G$. The last identity follows by setting $s=\tan y$, expanding $(1+s^2)^{-1}$ and integrating $-s^{2j}\log s$ on $[0,1]$. The integrated series converges absolutely.

Here $R-B$ solves the homogeneous ODE. The two solutions $A,C$ are independent because $A(0)=1$ while $C$ diverges logarithmically at $x=0$ by its Euler integral. Boundedness and the computed value give the connection identity
$$
                 B(x)+\tfrac{G}{2}A(x)
                 =D(x)+\tfrac{\pi^2}{16}C(x).                       \tag{4}
$$
With the functions in (5.9), the real equation (5.10) of arXiv:2510.04156v1 prints the opposite sign of $G A/2$ in its expression for $D$. Formula (3) decides that sign directly. The version history listed v1 alone on 2026-11-25. We use (4) solely as a real identity. The dyadic calculation in [the shift proof](shifts.md) fixes its value by the recurrence. [Printed (5.10)](https://arxiv.org/html/2510.04156v1#S5.E10) · [arXiv version history](https://arxiv.org/abs/2510.04156)

## Transfer to the coefficients

For the rest of the proof regard $A$ and $R$ as functions of $z=-16x$ and write $t=1-z$. The zero-balanced hypergeometric connection formula on $|\arg t|<\pi$, $|t|<1$ gives
$$
 \begin{split}
 A&=\frac{\sqrt t}{\pi}\sum_{k\ge0} f_k t^k
       \big(\log(1/t)+a_k\big),\\
 R&=D+\frac{\pi^2}{16}\sqrt t\sum_{k\ge0}f_k t^k,\qquad
 f_k=\left(\frac{(1/2)_k}{k!}\right)^2,\quad
 a_k=2\psi(k+1)-2\psi(k+1/2).
 \end{split}                                                     \tag{5}
$$
Here $\psi=\Gamma'/\Gamma$, $a_0=4\log2$, and $D$ is analytic in $t$ at zero. The original $A,B$ are analytic at $z=0$ and their ODE has no other finite singular point except $z=1$. They therefore admit single-valued continuation to a disk $|z|<1+\epsilon$ slit from $1$ along the positive real axis. A local Taylor polynomial of $D$ at $z=1$ contributes zero to sufficiently late coefficients. After subtracting any finite expansion in (5) the analytic remainder of $D$ can be taken to arbitrarily high order. Power and logarithm transfer on angular subdomains of this slit disk thus gives a full expansion to each finite order. These facts justify termwise use of (5) at the dominant singularity. [DLMF (15.8.10) with $m=0$](https://dlmf.nist.gov/15.8.E10) · [Flajolet and Odlyzko, Thm. 1 and Thm. 2](https://www2.math.upenn.edu/~pemantle/2009-SS/flajolet-odlyzko.pdf)

For half-integers $\alpha=k+1/2$,
$$
 d_n(\alpha)=[z^n]\,(1-z)^\alpha
   =\frac{\Gamma(n-\alpha)}{\Gamma(-\alpha)\Gamma(n+1)},\qquad
 \frac{[z^n]\,(1-z)^\alpha\log(1/(1-z))}{d_n(\alpha)}
   =\psi(n-\alpha)-\psi(-\alpha).
 \tag{6}
$$
The second formula is the negative $\alpha$ derivative of the first. By (4), $[z^n]R=(-16)^{-n}(u_n-Gv_n)$ and $[z^n]A=-2(-16)^{-n}v_n$. In particular
$$
 [z^n]R\ \sim\ -\frac{\pi^{3/2}}{32}\,n^{-3/2},\qquad
 \frac1{G-u_n/v_n}=\frac{[z^n]A}{2[z^n]R}.                        \tag{7}
$$
Equations (5) and (6) give the leading term $(8/\pi^3)(\log n+a_0-\psi(-1/2))$. The logarithmic coefficient is $0.2580122754\ldots$ and the constant term is $0.7059470639\ldots$, since $\psi(-1/2)=2-\gamma-2\log2$.

For the correction term put $w_k=f_k d_n(k+1/2)/d_n(1/2)$. After subtracting $\log n+a_0-\psi(-1/2)$ from the coefficient ratio scaled by $\pi^3/8$, its numerator is the sum with weights $w_k$ of
$$
   e_k=\psi(n-k-1/2)-\log n+
           a_k-a_0-\psi(-k-1/2)+\psi(-1/2).
$$
The denominator is the corresponding sum of weights. Keeping $k=0,1,2$ incurs error $O(n^{-3}\log n)$ by (5)–(6). The gamma recurrence and the digamma asymptotic give
$$
 \begin{array}{c|c|c}
 k & w_k & e_k\\ \hline
 0 & 1 & -1/n-11/(24n^2)+O(n^{-3})\\
 1 & -3/(8n)-9/(16n^2)+O(n^{-3}) & -8/3-2/n+O(n^{-2})\\
 2 & 135/(256n^2)+O(n^{-3}) & -17/5+O(n^{-1}).
 \end{array}
$$
The terms of order $1/n$ cancel. The coefficient of $1/n^2$ is $-11/24+9/4-459/256=-1/768$. The denominator is $1+O(1/n)$, proving (2). [DLMF (5.11.2), digamma asymptotics](https://dlmf.nist.gov/5.11.E2)

## The direction of convergence

Euler's integral represents $A$ as the average on $0\le\theta\le\pi/2$ of $\sqrt{1-z}/\sqrt{1-z\sin^2\theta}$. Its derivative in $z$ has integrand
$$
 -\tfrac12\cos^2\theta\, (1-z)^{-1/2}(1-z\sin^2\theta)^{-3/2}.
$$
Every coefficient of the negative derivative is strictly positive. It follows that $(-1)^n v_n>0$ for every $n\ge1$. The recurrence and the first two values give the exact determinant
$$
 u_n v_{n-1}-u_{n-1}v_n=-\frac{32\,256^{n-2}}{n^2(n-1)^2},
 \qquad n\ge2.                                                       \tag{8}
$$
Consecutive denominators have opposite signs, so $u_n/v_n$ strictly increases. Equation (2) identifies its limit. In particular the raw real linear form $u_n-Gv_n$ has absolute value asymptotic to $\pi^{3/2}16^n/(32 n^{3/2})$.
