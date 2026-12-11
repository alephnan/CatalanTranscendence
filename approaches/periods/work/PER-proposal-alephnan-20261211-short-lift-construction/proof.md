# A height floor for shifted powers in the first centered rows

## Rate and statement

Let $G=L(2,\chi_{-4})=\sum_{k\ge0}(-1)^k/(2k+1)^2$, where $\chi_{-4}$ is the odd quadratic character of conductor four. Define $F(z)=\sum_{k\ge0}(-z)^k/(2k+1)^2$ near zero, $f(u)=F(u/(2-u))$, $y=u-1$ and $\eta(y)=f(1+y)$ on the real branch. Thus $\eta(0)=G$. For $P=\sum_{i=0}^n y^iP_i(X)\in\mathbb Z[y,X]$, let $m\le n$ bound its full $X$-degree and $H\ge1$ be its maximum absolute centered coefficient. Assume $P(u-1,f(u))=O(u^M)$, and put $W=P_0$, $h=\log H$, $R=M^2/n$. All logarithms are natural.

**Proved here.** Fix an integer $D\ge1$. Suppose $W\ne0$. Choose an integer $b$, allowed to depend on the index, and expand each of $P_0,\ldots,P_{2D}$ in powers of $X-b$. Assume that all occupied exponents belong to one progression

$$
             \{a,a+q,\ldots,a+Dq\},\qquad a\ge0,\quad q\ge1
$$

with $a,q$ integers. Missing rows and coefficients are zero. Let $d_*=\max_{i\le2D,\,P_i\ne0}\deg P_i$, the largest ordinary degree among these rows. All later rows may have arbitrary support. On every sparse-contact sequence $n\to\infty,\ M=o(n),\ R\to\infty$ one has

$$
                 R\ \le\ C_D(1+d_*+\log H)\ \le\ C_D(1+a+Dq+\log H).                         \tag{1}
$$

In fact the proof works as soon as $1\le M\le n$ and $2\log(n+1)\le M/16$, with an enlarged $C_D$ independent of the shift and stride. If $b=0,\ D=1$ and $a+q=o(R)$, the argument below gives

$$
                \liminf \frac{\log H}{R}\ \ge\ \frac1{53\,760}.       \tag{2}
$$

These constants concern centered heights of integral forms, prior to any division by endpoint content.

In particular, at $m+h=o(R)$ the first $2D+1$ rows of nonzero-endpoint lifts must escape every such progression in every integer translate, eventually for each fixed $D$. For $D=2$, a design using only $1,(X-b)^q,(X-b)^{2q}$ throughout the first five rows fails at unbounded indices. Three terms in the endpoint alone leave the other four rows unrestricted. For example, the table in the [finite replay](output.txt) uses $n=t^4,M=t^3,a=q=t,m=3t,H\le2^t$. Its degree plus log-height budget is at most $4/t$ times $R$, so (1) rules out this class as $t\to\infty$. The proof treats the unshifted case first and then controls the cost of changing the power basis.

For an exact alleged degree $d$ with primitive irreducible polynomial $A$, the arithmetic target is $A\nmid W$ at unbounded indices. The sequence may depend on $A$. If $A(G)=0$, write $\mathcal M(A)=|\operatorname{lc}A|\prod_{A(\alpha)=0}\max(1,|\alpha|)$. A nonzero integer resultant would satisfy

$$
  1\le |\operatorname{Res}(A,W)|
     \le |W(G)|\,\mathcal M(A)^m((m+1)H)^{d-1}.
$$

This follows directly by multiplying the evaluations at the conjugates, including the leading coefficient of $A$. The estimate in (3) below makes its logarithm at most $-R/1536+dh+m\log\mathcal M(A)+(d-1)\log(m+1)+O(1)$. Thus $m+h=o(R)$ suffices for each fixed $A$, including nonmonic polynomials and $d=1$. Formula (1) eliminates a class of potential constructions before any endpoint reduction modulo a prime.

## Transferring finitely many derivatives

