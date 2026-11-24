# Two exact dyadic Padé errors

Use $c_j=4^j/((2j+1)\binom{2j}j)$, $S(z)=\tfrac12\sum_{j\ge0}c_j z^j/(2j+1)$, and the two power series $F(z)=S(z)$ or $S(2z-z^2)$. Their common real value at 1 is $G$ and their common dyadic value is $\eta$. The latter series specialize at $z=1$ in $\mathbb Q_2$ because $v_2(c_j)=2j-s_j$, where $s_j$ is the binary digit sum, and $2z-z^2$ is bounded on the closed dyadic unit disc. The identification with Calegari’s recurrence comes from the earlier Ramanujan proof. Throughout $v_2(2)=1$. [Predecessor, §§1–3, at its submitted head](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

Define the rational functional $L(x^j)=m_j=[z^j]F(z)$ on polynomials. For each $n\ge1$ the [real measures](real.md) show there is a unique monic polynomial $q_n$ of degree $n$ orthogonal to $1,\ldots,x^{n-1}$ for $L$. The approximant is of type $(n-1,n)$, matching the Taylor series through degree $2n-1$ at zero. Write $R_n$ for its rational value at $z=1$. The polynomial $q_n$ is in the moment variable $x$, so its reversed polynomial is the denominator in $z$. At $z=1$, $q_n(1)$ works in both conventions.

## A common Gram lemma

Write $K=\mathbb Q_2(\sqrt2)$, let $\pi_2=\sqrt2$, and use residue field $\mathbb F_2$. We will give half-integers $e_0,e_1,\ldots$ with $e_0=0$ and $e_{i+1}-e_i\ge1/2$. Set $d_i=\pi_2^{2e_i}$, so $v_2(d_i)=e_i$. Suppose the infinite matrix
$$
 C_{ij}=\frac{2m_{i+j}}{d_i d_j}
$$
is integral over the valuation ring and each leading principal minor is a unit. The orthogonality equations in the basis $x^i/d_i$ then show that in $q_n(x)=\sum_{i=0}^n a_i x^i$, $a_n=1$ and $v_2(a_i)\ge e_n-e_i$: the unknowns $a_i d_i/d_n$ solve a linear system on the leading $n\times n$ block of $C$, with right side $-C_{jn}$ and integral inverse. Thus $q_n(1)$ is a unit. The squared norm $L(q_n^2)$ is the ratio of the leading Hankel determinants of orders $n+1,n$; triangular elimination using the monic orthogonal polynomials proves this identity. Replacing the Hankel matrices by the scaled matrices $C$ gives
$$
 v_2(L(q_n^2))=2e_n-1.
$$
The Padé identity at 1 is
$$
 (F(1)-R_n)q_n(1)^2=\sum_{k\ge0} L(x^k q_n(x)^2).
$$
The formal polynomial-remainder identity is derived at general $y=1/z$ in [the real calculation](real.md). The identity specializes dyadically since $m_j\to0$. For $k\ge1$ every term on the right at index $k$ has valuation at least
$$
 (e_n-e_i)+(e_n-e_j)+(e_{i+k}+e_j-1)
 =2e_n-1+e_{i+k}-e_i>2e_n-1 .
$$
The gain grows at least as $k/2$. Hence the constant-index term uniquely determines $v_2(R_n-\eta)=2e_n-1$.

## The original germ

Here $2m_j=c_j/(2j+1)$ and $e_j=2j-s_j$. The valuation of $C_{ij}$ is $s_i+s_j-s_{i+j}$, the number of binary carries in adding $i,j$. Thus its residue is $\binom{i+j}{i}\pmod2$. By Vandermonde's identity the leading block of order $n$ reduces to $PP^{\mathsf T}$, with $P_{ik}=\binom ik$ for $0\le i,k<n$. This lower triangular matrix has diagonal 1. The required increments of $e_j$ are $1+v_2(j+1)$. The Gram lemma gives
$$
 v_2(R_n-\eta)=4n-2s_n-1.                                                \tag{1}
$$

## The quadratic substitution

The moment formula is
$$
 2m_j=2^{-j}c_j h^{\ast}_j,\qquad h^{\ast}_j=\sum_{a=0}^j\frac1{2a+1}.
$$
It follows from differentiating the beta integral for the density in [the real calculation](real.md). Write $h_j=v_2(j+1)$. We first prove $v_2(h^{\ast}_j)=2h_j$. With $N=j+1$ and $h=v_2(N)$, pairing each odd $t$ with $2N-t$ gives $h^{\ast}_j=N\sum_{1\le t<2N,\ t\text{ odd}}1/(t(2N-t))$. Modulo $2^{h+1}$ the inner sum is $-\sum t^{-2}$. The odd residues run through a whole number of reduced residue systems modulo $2^{h+1}$, and inversion permutes the classes. Thus this sum is congruent to $-\sum t^2=-N(4N^2-1)/3$, of valuation exactly $h$. The formula includes odd $N$.

Put $b_i=i-s_i=v_2(i!)$ and $e_i=b_i+h_i/2$. Then $e_{i+1}-e_i=(h_i+h_{i+1})/2\ge1/2$. The valuation of $C_{ij}$ is
$$
 v_2\binom{i+j}{i}+2h_{i+j}-\tfrac12(h_i+h_j).                        \tag{2}
$$
For $h_i=h_j=r$, write $i=2^{r+1}a+2^r-1$, $j=2^{r+1}b+2^r-1$. Both indices are even when $r=0$ and odd otherwise, so $h_{i+j}=0$. Their bottom $r$ ones cause $r$ carries, followed by a zero bit in both numbers which clears the carry. The subsequent carries are those of $a+b$. Thus (2) vanishes exactly when $\binom{a+b}{a}$ is odd.

For $h_i=r<h_j=s$, the pre-scaling valuation $v_2\binom{i+j}i+2h_{i+j}$ is at least $s$. If $r>0$, a carry starts at bit 0 and propagates through bit $s-1$ since $j$ has ones in those places. For $r=0$ the index $i$ is even. If $i=0$ or $2^s\mid i$ then $h_{i+j}\ge s$. Otherwise put $t=v_2(i)<s$. There are at least $s-t$ carries from positions $t$ through $s-1$, while $v_2(i+(j+1))=t$. In either case (2) is strictly positive. Interchanging $i,j$ gives the opposite ordering.

Reduction modulo $\pi_2$ now splits the leading block into classes indexed by $r=h_i$. Within each class that occurs among $0,\ldots,n-1$, the successive $a$ form an initial interval beginning at zero. Its block is the same unit Pascal Gram as for the original germ. Every leading principal determinant of $C$ is therefore a unit. Applying the lemma gives the exact valuation
$$
 v_2(R_n-\eta)=2n-2s_n+v_2(n+1)-1.                                     \tag{3}
$$
Equations (1) and (3) are at the specialized rational approximants, so clearing the Padé coefficients or later removing their common divisor cannot alter the claimed valuations.
