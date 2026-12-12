# The first digit for poles of unrestricted order below the degree cap

Use the rational moments $M^0(i,j)$ and the polar formulas (P1)–(P3)
of [the local note](digits.md). We prove the transfer for all
$2\sqrt H<p\le H$ with $p$ prime, $0\le j<H$ and $0\le2w<H$. In
particular the pole order $w$ may exceed $(p-1)/2$. Put
$s=(p-1)/2$ and $E=(1-t^2)^s$ in $\mathbb F_p[t]$.

## 1. Formula

For a rational input $P$ with polynomial part of degree $<H$
and a possible pole of order $\le w$ at $-1$, use coefficients
integral at $p$ in its polynomial and polar parts. Decompose
$$
 tEP=\sum_{a=0}^{p-1} t^a R_a(t^p)
       \quad\text{in }\mathbb F_p(t).
$$
The $R_a(y)$ are determined uniquely. For existence multiply
by $(1+t^p)^\sigma$ where
$\sigma=\lceil (w-s)/p\rceil\ge0$, group the polynomial by
residues of exponents, then divide the resulting polynomials
by $(1+y)^\sigma$. Clearing this common denominator also
proves uniqueness.

Use $\mathcal M_J(y^i)=M^0(i,J)$ for $i\ge0$,
$\mathcal M_J(1/y)=k^+_{J+1}=M^0(0,J+1)$, and
$\mathcal M_J(W_r)=M^0(W_r,J)$ for $W_r=(1+y)^{-r}$, $r\ge1$.
Define $\Phi_J(R)=\mathcal M_J(R/y)$ by linearity and partial
fractions. Write $\mathcal B(y^i)=m_{i-1}$ for $i\ge0$,
including $m_{-1}=0$, and $\mathcal B(W_r)=B_r$.
Then
$$
           p^2 M^0(P,pJ+a)\equiv\Phi_J(R_a)\pmod p .
                                                               \tag{L1}
$$
The input on the left is extended in the first argument as
in [the moment evaluation](digits.md). On the right the
rational arrays are reduced modulo $p$. In this statement
$J\le\lfloor(H-1)/p\rfloor$ and the polynomial numerators of
the $R_a$ over $(1+y)^\sigma$ have degrees at most
$\lfloor H/p\rfloor+1+\sigma$. This is $<p$ since
$H<p^2/4,\ w<H/2,\ \sigma\le w/p+1/2$ and $p\ge5$.
Also $J+1<p$ and $2\sigma<p$. Consequently the reduced
arrays are integral at $p$ by their recurrences. The same
degree limits apply to the enlarged numerator supports used
in the residue-space count.

The same rational functions give two coefficient identities
in $\mathbb F_p$. Take each square root with constant term one
in the indicated local variable. Then
$$
 \begin{aligned}
 [t^{pJ+a}]_0\frac{tP}{\sqrt{1-t^2}}
     &=[y^J]_0\frac{R_a(y)}{\sqrt{1-y^2}},\\
 [t^{pJ+a}]_\infty\frac{P}{\sqrt{1-t^{-2}}}
     &=(-1)^s [y^{J+1}]_\infty
                          \frac{R_a(y)}{\sqrt{1-y^{-2}}}.
 \end{aligned}                                                  \tag{L1a}
$$
Indeed $E\sqrt{1-t^2}=\sqrt{1-t^{2p}}$ at zero, and
$tE=(-1)^st^p(1-t^{-2})^s$ at infinity. After dividing off
the factors in $t^p$, extract the residue $a$ in the respective
expansions.

For a monomial $P=t^i$ the unique exponent contributing in a
fixed residue of $t^{i+1}E$ gives exactly (9) of
[the local note](digits.md), including the index $-1$.
It remains to treat $P=(1+t)^{-r}$, $1\le r\le w$.

## 2. Residue zero and the polar constants

