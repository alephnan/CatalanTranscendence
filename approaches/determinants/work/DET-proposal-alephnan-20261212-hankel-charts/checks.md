# Replay and author checks

Use Python 3.10 or later, standard library only, without `-O`.
From the package directory run

```
python3 -B replay.py
```

The author run used Python 3.14.7, about 20 seconds.
Compare [output.txt](output.txt) and [certificates.json](certificates.json).
The real and odd integral checks in [real.py](real.py) and
[odd.py](odd.py) are part of the proof, as described in
[real.md](real.md) §4 and [odd.md](odd.md) §5.
For the dyadic check, use the completed square after (3).
The approximation to $\log 2$ in [real.py](real.py) errs by
less than $170/2^{70}$. The coefficient of $\log 2$ in the
minimum over $0\le x\le1$ in (3) is bounded in modulus by 21.
Hence the lower bound in [replay.py](replay.py) with $10^{-10}$
subtracted is valid, even if the minimum of the completed square
were outside the interval.

## Finite controls

These are separate challenges to the formulas. Use $N=1,2,3$
with $\epsilon=0$ and $N=2$ with both $+1$ and $-1$ offsets
on the middle parameter, including an extra case outside the
chosen sign convention. All six polynomials are built independently
at each size. In the notation of [forms.md](forms.md), the rational
functions give
$$
     \mathcal L_{p,X}(B_k)=\binom sk\mathcal L_{p+(k,k,k,k,k),X}(1),
 \qquad
 B_i B_j=\sum_{k=0}^{\min(i,j)}\binom{i+j-k}i\binom ik B_{i+j-k}.
$$
The first identity follows by absorbing the falling factorial into
$(u+1)_m$ with $u$ shifted appropriately, equivalently
$(v-m+1)_m(v-m-k+1)_k=(v-m-k+1)_{m+k}$ in $R_p(v)$.
The second counts two subsets by their intersection size.

Clear all denominators and entry content before integer
determinants. The replay uses fraction-free elimination with
exact division checks, forward differences on $0,\ldots,r+1$,
and an extra check at $-1$. Remove all coefficient content and
choose positive leading coefficient. Store the signed rational
scale $P/\Delta$ as numerator and denominator. For (F7) check
the whole primitive polynomial and the scale ratio simultaneously.
At every prime $\sqrt{80N}<q<68N+5$ check the exact local
cost from (O4)–(O5) using every residue and the exact rational
multipliers. The actual pole cost is the valuation of the scale
by primitivity. The counts of tight and improved costs are in
the replay output.

## Both Taylor expansions

For the real enclosure, expand $1/(1+t^2)$ in powers of
$(1-t^2)/2$ against $-\log t$ on $[0,1]$. Through $B$ terms,
$$
 G=\sum_{j=0}^{B-1} h_j u_j + R,\quad 0\le R\le2^{-B},
 \quad h_j=\sum_{i=0}^j\frac1{2i+1},\quad
 u_0=\frac12,\quad u_{j+1}=u_j\frac{j+1}{2j+3}.
$$
Indeed differentiate the integral of $t^z(1-t^2)^j$, equal
to $2^j j!/\prod_{i=0}^j(z+2i+1)$ by integration by parts,
at $z=0$. Use $B=12000$ and round down on scale $2^B$.
Errors in $h_j,u_j$ cost at most $j+1,2$ units respectively,
by addition and contraction. Thus each floored product costs at
most $3(j+1)+1$ units. Including the remainder, $4(B+1)^2$
units suffice. In the $j$-th Taylor coefficient at $G$ use
the derivative bound $\sum_{i>j}(i-j)\binom ij|P_i|$ on $[0,1]$.
Each reported interval $[l,u,e]$ means $[l,u]2^e$, rounded
outwards. The first interval is for $P(G)$ itself.

For $2\eta$, the terms have ratio
$2(k+1)(2k+1)/(2k+3)^2$. The first $B$ terms suffice modulo
$2^B$ by the even numerator. Binary splitting combines the
product of ratios and the sum of prefix products, using only
odd denominators. Compute the $j$-th Taylor coefficient at
$\eta$ multiplied by $2^{r+1-j}$ modulo $2^B$, checking
nonzero residue before removing that shift. Coefficients and
all Taylor data are in ascending order. The displayed decimals
for finite rates are diagnostics only.
