# Two endpoint factors from the ordinary Taylor coefficients

Use $X,Z,K$ for the Catalan, arctangent and logarithm coordinates, respectively. Suppose $G=\alpha$ has degree $d$ over $\mathbb Q$, with primitive minimal polynomial $A$. Write $c=-1/32$. The following two distinct irreducible polynomials over $\mathbb Q$ have total degree $2d$:
$$
 F_\chi(X,Z,K)=A\big(X-2ZK/c+\chi K^2/c^2\big),\qquad \chi=1,-1.
$$
They have integer coefficients here. Their substitutions in $X$ are triangular polynomial automorphisms over $\mathbb Z$, so each remains primitive. The leading coefficient in $X$ is the same for both. Comparing the coefficient of $X^{d-1}$ rules out their being associates.

**Conditional theorem.** Use the single Taylor condition, degree box $\deg_yP\le n$, $\deg_{X,Z,K}P\le s$ and maximum centered coefficient $\le e^{hn}$ from the construction. Let $h=h_s$, $\tau=\tau_s$ be the explicit rates in the [swept-contact theorem](contact.md). The input to the present proof is its conclusion (R1) below, uniform over the forms at every sufficiently large $n$ for fixed $s,d$. Write
$$
 V_s=2H_s+\log192,\qquad t=\frac{\tau}{16s(V_s+2)},\qquad
 e_s=1+\left\lfloor\frac{t}{4h}\right\rfloor .
$$
For every fixed $d$, all sufficiently large fixed $s$ satisfy $h<\tau/(16s)$. At every sufficiently large $n$, the endpoint $W(X,Z,K)=P(0,X,Z,K)$ of **every** such form satisfies
$$
                       (F_+ F_-)^{e_s}\mid W .
$$
This also holds after primitive normalization of a nonzero endpoint. The construction supplies a nonzero endpoint at every sufficiently large $n$. Since $h_s\asymp\log(s)/s^3$ and $\tau_s\asymp_d 1/(s(\log s)^2)$, the guaranteed power has size $e_s\asymp_d s/(\log s)^4$. On the common unbounded sequence of indices supplied by the Davenport–Schmidt variant in that theorem, its larger $\tau_s^*\asymp_d1/(s\log s)$ can replace $\tau_s$ in the same formulas. The proof below uses (R1) separately at each index and forces a power $\asymp_d s/(\log s)^3$ for every form on that sequence. The guaranteed factor has total degree $4d e_s$, less than $s$ for sufficiently large $s$. For example, at $d=2$ and $s=2^{96}$ the explicit rates give $e_s\ge231$, hence at least 1,848 degrees in the forced product. The [rational calculation](return_check.py) bounds the parameters without forming a sum of $2^{96}$ terms.

On the common unbounded subsequence supplied by the [contact theorem](contact.md) one may replace $\tau_s$ by $\tau_s^*$ throughout this proof. Both prime-product arguments are made separately at each index $n$. The resulting necessary power on that subsequence has order $s/(\log s)^3$ for fixed $d$.

## The formal solutions and their prime reductions

Set $v=(r-1)/(r+1)$, $y=2v/(1+v^2)$, $u=1+y$, $b=(1-v)/(1+v)$. Let
$$
 L(v)=\log((1+v)/(1-v)),\quad B(v)=\arctan v,\quad
 I(v)=2\int_0^v\frac{\arctan z}{1-z^2}\,dz,\quad
 k(v)=\log(1+u(1-u)/64).
$$
For initial values $(x,z,k_0)$ at $v=0$ denote the solution in the three coordinates by
$$
 \Psi_v(x,z,k_0)=\big(b(x+zL+I),\ b(z+B),\ k_0+k(v)\big).
$$
In particular $\Psi_0$ is the identity. With $Y$ an indeterminate, the swept-contact input is the polynomial-coefficient formal identity
$$
 P(y(v),\Psi_v(\alpha,Y,0))=O(v^{\lfloor\tau n\rfloor})
 \quad\text{in }\mathbb Q(\alpha)[Y][[v]].                         \tag{R1}
$$
A zero at a single numerical $Y$ would not give (R1).

