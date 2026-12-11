# The forbidden ratios

## Rate check

Let $R_r=R(r,\lfloor5r/7\rfloor)=a_r/q_r$, with coprime integers $a_r,q_r$ and $q_r>0$. All logarithms are natural. Put $Q_n=q_nq_{5n}$ and $c=3849/250=15.396$. Call $n$ a hit in this note when $\log Q_n\le cn$.

**Claim.** Subject to the two prime-square statements in [the input review](inputs.md), there is $N_0$ such that for every pair of integer hits $N_0\le n<m$,
$$
                    m=5n\quad\hbox{or}\quad m>\frac{183}{20}n .
$$
The cap includes the smaller integer test and the strict symmetric exponent of #106. If the latter holds as a liminf, the claim applies to its low subsequence. There is no hypothesis about $G$'s algebraic degree in the spacing argument.

For $t=5/7$, set
$$
 H=(t+2)\log(t+2)-t\log t,\qquad A=2H-2\log2,\quad
 B=8\log2,\quad K=A+B,\quad h=4t+8-2H-4\log2 .
$$
Here $A=4.51496534037\ldots$ is the real error exponent, and $h=2.18329443341\ldots$ is the single-row no-carry denominator floor. For the single-hit product the floor $6h=13.09976660\ldots$ falls below $\log 4{,}844{,}179=15.3932883359\ldots$. Even the first row's entire guaranteed square mass $h$, added to $K$ by a cross determinant, gives only $12.2434372\ldots$. The new comparison uses *two* hits and the common squares in their middle rows. [Finite rate controls](replay.py) · [Three targeted index sizes](verification.txt)

## 1. A nonzero integer for each pair of distinct rows

For integers $j,k\ge0$, define the signed WZ steps
$$
 F(j,k)=(-1)^{j+k}\frac{2^{4j}(j!)^2(2j)!}
                       {\prod_{\ell=0}^{2j}(2k+2\ell+1)^2},\qquad
 W(j,k)=F(j,k)\frac{40j^2+56j+19+24jk+16k+4k^2}
                         {2(2k+4j+3)^2}.
