# Three primitive controls for the rate comparison

These are examples for [the quadratic test](proof.md) at small
dimensions. They check that the input enters the mixed moment in
the stated normalization. They have no bearing on the validity of
the monodromy argument for arbitrary dimensions.

## 1. Evaluation of the original column

Use $c_j=2^{-j}\binom{j}{j/2}$ for even $j\ge0$, zero for
all other integers. Write
$$
 \begin{aligned}
 A(i,j)&=\int_{-1}^1\int_0^1\frac{x^i s^j}{1-xs}\,ds\,
                           \frac{|x|\,dx}{\sqrt{1-x^2}},\\
 Z(i,j)&=\int_0^1\int_0^1\frac{x^i s^j}{1-xs}\,ds\,dx .
 \end{aligned}
$$
These are the two terms of $M_j$ in §3 there, with the second
multiplied by $-3/2$. The formulas below reproduce the moment
calculation of [OpenAI, §2][oa] used in [the split proposal][sp]
and [the two-group proposal][db]. We give the derivation to keep
the check independent of any proposed bounds.

Let $m_i$ be the integral of $x^i$ against
$|x|\,dx/\sqrt{1-x^2}$ and put $m_{-1}=0$. Parity kills odd
moments, $m_0=2$, and integration by parts gives
$(i+1)m_i=i m_{i-2}$ for $i\ge1$, so
$m_i=2/((i+1)c_i)$ for even $i\ge0$.
Geometric expansion integrates absolutely since the majorant
after integration in $s$ has at worst a logarithm times
$(1-|x|)^{-1/2}$. Hence
$$
 A(i,j)=\sum_{l\ge0}\frac{m_{i+l}}{j+1+l},\qquad
 A(i,j)-A(i+1,j+1)=\frac{m_i}{j+1}.
$$
For $K_d^-=A(d,0)$ and $K_d^+=A(0,d)$ one has
$$
 \begin{aligned}
 dK_d^-&=(d-1)K_{d-2}^-+m_{d-2}+m_{d-1} &&(d\ge1),\\
 (d-1)K_d^+&=(d-2)K_{d-2}^++2/(d-1) &&(d\ge2).
 \end{aligned}
$$
Omit terms with zero multiplier. For the first identity subtract
the summands at equal $l$ to get $m_{d+l-2}-m_{d+l}$. For the
second subtract summand $l$ of the second term from summand $l-2$
of the first for $l\ge2$, giving $m_{l-2}-m_l$. The omitted terms
cost $2(d-2)/(d-1)$. Both tails telescope since $m_j\to0$.

At zero, integrate in $s$, combine both signs of $x$ and use
$x=\sin\theta$, then $v=\tan(\pi/4-\theta/2)$. This gives
$$
 K_0^\pm=\int_0^{\pi/2}\log\frac{1+\sin\theta}{1-\sin\theta}\,d\theta
       =-4\int_0^1\frac{\log v}{1+v^2}\,dv=4G
$$
by absolute summability after integration. Also
$K_1^+=\sum_{k\ge1}1/(2k^2c_{2k})=\pi^2/4$.
Indeed the power series with these coefficients on $x^{2k}$
solves $(1-x^2)y''-xy'=2$ with zero initial data, and hence
equals $(\arcsin x)^2$ up to $1$ by monotone convergence.

Use the boundary recursions with $K_0^\pm=K_1^+=0$ and the same
diagonal recurrence to define $A^0$. The homogeneous recursions
and partial fractions in the geometric series for $Z$ give
$$
 \begin{aligned}
 A(i,j)&=A^0(i,j)+4G c_{i-j}+\frac{\pi^2}{4}c_{j-i-1},\\
 Z(i,j)&=Z^0(i,j)+{\bf1}_{i=j}\frac{\pi^2}6,\\
 Z^0(i,j)&=
 \begin{cases}
 -\sum_{l=1}^i l^{-2},&i=j,\\
 (H_i-H_j)/(i-j),&i\ne j,
 \end{cases}
 \qquad H_i=\sum_{l=1}^i l^{-1}.
 \end{aligned}                                                     \tag{C1}
