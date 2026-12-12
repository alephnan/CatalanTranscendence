# Individual odd-prime restrictions on the split kernel

Use [the mixed moments](moments.md) with
$$
 A_0=22N,\quad b=9N,\quad h=q=3N,\quad
 L=70N,\quad C=75N,\quad H=78N,\quad n=58N.
$$
We prove the following local implication. All indices start at zero. Suppose $p$ is a prime and
$$
          81N+3<2p,\qquad p<70N.                                     \tag{O1}
$$
For a polynomial $u$ of degree $<n$ with coefficients in $\mathbb Z_p$, assume all entries of $Bu$ are integral at $p$. Then
$$
    \phi=x^b(1-x)^q u\pmod p\quad\text{is supported in }[H-p,p).
                                                                         \tag{O2}
$$
In particular this applies to every integral $Bu+Av=0$, since $A$ is integral at odd primes. The conclusion concerns the support of **every** such $u$.

Throughout this proof $H<2p$. Write
$$
     e=(p-1)/2,\quad \varepsilon=(-1)^e,\quad E(t)=(1-t^2)^e,\quad
     J=H-p,\quad k=L-p,\quad K=k+h,\quad d=A_0+h=25N.
$$
Thus $J=K+5N$ and $0<k<J<p$. Outside the stated ranges polynomial coefficients are zero. All polynomial calculations after reduction are over $\mathbb F_p$. We identify labels in $\phi$ with the same powers of $t$ when using formal polynomials for lists of coefficients.

## 1. Raw entries and the row filters

Use $M^0(i,j),Z^0(i,j)$ from the rational reduction in the [moment note](moments.md), before either row or column filtering. All entries are integral after multiplication by $p^2$. For $0\le l<p$ with the column in range, we have
$$
 \begin{array}{c|cc}
        & p^2 M^0(i,j) & p^2 Z^0(i,j)\\ \hline
  j=l & 2\varepsilon E_{i-p-l}& \mathbf1_{i=p+l}\\
  j=p+l &2 E_{l-i-1}-2\varepsilon E_{i-p-l}
          &\mathbf1_{i=l}-\mathbf1_{i=p+l}.
 \end{array}                                                         \tag{O3}
$$
Here and below such tables give reductions modulo $p$. A [digit computation](digits.md) proves (O3) and the secondary formulas used in §3.

Write $\langle P,Z\rangle=\sum_i P_i Z_i$ for coefficient pairing and let $(P,D_*)$ be a split row. For $Q=tEP$ the contact is $D_*\equiv Q\bmod t^L$ since $(1-t^2)^{-1/2}=E(t)(1-t^{2p})^{-1/2}$ over $\mathbb F_p$. The same congruence holds for the square-root series through degree $H-1$ with $E$ alone on the right. Also $E_{p-1-i}=\varepsilon E_i$ for $0\le i<p$. Thus the row entries of $p^2 B\phi$ in raw-column notation, meaning $(p^2 B)u$ after the prescribed column filter, reduce by (O3) to
$$
     \sum_{l=0}^{J-1}\beta_l\big(2Q_{2p+l}-\tfrac32(D_*)_{p+l}\big)
                   +\tfrac12 \langle Q,\zeta\rangle ,                 \tag{O4}
$$
where
$$
       \beta_l=\phi_l-\phi_{p+l},\qquad
       \zeta_l=\phi_{p+l}\quad (0\le l<k),
$$
and $\deg\beta<J$, $\deg\zeta<k$. In fact $Q_{2p+l}=\varepsilon\sum_i P_i E_{i-p-l}$. The coefficient $1/2$ in (O4) comes from $2Q_l-\frac32(D_*)_l$.

Here is a useful rule for passing back to filtered rows. Consider any functional
$$
        \mathcal F(P,D_*)=
     \langle P,\mathcal M\rangle+\tfrac12\langle Q,\zeta\rangle
                            -\tfrac32\langle D_*,\mathcal Z\rangle .    \tag{O5}
$$
Put $W_D=[(1-t)^h\mathcal Z]_{<H}$, $Z=(1-t)^h\zeta$. Vanishing on the pure rows is exactly $\deg W_D<L+h$. Under this condition, vanishing on the upper rows is equivalent to
$$
 [t^a]\left\{(1-t)^h\mathcal M
             +\tfrac{\varepsilon}{2}t^{-p} E Z
             -\tfrac{3\varepsilon}{2}t^{-p} E W_D\right\}=0
                         \qquad(d\le a<H).                            \tag{O6}
$$
Indeed, $t^i(1-t)^h$ paired with any list $\lambda$ gives $(-1)^h[t^{i+h}]\,(1-t)^h\lambda(t)$. On an upper row the pairing with $D_*$ is
$$
     (-1)^h\sum_{j=i+1}^{L-1} E_{j-i-1}(W_D)_{j+h}
           =(-1)^h\varepsilon [t^{p+i+h}]E W_D .
