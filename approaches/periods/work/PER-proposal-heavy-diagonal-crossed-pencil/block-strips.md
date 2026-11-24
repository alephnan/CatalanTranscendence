# A second crossed boundary: repeated prime blocks

This argument bypasses a density problem. It does **not** assert a density or a multiplicity bound in the original crossed band near $16n$. Throughout, $v_p(p)=1$, $v_p(0)=+\infty$, reductions of rationals are in the local ring $\mathbb Z_{(p)}$, and $\epsilon=(-1)^{(p-1)/2}$. Let
$$
 L_m(X)=a_m+b_m X,\quad b_m=4^{-m}\binom{2m}{m},\quad u_m=a_m/b_m,\quad u_0=0,\qquad
 d_m=u_m-u_{m+1}=\frac{16^m(2m)!(m!)^2(6m+5)}{(4m+3)!}.
$$
These are the EMN triangle moments, not the Litsey pencil. The polynomial $M$ is the weighted determinant divided by its leading coefficient $B_n(h,k)$; $P=AM$ is its positive-leading primitive integral multiple. See [definitions and real estimates](proof.md).

## 1. A two-digit congruence for the affine moments

Fix any nonnegative integer $Q$. For primes $p>4(Q+1)+3$, $0\le q\le Q$, $0\le r<p$, the scaled entries are integral at $p$ and
$$
 b_{qp+r}\equiv b_q b_r,\qquad p^2a_{qp+r}\equiv \epsilon a_q b_r\pmod p.                  \tag{1}
$$
Only $r\le N=(p-1)/2$ can give a nonzero entry. As a truncated formal-series statement, with $A_0(x)=\sum a_qx^q,\ B_0(x)=\sum b_qx^q$, (1) says
$$
 \sum_{m<(Q+1)p}(p^2a_m+b_mY)x^m
 \equiv (1-x)^N\sum_{q=0}^Q(\epsilon a_q+b_qY)x^{qp}
 \pmod{(p,x^{(Q+1)p})}.                                      \tag{2}
$$
The $\epsilon$ affects only the constant, not the slope.

