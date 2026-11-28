# A prime interval forces a power of the index in the finite valuations

Fix a number field $K$ and real constants $0<c_0<c_1$. For $w\in K^\times$ define
\[
 B_K(w)=\sum_{\mathfrak q}|v_{\mathfrak q}(w)|\log N\mathfrak q,
\]
summing over the finite primes, with integer-normalized valuations. In particular $B_K(w)=0$ precisely for a global unit. Say that $w$ reduces to one on the interval $I_m=(c_0m,c_1m)$ if at **every** prime ideal above **every** rational prime $p\in I_m$ it is a local unit with reduction $1$.

**Theorem 1.** There exist $\kappa>0$ and $m_0$ depending only on $K,c_0,c_1$ such that, for $m\ge m_0$, every nonunit $w$ reducing to one on $I_m$ satisfies
\[
                         B_K(w)>\kappa\log m.                 \tag{1}
\]
There is no hypothesis on the infinite-place heights of $w$. Under GRH for the Dedekind zeta functions of the fields $L,E$ constructed below, the same conclusion holds with $\kappa\sqrt m$ on the right, possibly with a different constant. The first conclusion is unconditional.

## 1. A Kummer field with controlled ramification

It suffices to work in a fixed finite Galois extension $F/\mathbb Q$ containing $K$. The local congruences persist on extension and $B_F(w)=[F:K] B_K(w)$ by summing ramification and residue degrees. Put $k=[F:\mathbb Q]$, $B=B_F(w)>0$, and
\[
 g=\gcd\{|v_{\mathfrak q}(w)|:v_{\mathfrak q}(w)\ne0\}.
\]
Then $g\le B/\log2$. If $S$ is the set of rational primes below the nonzero valuations, then $\sum_{q\in S}\log q\le B/g$. Each $q$ on the left has at least one prime above it contributing at least $g\log q$ on the right.

Choose a fixed lower cutoff $\ell_0$ as specified in §2. There is an odd prime with
\[
 \ell\ge\ell_0,\quad \ell\nmid g,\quad
 \ell\le C_{\ell_0}\log(2g).                                 \tag{2}
\]
Indeed if all primes of $[\ell_0,y]$ divided $g$, their log-sum would be at most $\log g$. The prime number theorem makes that sum at least $y/2$ for large $y$, and finitely many small $g$ can be absorbed into the constant.

Put
\[
 L=F(\zeta_\ell),\qquad
 E=L\big((\sigma w)^{1/\ell}:\sigma\in\operatorname{Gal}(F/\mathbb Q)\big).
\]
Both fields are Galois over $\mathbb Q$. The radicals run over *all* conjugates, and $L$ contains all $\ell$th roots of unity. One valuation of $w$ is nonzero modulo $\ell$. It remains so after extension to $L$, because $[L:F]$ divides $\ell-1$. Adjoining an $\ell$th root of $w$ then requires ramification index divisible by $\ell$ at this place. Let $N_L,N_E$ denote the absolute degrees. We obtain
\[
 N_L\le k(\ell-1),\qquad
 \ell N_L\le N_E\le k(\ell-1)\ell^k.                        \tag{3}
\]

The rational primes ramified in $E$ belong to $S\cup\{\ell\}$ and the fixed ramification set of $F$. Away from these primes each binomial has a unit constant and a unit derivative on its roots in the residue field closure. It splits over an unramified local extension by Hensel's lemma. The set of rational primes below the valuations of $\sigma w$ equals $S$.

