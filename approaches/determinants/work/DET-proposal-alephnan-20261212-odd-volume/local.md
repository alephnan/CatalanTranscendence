# Reduction by quotient labels

Use [(1)](proof.md), always at $X=0$. Write $v_i=T_i$,
$v'_i=T'_i$ and
$$
 w_i=\frac{v_i}{2i+1}+\frac1{(2i+1)^2}
     =\frac{v_{i+1}}{2(i+1)}
$$
with the corresponding derivative $w'_i$. Write $F_m,K_m$
for the $m$ by $m$ matrices of divided differences of $v,w$
on $0,\ldots,m-1$, respectively, with the derivatives on the
diagonal. Thus $F_n=H_0$. The quotient-label reduction is
related to [#167, (8)](https://github.com/alephnan/CatalanTranscendence/blob/f76ab47deec8c88a0ba4013fda68c2f00961ee7b/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-signed/local.md),
unreviewed. We prove what we need below, including full rank
in the actual specialization.

## 1. Entry bounds

For odd $p$ write $\nu=\nu_p$. The recurrence and its derivative
give
$$
 \begin{aligned}
 c_i v_i &= \sum_{j<i}\frac{c_j}{2j+1},\\
 c_i v'_i &= \sum_{j<i}\frac{c_j}{2j+1}
      \left(-\frac2{2j+1}+
       \sum_{\ell=j}^{i-1}\left(\frac1{\ell+1}-\frac2{2\ell+1}\right)\right).
 \end{aligned}                                                       \tag{6}
$$
Indeed each term uses the multiplier product from $j$ through
$i-1$ and one extra inverse odd denominator. Differentiating
these gives the parenthesis. The initial value and derivative
vanish. Factorial valuations give
$0\le\nu(c_i)\le\lfloor\log_p(2n)\rfloor$ in the required range.
So each entry of $R$ and $S$ costs $O(\log_p(2n))$ powers
of $p$, including the division by a difference. Both have
integral entries above $2n$. For primes through $\sqrt{2n}$
this costs $O(n^{3/2}\log(2n))$ in any log minor denominator
and $O(\sqrt n\log(2n))$ to clear all entries.
From $\sqrt{2n}$ to $\epsilon n$ the entry cost is bounded
absolutely, so these respective log costs are $O(\epsilon n^2)$
and $O(\epsilon n)$ by the prime number theorem.

Suppose $p^2>2n$. Write $b=(p-1)/2$ and each label as
$kp+r$ with $0\le r<p$. Call $r\le b$ low and $r>b$ high.
We have $\nu(c_{kp+r})=\mathbf1_{r>b}$. Hence by (6)
the maximum poles for $v_i$ are one on low labels, two on
high. Derivatives cost at most one more power. For
$0\le i\le b$ both are integral.

## 2. Leading terms

Set $L(Z)=\prod_{r=0}^b(Z-r)$ and define nonzero scalars in
$\mathbb F_p$ by
$$
        A_r=L'(r)/b!\quad (r\le b),\qquad
        B_s=2L(s)/b!\quad (b<s<p).
$$
The following congruences hold whenever the indicated
labels are present,
$$
 \begin{array}{ll}
  p v_{kp+r}\equiv A_r v_k,&p^2 v'_{kp+r}\equiv A_r v'_k,\\
  p^2 v_{kp+s}\equiv B_s w_k,&p^3 v'_{kp+s}\equiv B_s w'_k
 \end{array}
           \qquad(\bmod p).                                         \tag{7}
$$
Indeed $k\le b$ on low labels and $k<b$ on high ones,
so quotient denominators are units. Use an increment $pY$
with $Y^2=0$ on the original labels and $Y$ on the quotients.
Start at zero with both terms zero. Within each half
the consecutive scalar ratios are $(2r+2)/(2r+1)$ by the
product for $L$ and the scaled additive terms vanish.
At the step $b\to b+1$, use $A_b=B_{b+1}=1$ and
$2(kp+b+pY)+1=p(2k+1+2Y)$. The recurrence times $p^2$ gives
exactly $w_k+Yw'_k$. At $p-1\to0$ use $B_{p-1}=-A_0$.
The recurrence times $p$ now gives
$2(k+1+Y)A_0(w_k+Yw'_k)=A_0(v_{k+1}+Yv'_{k+1})$.
The two coefficients prove (7).

In $F_n$ a block in one high residue of size $m$ thus
reduces to $B_s K_m$ after scaling by $p^3$. In one low
residue it reduces to $A_r F_m$ after scaling by $p^2$.
Distinct residues cost at most two powers, and distinct
low residues at most one, by the unit difference. In
particular multiplying the high rows by $p^3$ and the low
rows by $p^2$ gives an integral matrix that reduces, with
high labels first, to a block lower triangular matrix
with these diagonal blocks.

## 3. Nonzero quotient determinants

**Lemma.** Over $\mathbb Q$, $F_m$ is invertible for all
$m\ge2$ and $K_m$ for all $m\ge1$. In contrast $F_1=0$.

For $m<50$ both theorems use only the first two lines of
[`DET-20261212.odd-volume-checks`](https://github.com/alephnan/CatalanTranscendence/blob/9d7ea026d398450c1a40a82e6aa60d4229e0aa1e/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/output.txt#L1-L2).
The [finite certificate](controls.md#1-small-determinants-and-smith-powers)
computes $\det F_m$ for $2\le m<50$ and $\det K_m$ for
$1\le m<50$ modulo $1000003$. All 97 residues are nonzero.
The sampled volume and pairing rates play no role in the proof.

For $m\ge50$ choose an odd prime $q$ with
$$
       (m+1)/2<q<3(m+1)/5<2m/3
$$
by [Nagura, 1952, pp. 177 and 180, theorem with parameter five](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=1).
The source statement, a prime between $x$ and $6x/5$
for $x>25$, was checked. Thus $q\ge29$, $q^2>2(m+1)$
and $3q/2<m<2q$. In the reduction of $F_m$ at $q$,
each low residue occurs twice, each high one once or
twice. The determinants that can occur are
$$
             \det F_2=-4,\qquad \det K_1=-4,\qquad
             \det K_2=836/81 .
$$
They are units at $q$ since $836=4\cdot11\cdot19$.

For $K_m$ instead take the divided differences of
$v_j/(2j)$ on $j=1,\ldots,m$, using derivatives of that
quotient. These are exactly $K_m$ by translation.
At every nonzero residue the same reduced diagonal blocks
occur up to the scalar $1/(2r)$, since the extra derivative
term costs one power less than the derivative bound.
All low nonzero residues still occur twice.
At residue zero the sole label is $j=q$. Treat it as high.
Its value has pole at most two, and (7) gives
$$
 q^3\left(\frac{v'_q}{2q}-\frac{v_q}{2q^2}\right)
        \equiv A_0\,\frac{v'_1-v_1}2=-4A_0\pmod q .
$$
The distinct-residue bounds still hold with this designation.
Thus the scaled reductions for both matrices are invertible,
proving the lemma.

For each fixed $\epsilon>0$, in the range $\epsilon n\le p\le2n/3$
all block sizes are bounded in terms of $\epsilon$, and each
low block has size at least two. By the lemma, for sufficiently
large $n$ all required determinants are units at $p$.
This last qualification is essential. For example $p=11,19$
can kill the leading $K_2$ block.