$$
The upper cutoff uses the pure rows. The same reflection for $Q$ works with $Z$ and no upper cutoff. Varying $i$ through $[A_0,C)$ proves (O6).

## 2. Leading digit

For (O4) take $\mathcal M=2\varepsilon t^p E\beta$ and $\mathcal Z=t^p\beta$. Then $W_D=t^p W$ with
$W=[(1-t)^h\beta]_{<J}$. The pure equations give $\deg W<K$. By (O6),
$$
          [t^a]\big\{(4t^p-3)E W+t^{-p}E Z\big\}=0
                          \qquad (d\le a<H).                          \tag{O7}
$$
Truncating inside the $t^p$ term cannot affect these coefficients. Both $EW$ and $EZ$ have degree at most $p+K-2=L+h-2<H$.

We show $W=0$. If $p\le53N$, then $J\ge d$. Write $F_0=EW$. At $a=p,\ldots,H-1$, (O7) gives
$$
            3(F_0)_{p+s}=4(F_0)_s\qquad(0\le s<J).
$$
At $J\le a<p$ both $t^p F_0$ and $t^{-p}EZ$ have zero coefficient, so $(F_0)_a=0$. Hence $F_0=(1+\frac43 t^p)[F_0]_{<J}$. The factor $1+\frac43 t^p$ is nonzero at both $1$ and $-1$ since $p>7$. Thus $E$ divides $[F_0]_{<J}$, impossible for nonzero truncation since $J\le p-2$.

If $p>53N$, then $K<20N$ and (O7) gives $EW=P_0\bmod t^p$ with $\deg P_0<d$. Since $(1-t^2)E^2=1-t^{2p}$, the polynomial $(1-t^2)P_0^2-W^2$ is zero modulo $t^p$. Its degree is at most $50N<p$, so it vanishes identically. The order at $t=1$ rules out a nonzero $P_0$, proving $W=0$ again.

Since $(1-t)^h$ has constant term one, $\beta=0$. Equation (O7) now gives $\deg(EZ)<p+d$, hence $\deg\zeta\le A_0$. Consequently the only possible terms in $\phi\bmod p$ outside $[J,p)$ occur in pairs, giving
$$
   \phi\equiv (1+t^p)g+c,\qquad
   \operatorname{supp}(g)\subset[b,\min(A_0,k-1)],\qquad
   \operatorname{supp}(c)\subset[J,p).                               \tag{O8}
$$
Here $\operatorname{supp}$ denotes the integer exponents with nonzero coefficients. For $k\le b$ this already proves (O2).

## 3. Secondary digit

Lift $g,c$ integrally with their indicated supports and write $\phi=(1+t^p)g+c+p\psi$. The individual summands need only have degree $<L$ and order at least $b$, since the raw columns are defined throughout that range. Use $pBu\bmod p$ to resolve (O8). Its $\psi$ contribution has form (O4) with some new lists $\beta,\zeta$. By [the central-column identity (A2)](digits.md), $p$ times the $c$ contribution also has that form. Thus the new lists may be treated as arbitrary polynomials of degrees $<J,<k$.

Define the auxiliary polynomials over $\mathbb F_p$ by
$$
  \mathcal L=\sum_{j=1}^{p-1}\frac{t^j}{j},\qquad
  A_*=\sum_{\substack{1\le j<p\\ j\ {\rm odd}}}
                      \frac{t^j}{j E_{j-1}},\qquad
  R=\varepsilon A_*-t^{-p}\big(E\mathcal L-[E\mathcal L]_{<p}\big),
  \qquad
  g_-=\sum_l g_l\sum_{j=1}^l\frac{t^{l-j}}{j}.
$$
The [paired-column formula (A3)](digits.md) gives the remaining two lists in (O5). Including the contributions just absorbed into $\beta,\zeta$, they are
$$
 \begin{aligned}
  \mathcal M&=2\varepsilon t^p E\beta-2 A_* g
       +2\varepsilon t^p\big((R+E\mathcal L)g-2E g_-\big),\\
  \mathcal Z&=t^p\beta-\mathcal L g+t^p(\mathcal L g-2g_-).
 \end{aligned}                                                       \tag{O9}
$$
Only indices below $H$ in these lists are used. Missing low indices of the raw moment formulas do not matter, since $P,D_*$ start at $A_0,A_0+1$, respectively.

Put
$$
       f=(1-t)^h g,\qquad
       U=[(1-t)^h(\beta+\mathcal L g-2g_-)]_{<J}.
$$
We have $\deg f\le\min(d,K-1)$ and $W_D=t^p U-\mathcal L f$ as a polynomial equality, since $\deg(\mathcal L f)\le L+h-2$ and $p+J=H$. The pure equations give $\deg U<K$. Also
$$
 (1-t)^h\mathcal M\equiv 2\varepsilon t^p(EU+Rf)-2A_* f\pmod{t^H}.