The integral $F(z)=\int_0^1(-\log t)/(1+zt^2)\,dt$ follows from the moments $\int_0^1(-\log t)t^{2k}\,dt=(2k+1)^{-2}$. It supplies the required continuation and $8/9<G<15/16$ follows from the alternating series. Put $E(y)=P(y,\eta(y))$. For each fixed $j\ge0$, including those through $2D$, we prove

$$
                    |[y^j]E(y)|\le C_j H e^{-R/1536}.                 \tag{3}
$$

The estimate is uniform in $m\le n$, including when $R=o(\log n)$.

On $\mathcal D=\{|y+1/4|\le3/4\}$ let $u=1+y$, $z=(1+y)/(1-y)$, $v=\Re z$. Here $0\le v\le3$. The integral gives $1-|F(z)|\ge v/36$ since $1-(1+vt^2)^{-1}\ge vt^2/4$. On the boundary $1-|y|^2=|u|^2/3$ and $v=(1-|y|^2)/|1-y|^2$. Consequently $1-|y|\ge |u|^2/6$ and $1-|\eta(y)|\ge |u|^2/432$ there. Two geometric sums bound $I=u^4E$ by $2592H$ on the boundary, with continuity at $u=0$.

Take $r=M/(64n)$. On $|u|\le2r$, one has $|y|\le e^{|u|}$ and $|f(u)|\le (2-|u|)/(2-2|u|)\le e^{|u|}$ by the power series. Hence $|I|\le(n+1)^2 H e^{4nr}\le H e^{M/8}$. The order-$M$ zero on this larger disk gives $|I|\le H e^{-M/2}$ on $|u|\le r$, using $2^{-M}$. In the unit disk coordinate $(4y+1)/3$, the arc $|\theta-\pi|\le r$ lies in $|u|\le r$. The Poisson kernel is at least $1/3$ from every $|y|\le1/8$, so its harmonic measure is at least $r/(3\pi)$. Applying the subharmonic mean inequality to $\log|I|$ gives at most $\log(2592H)-R/(384\pi)$ there. Since $\pi<4$, division by $|u|^4\ge(7/8)^4$ and Cauchy's coefficient inequality prove (3) with $C_j=2592(8/7)^4\,8^j$. The finite hypothesis on $\log(n+1)$ holds eventually because $M/\sqrt n\to\infty$.

## Recovering the two derivatives of a power

First take $b=0$. If necessary choose $a$ equal to the least occupied exponent. With two or more exponents take the original step, which is at most $d_*$. A singleton uses step one. Thus $a+q\le 2d_*+1$. Write $Z(y)=\eta(y)^q=\sum_{i\ge0} z_i y^i$. The support hypothesis gives $P_i(X)=X^aQ_i(X^q)$ for $0\le i\le2D$, where $\deg Q_i\le D$ and $H(Q_i)\le H$. Put $Q(y,T)=\sum_{i=0}^{2D}y^i Q_i(T)$. The first $2D+1$ coefficients of $Q(y,Z(y))$ agree with those of $\eta^{-a}E$ at the center. This comparison takes place at $y=0$ and permits arbitrary later rows. On a fixed small circle about the center $|\eta|>G/2$ by continuity. Cauchy's inequality and (3) give

$$
 \max_{j\le2D}|[y^j]Q(y,Z(y))|
        \le H\exp[-R/1536+O_D(1+a)].                                \tag{4}
$$

Also $|z_i|\le8^i$ by $|\eta|\le1$ on $|y|=1/8$, and $z_0=G^q$.

The following size bounds make division and multiple roots precise. For a number in a field of bounded degree, suppose that $e^\ell$ bounds both the moduli of its conjugates and a positive integer clearing its denominator to an algebraic integer. A bounded number of additions and multiplications preserves these bounds with $\ell$ replaced by $O_D(1+\ell)$. A nonzero such number has modulus at least $e^{-O_D(1+\ell)}$ at every embedding by the nonzero integer norm of its cleared numerator. The same norm clears its reciprocal. If a nonconstant polynomial of degree at most $D$ has coefficients with these bounds, adjoining a root multiplies the field degree by at most $D$ and gives both bounds for the root with exponent $O_D(1+\ell)$. Indeed, clear all coefficients, call the leading one $c$, and use the lower bound on $|\sigma c|$ and the ordinary Cauchy root bound at all embeddings. The product of the root with $c$ is integral by its monic rescaled equation, and $|N(c)|/c$ is an algebraic integer up to sign. All applications below use boundedly many operations for fixed $D$.