Write $D_M=|\operatorname{disc}(M/\mathbb Q)|$. Serre's discriminant inequality for a normal degree-$N$ field gives
\[
 \log D_M\le (N-1)\sum_{p\ {\rm ramified}}\log p+N\log N .
\]
Hence for a constant $C_*$ depending only on the field and the chosen fixed cutoff,
\[
 \log(D_E N_E^{N_E})
 \ll_{F,\ell_0}\ell^{k+1}\{1+\log\ell+B/g\}
 \le C_*(1+B).                                                \tag{4}
\]
For the final inequality use that $\log(2g)^{k+1}/g$ is bounded for positive integral $g$, while $\log(2g)^{k+1}\log(2+\log(2g))\ll_k g$. This step makes the estimate uniform even when every small prime divides the valuation gcd. It also explains why unconstrained multiplication by large units does not affect (4). [Serre, *Quelques applications du théorème de densité de Chebotarev* (1981), §1.4, Proposition 6](https://numdam.org/articles/10.1007/BF02698692/)

For any $p\in I_m$ with $p\ne\ell$ splitting completely in $L$, every conjugate $\sigma w$ reduces to $1$ at every prime above $p$. The polynomial $X^\ell-1$ has distinct linear factors over $\mathbb F_p$, precisely because $p$ splits in $L$ and $p\ne\ell$. Hensel's lemma lifts the roots of every $X^\ell-\sigma w$ in the already split completion $\mathbb Q_p$. Thus $p$ splits completely in $E$. Write $\pi_M(y)$ for the number of unramified rational primes up to $y$ splitting completely in a Galois field $M$. After accounting for a possible endpoint by at most one, this gives
\[
 \pi_L(c_1m)-\pi_L(c_0m)-1\le \pi_E(c_1m)                  \tag{5}
\]
when $\ell<c_0m$.

## 2. The unconditional comparison is uniform in both fields

Thorner and Zaman's Theorem 1.1 applied to the identity conjugacy class of $E/\mathbb Q$ gives absolute constants $b,C_0>0$ such that
\[
 \pi_E(y)\le C_0\,\frac{\operatorname{Li}(y)}{N_E}
 \quad\hbox{if } y\ge(D_E N_E^{N_E})^b .                    \tag{6}
\]
Indeed their secondary main term has coefficient $0,1$ or $-1$, so its absolute upper bound including $\operatorname{Li}(y)$ is at most $2\operatorname{Li}(y)$ for large $y$. Their multiplicative error is absolutely bounded throughout the stated range. This argument uses only an upper bound for $E$, without lower-bounding an exceptional zero gap there. Fix $\ell_0>\max(5,8C_0c_1/(c_1-c_0))$. The constant $C_*$ in (4) is now fixed. [Thorner and Zaman, *A unified and improved Chebotarev density theorem* (2019), Theorem 1.1 and (1-9)](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf)

Suppose $B\le\kappa_0\log m$ with $0<\kappa_0<1/(4bC_*)$. For all sufficiently large $m$, (4) implies $b\log(D_E N_E^{N_E})<\log(c_1m)$, checking the full range in (6). Also $\ell\ll_{F,I}\log\log m$ by (2). We require a uniform *lower* count in the shorter proportional interval for $L$, which has ramification only at the fixed primes and $\ell$. Serre's inequality gives
\[
 N_L=O_F(\ell),\qquad \log D_L=O_F(\ell\log(2\ell)),\qquad
 D_L^{1/N_L}\le C_F (2\ell)^{C_F}.                           \tag{7}
\]
For the last inequality use $\log D_L/N_L\le\sum_{p\ {\rm ramified}}\log p+\log N_L$ before inserting the first bound.

Apply Lagarias–Odlyzko's Theorems 1.3 and 1.4 to $L/\mathbb Q$ at $y=c_0m$ and $c_1m$. Their required range $\log y\ge10N_L(\log D_L)^2$ follows from (7) and $\ell\ll\log\log m$. The absolute error is bounded by
\[
 N_L^{-1}\operatorname{Li}(y^{\beta_0})+
 C y\exp\{-c\sqrt{\log y/N_L}\}
\]
with the first summand only if there is an exceptional zero. Since $L/\mathbb Q$ is normal, their Stark bound (1.8) has $m_L=4$ and gives
$1-\beta_0\gg 1/\max(\log D_L,D_L^{1/N_L})\gg_F(2\ell)^{-C_F}$.
Thus $(1-\beta_0)\log y\to\infty$ faster than any fixed multiple of $\log\log m$, uniformly in these fields. Both error terms are $o(m/(N_L\log m))$. Differencing the two individual counts proves, for all sufficiently large $m$,
\[
 \pi_L(c_1m)-\pi_L(c_0m)-1
 \ge\frac{(c_1-c_0)m}{2N_L\log m}.                          \tag{8}
\]
In particular we have used the endpoints of the interval where divisibility is actually known. [Lagarias and Odlyzko, *Effective versions of the Chebotarev density theorem* (1977), Theorems 1.3 and 1.4, formulas (1.6)–(1.8)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf)

Equation (6) gives $\pi_E(c_1m)\le 2C_0c_1m/(N_E\log m)$. By (3) and the choice of $\ell_0$ this is smaller than (8), contradicting (5). This proves the unconditional theorem after returning from $F$ to $K$. The proof gives existence of a positive exponent depending on the original fixed data. The numerical constants in the analytic input have not been evaluated here.

## 3. Conditional comparison under Dedekind GRH

Suppose all nontrivial zeros of $\zeta_E$ and $\zeta_L$ have real part $1/2$ for the fields under consideration. For $M=E,L$, put $\Psi^{(1)}_M(x)=\sum_{\mathfrak p,j\ge1}(x-N\mathfrak p^j)_+\log N\mathfrak p$, where the sum runs over prime ideals and all integer powers $j\ge1$. Grenié and Molteni's Theorem 1.1 gives, for all $x\ge3$,
\[
 \Psi^{(1)}_M(x)=x^2/2+O\big(x^{3/2}(\log D_M+N_M)\big) .
\]
The stated absolute bound follows from their first displayed inequality, using $x\log x\ll x^{3/2}$ for the lower-order degree term. Only Dedekind GRH for the individual field is used. [Grenié and Molteni, *Explicit smoothed prime ideals theorems under GRH*, Theorem 1.1, arXiv:1312.4465v5](https://arxiv.org/abs/1312.4465v5)

Let $t=(c_0+c_1)/2$, $h=(c_1-c_0)/2$, and $W(u)=(c_1-u)_+-2(t-u)_++(c_0-u)_+$. This nonnegative triangle is positive only on $(c_0,c_1)$. Subtract the three smoothed formulas at $x=c_1m,tm,c_0m$ with respective coefficients $1,-2,1$, and divide by $m$. Since $(c_1^2-2t^2+c_0^2)/2=h^2$, the result is
\[
 U_M:=\sum_{\mathfrak p,j\ge1} W(N\mathfrak p^j/m)\log N\mathfrak p
 =h^2m+O_I\big(\sqrt m(\log D_M+N_M)\big).                 \tag{9}
\]
Let $V_M=\sum_{p\text{ split completely in }M}W(p/m)\log p$, counting only unramified rational primes. Positivity gives $V_E\le U_E/N_E$. For $L$, the ramified primes are fixed or $\ell$. Under $B\le\kappa_1\sqrt m$, (2) gives $\ell=O_{F,I}(\log m)$, so their first rational powers eventually have zero weight. In a normal field an unramified degree-one prime splits completely. For each rational prime power $p^s$ with $s\ge2$, the total coefficient of all prime-ideal powers with that norm divided by $N_L$ is at most $\log p$, by summing the residue degrees above $p$. There are $O_I(\sqrt m\log m)$ candidate pairs $p^s\le c_1m$ with $s\ge2$. Thus $V_L\ge U_L/N_L-O_I(\sqrt m\log^2m)$. Applying (7), (9), and $N_L=O_{F,I}(\log m)$ yields
\[
 V_L\ge(h^2-o(1))m/N_L,\qquad
 V_E\le(h^2+O_{F,I}(\kappa_1))m/N_E+O_{F,I}(\sqrt m).
\]
The second inequality uses $\log D_E\le C_*(1+B)$ from (4). Choose $\kappa_1$ small enough that its contribution to the coefficient of $m/N_E$ is at most $h^2$. Since $N_E\ge\ell N_L$ and $\ell\ge5$, these bounds give $V_E<V_L$. But every split prime contributing to $V_L$ also splits in $E$, by the local argument preceding (5). This contradiction establishes the conditional square-root bound.
