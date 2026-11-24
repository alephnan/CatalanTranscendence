# Which shifted multipliers would prove transcendence?

Let $x$ be a nonzero real number and let $\|u\|$ denote the distance to the nearest integer. For integers $d\ge1$, $h\ge2$, define
$$
 E_{d,h}(k;x)=\max_{1\le e\le d}\|(k+1/h)x^e\|,\qquad k\in\mathbb Z .
$$

**The fixed-degree criterion.** One has $\inf_k E_{d,h}(k;x)=0$ exactly when $h$ divides the constant term of every integer polynomial $P$ with $\deg P\le d$ and $P(x)=0$.

Indeed, put $v=(x,x^2,\ldots,x^d)$. Kronecker's approximation theorem says that $-v/h$ belongs to the closure of the orbit $\{kv\bmod\mathbb Z^d:k\in\mathbb Z\}$ exactly when every $a\in\mathbb Z^d$ with $a\cdot v\in\mathbb Z$ also has $a\cdot(-v/h)\in\mathbb Z$. The integer $-a\cdot v$ is precisely the constant term of the relation $-a\cdot v+\sum_{e=1}^d a_e X^e$. This proves the criterion. [C. L. Siegel, *Lectures on Quadratic Forms*, Chapter I, §4, Corollary 1, pp. 15–16](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr07.pdf)

If $x$ is algebraic with primitive minimal polynomial $A\in\mathbb Z[X]$ and $d\ge\deg A$, these constant terms form the ideal $A(0)\mathbb Z$. Gauss's lemma writes each integer relation as $P=AQ$ with $Q\in\mathbb Z[X]$, and the constant multiples of $A$ attain the whole ideal. Its positive gcd is $|A(0)|$. Thus the attainable moduli are precisely the divisors $h\ge2$ of $|A(0)|$. For instance, $x=\sqrt{31/32}$ admits arbitrarily accurate shifts with $h=31$ in every degree, since its primitive minimal polynomial is $32X^2-31$.

**A diagonal criterion.** The real Catalan constant $G$ is transcendental if and only if there exist integers $h_n,d_n\to\infty$ and $k_n\in\mathbb Z$ such that
$$
                      h_n E_{d_n,h_n}(k_n;G)\longrightarrow0 .
$$
Under transcendence, the characters in Kronecker's criterion impose no condition. For any prescribed sequences $h_n,d_n\to\infty$ one may choose $k_n$ with $E_{d_n,h_n}(k_n;G)<h_n^{-2}$. In particular one can prescribe $h_n=d_n=n$ for $n\ge2$.

Conversely, a nonzero relation for $G$ can be divided by its largest power of $X$ to give $P(X)=a_0+\sum_{e=1}^D a_eX^e$ with $a_0\ne0$. For $d_n\ge D$,
$$
 \|a_0/h_n\|\le
    \left(\sum_{e=1}^D |a_e|\right) E_{d_n,h_n}(k_n;G).
$$
For $h_n>2|a_0|$ the left side is $|a_0|/h_n$, contradicting the proposed diagonal limit. This equivalence places no height bound on $k_n$. The [finite certificate](outliers.md) verifies one modulus, a bounded degree profile and an explicit multiplier size. A proof of the diagonal limit for $G$ remains open.
