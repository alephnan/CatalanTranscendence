# The height lost on reducing a complete prime cutoff

All logarithms are natural. Write $\pi(x)$ for the prime-counting function and $\vartheta(x)=\sum_{p\le x}\log p$. A rational $r=a/b$ is always reduced with $b>0$; $H(r)=\max(|a|,b)$.

## 1. The cutoff and the result

Choose a sign $\sigma_{p,x}\in\{-1,1\}$ for every odd prime $p\le x$. It need not be a character, or even agree with the sign chosen at an earlier cutoff. Define
$$
 A_x=\prod_{2<p\le x}p^2,\quad
 B_x=\prod_{2<p\le x}(p^2-\sigma_{p,x}),\quad
 R_x=A_x/B_x=a_x/b_x .
$$

**Theorem 1 (complete cutoffs).** Uniformly over these choices,
$$
 \log\gcd(A_x,B_x)=o(x),\qquad
 \log a_x=2x+o(x),\qquad \log b_x=2x+o(x).
$$
In fact all but $o(\pi(x))$ of the odd numerator primes retain their full exponent two **simultaneously for every choice**. The coefficient $2$ is a limit, not a finite lower bound. It is the same one obtained *before* reduction.

For $\sigma_p=\chi_{-4}(p)$ (equal to $1$ on $1\bmod4$ and $-1$ on $3\bmod4$), the absolutely convergent Euler product at $s=2$ tends to Catalan's constant $G$. There is no factor at $2$. Theorem 1 does not invoke GRH or any effective zero-free-region estimate. Its additional analytic input is equidistribution for roots of quadratics **to prime moduli**, not a bound for the error $G-R_x$.

## 2. Which numerator primes can meet a denominator?

**Lemma 2 (collision set).** Fix a finite collection $\mathcal F$ of nonzero polynomials in $\mathbb Z[X]$ of degree at most two, all satisfying $F(0)\ne0$. Put
$$
 E_{\mathcal F}(x)=\{q\le x:q\ \text{prime},\
 q\mid F(p)\ne0\ \text{for some prime }p\le x,\ F\in\mathcal F\}.
$$
Then $|E_{\mathcal F}(x)|=o(\pi(x))$. Consequently $\sum_{q\in E_{\mathcal F}(x)}\log q=o(x)$. Primes dividing zero values are *not* counted.

**Proof.** Fix $0<\epsilon<1$, count $q\ge\epsilon x$, and handle one fixed $F$ at a time. Content primes and primes dividing any fixed nonzero integer affect only a finite set. Thus constants are harmless. A reducible quadratic splits over $\mathbb Z$ up to content; its linear factors have nonzero constant terms.

*Linear factor $uX+v$.* Change its sign so $u>0$. Apart from finitely many small $p$ with nonpositive value, a collision gives $up+v=kq$ for a positive integer $k\le (u+1)/\epsilon$ once $x\ge |v|$. Fix $k$. Take a product $M$ of finitely many distinct primes $\ell>2$ with $\ell\nmid uvk$. Apart from the finite cases $p\mid M$ or $q\mid M$, a candidate prime $q$ lies in a reduced class modulo each $\ell$ and cannot equal $vk^{-1}\pmod\ell$, since that would give $\ell\mid p$. There are at most $\prod_{\ell\mid M}(\ell-2)$ allowed classes modulo $M$. The prime number theorem in these **fixed** classes gives an upper limit, after division by $\pi(x)$, of
$$
 \prod_{\ell\mid M}\frac{\ell-2}{\ell-1}.
$$
Let the finite set of auxiliary primes increase. The product tends to zero because the reciprocal primes have divergent sum. There are only finitely many $k$ for fixed $\epsilon$. This includes both factors of $X^2-1$; it assumes no prime-pair conjecture.

