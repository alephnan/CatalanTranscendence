# Rational approximation by the primitive mixed-moment pencil

Use $v_2(2)=1$, $|x|_2=2^{-v_2(x)}$ and $H(a/b)=\max(|a|,b)$ for a reduced rational $a/b$ with $b>0$. For an irrational $z\in\mathbb Q_2$ define $\mu_2(z)$ as the supremum of $\mu$ such that $|z-a/b|_2<H(a/b)^{-\mu}$ for infinitely many reduced rationals. We prove for the $\eta$ in [the exact formula](proof.md) that
$$
 \eta\notin\mathbb Q,\qquad
 \mu_2(\eta)\le \frac{14\log2}{6\log2-11/3}<19.716.                     \tag{1}
$$
This is an application of the nonlinear determinant. Calegari's earlier linear forms imply a stronger bound for this same number, as explained below.

## Rationality already fails at the center

Suppose $\eta=a/b$ with $b>0$. The integer $Z_n=b^nP_n(a/b)$ is nonzero by the exact valuation formula. Its ordinary absolute value is at most $H(a/b)^n\|P_n\|_1$, and $|Z_n|_2\le |P_n(\eta)|_2$. By [the primitive height bound](height.md) and the valuation formula their product is at most $\exp((K-8\log2+o(1))n^2)$ with $K=11/3+2\log2$. The inequality $K<8\log2$ contradicts $|Z_n|\,|Z_n|_2\ge1$. Rationality of the real Catalan constant plays no role in this argument.

## Choosing an index uniformly for every rational target

At zero shift, equations (9)–(10) of [the translated coefficient proof](proof.md) show that, for $n\ge2$,
$$
 v_2(P_n(x))=v_2(P_n(\eta))=8n^2+O(n\log(n+1))
 \quad\text{if }v_2(x-\eta)\ge14n .
$$
Indeed the largest allowed root distance valuation is at most $14(n-1)-2$, and the dyadic valuations of all terms of positive order in $x-\eta$ strictly exceed that of the constant term throughout this smaller ball. This guarantees nonvanishing at every rational target in the ball.

Fix $\mu>14\log2/(8\log2-K)$ and choose a real $\lambda$ with $1/(8\log2-K)<\lambda<\mu/(14\log2)$. For a reduced rational $x=a/b$ of sufficiently large height $H$, set $n=\lceil\lambda\log H\rceil$. If $|x-\eta|_2<H^{-\mu}$ then $v_2(x-\eta)\ge14n$. Consequently $Z=b^nP_n(x)$ is a nonzero integer with
$$ \log(|Z|\,|Z|_2)\le n\log H+(K-8\log2+o(1))n^2<0, $$
since $1/\lambda<8\log2-K$. This contradiction gives (1) uniformly for all reduced rationals of sufficiently large height.

## Comparison with Calegari's linear forms

Calegari proved the irrationality of the dyadic period in Theorem 4.2. His paper uses the quotients $2a_n/b_n$ and its half-period occurs in the modular form. The sequences in his 2013 question are $a_n$ and $b_n/2$, respectively, from $n=1$ onward by the initial values and recurrence. The limit is the $\eta$ used here. [Calegari, 2005, §4, Lemma 4.1 and Theorem 4.2](https://math.uchicago.edu/~fcale/papers/Beukers.pdf#page=13) · [Calegari, 2013 recurrence](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/) · [Pinned recurrence normalization](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

For clarity, Calegari's data imply $\mu_2(\eta)\le B/(B-A)<7.178$, where $A=4\log2+2$, $B=8\log2$. To derive this corollary, take the integer pairs $(p_n,q_n)=\operatorname{lcm}(1,\ldots,n)^2(2a_n,b_n)$. The archimedean estimates and denominator bounds (4.9)–(4.10) give $\max(|p_n|,|q_n|)\le\exp((A+o(1))n)$. Lemma 4.1 gives $|p_n-q_n\eta|_2\le\exp((-B+o(1))n)$. The pairs at successive indices are linearly independent for every $n\ge1$: their initial determinant is nonzero and equation (4.12) multiplies subsequent unscaled determinants by $256(n-1)^2/(n+1)^2$ for $n\ge2$.

For a reduced $x=a/b$ with height $H$, choose $n=\lceil\lambda\log H\rceil$, $\lambda>1/(B-A)$. At least one of indices $j=n,n+1$ has $Z=bp_j-aq_j\ne0$. Then $|Z|\le2H\exp((A+o(1))j)$ and
$$ |Z|_2\le\max\big(\exp((-B+o(1))j),|x-\eta|_2\big). $$
The first term is smaller than $1/|Z|$ at sufficiently large $H$. Since $|Z|\,|Z|_2\ge1$, this gives $|x-\eta|_2\ge H^{-1-A\lambda-o(1)}$. Letting $\lambda\downarrow1/(B-A)$ gives the stated comparison. The number $8\log2/(4\log2+2)$ appearing directly in Calegari's Theorem 4.2 describes his special approximants; the uniform upper bound here uses the adjacent determinants as well.