Write $r-1=hp+v$ with $0\le v<p$, and set
$$
      c=2^{-v}\binom vs,\qquad
      \sigma_r=h+{\bf1}_{v\ge s},\qquad
      u=s-r+p\sigma_r\in[0,p).
$$
Denote the residue functions for this input by $R_{r,a}$.
Over the denominator $(1+t^p)^{\sigma_r}$ the numerator is
$t(1-t)^s(1+t)^u$ of degree $<2p$, so
$$
                R_{r,0}(y)=c\,y W_{h+1}(y).                     \tag{L2}
$$
Indeed if $v<s$ the numerator has degree $<p$. Otherwise
expand $(1-t)^s=(2-(1+t))^s$. For the coefficient of $t^{p-1}$
in $(1-t)^s(1+t)^u$, a term of index $i$ in this expansion
can contribute only if $i+u=p-1$. Higher powers with
$p\le i+u<2p-1$ give zero in this degree by
$(1+t)^p=1+t^p$. Thus $i=v-s$ and the coefficient equals
$(-1)^{v-s}\binom{s}{v-s}2^{2s-v}=c$ in the field, using
$-s-1\equiv s$ and $2^{2s}=1$.

For $r\ge1$, the finite sums (P3) give
$$
           pB_r\equiv c B_{h+1},\qquad
           p^2 K_r\equiv c K_{h+1}.                             \tag{L3}
$$
In the first sum a contributing $k$ must have $k=ip+s$.
Its scaled denominator becomes $2i+1$ and the binomial
reduces to $\binom hi\binom vs$ by the binomial expansion
in base $p$. This also handles a zero coefficient when $v<s$.
In the second sum one additionally needs $j=mp+s+1$,
$0\le m<i$. Its scaled denominator becomes $2m+1$, and
$(-1)^{k-j}=(-1)^{i-m-1}$. All original denominators are
below $p^2$ and $2^{hp}=2^h$ in the field. Substituting
in (P3) proves (L3).

It follows from (L2)–(L3) that
$pB_r\equiv\mathcal B(R_{r,0}/y)$ and that (L1) holds at
$J=a=0$. The identity for $pB_r$ also holds at $r=0$ because
$R_{0,0}=(-1)^s y$ and $B_0=\mathcal B(1)=0$.

## 3. Passing from one column to the next

For each rational $R$ occurring here and $J\ge1$ we have
$$
         \Phi_{J-1}(R)-\Phi_J(yR)=\mathcal B(R)/J .             \tag{L4}
$$
On monomials of positive degree this is the diagonal
recurrence, and at degree zero it is the convention for
$\mathcal M_{J-1}(1/y)$. On a polar term use
$W_i/y=1/y-\sum_{k=1}^i W_k$. Summing (P2) from $k=1$
through $i$ gives (L4), since
$\sum_{k=1}^i m(W_k)=B_0-B_i=-B_i$.

Now induct on $r$ and within each $r$ on $j=pJ+a$.
The case $r=0$ is the monomial calculation, and $j=0$
was settled above. The identity $(1+t)W_r=W_{r-1}$ at $t$
gives
$$
 R_{r-1,a}=R_{r,a}+R_{r,a-1}\quad (a>0),\qquad
 R_{r-1,0}=R_{r,0}+yR_{r,p-1}.
$$
For $a>0$ the first identity gives exactly (P2) scaled by
$p^2$ since $p\,m(W_r)$ is integral at $p$. For $a=0$ and
$J\ge1$, (L4) gives
$$
 \Phi_J(R_{r,0})+\Phi_{J-1}(R_{r,p-1})
  =\Phi_J(R_{r-1,0})+\mathcal B(R_{r,p-1})/J .
$$
The last numerator equals the reduction of
$p(B_{r-1}-B_r)=p\,m(W_r)$ by the second residue identity
and (L3). This is precisely the last term of the scaled
(P2) for $j=pJ$. This proves (L1) in all cases.
