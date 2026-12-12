# Cancelling the second denominator charge on one prime class

## Rate check and result

[Theorem 1](proof.md) gives rate $5/6$ at radius $1/5$ for $E$.
A useful modification would reduce the rate without introducing
a nearer singularity. Write $J=(A+9E)/10$ and let $d=3$ for $E$
or $d=4$ for $J$, their respective initial degrees. Matching through
degree $M-1$ moves the second charge from $dp$ to at least $Mp$
on one of the two odd residue classes modulo four. The resulting
upper rate is
$$
                 \frac12+\frac1{2d}+\frac1{2M}.
$$
The [replay](output.txt) tests both rows in the table below using
$a=1,b=0$ and cancellation on the primes $1\bmod4$. All rates use
the actual reduced prefix denominators of $T$ times the modified
primitive.

| Germ | $M$ | $N=900$ | $N=1800$ | $N=3600$ | Upper rate |
|---|---:|---:|---:|---:|---:|
| $E$ | 7 | 0.73212213 | 0.73187330 | 0.73256225 | $31/42$ |
| $J$ | 10 | 0.66883202 | 0.66166572 | 0.67303964 | $27/40$ |

**Theorem 2 (proved here).** For $U=E$ or $J$, fix $M>d$ and
$a,b\in\mathbb Z$ with $a\ne0$. There is an explicit rational
combination $V$ of $B_d,\ldots,B_M$ defined below for which
$F_*=aU+V$ has endpoint $aG+b\pi^2$. The series
$Y^*_X=T(X-F_*)$ extends across $\alpha$ exactly at this endpoint.
Its radius there is strictly greater than $\alpha$. The limsup of
the prefix log-rate of $F_*$ or of $Y^*_X$ at fixed rational $X$
is bounded as above. For the two displayed choices the exact radii
at the regular value are unchanged, respectively $1/5$ and $r$.
For these choices the exact even prime-power thresholds are given
below outside a fixed finite set. The rate for $E,M=7$ is exactly
$31/42$. For $J,M=10$ we obtain
the more precise expression
$$
 \log\mathcal D_N(F_*)=
 \frac{27}{40}N-\sum_{\substack{N/3<p\le N/2\\p\mid q_p(2)}}\log p+o(N).
$$
The same expression holds for $Y_X^*$ at fixed rational $X$.
We use no density hypothesis on the exceptional primes.

The limit of the upper bounds as $M$ grows is $2/3$ for $E$ and
$5/8$ for $J$. All assertions take $M$ fixed before $N$ tends to
infinity. The guaranteed radial gain also decreases for large $M$.

## Triangular construction and analytic range

With $t$ as in (1), set
$$
 B_j=3(j+1)(j+2)\operatorname{Li}_2(t^j)
      -6j(j+2)\operatorname{Li}_2(t^{j+1})
      +3j(j+1)\operatorname{Li}_2(t^{j+2}).
$$
Thus $B_4=B$, every $B_j(\alpha)=\pi^2$, and
$[x^j]B_j=3(j+1)(j+2)2^j$ is its leading coefficient. Solve
the triangular system
$$
 U=\sum_{j=d}^M c_j B_j+O(x^{M+1}),\qquad C_M=\sum_{j=d}^M c_j .
$$
For $\sigma\in\{1,-1\}$ choose either sign making
$b+\sigma a C_M\ne0$ if possible, preferring $+1$ if both work.
Otherwise take $+1$. Set
$$
 V=-\sigma a\sum_{j=d}^M c_j B_j+(b+\sigma a C_M) B_M .
$$
Then $V(\alpha)=b\pi^2$ and $\sigma a U+V$ vanishes to order at
least $M$. The order is exact when the last multiplier is nonzero.
The [replay](replay.py) gives $C_7=109/864$ for $E$ and
$C_{10}=1294213/3041280$ for $J$, so one sign always works in
the two displayed cases.

