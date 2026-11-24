# How much can separation of the polylogarithm poles buy?

Fix a proposed algebraic degree $d\ge2$ for $G=\alpha$. Use the [delayed auxiliary functions](delayed-lattice.md)
$$
 H_0=1,\qquad H_i=\operatorname{Li}_{w_i}(\omega_i(u)),\qquad
 \omega_i(u)=a_i u^{N_i}(1-u)^{A_i}\quad(1\le i\le J).
$$
Here $0\ne a_i\in\mathbb Q$, all orders are positive integers, $y=u-1$, and all these parameters stay fixed as $n\to\infty$. In this note the form is **linear in the entire list** $H_1,\ldots,H_J$ and of degree at most $d-1$ in the Catalan coordinate. Write its evaluation as
$$
 R=\sum_{b=0}^{d-1} f^b V_b,\qquad
 V_b=\sum_{i=0}^J C_{bi}(y)H_i(u),\quad
 C_{bi}\in\mathbb Z[y]_{\le n},\quad H(C_{bi})\le e^{hn}.
$$
The single prescribed order is $R=O(u^{\lfloor\lambda n\rfloor})$ at zero. Height always refers to coefficients of powers of $y$. A nonzero endpoint polynomial has some $C_{bi}(0)\ne0$ before the numerical substitution for the $H_i$. We analyze two proposed prime tests to prevent this under the algebraic hypothesis. Their failure is a limitation of particular estimates.

## Separating the powers of a hypothetical algebraic value

Suppose the first surviving ordinary Taylor row of the $V_b$ at $y=0$ is $j$, so $v_b=[y^j]V_b$ are rational and at least one is nonzero. Then
$$
                 [y^j]R=\sum_{b=0}^{d-1}v_b\alpha^b\ne0.              \tag{D1}
$$
The earlier rows of every $V_b$ are zero. The coefficient field at this first row therefore involves $\alpha$ alone, and the degree bound gives independence of $1,\ldots,\alpha^{d-1}$. An algebraic norm can prove $V_b=O(y^{\lfloor\tau n\rfloor})$ simultaneously if the analytic smallness strictly exceeds the rational clearing and other embeddings' heights. No measure for $\pi$ enters this low-degree step.

We give the analytic accounting with the improvement available precisely at a first surviving row. Let $\Omega$ be a bounded simply connected common domain containing 0 and 1 on which the specified germs continue. For $j=0,1$ let $\phi_j:\Omega\to\mathbb D$ be a conformal isomorphism with $\phi_j(j)=0$. Write $r_j=1/|\phi_j'(j)|$ and $g=-\log|\phi_0(1)|=-\log|\phi_1(0)|>0$, the equality following from disk automorphisms. If a bounded analytic function of supremum $M$ has zeros of orders at least $k$ at 0 and $j$ at 1, then
$$
 |[(u-1)^j]F|\le M e^{-kg}r_1^{-j}.
$$
Divide by the corresponding powers of $\phi_0,\phi_1$ and use the maximum principle in the disk. Equivalently, first work on interior disks and then exhaust the domain. For (D1) only the distinguished function $R$ enjoys the order $\lfloor\lambda n\rfloor$ at 0. At each other embedding use $\sum_b\sigma(\alpha)^bV_b$, with the same order $j$ at 1. Constants on compact interior domains can depend on the fixed functions and $d$. A uniform archimedean coefficient factor is $\exp((h+B)n+o(n))$, with $B=\max(0,\log\sup_\Omega |y|)$. One fixed algebraic denominator clears the powers of $\alpha$.

Write $D_1$ for the log-rate per Taylor order of a common rational denominator for all the endpoint $V_b$ coefficients, and $C_1=D_1-\log r_1$. The norm comparison using those clearings and these bounds would require a strict margin. Even after dropping the nonnegative $B$, the following is its relaxed requirement when $C_1>0$:
$$
                       d(h+C_1\tau)<g\lambda .                       \tag{D2}
$$
This credits the negative term $-\log r_1$ at *every* embedding; a Cauchy bound on a fixed circle about 1 could cost more.

## The first bad coefficient at a prime

Suppose a scalar slot $V=C_0(y)+\sum_{i=1}^J C_i(y)H_i(1+y)$ vanishes through all indices below $T=\lfloor\tau n\rfloor$. Then $C_0(0)=0$. Omit identically zero polynomials $C_i$ in the following argument. Write $\ell_i=\operatorname{ord}_0 C_i(y)$ and $b_i=[y^{\ell_i}]C_i(y)\ne0$. For each sufficiently large prime $p$ outside the finite set dividing the numerators or denominators of the $a_i$, the first coefficient of $H_i(1+y)$ with a $p$-denominator is at $A_i p$, of valuation $-w_i$. In fact all terms of the defining polylogarithm with index below $p$ are integral there; term $p$ has first coefficient $(a_i(-1)^{A_i})^p/p^{w_i}$. Every later term starts at larger order. Thus at any prime where the minimum
$$
                  \min_i (\ell_i + A_i p)