Let $s=\deg Q_0$. Since $W\ne0$, $Q_0\ne0$. If $s=0$, (4) bounds a nonzero integer and gives (1). Otherwise $1\le s\le D$. Put $L=1+a+q+h$. In proving (1) we may take $R/L$ arbitrarily large, so bounds of the form $\exp[-c_D R+O_D(L)]$ below are small. We keep the losses to show uniformity.

1. By the product over the roots of $Q_0$ and (4), choose a root $\alpha$ within $\exp[-R/(1536D)+O_D(L)]$ of $z_0$. Its field degree is at most $D$ and its size exponent in the preceding sense is $O_D(1+h)$.
2. Expand $Q(y,\alpha+yT)$ as a polynomial in $y,T$. Take its first coefficient in $y$ which is a nonzero polynomial $L_1(T)$. Its index $j_1$ is at most $s$ because the coefficient of $y^s T^s$ is the leading coefficient of $Q_0$. Replace $z_0$ by $\alpha$ in the true series. Up to order $2D$ each resulting change in a coefficient of $Q(y,Z(y))$ is at most $\exp[O_D(1+h)]\,|\alpha-z_0|$ when this distance is at most one. This follows by expanding a bounded number of products of bounded Taylor coefficients. At $j_1$ the new coefficient is exactly $L_1(z_1)$ since all earlier coefficient polynomials vanish identically. Its absolute value is at most $\exp[-R/(1536D)+O_D(L)]$. The coefficients of $L_1$ lie in $\mathbb Q(\alpha)$ with size exponent $O_D(1+h)$. A nonzero constant contradicts the lower bound above. Otherwise divide by the nonzero leading coefficient and take a closest root $\beta$. The root product gives $|\beta-z_1|\le\exp[-R/(1536D^2)+O_D(L)]$.
3. Expand $Q(y,\alpha+\beta y+y^2T)$. Its first nonzero coefficient polynomial $L_2(T)$ occurs by order $2s$ because the coefficient of $y^{2s}T^s$ is again the leading coefficient of $Q_0$. Now replace $z_0,z_1$ by $\alpha,\beta$, retaining all later true coefficients. The first surviving order evaluates to $L_2(z_2)$. The same bounded-product comparison, norm bound, and root product either give (1) already or supply $\gamma$ with

$$
 |\alpha-z_0|+|\beta-z_1|+|\gamma-z_2|
           \le \exp[-R/(1536D^3)+O_D(L)].                            \tag{5}
$$

The field $K=\mathbb Q(\alpha,\beta,\gamma)$ has degree at most $D^3$, and all three size exponents are $O_D(1+h)$. Complex roots and repeated roots are allowed. This finite procedure uses no assumption about algebraicity of $G$.

## The arithmetic cost at the real center

With $w=\sqrt{(1+y)/(1-y)}$ locally about zero, $(1-y^2)\partial_y=w\partial_{w}$. The power series gives $w F(w^2)=\int_0^{w}(\arctan t)/t\,dt$ by continuation along the positive reals. Thus for $\mathcal T=1+(1-y^2)\partial_y$ one has $\mathcal T\eta=\arctan(w)/w$ and $\mathcal T^2\eta=(1-y)/2$. In particular $\eta'(0)=\pi/4-G$ and $\eta''(0)+2\eta'(0)+G=1/2$. Let $v=\eta'(0)/G$ and let $v'$ denote the derivative of $\eta'/\eta$ at zero. Then

