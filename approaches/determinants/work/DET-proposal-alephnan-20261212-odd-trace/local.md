# Graph estimates and the necessary odd divisor

This note proves the lower bound needed here from the
recurrence. It follows the argument of
[#169, local reductions and (9)–(11)](https://github.com/alephnan/CatalanTranscendence/blob/b97a1353d556729c83e149b970a66641c19e3021/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/smith.md),
an unreviewed comparison. We need the lower bound even
when imposing all the trace equations.

## 1. Entry formulas

Use [(1)](proof.md) at $X=0$, and set $w_i=T_{i+1}/(2i+2)$
with formal derivative $w'_i$ of that quotient.
Write $F_m,K_m$ for the divided-difference matrices on
$0,\ldots,m-1$ of $T,w$ including derivatives on the
diagonal. In particular $F_n=H_0$. Iteration gives
$$
 c_i T_i=\sum_{j<i}\frac{c_j}{2j+1}.
$$
For $c_i T'_i$ multiply each summand by
$-2/(2j+1)+\sum_{l=j}^{i-1}(1/(l+1)-2/(2l+1))$,
by differentiating the multiplier product from $j$ to $i-1$
and the extra inverse odd factor at $j$. Factorial valuations
give $0\le\nu_p(c_i)\le\lfloor\log_p(2n)\rfloor$ for odd
primes. Thus the pole orders in $H_0$ and $M$ at odd $p$
are at most $O(\log_p(2n))$, including division by a difference.
No such prime above $2n$ is needed. At two (1) or these sums
give cost $O(n)$ powers per entry by the same factorial formula.
Hence the log of a common denominator is $O(n)$ by the prime
number theorem. In particular $a_p=\max(0,\max_{i,j}-\nu_p(M_{ij}))$
satisfies $\sum_{2<p\le\sqrt{2n}}a_p\log p=o(n)$.

For $p^2>2n$ put $b=(p-1)/2$. Call residues through $b$ low,
the rest high. With $L(Z)=\prod_{i=0}^b(Z-i)$ put
$A_i=L'(i)/b!$ at low $i$ and $B_s=2L(s)/b!$ at high $s$.
All these scalars are units. Then
$$
 \begin{array}{ll}
    pT_{kp+i}\equiv A_i T_k,&p^2 T'_{kp+i}\equiv A_i T'_k,\\
    p^2 T_{kp+s}\equiv B_s w_k,&p^3 T'_{kp+s}\equiv B_s w'_k
 \end{array}
                 \qquad(\bmod p).                                   \tag{6}
$$
Indeed the low and high values of $\nu_p(c_j)$ are zero and
one, so the displayed quantities are integral by the sums.
All $T_i,T'_i$ for $0\le i\le b$ are integral.
Use increments $pY$ on the original grid and $Y$ on the
quotient grid with $Y^2=0$. The scaled formulas start
at zero. Within either half the scalar ratio is
$(2i+2)/(2i+1)$ and the scaled additive term vanishes.
Going from $b$ to $b+1$, $A_b=B_{b+1}=1$ and the recurrence
times $p^2$ gives exactly $w_k+Yw'_k$ since the denominator
is $p(2k+2Y+1)$. At $p-1$ we have $B_{p-1}=-A_0$.
The next value multiplied by $p$ reduces to
$2(k+1+Y)A_0(w_k+Y w'_k)=A_0(T_{k+1}+Y T'_{k+1})$.
Only quotients $k<b$ occur on high labels and $k\le b$ on low.
This proves (6).

## 2. The smaller band

Scaling high rows of $H_0$ by $p^3$ and low rows by $p^2$
gives a block lower triangular reduction with high labels
first. Within a high residue of size $m$ the block is
$B_s K_m$ by (6), and within a low residue it is
$A_i F_m$. Between distinct residues the original poles
are at most two, and at most one between distinct low residues.

Here $K_m$ is nonsingular over $\mathbb Q$ for $m\ge1$ and
$F_m$ for $m\ge2$. For $m<50$ the [finite proof](controls.md#1-finite-determinant-lemma)
uses exactly lines 1–2 of [`DET-20261212.odd-trace-controls`](output.txt),
identical to the [two archived lines](https://github.com/alephnan/CatalanTranscendence/blob/012350bab21b13717b86481989ee5a0f6fe0f7df/docs/knowledge/inputs/DET-proposal-alephnan-20261212-odd-volume/output.txt#L1-L2).
Every one of the $97$ determinant residues modulo $1000003$
is nonzero. No sampled rate is a premise here.
For $m\ge50$ take $(m+1)/2<q<3(m+1)/5<2m/3$ prime by
[Nagura, pp. 177 and 180, theorem for parameter five](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf#page=1),
whose statement for arguments above $25$ was checked.
At this $q$, each low residue of $0,\ldots,m-1$ occurs twice,
each high residue once or twice. Thus $F_m$ has invertible
scaled reduction, since
$\det F_2=-4$, $\det K_1=-4$, $\det K_2=836/81$
are units at $q\ge29$.
For $K_m$ use instead $T_j/(2j)$ on $1,\ldots,m$.
The nonzero residues retain those blocks up to unit factors
since the derivative of $1/(2j)$ costs nothing there.
At zero the sole label is $q$ and has pole at most two.
Treat it as high. Its derivative multiplied by $q^3$
reduces to $A_0(T'_1-T_1)/2=-4A_0$ by (6).
This proves nonsingularity in both cases.

Now fix $\epsilon>0$. On $\epsilon n\le p\le 2n/3$ every
low block has size at least two and all sizes are bounded
in terms of $\epsilon$. The finitely many required determinants
are therefore units at $p$ for all sufficiently large $n$.
Since $H_1^{-1}$ scales the high rows by $p$ times units
and low rows by units, $p^2M$ is then invertible on reduction.
Both inputs in (3) must be divisible by $p^2$.

## 3. The middle band

For $2n/3<p<n$, let $t=n-p$, $A=[t,b]$ and $B=[b+1,p-1]$.
The low residues below $t$ have pairs $i,i+p$ and $A$ consists
of $k=b+1-t$ low singletons. Put $x=v$ or $x=H_1^{-1}u$.
By (3), $H_0x$ and $H_0 D x$ have integral low coordinates and
high poles at most one. All inputs $x$ are integral at $p$.

The high square block times $p^3$ reduces to
$-4\operatorname{diag}(B_s)$. Its coupling to either low
label of residue $i$ times $p^2$ reduces to $B_s/(s-i)$.
Thus the high coordinates of $x$ are divisible by $p$,
and then so are each low pair by the leading $A_i F_2$
blocks. Eliminating the high variables changes low entries
by terms of pole order at most one and preserves integrality
of the low right side, since the row multipliers are divisible
by $p$. The paired block thus still has invertible reduction
after multiplication by $p^2$. Its coupling to singletons
has poles at most one, so eliminating it changes singleton
entries by integral terms. The original singleton block was
integral. Consequently the remaining matrix multiplied by $p$
reduces to
$$
        \tfrac14 C^t\operatorname{diag}(B_s) C,\qquad
                C_{s,i}=1/(s-i)\quad(s\in B,\ i\in A).              \tag{7}
$$
The reductions of $x_A$ and $(D x)_A$ both lie in its kernel.

For completeness that kernel has dimension at most one,
and a nonzero vector has both endpoint entries nonzero.
Write $s=b+1+j$ with $0\le j<b$. Then
$B_s\equiv(-1)^j\binom{b-1}j$. Passing from $y$ to the
numerator polynomial in
$\sum_{i\in A}y_i/(s-i)=P(j)/(j+1)_k$ is invertible onto
polynomials of degree below $k$. Here $(Z+1)_k=\prod_{i=1}^k(Z+i)$.
If $y$ is a nonzero null vector then
$$
 \sum_{j=0}^{b-1}\frac{(-1)^j P(j)j^l}{j!(b-1-j)!(j+1)_k^2}=0
              \qquad (0\le l<k).
$$
Replacing $j^l$ by $1/(Z-j)$ gives a rational function with
numerator degree at most $b-k-1$ over $\prod_{j=0}^{b-1}(Z-j)$,
by expansion at infinity. Its residues give a nonzero polynomial
$R$ of degree at most $b-k-1$ with $R(j)(j+1)_k^2=P(j)$.
Thus $k<b$. The polynomial
$$
       (Z+k+1)^2 R(Z+1)P(Z)-(Z+1)^2 R(Z)P(Z+1)
$$
has degree at most $b-1$ by leading cancellation and vanishes
at $0,\ldots,b-2$. It cannot vanish identically, since then
$R(Z)(Z+1)_k^2/P(Z)$ would be translation invariant.
Both degrees are below $p$, so no finite zero or pole can
have its full orbit in this nonconstant function.
Hence $\deg P=k-1$ and the displayed polynomial is nonzero
at $-1,-k-1$. This forces $P(-1)P(-k)\ne0$, proving the
endpoint claim and the dimension bound by linear combination.

For $k\ge2$ this rules out a nonzero $x_A$ on reduction,
since a line with both endpoints nonzero cannot be invariant
under the distinct diagonal labels. Now all $x$ coordinates
are divisible by $p$, so the high equations force the high
coordinates to be divisible by $p^2$. Multiplication by $H_1$
costs one high power. Thus $v$ and $u$ are both divisible
by $p$. At most one prime has $k=1$ for a given $n$.