$$
The Basel sum here follows for instance by Parseval on $(-\pi,\pi)$
for $x$ with sine coefficients $2(-1)^{k+1}/k$.
Thus the rank-four contact $D\equiv yP\pmod{t^L}$ removes the
$\pi^2$ term in each column $b\le j<L$. With the rank-five
contact columns of §3, adding $\pi^2/4$
times each contact to
$A^0(P,j)-3Z^0(D,j)/2+4X W_j(P)$ recovers the moment at
$X=G-\kappa\pi^2/16$. Here a polynomial argument denotes linear
extension in the first index.

## 2. Matrices and normalization

For $N=1,2,3$ take $n=6N$, $b=N$, $L=7N$, $H=8N$.
Use $b\le j<L$ in increasing order. The rows $(P,D)$ are
$$
 \begin{aligned}
  &\left(t^i,\sum_{l=0}^{L-1}c_{l-i-1}t^l\right)
                                   &&(3N\le i<H),\\
  &(0,t^i)                        &&(L\le i<H)
 \end{aligned}
$$
in the given order with each index increasing. These form the
monomial basis with $P$ of order at least $3N$ and rank-four
contact at zero. Form
$$
 \Delta_N(X)=
  \det\left(A^0(P,j)-\tfrac32Z^0(D,j)+4X W_j(P)\right) .
 \tag{C2}
$$
The last $N$ rows are constant and the degree is at most $5N$.

For scale, the raw coefficient length is at most
$\exp(O(n\log n))$ by the determinant expansion. Indeed the
moments in (C1) are bounded by absolute integration and each
row uses at most $O(n)$ terms of bounded magnitude.
The entry denominators have one simultaneous clearing of log
size $O(n)$. To see this put $D_H=\operatorname{lcm}(1,\ldots,H)$.
Each binomial coefficient with top index $\le H$ divides $D_H$,
since the factorial formula gives at most one power for each
prime power $\le H$. In either boundary recursion the products
of consecutive step multipliers are ratios of $c_{2j}$ for
even-index steps $(2j-1)/(2j)$, and ratios of
$1/((2j+1)c_{2j})$ for odd-index steps $2j/(2j+1)$.
Their denominators divide $2^H D_H^2$. The inhomogeneous terms
have denominators dividing $D_H^3$. Thus $2^{H+1}D_H^5$ suffices
for the entries of (C2). The estimate $\log D_H=O(H)$ follows
by iterating $D_{2k}/D_k\mid\binom{2k}{k}$ on powers of two.
The log cost of determinant clearing is therefore $O(n^2)$,
which explains the scale in §1 of the proof. The controls below
remove all content directly.

[controls.py](controls.py) clears each row, uses fraction-free
elimination at $0,\ldots,5N$ and interpolates by finite differences.
It checks $-1$ separately, divides by the signed gcd to get
positive leading coefficient and verifies degree $5N$ and
content one. [controls.json](controls.json) records the resulting
primitive $P_n$ in ascending powers, maximum absolute coefficient,
coefficient length, degree, signed rational multiplier
$P_n/\Delta_N$ and a rational interval at $G$. Each interval is
the pair of stored lower and upper integers divided by the stored
positive denominator.

To enclose $G$ let $a_k,b_k$ be the integrals of $(1-x^2)^k$
on $[0,1]$ with weights $1,-\log x$ respectively. Integration by
parts gives $a_0=b_0=1$ and
$$
 a_k=\frac{2k a_{k-1}}{2k+1},\qquad
 b_k=\frac{2k b_{k-1}+a_k}{2k+1}.
$$
Expanding $1/(1+x^2)$ in powers of $(1-x^2)/2$ gives
$$
              G=\sum_{k\ge0}\frac{b_k}{2^{k+1}}.
              \tag{C3}
$$
The omitted terms after $K$ terms sum to at most $2^{-K}$.
We use $K=384$ plus the maximum bit length of a coefficient,
then outward dyadic rounding and interval Horner evaluation.
The exact endpoints have the same nonzero sign, and even the
smaller absolute endpoint times the coefficient length exceeds
one in all three cases. The printed natural logarithms rounded
to six decimal places are illustrative only.

[oa]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[sp]: https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/digits.md
[db]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/digits.md
