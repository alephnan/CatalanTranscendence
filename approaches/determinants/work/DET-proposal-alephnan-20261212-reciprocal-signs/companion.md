# Additional equations for a quadratic companion

Here $F(X)=X^2-rX+\sigma$ with $r,\sigma\in\mathbb Q$ fixed. The number $\theta\in\mathbb Q_2$ is the second evaluation in [the moment calculation](moments.md). We impose equations on the actual matrices and draw consequences in both cases $F(\theta)=0$ and $F(\theta)\ne0$. No hypothesis on $F(G)$ is needed to do this.

## 1. Consecutive rows and shifts

Let $I\ge1$, $\ell\ge0$, $I+\ell\le g$, with $I\ge3$ if $\ell>0$. Denote by $T$ the right shift on the column polynomials, multiplication by $x$ without truncation. Suppose $w=(u,v)\in\mathbb Z_2^{2n}$ has both degrees below $n-\ell$, and for $j=0,\ldots,\ell$,
$$
 \begin{aligned}
      B T^ju + A T^jv &=0,\\
      B_i^R T^jv + A_i^R T^j(rv-\sigma u)&=0\qquad(L+\ell\le i<L+\ell+I),
 \end{aligned}                                                       \tag{C1}
$$
where the rows in the second line are (M1) with
$$
              P=t^i R(t),\qquad D_*=0,\qquad
              R(t)=(1-t)^h(1+t)^{g-I-\ell}.
$$
These rows are integral linear combinations of the upper rows with indices from $L$ through $C-1$. Thus the first equation of (C1) holds on these rows as well.

**Conclusion.** Put $J_0=I+\ell$. For all $N$ we have the following alternatives with uniform logarithmic losses, depending on $r,\sigma$.

* If $F(\theta)\ne0$, each nonzero $f\in\{u,v\}$ with first nonzero index $e$ satisfies
$$
              \nu f_{e+k}\ge J_0-k-O(\log(N+2))\quad(0\le k<n-e).     \tag{C2}
$$
* If $F(\theta)=0$, set $\alpha=r-\theta$ and $f=v-\alpha u$. For the rational moments extended by linearity to $\mathbb Q_2$,
$$
       H_k(f)=\int_0^1 x^k\phi_f(x)\,dx
              =\sum_a\frac{[x^a]\phi_f}{k+a+1},
$$
one has
$$
       H_k(f)=0 \quad (0\le k<\ell),\qquad
       \nu H_k(f)\ge J_0-k-O(\log(N+2))\quad(0\le k<J_0).             \tag{C3}
$$
In the integral notation the coefficients are applied to the rational monomial integrals after integration.

## 2. Elimination in the companion

Let $S_i^R(f)=S(t^iR,\phi_f)$. Since $i\ge L$ here, $B_i^R+\theta A_i^R=S_i^R$ by (M3). Put $\alpha=r-\theta$ in either case. From the first line of (C1),
$$
        A_i^R T^j(v-\theta u)=-S_i^R(T^ju).
$$
Subtracting $\alpha$ times this equation in the second line gives
$$
        F(\theta) A_i^R T^ju = S_i^R\big(T^j(v-\alpha u)\big).        \tag{C4}
$$
If $F(\theta)\ne0$, both $A_i^R T^ju$ and $A_i^R T^jv$ therefore have valuation at least $i-O(\log(N+2))$. The valuation loss from dividing by the nonzero fixed $F(\theta)$ is constant. We have $A_i^R T^jf=A_{i-j}^R f$, so this covers every effective index $p=i-j$ in $[L,L+J_0)$. As in (M4), now with $w_0=g-I-\ell$,
$$
    A_p^R f=4(-1)^h 2^{6N-p-w_0}
        [t^{p+w_0-6N}]\,(1+2t)^{w_0}g_*(t)f(2t).
$$
Indeed the reciprocal of the extra factor contributes $t^{-w_0}(1+t)^{w_0}$. With the common zero prefix stripped from $f$ itself, (G1) of [the gap estimate](gap.md) applies to $(t^{-e}f)(2t)$, with $D=L+w_0-6N-e>0$, length $J_0$, and $W=(1+2t)^{w_0}(1-2t)^{6N}$. The gap coefficients have valuation at least $2p+w_0-6N-2-e-O(\log(N+2))$, which exceeds $J_0$ for large $N$. Tail coefficients at index $k\ge J_0-1$ have valuation at least $k$. This proves (C2) for $J_0\ge2$, and the length-one estimate follows from integrality.