For $p$ an odd prime let $\chi=(-1)^{(p-1)/2}$. In the following lemma $p>2s+2$ and any fixed denominator of $\alpha$ is avoided. Work over the ring of integers of $\mathbb Q(\alpha)$ localized away from $p$, with polynomial variables adjoined as needed. For $N=2s$ and a truncated series $H=\sum h_jv^j$ such that $p^{\lfloor j/p\rfloor}h_j$ is integral at $p$ for $0\le j<(N+1)p$, put
$$
 \mathcal R_p H=\sum_{a=0}^N\sum_{i=0}^{p-1}
       \overline{p^a h_{ap+i}}\,V^i w^a
    \quad\pmod{V^p,w^{N+1}}.
$$
The overline denotes reduction modulo the rational prime $p$, i.e. modulo $p\mathcal O_{\mathbb Q(\alpha)}$ after unit denominators are cleared. This map preserves sums and products. Under convolution a carry $i_1+i_2\ge p$ introduces an extra factor $p$, so those terms disappear just as $V^p$ does on the right.

For initial parameters integral at $p$, the action on the solution is
$$
  \mathcal R_p \Psi_v(x,z,k_0)
       =\Psi_V\big(x+2zw+\chi w^2,\ z+\chi w,\ k_0+cw\big)
      \pmod{p,V^p,w^{N+1}} .                                         \tag{R2}
$$
On the right each ordinary series in $V$ is taken through order $p-1$. To verify this, $y,b$ have integral Taylor coefficients and retain only their $V$ series. Since $(N+1)p<p^2$, $\mathcal R_p L=L(V)+2w$ and $\mathcal R_p B=B(V)+\chi w$ by their odd-index reciprocal coefficients. The odd coefficients of $I$ vanish. For even $j>0$,
$$
 [v^j]I=\frac{2}{j}\sum_{\substack{1\le m<j\\m\ \mathrm{odd}}}
                  \frac{(-1)^{(m-1)/2}}{m}.
$$
For $j=p+i$, $0<i<p$, the only contributing pole in the sum is $m=p$ when $i$ is odd. Its residue after multiplication by $p$ is $2\chi/i$. At $j=2p$, the residue after multiplication by $p^2$ is $\chi$. For $j=2p+i$, $0<i<p$, the denominator has at most one $p$, and all later weights have at most two. Thus $\mathcal R_p I=I(V)+\chi w L(V)+\chi w^2$. Finally write $k(v)=\log(1+a(v))$, where $a(0)=0$, $a'(0)=c$. In the first positive weight only $a(v)^p/p$ can contribute a pole. Its reduction after multiplication by $p$ is supported at $v^p$ through degree $2p-1$, with coefficient $c^p\equiv c$. Higher weights vanish because the denominators of the logarithm have at most one $p$ in this truncation. This proves (R2) and the required integrality, which also holds for polynomial substitutions by the convolution argument.

## Contact with each returned family

Let
$$
 S_\chi(Y,w)=(\alpha+2Yw+\chi w^2,\ Y+\chi w,\ cw).
$$
We claim
$$
 P(y(v),\Psi_v(S_\chi(Y,w)))=O(v^{\lfloor tn\rfloor})
                   \quad\text{in }\mathbb Q(\alpha)[Y,w][[v]] .       \tag{R3}
$$
For $0\le i<\lfloor tn\rfloor$ take primes in the class $\chi$ with $tn<p<(\tau-t)n/(2s)$, moving the upper endpoint in by a constant if necessary for the floor in (R1). Then $i<p$ and $i+2sp<\lfloor\tau n\rfloor$. By (R2), the $i$th Taylor coefficient on the left of (R3) is zero modulo $p$ as a polynomial in $Y,w$. Indeed its degree in $w$ is at most $2s$ since the initial coordinates have degrees $2,1,1$ and their evolution is affine. Every one of its coefficients is tested by a row $i+ap$ of (R1).

For the height comparison, multiply this $i$th coefficient by a fixed positive integer depending on $s,\alpha$ and by
$$
  D_s(i)=64^i\prod_{j=1}^{s}\operatorname{lcm}(1,\ldots,\lfloor i/j\rfloor)^2