Differentiation in $\log t$ gives $3j(j+1)(j+2)$ times the logarithm
of
$$
 \frac{(1-t^{j+1})^2}{(1-t^j)(1-t^{j+2})}
 =\frac{t^{j+1}+t^{-j-1}-2}{t^{j+1}+t^{-j-1}-(t+1/t)} .
$$
The ratio is rational in $v=t+1/t=(1-x)^2/(2x)$ and has a finite
positive limit at $t=1$. Every other possible singularity in $t$
is a root of unity of order at most $M+2$. Thus $-2\le v\le v_M$
there with $v_M=2\cos(2\pi/(M+2))<2$. By the argument in §4 of
[the analytic proof](proof.md), the logarithms are regular at least
in the open disk of radius
$$
 \rho_M=1+v_M-\sqrt{v_M(v_M+2)}>\alpha.
$$
The same continuation proof gives radius at least the minimum of
$\rho_M$ and the original radius. For $M=7$, $v_M$ is the root
above one of $v^3-3v+1=0$, hence $v_M<8/5$ by substitution.
For $M=10$, $v_M=\sqrt3<7/4<(1-r)^2/(2r)$.
Thus $\rho_7>1/5$ and $\rho_{10}>r$. The original boundary
logarithms persist, proving the two exact radii.

## The two residues at every prime power

Work through degree $Mp^h$ for $h\ge1$ and primes
$p>\max(29,M)$ outside the prime divisors of $a$ and the fixed
coefficient denominators. All series below have cost at most
$2h$ in that range. If
$\chi_p=(-1)^{(p-1)/2}$, then coefficientwise modulo $p$,
$$
 p^{2h}U(x)\equiv\chi_p^h U(x^{p^h}),\qquad
 p^{2h}B_j(x)\equiv B_j(x^{p^h}).                                          \tag{11}
$$
For a dilogarithm, after multiplication by $p^{2h}$ only summation
indices divisible by $p^h$ remain, and $t(x)^{p^h}\equiv t(x^{p^h})$.
For the other congruence use [equation (7)](arithmetic.md).
In $p^{2h}[Z^n]f$ only $n=kp^h$ and $m=lp^h$ in the sum can
contribute. Since $A_{lp^h}\equiv A_l^{p^h}$, the result is
$([Z^k]f)^{p^h}$ modulo $p$. Thus $p^{2h}f(Z)$ agrees through
degree $Mp^h$ modulo $p$ with the $p^h$th power of the truncation
of $f$ through degree $M$. Composition with $Z(x)$ preserves the
congruence. The outer factor $-1/(4i)$ divided by its $p^h$th
power is $\chi_p^h$ modulo $p$, giving (11) for $A,E$ and hence
$J$.

The first cost of $F_*$ agrees with that of $U$, since each $B_j$
is integral through degree $dp-1$ at $p$. For $E$ it occurs at
$2p+\epsilon_p$. For $J$ it occurs at $2p$ or $3p+1$ as shown
in [§8](arithmetic.md#8-cancelling-the-leading-term).
By (11), the first cost of $p^{2h}$ occurs at $dp^h$ for
$\chi_p^h=-\sigma$ and no earlier than $Mp^h$ for
$\chi_p^h=\sigma$. The latter index is exact for the two displayed
cases, outside the additional fixed prime divisors of the numerator
of $b+\sigma a C_M$. Indeed in these cases $p>29$ also avoids the
prime divisors of the leading coefficients of $U$ and $B_M$.

For summation take $p>\sqrt N$ first. Every prefix has cost at most
two there by Theorem 1 and the dilogarithm expansions, outside the
fixed exceptional set. The smaller primes and the fixed exceptional
set cost $O(\sqrt N\log N)$ in total by the same bounds with fixed
rational clearings. Each class $1,3\bmod4$ contributes
$\sum_{p\le y}\log p=y/2+o(y)$ when restricted to that class, by
[Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085v3#page=5)
with modulus four (source statement checked). Summing first and
second costs proves the stated rates. The shift by one in $3p+1$
can change the exceptional sum by at most $O(\log N)$. The integral
units $T,1/T$ and a fixed rational initial value do not change these
asymptotic formulas.