Suppose instead that $F(\theta)=0$. Then $S_i^R(T^jf)=0$ by (C4). For $1\le j\le\ell$,
$$
 S_{i-1}^R(T^{j-1}f)-S_i^R(T^j f)
      =\left(\sum_a [t^a]R\, m_{i-1+a}\right)H_{j-1}(f).
$$
When $\ell>0$, choose consecutive indices $i-1,i$ of (C1) with $i-1$ even. This is possible by $I\ge3$. The rational coefficient in parentheses is strictly positive by the real integral defining $m_a$, since the polynomial $t^{i-1}R(t)$ is nonnegative on $[-1,1]$ and positive on $(0,1)$. Thus $H_{j-1}(f)=0$. Iterating the same identity gives $S_i^R(T^j f)=S_{i-j}^R(f)$. Consequently
$$
                        S_p^R(f)=0\qquad(L\le p<L+J_0).              \tag{C5}
$$

## 3. Inverting the moment block

Write $H'_k=[t^k]R(t)\sum_{j\ge0}H_j(f)t^j$, so $\nu H'_k\ge-O(\log(N+k+2))$. Expanding (C5) gives
$$
      0=2^{-p} S_p^R(f)
       =\sum_{k\ge0}2^{-p-k}m_{p+k}\,2^k H'_k .
$$
The terms with $k\ge J_0$ sum to an element of valuation at least $J_0-O(\log(N+2))$. We show that the inverse of the square matrix $2^{-p-k}m_{p+k}$, $L\le p<L+J_0$, $0\le k<J_0$, has entry valuations at least $-O(\log(N+2))$.

The two parity blocks are square since $L$ is even. In either nonempty block, with indices $a,b$ starting at zero, the entries are
$$
  4^{-d-a-b}\int_0^1 x^{d+a+b}(1-x)^{-1/2}\,dx,\qquad
        d=L/2\ \text{or}\ L/2+1 .
$$
These are rational Gram entries in the basis $(x/4)^a$, with weight $4^{-d}x^d(1-x)^{-1/2}$. Use the orthogonal polynomials
$$
 \begin{aligned}
 p_j(x)&=\frac{1}{j!\,x^d(1-x)^{-1/2}}
          \frac{d^j}{dx^j}\left(x^{d+j}(1-x)^{j-1/2}\right)\\
       &=\sum_{a=0}^j (-1)^a \binom{d+j}{j-a}\binom{j-1/2}{a}
                    x^a(1-x)^{j-a}.
 \end{aligned}
$$
The second formula is the product rule. In the scaled basis the coefficients are integral at two since
$\nu(4^a\binom{j-1/2}{a})=a-\nu(a!)\ge0$. The leading coefficient in ordinary powers is $(-1)^j\binom{d+2j-1/2}{j}$ by binomial convolution. Integration by parts $j$ times proves orthogonality to all lower degrees, with all boundary terms zero, and gives the squared norm
$$
     h_j=4^{-d}\binom{d+2j-1/2}{j}
           \frac{(d+j)!}{\prod_{a=0}^{d+j}(j+1/2+a)} .
$$
The last factor is the beta integral obtained after the derivatives are transferred to $p_j$. Hence
$$
           \nu h_j=1-d+\nu((d+j)!)-\nu(j!)
                  =1-s_2(d+j)+s_2(j)
$$
where $s_2$ counts binary ones. This is $O(\log(N+2))$ in absolute value. If $U$ is the matrix of the polynomial coefficients in the scaled basis, the inverse Gram matrix is $U^{\mathsf T}\operatorname{diag}(h_j^{-1})U$, proving the asserted inverse bound.

It follows that $\nu H'_k\ge J_0-k-O(\log(N+2))$ for $0\le k<J_0$. The formal inverse of $R$ has integral coefficients, so the same bound holds for $H_k(f)$. This proves (C3).