*Irreducible quadratic.* We use the following published input. For a fixed primitive irreducible quadratic $f\in\mathbb Z[T]$ and a fixed interval $I\subset[0,1]$,
$$
 \frac1{\pi(x)}
 \sum_{\substack{q\le x\\q\ {\rm prime}}}
 \#\{0\le u<q:f(u)\equiv0\bmod q,\ u/q\in I\}\ \longrightarrow\ |I|.
 \tag{1}
$$
This is the negative-discriminant theorem of [Duke, Friedlander and Iwaniec (1995)](https://annals.math.princeton.edu/1995/141-2/p08), with [Tóth (2000)](https://academic.oup.com/imrn/article-abstract/2000/14/719/667937) for positive nonsquare discriminant. [Iwaniec, §7, displayed theorem, p. 20](https://www.ias.edu/sites/default/files/video/ams/2001/Automorphic%20Forms/AutomorphicForms-Spectral_Theory_of_Automorphic_Forms_and_Analytic_Number_Theory-Iwaniec.pdf#page=20) gives the $\pi(x)$ normalization for continuous periodic test functions; approximate the interval indicator from above and below, as the endpoints have Lebesgue measure zero. The result concerns all roots, not just the smaller root or selected prime-valued roots.

Choose a squarefree integer $M>1/\epsilon$, fixed while $x$ grows. Primes $p\mid M$ produce only fixed values of $F(p)$; discard them. Write $p=Mu+a$ with $1\le a<M$ and $(a,M)=1$. If $q\ge\epsilon x$ then
$$
 0\le u/q\le 1/(\epsilon M)<1.
$$
Here $u$ itself, not a possibly different residue representative, is the root to count. For each fixed $a$, take the primitive part $f_a(T)$ of $F(MT+a)$. It is irreducible over $\mathbb Q$ by the invertible affine substitution. Its discriminant has the original sign and is nonsquare (before dividing content it is $M^2\operatorname{disc}(F)$). Away from the finitely many content primes, $q\mid F(p)$ implies $f_a(u)\equiv0\bmod q$. Removing leading-coefficient and discriminant primes would also change only finitely many moduli. For the Catalan factor $F=X^2+1$ the discriminant before removing content is $-4M^2$, so only the negative-discriminant theorem is needed.

Drop the requirement that $Mu+a$ be prime and count *all* root pairs for this one polynomial. Each candidate $q$ accounts for at least one pair. By (1) the upper limit of their count divided by $\pi(x)$ is at most $1/(\epsilon M)$. Sum the upper bounds over the $\varphi(M)$ residue classes, a fixed finite set. Thus
$$
 \limsup_{x\to\infty}\frac{\#\{q\in E_{\{F\}}(x):q\ge\epsilon x\}}{\pi(x)}
 \le \frac{\varphi(M)}{\epsilon M}.
$$
Only **after** this limit, take $M$ through primorials. Their ratios $\varphi(M)/M=\prod_{\ell\mid M}(1-1/\ell)$ tend to zero. No estimate uniform in growing discriminants, intervals or moduli is used. Primality of $p$ matters in the reduction to $\varphi(M)$ classes, even though it was dropped inside each root count.

Take the finite union over $\mathcal F$. The remaining $q<\epsilon x$ number at most $\pi(\epsilon x)$, with $\pi(\epsilon x)/\pi(x)\to\epsilon$. Let $\epsilon\downarrow0$. The weight assertion follows from $|E_{\mathcal F}(x)|\log x=o(x)$ by the prime number theorem. $\square$

## 3. From collisions to reduced heights

For $\mathcal F=\{X^2-1,X^2+1\}$, every odd $q\le x$ outside $E_{\mathcal F}(x)$ has $v_q(a_x)=2$ for **all** assignments. A bad $q$ can remove at most two powers from $A_x$, however many denominator factors it divides. Hence
$$
 0\le\log\gcd(A_x,B_x)\le2\sum_{q\in E_{\mathcal F}(x)}\log q=o(x).
$$
Since $\log A_x=2\vartheta(x)-2\log2=2x+o(x)$ for $x\ge2$, this proves the numerator assertion. For either sign,
$\sum_{2<p\le x}|\log(1-\sigma_{p,x}/p^2)|$ is bounded by a constant times $\sum_{n\ge3}n^{-2}$, independently of all choices. Thus $\log B_x-\log A_x=O(1)$ and the denominator assertion follows. In particular the products stay between two absolute positive constants. This proves Theorem 1.

**Fixed-menu consequence.** For fixed $s\in\mathbb Z_{\ge1}$, one may replace $p^2$ by $p^s$ and use *any* nonzero choice $|F_{p,x}(p)|$ from the fixed menu in Lemma 2 for each denominator. The gcd still has logarithm $o(x)$, uniformly, with $s$ in place of $2$ in the upper bound. The reduced numerator has logarithm $sx+o(x)$ and the reduced denominator has logarithm
$$
 \sum_{2<p\le x}\deg(F_{p,x})\log p+o(x).
$$
Indeed, $\log|F(p)|=\deg(F)\log p+O_{\mathcal F}(1)$ at all sufficiently large primes, uniformly in the finite menu; $O(\pi(x))=o(x)$. A zero choice is not a rational factor. The constant-term restriction is necessary: $F=X^2$ would cancel the entire numerator for $s=2$. The fixed-menu restriction is also real: $F_p(X)=X^2-pX+p^2$ has $F_p(0)\ne0$ but $F_p(p)=p^2$ for every $p$. Allowing *integer* inputs $n$, even $F=X+1$ hits every odd prime $q$ at $n=q-1$.

## 4. Fixed polynomial combinations at several cutoff scales

Let $0=c_0<c_1\le\cdots\le c_k$ be fixed (equal positive scales are allowed). Form any sign products $R_j$ as in Theorem 1 at cutoff $c_jx$. For a fixed nonzero polynomial $P=\sum_{\alpha} d_{\alpha}Y^\alpha\in\mathbb Q[Y_1,\ldots,Y_k]$ with no constant term, define
$$
 m_i=\min_{\alpha:d_{\alpha}\ne0}\sum_{j=i}^k\alpha_j,\qquad
 D=2\sum_{i=1}^k(c_i-c_{i-1})m_i .
$$
Whenever $S=P(R_1,\dots,R_k)\ne0$, its reduced numerator and denominator satisfy
$$
 \log|\operatorname{num} S|\ge Dx-o(x),\qquad
 \log\operatorname{den}S\ge Dx-o(x).
 \tag{2}
$$
The errors are uniform in all signs. For equal scales $c_j=1$ the bound is $2hx-o(x)$, with $h$ the least total degree occurring in $P$. For unequal scales, $D\ge2c_1 h$ and is attained to first order for a single monomial.

Indeed, discard $2$, the finitely many coefficient-denominator primes and $E_{\mathcal F}(c_kx)$ for the two sign polynomials. The discarded primes up to $c_kx$ have total log weight $o(x)$. At every other $q$ in $(c_{i-1}x,c_ix]$, one has $v_q(R_j)=2$ for $j\ge i$ and $v_q(R_j)=0$ for $j<i$. Consequently each summand has valuation at least $2m_i$; a nonzero sum cannot have lower valuation. The surviving log weight in this band is $(c_i-c_{i-1})x+o(x)$ by the prime number theorem, which proves the numerator bound. All $R_j$ are uniformly bounded, so $|S|$ is bounded, giving the denominator bound. For one monomial the unreduced product of the numerator powers gives the matching upper bound.

For a fixed rational constant $u/v$ with $v>0$, the denominators of $S$ and $S+u/v$ divide $v$ times each other, so the lower bound for the **denominator** survives translation. The requirement that the nonconstant part evaluate nontrivially cannot be dropped. In particular $2R_{2x}-R_x$ for the actual Catalan cutoffs tends to $G>0$ and has reduced denominator of logarithm at least $2x-o(x)$. Extrapolation can still improve the *error*: (2) only rules out saving the leading common prime mass. Varying coefficients and arbitrary multivariate quotients are not covered.

**One exact target left by extrapolation.** For the actual character signs, write $U=\prod_{x<p\le2x}p^2$, $V=\prod_{x<p\le2x}(p^2-\chi_{-4}(p))$ for $x\ge3$. Then
$$
 \log\operatorname{den}(2R_{2x}-R_x)
 =4x-\log\gcd(B_x,|2U-V|)+o(x).
 \tag{3}
$$
Indeed, the raw fraction is $A_x(2U-V)/(B_xV)$ and is nonzero for all large $x$ since $U/V\to1$. Put $D=\gcd(A_x|2U-V|,B_xV)$ and $d=\gcd(B_x,|2U-V|)$. Prime valuations give
$$
 d\mid D,\qquad D/d\le \gcd(A_x,B_xV)\,\gcd(2U,V)
 \le 2\gcd(A_x,B_{2x})\,\gcd(U,V).
$$
Both gcds on the right divide $\gcd(A_{2x},B_{2x})$, of logarithm $o(x)$ by Theorem 1. Also $\log(B_xV)=4x+o(x)$. This isolates the only gcd capable of changing the leading $4x$ term: the **earlier denominator against the new block difference**. No fixed odd prime can persist in this residual gcd: if $q$ ever divides $B_x$, one witnessing odd prime $p_0$ is coprime to $4q$ (a numerator prime never divides its own denominator factor). By the prime number theorem in the fixed class $p_0\bmod 4q$, every sufficiently large $(x,2x]$ contains a prime with the same character sign and the same root modulo $q$. Then $q\mid V$, while $q\nmid U$ for $x\ge q$, so $q\nmid 2U-V$. The residual has $v_2=1$ for all sufficiently large $x$, because $U$ is odd and $4\mid V$. These local facts do **not** bound the mass of moving primes. Its logarithmic growth is not determined here.

## 5. How sparse would exceptionally good cutoffs have to be?

Now fix the signs once per prime, so successive products have a shared prefix. For any real target $L$ and $\mu>0$, call an odd **prime** cutoff $x$ good for approximation when $|R_x-L|\le b_x^{-\mu}$. If there are infinitely many, then for any two such distinct primes $x<y$ with $x\to\infty$,
$$
 \liminf \frac yx\ \ge\ 1+\mu .
 \tag{4}
$$
In particular only $O_\mu(\log X)$ of them can lie below $X$ (with $L$ and the fixed assignment understood). This includes $L=G$ for the character signs. Restricting to primes avoids counting several real cutoffs giving the same rational.

To prove (4), write $R_y/R_x=U/V$ using the **raw** products for the nonempty block $(x,y]$. The integer $U$ is odd and $V$ is even. Hence $|U-V|\ge1$. Also $V\ll\exp(2(\vartheta(y)-\vartheta(x)))$ by the bounded log correction in §3, and $R_x$ is bounded away from zero. Therefore
$$
 |R_y-R_x|\ge R_x/V\gg \exp(-2(\vartheta(y)-\vartheta(x))).
$$
In the other direction, for any fixed $0<\delta<2$, Theorem 1 gives $b_z\ge e^{(2-\delta)z}$ for all sufficiently large $z$. If both cutoffs are good for approximation, then $|R_y-R_x|\le 2e^{-(2-\delta)\mu x}$. Comparing and letting $\delta\downarrow0$ gives $\vartheta(y)-\vartheta(x)\ge(\mu-o(1))x$. On any subsequence of bounded $y/x$, the prime number theorem makes the left side $y-x+o(x)$; on a subsequence with $y/x\to\infty$ there is nothing to prove. This proves (4), and eventual growth by a factor greater than $1$ gives the counting bound.

No actual good cutoff sequence is asserted or ruled out. Neither (4) nor a polynomial-in-$x$ upper bound for the analytic tail decides whether $G$ is algebraic. A construction with a sharply controlled sparse subsequence, transformed Euler factors outside this class, or a different use of GRH would need separate estimates.