$$
with an empty lcm equal to 1. This makes every coefficient integral. In one positive index $b_0$ of a basic coordinate, $L,B$ cost a single denominator at most $b_0$, $I$ costs at most two, and $k$ at most one besides $64^{b_0}$. The rational functions $y,b$ have integral series. Sort the at most $s$ positive factor indices in a monomial of index at most $i$ in decreasing order to get the asserted common clearing. At any embedding, on $|v|=1/3$, $|Y|,|w|\le1$, the coordinates of $\Psi_v(S_\chi)$ are bounded uniformly in $n$ and $|y(v)|\le3/4$. Thus Cauchy's bound before clearing is $O_{s,\alpha}(e^{hn}3^i)$ for each coefficient. The prime number theorem for the lcm gives a log-height upper bound after clearing of $hn+V_s i+o_s(n)$ uniformly for $0\le i\le tn$, including bounded $i$. The product of the primes just used has log-rate
$$
       \frac12\left(\frac{\tau-t}{2s}-t\right)>h+V_s t .
$$
The inequality follows from the displayed choice of $t$ and $h<\tau/(16s)$. The rate follows from the prime number theorem in the two reduced classes modulo 4 by partial summation. A nonzero integral coefficient divisible by this product would have absolute norm at least its $d$th power; all $d$ embeddings satisfy the contrary height bound. This proves (R3) uniformly in all the forms. [Prime number theorem in arithmetic progressions, MIT 18.785, Problem Set 9, Problem 5](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_pset9.pdf)

## The opposite prime class gives a multiplicity

Over $\mathbb Q(\alpha)$ put $B_\chi=X-\alpha-2ZK/c+\chi K^2/c^2$. The map $S_\chi$ parametrizes the whole graph $B_\chi=0$: its last two coordinates have polynomial inverse $w=K/c$, $Y=Z-\chi K/c$. Thus (R3) at $v=0$ implies $B_\chi\mid W$. If $W\ne0$, write $W=B_\chi^a Q$ with $Q(S_\chi)\ne0$. For the other prime class the change in initial parameters of (R2) sends a point $(x,z,k_0)$ to $(x+2zT-\chi T^2,\ z-\chi T,\ k_0+cT)$ with $T$ a new indeterminate. On $S_\chi(Y,w)$ the evaluation of $B_\chi$ becomes $4\chi wT+2\chi T^2$. The coefficient of $T^a$ in the composite evaluation of $W$ is therefore
$$
                    (4\chi w)^a Q(S_\chi(Y,w))\ne0.                 \tag{R4}
$$
If $a\le\lfloor t/(4h)\rfloor$, every sufficiently large opposite-class prime with $ap<\lfloor tn\rfloor$ forces (R4) to vanish modulo $p$ by (R2) applied to (R3), now using just row $ap$. Here $a\le s$ for a nonzero $W$ and $N=2s$ suffices. From the direct substitution of $W$, the coefficients in (R4) have a fixed common algebraic denominator and conjugate sizes $O_{s,\alpha}(e^{hn})$. These bounds are uniform for $a\le s$. The log-rate of the prime product is $t/(2a)\ge2h$. The same norm argument gives a contradiction. Hence $B_\chi^{e_s}$ divides $W$ for each sign. Conjugating and multiplying the distinct monic factors proves the asserted integer divisibility by Gauss's lemma.

The formal identity (R1) at bounded order would have a weaker consequence. With the current arctangent coordinate $Z$ free, the first two coordinates satisfy $X=L(v)Z+b(v)(\alpha+I(v)-B(v)L(v))$ exactly. Truncating the corresponding equation, or its product over the conjugates of $\alpha$, to any fixed Taylor degree and clearing denominators gives a polynomial in $v,X,Z$ with endpoint proportional to $A(X)$ just once. The two powers above use contact linear in $n$, the integral centered coefficients and both prime classes. The [finite replay](return_check.py) and [its output](return-output.txt) check the reductions and the transverse coefficient. The asymptotic norm and prime-product arguments are mathematical proofs.
