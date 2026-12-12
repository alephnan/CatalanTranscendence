# Reducing all logarithmic coefficients

This is a supplement to [the theorem](proof.md). Its two
outputs in (1) use one common polynomial. The supplementary
rows below are applied separately to the two outputs.

**Corollary.** With the same $q,E$ we can produce
$$
 g'=qG/3+A'\cdot b+B',\qquad h'=-q\pi^2/6+D'\cdot b+F'              \tag{9}
$$
with integral $A',D'\in\mathbb Z^3$ and $B',F'\in\mathbb Z$.
Put $S'=e^{.799n}$. For any fixed bounded set of targets
$(a,d,u,v)\in\mathbb R^3\times\mathbb R^3\times\mathbb R^2$,
uniformly on that set,
$$
       (A'/S',D'/S',g'/E,h'/E)=(a,d,u,v)+O(e^{-.006n}).            \tag{10}
$$
In particular the logarithmic coefficients now have absolute
value below $e^{.8n}$ for all sufficiently large $n$.
Both log vectors may use all three logarithms.
The [primitive refinement](primitive.md) is available for both
the original and reduced pairs.

For (10) we add at most 48 integer multiples per output
of Legendre forms $d_m K_m(c)$, where
$d_m=\operatorname{lcm}(1,\ldots,m)$ and the notation $K_m$
is from [§3](proof.md#3-legendre-estimates-and-exact-differences).
Their degrees are below $.63n$ and the multipliers below
$e^{1.67n}$ in absolute value for sufficiently large $n$.
The primitive refinement may add two further multiples per output.

**Proof.** Use $c=-80,-24,-15$. The three logarithms $b_c$
have coefficient rows
$$
 (-4,4,-1),\quad(-3,-1,2),\quad(4,-1,-1)
$$
in the coordinates $b$. Their determinant is one.
With $\ell_c=\log|\lambda_c|$ put
$$
    d_m K_m(c)=p_m(c)b_c+r_m(c),\qquad
    p_m=d_mP_m(c),\qquad r_m=d_m Z_c(P_m).
$$
The coefficients are integers by polynomial division and
integration. By (5) and the prime number theorem,
$$
 \log|p_m|=(\ell_c+1)m+o(m),\qquad
 \log|d_m K_m(c)|=-(\ell_c-1)m+o(m).
$$
These forms change the log coefficients while preserving $q$.

First take the pair (1) with prescribed $u,v$ and bounded
targets for the other coordinates, for instance $1$ and
$(1,2,3)$. For each output express the discrepancy from the
desired log coefficients $aS'$ or $dS'$ in the new basis.
Its coordinates are at most $e^{(\rho_0+o(1))n}$, $\rho_0=4.708$.
For $0\le j<16$ put
$$
 \rho_{j+1}=.622(\rho_j+.48),\qquad
 m=m_{j,c}=1+\left\lfloor\frac{(\rho_j+.48)n}{2\ell_c}\right\rfloor.
$$
If the current discrepancy in the $c$ coordinate is $z$,
subtract $d_m K_m(c)$ times the nearest integer to $z/p_m$.
Assuming $|z|\le e^{(\rho_j+o(1))n}$, this multiplier has log
size at most
$$
 \left(\rho_j-\frac{\ell_c+1}{2\ell_c}(\rho_j+.48)+o(1)\right)n.
$$
The main expression is positive at every step, and below $1.67$,
since $4.126<\ell_c<5.775$ and $.791<\rho_j\le4.708$.
The new discrepancy has absolute value at most $|p_m|/2$,
with rate at most $\rho_{j+1}$ since
$(\ell_c+1)/(2\ell_c)<.622$. The change in the real value
has rate at most
$$
 \rho_j-\frac{(\ell_c+1)+(\ell_c-1)}{2\ell_c}(\rho_j+.48)=-.48.
$$
These calculations give the induction in all coordinates.
We have $\rho_{16}<.792$, and $.48-(\gamma-\tau)>.007$.
This proves (10), also after changing back to the original basis.

**What still has to vanish.** For fixed rational $\kappa$ the
combination $3g'+6\kappa h'$ has $G$ and $\pi^2$ coefficients
$q,-q\kappa$ with $q>0$. It has nonzero real value of decay
rate $\gamma-\tau$ if $u+2\kappa v\ne0$. One can now impose
the *target* condition $a+2\kappa d=0$ at the same scale in
both log vectors. Showing $A'+2\kappa D'=0$ exactly with such
real separation at unbounded indices remains open. In particular
(10) gives no new irrational slope on its own.

**Finite rate check.** The [check](compress.py) starts with
the same inputs as in the main table and uses
$a=(1,2,3)$ and $d=(-3,-2,-1)$.
The entries are log rates after joint content removal, with
the last two columns using negative logs. The log vector columns
use maximum absolute coefficient.

| $n$ | Residue | Logs of $g'$ | Logs of $h'$ | Decay of $g'$ | Decay of $h'$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 96 | 1.843606 | .803053 | .803001 | .497512 | .496336 |
| 192 | 1.849161 | .797476 | .797437 | .487468 | .489106 |
| 384 | 1.858703 | .798254 | .798275 | .482282 | .482371 |