$$
is unique, lies below $T$, and is reached by $i$, one has $p^{w_i}\mid b_i$. This follows directly at that coefficient: the sole potentially nonintegral contribution is the leading $C_i$ coefficient times the first bad term of its slot. In particular the numerator height for a selected slot is at most $e^{hn}$ in the actual centered basis.

For **distinct** $A_i$ there are at most $\binom{J}{2}$ tie primes, even when the $C_i$ vary with $n$. If some $C_i(0)\ne0$, the minimum is below $T$ at every $p<T/A_{\max}$, $A_{\max}=\max_i A_i$. Summing the prime number theorem over the slots selected at these primes gives the necessary inequality for such endpoints on an unbounded sequence
$$
                \tau/A_{\max}\le h\sum_{i=1}^J1/w_i.                 \tag{D3}
$$
Indeed the log product of the primes allocated to slot $i$ is at most $hn/w_i$. This proof imposes no distribution assumption on the minimizing slots. The opposite strict inequality is an endpoint-exclusion test. It would need independent height and contact bounds to apply.

For comparison, if all $A_i=A$ and the weights are distinct, order them as $0=w_0<w_1<\cdots<w_J$. At row $Ap$ only the coefficients $C_i(0)$ meet poles. Multiplication by $p^{w_J}$ proves $p^{w_J-w_{J-1}}\mid C_J(0)$. If this coefficient vanishes identically over the integers, descend at the **same** row. Thus $\tau\min_i(w_i-w_{i-1})/A>h$ suffices for endpoint exclusion. The gap sizes sum to $w_J$.

## A barrier allowing different prime intervals for different delays

Here we assume $J\ge2$ and $A_1<\cdots<A_J$. Consider the procedure that eliminates the first remaining polynomial $C_i$ by choosing primes
$$
          p>n/(A_{i+1}-A_i),\qquad A_{J+1}=\infty.
$$
These primes separate its entire $y$-degree interval from the first bad rows of every later slot. Its leading coefficient then gets $p^{w_i}$ provided $\ell_i+A_ip<T$. To eliminate a coefficient polynomial of unrestricted order $0\le\ell_i\le n$ this procedure needs $\tau\ge1$; the endpoint coefficient of a later slot may still be nonzero. Even granting the generous upper limit $p<T/A_i$ at every step, the product-of-primes comparison needs
$$
        h<w_i\left(\frac{\tau}{A_i}-\frac1{A_{i+1}-A_i}\right)
                      \qquad(1\le i\le J).                            \tag{D4}
$$
This sequence of tests grants each step its own interval. It makes no demand that all primes exceed $n$.

The following calculation concerns the usual *row-clearing and Cauchy counting proof*. Write $a_i=l_i/q_i$ in lowest terms with $q_i>0$. At endpoint order $k$, this proof uses a multiple of the clearings
$$
 q_i^{\lfloor k/A_i\rfloor}
 \operatorname{lcm}(1,\ldots,\lfloor k/A_i\rfloor)^{w_i};
$$
the same clearings at 0 use $N_i$ in place of $A_i$. They follow by expanding the integer polynomials $u^{N_i}(1-u)^{A_i}$ in the appropriate coordinate. Integral coefficient polynomials and products with the Catalan coordinate may require further factors. At both places one can take the least common multiple across the slots. Let $D_0$ denote the source rate per Taylor order for this choice and set $C_0=D_0-\log r_0$ in the remaining formulas (a rate, distinct from the coefficient polynomial $C_0(y)$ above). For unit-denominator primes at the endpoint, the first bad coefficient in each slot already proves the necessity of the following portion of the common prefix denominator:
$$
 B_1=\sum_{i=1}^J \left(\max_{b\le i} w_b\right)
                          \left(\frac1{A_i}-\frac1{A_{i+1}}\right).
$$
Indeed the primes $k/A_{i+1}<p\le k/A_i$ expose every slot up to $i$; the prime number theorem gives their displayed log-rate. The finitely many primes dividing the rational $a_i$ add $o(k)$ to this calculation. Separately the stated rational scales have rate at least $\max_i (\log q_i)/A_i$ at the endpoint; their prime factors are confined to a fixed finite set. Consequently this argument uses
$$
 D_1\ge B_1+\max_i(\log q_i)/A_i,\qquad
 D_0\ge\max_i(\log q_i)/N_i .
$$
The latter estimates for the rational scales describe these clearings, without asserting sharpness for all integral combinations.

Assume the common domain $\Omega$ satisfies $|\omega_i(u)|\le1$ for all $i$. Comparing the first nonzero coefficient of $\omega_i$ at each zero after dividing by its two Blaschke factors yields
$$
 N_i\log r_0\le -\log|a_i|-A_i g,\qquad
 A_i\log r_1\le -\log|a_i|-N_i g.
