# Exact finite controls

[The replay](replay.py) uses Python integers and rational arithmetic.
From this directory run

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~

Do not disable assertions. [The saved output](output.txt) covers
$N=8,16,32$ for the six-shift result. The seventh is
used only for the relation at the end of [§4](rank.md).
The finite checks supplement the proofs for arbitrary indices.

The [extension](shifts.md) uses $J=\lfloor d/100\rfloor$ in
the following further controls, including all $J+1$ rows.
The final column is $\log(L_1L_2)/d$ from (26).

| $N$ | $d$ | $J$ | Multiplier | Raw decay | Net decay | Lcm cost |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 | 720 | 7 | 1.256137 | 1.388179 | .132043 | .098040 |
| 80 | 960 | 9 | 1.251392 | 1.388236 | .136844 | .103190 |
| 100 | 1200 | 12 | 1.256820 | 1.387893 | .131073 | .109666 |

In each case the replay checks the $J-5$ relations from (23)
for successive monomials $E$, all entries of the triangular
inverse in (25), the stated common lcm and the primitive
normalization. It compares the last row with the separate
recurrence given below.

## Coefficients and ranks

Compute (6) by two polynomial divisions and integrations. Compare
every entry at the first three sizes with a separate recurrence. For
$f_k=\int_0^1 y^k f(y)\,dy$ and
$m_k=\int_0^1 y^k/(1+y^2)\,dy$ we have
$$
 m_0=\pi/4,\quad m_1=(\log2)/2,\quad
 m_{k+2}=\frac1{k+1}-m_k,\qquad
 f_{k+2}=\frac{2\pi-4m_{k+1}}{k+1}-f_k .
$$
The last formula follows by parts, with (5) giving the two
initial values. The recurrence is evaluated separately on all
five formal coordinates.

The script verifies the common divisibility (9) and clearing
(10), then divides by the ordinary gcd of all entries. On
this primitive matrix it checks the two-column determinant,
and takes the six signed maximal minors by fraction-free
elimination. They are not all zero. Dividing their vector by
its gcd gives the primitive integral generator of the formal
kernel. The column `kernel` is its log maximum norm divided by
$d$. The column `direction` is $d^{-1}\log H_0(N)$ from (22).
For example the three direction rates are $1.113559,1.153110,
1.144382$ to six places. The agreement of the Wronskian
computation with (16) is checked by computing the coefficients
of $U_*$ directly from monomial division.

## Numerical enclosures

At $B=7d+150$ binary places, enclose $\pi/4$ and $G$ by the sums
$$
 \frac{\pi}4=\sum_{k\ge0}a_k,\qquad
 G=\sum_{k\ge0}a_k h_k,\qquad
 a_0=\frac12,\quad a_{k+1}=a_k\frac{k+1}{2k+3},\quad
 h_k=\sum_{j=0}^k\frac1{2j+1}.
$$
Indeed expand $1/(1+t^2)$ on $[0,1]$ in powers of
$(1-t^2)/2$, then integrate with weights $1$ and $-\log t$.
For the second weight differentiate the elementary integral
$$
 \int_0^1 t^s(1-t^2)^k\,dt
      =\frac{2^k k!}{(s+1)(s+3)\cdots(s+2k+1)}
$$
at $s=0$. The discarded tails starting at $k=B$ are at most
$2^{-B}$ and $(B+2)2^{-B}$ since $a_k\le2^{-k-1}$ and
$h_k\le k+1$. The enclosure for $\log2$ sums $2^{-j}/j$ for
$1\le j\le B$ with tail at most $2^{-B}$. Integer division
rounds outwards, including on every product of positive endpoints.
The script then checks that all six real form intervals exclude
zero at each tested size.

To take logarithms, reduce to $1\le x\le2$ by powers of two,
rounding $x$ outwards on the grid $2^{-48}\mathbb Z$. With
$t=(x-1)/(x+1)$ use
$$
 \log x=2\sum_{j=0}^{19}\frac{t^{2j+1}}{2j+1}+R,\qquad
 0\le R\le\frac{2t^{41}}{41(1-t^2)} .
$$
Printed rates require both endpoints to round to the same
six places. The same bounds and rational comparisons of squares
check the strict constants in (2), (13) and (21).