For $m=qp+r$ the factorial part of $v_p(d_m)$ is $\lfloor2r/p\rfloor-\lfloor(4r+3)/p\rfloor$. Higher factorial floors vanish by the bound on $p$; the four copies of $q$ cancel. The integer $6m+5$ can only increase this valuation. Thus $p^2d_m,p^2u_m$ are integral, and the only possible surviving increments modulo $p$ occur at $r=N$ or at $r\in I=[\lfloor3p/4\rfloor,p-1]$. The centered and terminal residues in [#30, residue proposition and §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/d074ef753286edf5c5a45a29d1e51598ae6d4866/approaches/periods/work/PER-proposal-triangle-terminal-residue/residue.md) give
$$
 p^2d_N\equiv\epsilon,\qquad \sum_{r\in I}p^2 d_r\equiv-\epsilon/6.
 \tag{3}
$$
Thus (3) uses the terminal-sum argument in that pinned, **unmerged at submission base** predecessor. It is not an extrapolation of tested primes. Neither (3) nor its underlying logarithmic-derivative proof is claimed here as new.

For $0\le v,w<p$, the factorial unit $(vp+w)!/p^v\equiv (-1)^v v!w!\pmod p$. Applying it at $qp+r$ and at $r$ gives the following **multipliers on the scaled residues**:
$$
 p^2d_{qp+N}\equiv W_0(q)p^2d_N,\qquad
 p^2d_{qp+r}\equiv W_1(q)p^2d_r\quad(r\in I),
$$
$$
 W_0(q)=\frac{2!\,16^q(2q)!(q!)^2}{(4q+2)!},\qquad
 W_1(q)=\frac{3!\,16^q(2q+1)!(q!)^2}{(4q+3)!}.
$$
Indeed the block quotients of the factorial arguments $(2m,m,4m+3)$ are $(2q,q,4q+2)$ at the center and $(2q+1,q,4q+3)$ in the terminal range, with the same remainders as for $q=0$. The extra signs cancel, $16^{qp}\equiv16^q$, and $6(qp+r)+5\equiv6r+5$; no division by the latter factor is needed. The full block contributes
$$
 \sum_{r=0}^{p-1}p^2 d_{qp+r}\equiv\epsilon(W_0(q)-W_1(q)/6)=\epsilon d_q .
$$
After factoring out $16^q(2q)!(q!)^2/(4q+3)!$ the remaining numerator is $2(4q+3)-(2q+1)=6q+5$. Telescoping blocks gives $p^2u_{qp}\equiv\epsilon u_q$, and this also holds for $u_{qp+r}$ when $r\le N$: the centered increment is not yet included. The identity $(1+x)^p=1+x^p$ applied to $\binom{2m}{m}$ gives $b_{qp+r}\equiv b_q b_r$ if $r\le N$ and zero if $r>N$ (a base-$p$ carry). Since $b_r\equiv(-1)^r\binom N r$ for $0\le r<p$, this proves (1)–(2), including where $u$ alone is no longer constant.

## 2. A first nonzero anti-diagonal and its primitive contribution

Suppose $h/n,k/n\to a$; write $d=h+k$. Fix an integer $J\ge1$ with $a>2J-1$. For each fixed $1\le j\le J$ consider the strip
$$
                 d+n < 2jp < d+2n-1 .                        \tag{4}
$$
Define $r=2jp-d-n+1,\ s=n-r$. For all sufficiently large $n$ and every prime in this strip,
$$
 v_p(B_n(h,k))=r,\qquad v_p(A)\ \ge\ 2s.                     \tag{5}
$$
The finitely many primes dividing the fixed rational constants inverted below disappear automatically as $n\to\infty$.

**Range checks.** Uniformly in (4), $p/n$ ranges, up to $o(1)$, from $(2a+1)/(2j)$ to $(2a+2)/(2j)$. In particular $p>n$. For both $z=h,k$,
$$
  (j-\tfrac12)p<z<jp,\qquad z+n<(j+\tfrac12)p,\qquad
  (2j-1)p<d<2jp,\qquad d+2n-2<(2j+1)p .
$$
For the first lower bound the margin at the worst (upper) endpoint, divided by $n$, tends to $(a-2j+1)/(2j)>0$. For the upper half-integer bound the worst (lower) endpoint gives margin $(2a+1-2j)/(4j)>0$. Also $jp-z$ is between $n/2+o(n)$ and $n+o(n)$; the last upper bound follows from $d+2n-2-2jp<n<p$. The bound $d>(2j-1)p$ follows by adding the two lower bounds for $z$. All factorial arguments here are $O(n)<p^2$ eventually.

By the [predecessor beta determinant, equation (5)](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md),
$$
 B_n=b_*^n\prod_{i=0}^{n-1}
 \frac{i!(h+1/2)_i(k+1/2)_i}{(d+1)_{n+i-1}},
 \qquad b_*=\frac{(1/2)_h(1/2)_k}{d!}.
$$
Here $(t)_i$ denotes the rising factorial. Each numerator half-factorial in $b_*$ has valuation $j$, while $d!$ has valuation $2j-1$. All numerator products in the display are units, by the half-integer bounds. The denominator of its $i$-th factor contains $2jp$ precisely when $i\ge r$, and no other multiple of $p$. Thus $v_p(B_n)=n-s=r$.

**Weighted entries modulo $p$.** Put $E_m(Y)=\sum_{\ell=0}^k(-1)^\ell\binom{k}{\ell}(p^2a_{m+\ell}+b_{m+\ell}Y)$. This is $(-1)^k[x^{m+k}]$ of the scaled raw series times $(1-x)^k$. Since $e=k+N-jp$ satisfies $0\le e<p$, (2) turns the latter product into
$$
 (1-x)^e \sum_{v\ge0}\left([\xi^v]\,(1-\xi)^j(\epsilon A_0(\xi)+Y B_0(\xi))\right)x^{vp}
$$
through every index used (take $Q=2j$). Here $A_0,B_0$ need be read only through degree $2j$, so all relevant coefficients are defined modulo $p$. For $h\le m\le h+2n-2$, $m+k\ge d>(2j-1)p+e$; indeed $(2j-1)p+e=k+(j-1)p+N<k+h$. Hence every $E_m$ with $m+k<2jp$ vanishes modulo $p$. At $m+k=2jp$ its value is
$$
 (-1)^{k+j}\big(\epsilon\,a_j^{(j)}+b_j^{(j)}Y\big),\qquad
 c_j^{(j)}=\sum_{\ell=0}^j(-1)^\ell\binom j\ell c_{j+\ell}\quad(c=a,b).
 \tag{6}
$$
This shift of the **earlier** moment matters: at $j=1$ the affine form before $(-1)^k$ is $\epsilon(a_2-a_1)+(b_2-b_1)Y=\epsilon\,131/1680-Y/8$, not the raw index-two form.

**The root in (6) is nonzero.** The arcsine law gives $b_j^{(j)}=4^{-j}b_j>0$, by $t=(1+\cos\theta)/2$. The mass of $\mu$ is $G>0$, and $t(1-t)\le3/16$ on its support $[0,1/4]$. Thus
$$
 a_j^{(j)}=\int (t(1-t))^j\,d\mu-G b_j^{(j)}
 \le G4^{-j}\big[(3/4)^j-b_j\big].
$$
At $j=5$, $b_5=63/256>(3/4)^5$, and $b_{j+1}/b_j=(2j+1)/(2j+2)>3/4$ thereafter. For $j=1,2,3,4$, the exact recurrence at the start gives respectively
$$
 -131/1680,\quad -29651/1647360,\quad
 -8339252797/2056023889920,\quad -18187164635947/19715898421739520 .
$$
Both coefficients in (6) are units for all sufficiently large $p$ at each fixed $j$.

**Rows, not matrix rank.** In the pencil $[E_{h+i+\ell}(Y)]_{i,\ell<n}$ divide its first $r$ rows by $p$. This is integral, since the largest index $d+(r-1)+(n-1)=2jp-1$ in those rows is before (6). After reduction modulo $p$, the bottom-left $s$-by-$r$ block vanishes for the same reason (its rows were not divided). The bottom-right $s$-by-$s$ block vanishes before its anti-diagonal; on that anti-diagonal $d+2r+s-1=d+n+r-1=2jp$. Its anti-diagonal is exactly (6). Reversing these $s$ columns makes it triangular. Dividing the whole determinant by $B_n/p^r$, a unit, gives
$$
 \Phi_p(Y)=p^{2n}M(Y/p^2)\in\mathbb Z_{(p)}[Y],\qquad
 \big(Y+\epsilon a_j^{(j)}/b_j^{(j)}\big)^s\mid\overline{\Phi_p(Y)} .
$$
It is monic of degree $n$. Consequently its order at zero is at most $n-s$: at least one coefficient of index $i\le n-s$ is a unit. If $c_i=[X^i]M$, then $v_p(c_i)=-2(n-i)\le-2s$. Since $A$ is the least common denominator of *the monic polynomial*, (5) follows. No assertion about the ordinary rank of the undivided specialization or about the untested upper block is used.

## 3. Logarithmic prime mass

The strips for $j=1,\ldots,J$ are mutually disjoint eventually: for successive strips $(2a+2)/(2(j+1))<(2a+1)/(2j)$ since $j<2a+1$. They are far below the predecessor band $p>4(d+n)$. By the ordinary prime number theorem $\vartheta(x)=x+o(x)$, summing (5) over one strip contributes at least
$$
 \liminf\frac1{n^2}\sum_{p\ {\rm in}\ (4)}v_p(A)\log p
 \ \ge\ \int_{(2a+1)/(2j)}^{(2a+2)/(2j)}2(2a+2-2jx)\,dx
 =\frac1{2j}.
$$
Step-function approximation at fixed scaled endpoints proves the displayed integral. Varying each endpoint by $o(n)$ costs $o(n)$ in prime-logarithm mass by sandwiching, and rounding $s$ by $O(1)$ costs $O(n)$ in the unnormalized sum. The earlier band supplies $2n^2+o(n^2)$. We obtain
$$
 \boxed{\displaystyle\liminf n^{-2}\log A\ge 2+\tfrac12 H_J,\qquad
 H_J=\sum_{j=1}^J\frac1j,\quad a>2J-1.}
 \tag{7}
$$
Take $H_0=0$ without a slope restriction. At slope eight, $J=4$, giving $2+25/24$. The single $j=1$ strip already overcomes the old deficit; the other three are independent bonuses. These are prime denominator lower bounds, **not** coefficient upper bounds or equality claims for individual primes.