$$
Since $-\log|a_i|\le\log q_i$, putting $\rho=\max_i N_i/A_i$ gives
$$
          C_0\ge g/\rho,\qquad C_1\ge B_1+\rho g.                  \tag{D5}
$$
In the source box count there are $d(J+1)(n+1)$ integer coefficients. Bounding absolute Taylor entries by Cauchy's inequality on a disk about 0 inside $\Omega$ costs at least $-\log r_0$ per order in this estimate: the radius of that disk is at most $r_0$ by Schwarz's lemma. Taking products of the cleared row bounds therefore includes $C_0\lambda^2 n^2/2+o(n^2)$ in the exponent. The binomial cost of the centered coefficient basis is nonnegative. Even granting all the input dimensions, removing the loss of the $M$ output coordinates and dropping additional costs from $f$, a volume surplus by this estimate needs
$$
                   d(J+1)h\ge C_0\lambda^2/2.                       \tag{D6}
$$
A direct estimate on the saturated lattice may differ; the [projected lattice theorem](delayed-lattice.md) supplies a separate intrinsic lower bound in its specified parameter range.

**Comparison theorem.** For $d\ge2$, $J\ge2$ and $\tau\ge1$, (D2), (D4), (D5) and (D6) are incompatible. This rules out this complete disjoint-interval descent combined with the specified height proof. To see this, let $b_i=1-A_i/A_{i+1}$ and $b_J=1$. Equation (D4) implies $(1+\tau)b_i>1$ and
$$
  B_1\ \ge\ \sum_i (w_i/A_i)b_i
  \ >\ h\sum_i\frac{b_i^2}{(1+\tau)b_i-1}
  \ \ge\ \frac{4Jh}{(1+\tau)^2}.
$$
The last inequality is $((1+\tau)b_i-2)^2\ge0$. Substitution in (D2), followed by (D5) and (D6), would give
$$
 \lambda>d\rho\tau+
        \frac{2J}{J+1}\frac{\lambda^2}{\rho}\frac{\tau}{(1+\tau)^2}.
$$
The arithmetic-geometric mean inequality on the right requires
$1>2\sqrt{2dJ/(J+1)}\,\tau/(1+\tau)$, impossible for the stated parameters. Using a single $\Delta=\min_{i<J}(A_{i+1}-A_i)$ for all slots is a special case. The comparison allows geometrically increasing delays and weights.

The same obstruction applies when the arguments are only known to take values in the standard slit plane $\mathbb C\setminus[1,\infty)$, provided all $w_i\ge3$. To see the additional cost, compose $\omega_i$ with
$$
       \psi(z)=\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}},\qquad
       |\psi(z)|<1,\quad \psi(0)=0,\quad \psi'(0)=1/4 .
$$
The principal square root has positive real part. The two leading coefficients used above lose a factor four, adding $\log 4$ to each right hand side in the radius inequalities. At the source, the first bad row $N_i p$ gives a good-prime rate at least $w_i/N_i$, in addition to the fixed-prime scale rate $(\log q_i)/N_i$. Thus $C_0\ge g/\rho$ still holds. At the endpoint choose an index $i$ attaining $N_i/A_i=\rho$. Since $B_1\ge w_i/A_i$, the weakened bound is
$$
 C_1\ge \rho g+B_1-(\log4)/A_i\ge \rho g+\eta B_1,\qquad
 \eta=1-\frac{\log4}{\min_i w_i}>1/2 .
$$
The same product estimate would require
$1>2\sqrt{2dJ\eta/(J+1)}\,\tau/(1+\tau)$. For $d,J\ge2$ and $\tau\ge1$, the right hand side exceeds $\sqrt{4/3}>1$. Thus allowing analytic continuation anywhere on this principal sheet preserves the comparison, subject to the same common-domain and Cauchy assumptions. Interior exhaustion can be used for the norm estimate if continuation is unbounded at the boundary.

On the original unit-disk argument domain, the simpler lower-envelope test (D3) with the opposite strict inequality also has a transparent cost. Here $C_1\ge\max_i w_i/A_i$, so it would require $C_1\tau>Jh$ and hence $g\lambda>d(J+1)h$ by (D2). The same conclusion holds for the equal-delay, unequal-weight descent since $w_J\ge J\min_i(w_i-w_{i-1})$. These are necessary budgets for those *sufficient tests*. Additional information on which coefficient rows can be shortest, another domain, or different arithmetic estimates would need a separate argument.

The [exact endpoint calculation](delayed_capacity_check.py) expands 216 jets with the binomial formula. It also checks that the single-prime exponent can be attained with integral coefficients, that a tie can cancel, and that the weight gap in the equal-delay test is sharp at an individual prime. Run `python -B delayed_capacity_check.py` in this directory.