$$
Starting at $R(0,0)=0$, the increments to the right and upward are $F$ and $W$. Substitution verifies $F(j+1,k)-F(j,k)=W(j,k+1)-W(j,k)$, so either monotone path gives the same rational. These are the normalized Theorem 3 steps. [Original WZ pair](https://dmtcs.episciences.org/articles/504/download#page=10)

Put $b_j=8j-3s_2(j)$, where $s_2$ counts binary ones. Legendre's factorial valuation gives $v_2(F(j,k))=b_j$. The polynomial multiplying $F$ in $W$ has odd numerator, so $v_2(W(j,k))=b_j-1$. Also $b_{j+1}-b_j\ge5$. On a path between rows $r<s$ on this increasing floor ray, the first vertical step is the unique step of least valuation. Thus $v_2(R_s-R_r)=b_r-1$. For two arbitrary columns one may first move horizontally to the destination column, reversing horizontal steps if necessary, and then move vertically. This gives the same dyadic formula for the unequal slopes in the comparison. The same calculation from row zero gives $v_2(q_r)=1$ for $r\ge1$. These facts use only the rational steps.

Write $U_r=|F(r,\lfloor5r/7\rfloor)|$. Telescoping the WZ identity to infinity at a fixed row gives a signed alternating tail of decreasing magnitudes whose first magnitude is $U_r$. Hence $|R_r-G|<U_r$. Stirling's formula on this positive floor ray gives $U_r=\exp(-Ar)r^{-1/2}\exp(O(1))$. Indeed the three numerator factorials contribute $+\tfrac32\log r$, and the squared ratio $\Gamma(k+1/2)^2/\Gamma(k+2r+3/2)^2$ contributes $-2\log r$ beyond the leading rates. Replacing $k/r$ with $t$ costs $O(1)$ in the log. [Stirling formula](https://dlmf.nist.gov/5.11.E1)

Let $D=\operatorname{lcm}(q_r,q_s)$. The integer $D(R_r-R_s)$ has valuation $b_r$, so
$$
 2^{b_r}\le |D(R_r-R_s)|<D(U_r+U_s).
$$
Uniformly for $s>r$, $U_r+U_s\ll r^{-1/2}e^{-Ar}$, and $s_2(r)=O(\log(r+2))$. Multiplying $D$ by the gcd therefore gives
$$
 \log(q_rq_s)\ \ge\ Kr+\log\gcd(q_r,q_s)-O(\log(r+2)).                 \tag{1}
$$
For $r=s$ the integer in this proof is zero. The distinction is essential even for pairs one row apart.

## 2. The middle rows of two hits

By the #100 floor, $\log q_j\ge (h-o(1))j$ along the entire ray. Put $u=c-5h<4.480,\ v=c-h<13.214$. At a hit $n$,
$$
 \log q_n\le (u+o(1))n,\qquad \log q_{5n}\le (v+o(1))n .
$$
If the claim fails, there are hits $n<m$ with $n\to\infty$, $m\ne5n$ and $m/n\le183/20$. Take a subsequence on which $m/n\to s$. Apply (1) to $(n,m)$ and $(5n,5m)$, and add, using the two hit budgets. Also apply (1) to the distinct middle rows $(m,5n)$. Dropping their gcd terms gives
$$
       6K\le c(1+s),\qquad K\min(s,5)\le v+us .
$$
Since $K>10.060$, the first inequality forces $s>2.92$. If $s\le5$, the second forces $s<2.37$, a contradiction. For $s\ge5$ it forces
$$
                  s\ge (5K-v)/u > 8.25 .
$$
In particular, sufficiently late ratios of any such subsequence lie in $[8.25,9.15]$. This also excludes the case in which $m/n\to5$ while $m\ne5n$. At the original integer budget these same inequalities alone give $s\ge8.28506657\ldots$ for the noncoincident case.

## 3. Common prime squares throughout the remaining interval

For $z=r/p$, the proportional no-carry criterion of #100 protects $p^2\mid q_r$ on compact interiors with
$$
  z>7/38,\qquad \{2z\}+\{5z/7+1/2\}<1 .
$$
The first restriction places $p$ inside the endpoint denominator range. In an open cell with $i=\lfloor2z\rfloor,\ j=\lfloor5z/7+1/2\rfloor$, these conditions give exactly $a<z<b$, apart from boundaries, where
$$
 \begin{split}
 a&=\max(i/2,\,7(2j-1)/10,\,7/38),\\
 b&=\min((i+1)/2,\,7(2j+1)/10,\,7(2i+2j+1)/38,\,37).
 \end{split}
$$
We retain $p/n\ge1/4$. For $r=5n$ or $m\le9.15n$, $z\le36.6<37$. Thus $0\le i\le74,\ 0\le j\le27$ suffice, giving 94 nonempty disjoint open cells.

For a closed ratio box $[L,U]$, write $y=p/n$. A cell $(a,b)$ for row $5n$ and a cell $(d,e)$ for row $m$ certify every $y$ in the interval
$$
 \left(\max(1/4,5/b,U/e),\ \min(5/a,L/d)\right).                    \tag{2}
$$
Empty intervals are discarded. Indeed $5/y\in(a,b)$ and $(m/n)/y\in(d,e)$ for every ratio in the box. For a fixed box, no two of these intervals overlap in positive length, because at any one ratio their labelled cells are disjoint.

Denote twice the sum of their lengths by $g(L,U)$. Trim each open interval before applying #100. Both row/prime ratios stay in compact interiors uniformly over the closed ratio box, and their coarse indices are bounded. The strict margins absorb the column floors and the finitely many exceptional numerator primes disappear as $n$ grows. The prime number theorem gives the length of each trimmed interval as the limit of its log-prime mass divided by $n$. Removing the trimming gives
$$
       \liminf \frac{\log\gcd(q_{5n},q_m)}n\ \ge\ g(L,U)
$$
on any sequence in that box. [Prime number theorem](https://dlmf.nist.gov/27.12.E1)

At least one of the 90 boxes $[i/100,(i+1)/100]$, $825\le i<915$, contains infinitely many ratios of the alleged counterexample sequence. Since $m>5n$ there, (1) and the hit budgets require $5K+g(L,U)\le v+uU$. Direct rational evaluation of (2) gives
$$
       \min_{825\le i<915}\bigl[g(L,U)+50.300-13.214-4.480U\bigr]
           > 0.00652 .
$$
The minimum is attained at $i=914$. The [replay](replay.py) tests every rational interval, disjointness, and the exact minimum displayed in [the output](verification.txt). The strict surplus contradicts the necessary inequality in every box and proves the claim, on its stated inputs.

A separate skeptical calculation uses $x=p/(5n)$ and $\lambda=m/(5n)$. On $x\ge1/25$ the floor jumps give 63 protected bands for one row, merging adjacent open intervals up to finitely many boundary points. For two bands $(a,b)$ and $(d,e)$ consider the raw width $w(\lambda)=\min(b,\lambda e)-\max(a,\lambda d)$. In each of $[33/20,9/5]$, $[9/5,181/100]$ and $[181/100,183/100]$, retain pairs with nonnegative width at both ends. Concavity gives a nonnegative width throughout and bounds the sum of widths below by its endpoint chord. The intervals counted at any fixed ratio are disjoint in their interiors. Along a convergent ratio subsequence, remove arbitrarily short neighborhoods of the finitely many limiting internal floor jumps of both rows before using the prime number theorem. This justifies the merged bands also when the ratio varies. The replay checks that twice the sum exceeds $(c-2.18329)/5+(c-5\cdot2.18329)\lambda-10.06014$ at **all six ends** by at least $795/100000$ per $5n$. These lower approximations to $h,K$ round the required mass upward. This second certificate proves the same forbidden interval using a different partition.

## 4. Limits and falsifiers

* At $m=5n$, the middle determinant vanishes identically. Assign abstract log-heights $5r/2$ on rows $r=5^jN$ for every $j\ge0$. They meet the original integer budget since $15<\log4{,}844{,}179$, and they exceed $hr$. For distinct chain rows $a<b$, even a maximal common factor leaves the larger log-height $(5/2)b\ge12.5a>Ka$ available for the lcm. These rates satisfy the inequalities used here. Realization by the WZ denominators is open.
* At the distinct integer ratio $m/n=10$, the full no-carry common-square mass from the tested criterion is less than $6.656n+o(n)$. On $p/n\ge1/4$, the exact floor partition gives twice the common length between $6.15560$ and $6.15561$. The omitted interval adds at most $1/2$ per $n$ to that particular mass. The rates $(11/5,13,221/5,219/2)n$ at rows $n,5n,10n,50n$ meet both original budgets, every individual floor and every resulting pair inequality. For the middle pair, $13+221/5>5K+6.656$. For the other five, the larger rate alone meets the lcm constraint. Actual common divisors could be larger.
* On the schedule $n=a2^j$, with fixed positive integer $a$, exponents of sufficiently late hits differ by at least four. Ratios $2,4,8$ all lie in the forbidden range. More generally, successive sufficiently late hits have ratio at least five, so their counting function has upper limit at most $1/\log5$ after division by $\log X$. Both conclusions allow infinitely many hits.
* The first unresolved estimate is pointwise on the original rows. One sufficient falsifier would be a liminf exceeding $\log4{,}844{,}179-6h=2.2935217354\ldots$ for the pooled surviving carry-prime log mass per $n$, with each surviving prime counted once in each row. [Derivation](comparison.md) Conversely, proving the original upper bound along an infinite sparse sequence would invoke the conditional all-degree test.