$$
 v={z_1\over qz_0},\qquad
 v'={2z_2/z_0-(z_1/z_0)^2\over q},\qquad
 (1+v)^2+v'={1\over 2G},\qquad
 \pi={2(1+v)\over(1+v)^2+v'}.                                        \tag{6}
$$

Replace $z_0,z_1,z_2$ in (6) by $\alpha,\beta,\gamma$ to obtain $\theta\in K$. Since $z_0=G^q\ge e^{-O(q)}$, (5) gives $|\alpha|\ge z_0/2$ for sufficiently large $R/L$. At the first two rational expressions, reciprocal powers of $z_0,\alpha$ cost at most $e^{O(q)}$. The last denominator is within $o(1)$ of $1/(2G)>1/2$. Therefore

$$
      |\pi-\theta|\le \exp[-R/(1536D^3)+O_D(L)].
$$

The size exponent of $\theta$ is $O_D(1+h+\log(q+1))$ by the norm bounds above. If $k$ is its ordinary denominator clearing integer, $B(T)=N_{K/\mathbb Q}(kT-k\theta)$ is a nonzero integral polynomial of degree at most $D^3$, with coefficient height $\le e^{O_D(1+h+\log(q+1))}$. Keeping the factor $k(\pi-\theta)$ and bounding the other factors gives the same upper exponential estimate for $|B(\pi)|$.

Waldschmidt's Corollary 3.2 gives $\log|B(\pi)|\ge -C_D(1+\log H(B))$ at this fixed degree, also when the approximating field is complex. Use degree parameter $\max(2,D^3)$ and height at least 16 in that statement. Together with the upper estimate this proves (1). [Waldschmidt, *Transcendence measures for exponentials and logarithms* (1978), p. 452](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/JAustralMS25-1978-445-465.pdf#page=8)

## Uniformity under moving integer translations

If $d_*\le D$, the same rows in the original $X$-basis have support in $\{0,1,\ldots,D\}$. The unshifted bound already applies. Suppose $d_*>D$. Use a row $V$ of degree $d_*$, and let $s\le D+1$ be its number of occupied powers of $X-b$. The integral coefficient of its highest power is its ordinary leading coefficient and has modulus at least one. For every other occupied exponent $e$ apply

$$
                     (X-b)\partial_X-e .
$$

The operators are diagonal on the shifted powers. Their product leaves the top power multiplied by the nonzero integer $\prod_{e<d_*}(d_*-e)$. Each operator has norm at most $d_*(1+|b|)$ in the raw coefficient $\ell^1$ norm since $|j-e|\le d_*$ and $j\le d_*$ on $X^j$. The surviving polynomial therefore yields

$$
 (1+|b|)^{d_*}\le (d_*+1)H\,[d_*(1+|b|)]^{s-1},
 \qquad (d_*-D)\log(1+|b|)\le h+(D+1)\log(d_*+1).                  \tag{7}
$$

Since $d_*/(d_*-D)\le D+1$, this gives $(d_*+1)\log(2+|b|)=O_D(1+d_*+h)$. The exponent $d_*-D$ in this coefficient estimate is sharp for fixed $d_*,D$ as $|b|\to\infty$. Indeed $X^D(X-b)^{d_*-D}$ uses shifted exponents $d_*-D,\ldots,d_*$ and has exact raw height $|b|^{d_*-D}$ when $|b|\ge\max(1,d_*-D)$. This example concerns one row. The raw coefficient cost controls uniformity in $b$.

Choose $a,q$ with $a\le d_*$, $q\le d_*$ as in the unshifted argument. Set $L_*=1+d_*+h$ and $\xi(y)=\eta(y)-b$. The coefficients of each $P_i(X+b)$ have modulus at most $(d_*+1)H(1+|b|)^{d_*}$ by the binomial theorem, so $\log H(Q_i)=O_D(L_*)$ for every nonzero shifted row. On a fixed small circle about zero, $|\xi(y)|\ge1/32$ uniformly over integers $b$ because $8/9<G<15/16$. Consequently (4) for $Z=\xi^q$ follows by dividing the jets of $E$ by $\xi^a$. Also $|[y^i]\xi^q|\le8^i(1+|b|)^q$ by the disk estimate. The coefficients through $2D$, all the bounded-product error multipliers in steps 1–3, and the algebraic denominator and conjugate bounds are therefore at most $\exp[O_D(L_*)]$. In (5) this replaces $O_D(L)$ by $O_D(L_*)$. The root choices and their field degree bound are identical.

At the real center $|G-b|^q\ge(1/16)^q$. Write $v=\xi'/\xi$ at zero and $v'=(\xi'/\xi)'(0)$. The logarithmic derivatives in (6) still follow from $Z=\xi^q$, and the two source identities now give

$$
 (1+v)^2+v'=\frac{1/2-b}{G-b},\qquad
 \pi=4b+\frac{4(1/2-b)(1+v)}{(1+v)^2+v'}.                          \tag{8}
$$

For integer $b$, the modulus of the true denominator is at least $1/2$. For $b\ge1$ the ratio is at least one, and for $b\le0$ it is at least $1/2$. Both $v,v'$ are bounded independently of $b$. The errors incurred when substituting the algebraic approximants in (8) are at most $\exp[-R/(1536D^3)+O_D(L_*)]$, since the reciprocal of $|G-b|^q$, the numerator coefficients and $1+|b|$ each cost at most $\exp[O_D(L_*)]$. The size exponent of the algebraic result is also $O_D(L_*)$ by (7). The same fixed-degree measure at $\pi$ proves (1) uniformly. At $b=1/2$ the true denominator in (8) and its prefactor $4(1/2-b)$ both vanish. This explains the integer-shift hypothesis in this proof.

## A numerical rate for two unshifted powers

For $b=0$ and $D=1$ write the first three rows as $X^a(A_i+B_i X^q)$. Put $A(y)=\sum_{i=0}^2 A_i y^i,\ B(y)=\sum_{i=0}^2 B_i y^i$ in this paragraph. With $a+q=o(R)$, (4) bounds the ordinary derivatives through order two of $A+B\eta^q$ at zero by $\delta=\exp[-R/1536+h+o(R)]$. If exactly one of $A_0,B_0$ is nonzero, the endpoint has absolute value at least $G^{a+q}$, giving $\liminf h/R\ge1/1536$ along these indices.

Suppose both are nonzero and $h/R$ stays below $1/(35\cdot1536)$ by a fixed margin on some subsequence. The values of $A$ and $C=-B\eta^q$ and their first two derivatives differ by at most $\delta$. Their values have modulus at least $1/2$, and these derivatives are $O(H)$. Replacing $C$ by $A$ in $C'/C$ and $(C'/C)'$ costs $O(H^2\delta)$ by elementary division. Subtract the corresponding logarithmic derivatives of $B$ and divide by $q$. This gives rational approximations to $v,v'$ with error $O(H^2\delta)=o(1)$. Substitution in (6) gives a rational approximation to $\pi$ with the same error. Explicitly put

$$
 J=A_0B_0,\quad U=A_1B_0-B_1A_0,\quad
 V=(2A_2A_0-A_1^2)B_0^2-(2B_2B_0-B_1^2)A_0^2,\quad S=qJ+U.
$$

The rational is $2qJS/(S^2+qV)$. Its denominator is nonzero by (6) and the convergence just proved. In lowest terms its positive denominator $\nu$ is at most $((q+2)^2+6q)H^4$. The published bound $\mu(\pi)<8$ gives $|\pi-p/\nu|\ge c \nu^{-8}$ for all reduced rationals, after absorbing bounded denominators. Hence

$$
          -32h-o(R)\le \log|\pi-p/\nu|
                 \le -R/1536+3h+o(R).
$$

This contradicts the stipulated margin and proves (2). [Zeilberger and Zudilin, *The Irrationality Measure of Pi is at most 7.103205334137…*, v2 (2020)](https://arxiv.org/abs/1912.06345v2)

The first open arithmetic estimate is existence, for each fixed candidate $A$, of a matched form outside $(A)$ in the raw endpoint at unbounded indices with $m+h=o(R)$. Progressions of unbounded length and rows without common progression structure remain possible. The endpoint together with its neighboring centered rows determines the scope of (1).
