# Odd Smith profiles

We prove [(3)](proof.md). All valuations and integral operations
here are at an odd prime $p$ with $p^2>2n$. Use the
[local notation](local.md). Smith pivots can be obtained
by taking an entry of minimum valuation, clearing its row
and column by integral operations and repeating. The minimum
valuation among minors of each size is unchanged by invertible
integral operations by Cauchy–Binet, applied in both directions.
Consequently the negative valuations of the pivots in descending
order have initial sums equal to the largest pole orders.

## 1. Small primes on the linear scale

Take $\epsilon n\le p\le2n/3$ at fixed $\epsilon>0$ and all
sufficiently large $n$. The scaled $H_0$ in §2 of the local
proof is then invertible modulo $p$ by its lemma. Appending
the correspondingly scaled $H_1$ retains integrality. Right
multiplication by the inverse of the first scaled block on
its columns gives diagonal pivots of orders three on high
rows and two on low. The appended columns can be cleared
integrally. For $S$ the same calculation uses order two on
every row since $H_1^{-1}$ contributes one power on high
labels. In particular $p^2M$ is invertible modulo $p$.

The high count is
$n/2-(p/2)\operatorname{dist}(n/p,\mathbb Z)+O(1+n/p)$.
Indeed, in the variable $i/p$ the high length in $[0,n/p)$
is half the endpoint minus half its distance to an integer.
Each full or partial period has error $O(1)$ in the count.

## 2. A common elimination in the other two bands

For $2n/3<p\le2n$, the high labels form the interval
$B=[b+1,\min(p,n)-1]$, of size $h$. There is just one label
per high residue. Put $t=(n-p)_+$. The low residues
$r=0,\ldots,b$ consist of the pairs $\{r,r+p\}$ for $r<t$
and the singletons
$$
                     A=[t,b],\qquad k=b+1-t .
$$
This describes all labels since $p$ is odd. The high block
of $H_0$ times $p^3$ reduces to $-4\operatorname{diag}(B_s)$.
The coupling from high $s$ to either low label of residue $r$
times $p^2$ reduces to $B_s/(s-r)$ by (7).

Eliminate the high square block. In $R$ both couplings have
pole order at most two, so clearing uses integral operations.
The new entries coming from the high columns of $H_1$ in
the low rows are integral since the row multipliers contain
$p$. In $S$ the high rows of the first block have been scaled
by $p$ times units and the low rows by units. Thus the pivot
cost is two and clearing is still integral. In both cases
the remaining first block is the same Schur complement,
up to units multiplying rows. The appended block still gives
unit columns on every remaining label. These statements
also follow by the block factorization into two unit triangular
matrices and diagonal blocks. The original coupling times
the pivot inverse, and the inverse times the opposite coupling,
are integral in both normalizations.

The high elimination changes low entries by terms of pole
order at most one. Thus the $2t$ paired labels have invertible
square block after multiplying by $p^2$, reducing before row
units to the blocks $A_r F_2$. Here $\det F_2=-4$.
Eliminate this part as well. Its couplings to the singletons
have pole order at most one since they join different low
residues. The induced correction on the singletons is integral.
In the original $H_0$ the singleton block was integral.
Thus the remaining first block has pole order at most one,
and after multiplying by $p$ its reduction up to row units is
$$
          \frac14\,C^t\operatorname{diag}(B_s) C,\qquad
             C_{s,r}=\frac1{s-r}\quad(s\in B,\ r\in A).              \tag{8}
$$
This is the negative Schur correction for the high block with
leading factor $-4$. Its rank counts the remaining pivots of
order one. The other pivots are units since the remaining
appended columns include the corresponding diagonal units.

For $n\le p\le2n$, $h=n-b-1\le b+1=k$. The Cauchy matrix
has full row rank, so (8) has rank $h$, including $h=0$.
This gives the last line of (3).

## 3. A shift lemma

Write $(z+1)_l=(z+1)\cdots(z+l)$. On $0,\ldots,N$ in
$\mathbb F_p$, use weights
$$
     a_j=\frac{(-1)^j}{j!(N-j)!}\,(j+1)_l^{\,2\sigma}.
$$
For the bilinear form $\sum_{j=0}^N a_j P(j)Q(j)$ on
polynomials of degree $<k$, the nullity is at most one in
either of these cases,
$$
 \begin{array}{c|ccc|c}
      &N&l&\sigma&\text{range}\\ \hline
  \text{I}& b-1 & k &-1&1\le k\le b\\
  \text{II}& b & b-k &1&1\le k<b .
 \end{array}                                                        \tag{9}
$$
All weights are defined and nonzero. In case I any nonzero
null polynomial has $P(-1)P(-k)\ne0$.

Indeed a nonzero null $P$ gives a rational function
$$
    \sum_{j=0}^N\frac{a_jP(j)}{Z-j}
              =\frac{(-1)^N A(Z)}{\prod_{j=0}^N(Z-j)} .
$$
Vanishing of the first $k$ moments gives $\deg A\le N-k$
by expansion at infinity. Residues give
$A(j)=(j+1)_l^{2\sigma}P(j)$. Thus $A$ is nonzero, which
already excludes case I when $k=b$. Form the polynomial
$$
     E(Z)=(Z+l+1)^2 A(Z+1)P(Z)-(Z+1)^2 A(Z)P(Z+1)                    \tag{10}
$$
in case I. In case II interchange just the two squared factors.
It vanishes at $0,\ldots,N-1$. Its degree is at most $N$
since the leading terms cancel, and at most $N-1$ if
$\deg P\le k-2$.

The polynomial $E$ cannot vanish identically. That would make
$A(Z)/(P(Z)(Z+1)_l^{2\sigma})$ invariant under translation
by one. Its numerator and denominator have degree below $p$.
In case I the numerator degree is at most $b-1+k$,
and in II the denominator degree is at most $2b-k-1$.
Hence the rational function is constant, since each finite
zero or pole over the algebraic closure would have an orbit
of length $p$. In case I this would force $\deg P\ge 2k$,
and in case II it would force $\deg A\ge2(b-k)>b-k$.
Both are impossible. Thus $\deg P=k-1$, proving the
nullity bound by linear combination. Also $E$ is a nonzero
multiple of $\prod_{j=0}^{N-1}(Z-j)$. In case I the points
$-1,-k-1$ are outside its zero set and (10) gives the two
asserted nonvanishings.

## 4. The middle band

For $2n/3<p<n$ we have $h=b$, $1\le k=b+1-t\le b$.
To compute the rank of (8), put $s=b+1+j$ with
$0\le j<b$. For $r\in A$ the denominators $s-r$ are
$j+1,\ldots,j+k$. Thus
$$
       \sum_{r\in A}\frac{y_r}{s-r}=\frac{P(j)}{(j+1)_k}
$$
is an invertible change from column vectors to polynomials of
degree below $k$, by partial fractions. Moreover
$$
       B_s=\frac{2(j+1)_{b+1}}{b!}
          \equiv (-1)^j\binom{b-1}j\pmod p .
$$
Indeed $2(b+1)=1$ in the field and
$\binom{j+b+1}{j}\equiv(-1)^j\binom{b-1}j$.
So (8) is equivalent up to a nonzero scalar to case I
of (9). Its nullity is at most one. When the nullspace
is nonzero, both endpoint coordinates $y_b,y_t$ of a
nonzero null vector are nonzero by evaluating $P$ at
$-1,-k$. This proves the middle line of (3), including
the possible loss of one order-one pivot.