$$
Substitute in (O6) and multiply by $2/\varepsilon$. Using
$E\mathcal L=[E\mathcal L]_{<p}+t^p(\varepsilon A_*-R)$, the gap becomes
$$
 [t^a]\left\{(4t^p-3)(EU+Rf)-\varepsilon A_* f
       +t^{-p}\big(EZ+3[E\mathcal L]_{<p} f\big)\right\}=0
                        \qquad (d\le a<H).
$$
The Laurent term has top degree at most $K-2$. Therefore there exists $V$ of degree at most $\max(d-1,K-2)$ with
$$
      U Y_1+fY_2+V\equiv0\pmod{t^H},\qquad
      Y_1=(3-4t^p)E,\qquad Y_2=(3-4t^p)R+\varepsilon A_* .            \tag{O10}
$$

## 4. A zero estimate in characteristic $p$

With $\partial=t(1-t^2)d/dt$ the [differential identities (A4)](digits.md) imply
$$
 \partial Y_1=t^2Y_1,\qquad
 \partial Y_2=t^2Y_2+(1+t)Y_1+\varepsilon t-3+4t^{2p}.
$$
The last monomial is beyond the precision $H$. Introduce the row operation
$$
 \nabla C_0=\partial C_0+C_0
    \begin{pmatrix}
      t^2&0&0\\
      1+t&t^2&\varepsilon t-3\\
      0&0&0
    \end{pmatrix}.
$$
Start at $C_0=(U,f,V)$ and take $C_j=\nabla^j C_0$ for $j=1,2$. Each row paired with $(Y_1,Y_2,1)^{\mathsf T}$ vanishes through order $H-1$, by (O10) and differentiation.

Let $\mathcal W$ be the determinant of these three rows. Its second column is divisible by $t^b(1-t)^h$, since $\partial$ preserves these factors. Replacing the last column by the displayed pairings gives another factor $t^H$ without changing the determinant. But the degrees in row $j$ are at most
$$
         K-1+2j,\qquad d_f+2j,\qquad d_V+2j,\qquad
         d_f=\min(d,K-1),\quad d_V=\max(d-1,K-2).
$$
The bounds follow by induction since the two off-diagonal multipliers have degree one. Hence
$$
        \deg\mathcal W\le K-1+d_f+d_V+6<90N=H+b+h .
$$
For $K\ge d+1$ the upper estimate is $2K+d+3$ and the strict inequality is (O1). For smaller $K$ use $3d+6<90N$. Therefore $\mathcal W=0$.

Suppose $f\ne0$. Divide the starting row by $f$ to obtain $(a,1,c)$, where $a=U/f$, $c=V/f$. The row and its first two iterates are still dependent, since rescaling gives a triangular change of successive rows with nonzero diagonal. Subtracting $t^2$ times the starting row from its first iterate gives
$$
 (\lambda,0,\mu)=
 \left(\partial a+1+t,\quad 0,\quad \partial c+\varepsilon t-3-t^2c\right).
$$
Here $\lambda\ne0$, since $a'=-1/(t(1-t))$ would have nonzero residue at zero, impossible for a rational derivative. Apply $\nabla$ to $(\lambda,0,\mu)$. By the dependence the result lies in the span of $(a,1,c)$ and $(\lambda,0,\mu)$, and its middle entry is zero. Thus it is proportional to the latter, giving
$$
                  \partial(\mu/\lambda)=t^2(\mu/\lambda).
$$
Since $\partial E=t^2 E$, we have $\mu/\lambda=C(t^p)E$ for some rational function $C$ over $\mathbb F_p$. Indeed $1,t,\ldots,t^{p-1}$ are a basis over $\mathbb F_p(t^p)$ and the kernel of $t\,d/dt$ consists of the constant component.

Substitute this ratio and differentiate to obtain
$$
 t\frac d{dt}\left(\frac{c}{E}-C(t^p)a\right)
       = \frac{C(t^p)}{1-t}
             -\frac{(\varepsilon t-3)E}{1-t^{2p}}.
$$
The component on $1$ of the left side over $\mathbb F_p(t^p)$ is zero. For $1/(1-t)$ that component is $1/(1-t^p)$, and for $(\varepsilon t-3)E$ it is $t^p-3$, using $E_{p-1}=\varepsilon$. It follows that
$$
        C(t^p)=\frac{t^p-3}{1+t^p},\qquad
        \frac{\mu}{\lambda}
           =\frac{(t^p-3)(1-t)^e}{(1+t)^{e+1}} .                    \tag{O11}
$$
The last numerator has degree $p+e$ and is coprime to the denominator since $p>3$. On the other hand, multiplying the original numerator and denominator $\mu,\lambda$ by $f^2$ gives polynomials with numerator degree at most $\max(d_f+d_V+2,2d_f+2)\le\max(K+d,2d+2)$. This is strictly smaller than $p+e$ by (O1). The contradiction proves $f=0$, hence $g=0$ in (O8), as required.
