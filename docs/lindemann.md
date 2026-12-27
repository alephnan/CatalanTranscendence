# Transcendence of π using Mathlib alone

[Lindemann.lean](../lean/Lindemann.lean) proves `Lindemann.transcendental_of_exp_eq_neg_one`. Every complex $z$ satisfying $e^z=-1$ is transcendental over $\mathbb Q$. Taking $z=\pi i$ proves `CatalanTranscendence.pi_transcendental`, since $i$ is algebraic and $e^{\pi i}=-1$. Catalan’s constant $G$ plays no role in this argument. Run `lake build Lindemann` to check it separately.

## A sum over subsets

Suppose $z$ is algebraic. Let $A$ be the set of its conjugates in $\overline{\mathbb Q}\subset\mathbb C$. For each subset $T\subseteq A$ put $x_T=\sum_{a\in T}a$. The factor at $z$ vanishes, so

$$
0=\prod_{a\in A}(1+e^a)=\sum_{T\subseteq A} e^{x_T}
  =m+\sum_{T\in S} e^{x_T},
$$

where $S$ consists of the subsets with $x_T\ne0$. The other $m$ subsets include the empty set, so $m\ge1$. Indexing by subsets keeps the multiplicity of each repeated sum.

In [Conjugates.lean](../lean/Lindemann/Conjugates.lean), `conjugate_sums` uses the fact that each $\sigma\in\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$ permutes $A$ and hence $S$, with $\sigma(x_T)=x_{\sigma(T)}$. Thus $\sum_{T\in S}g(x_T)$ is fixed by the whole group and is rational for each $g\in\mathbb Z[X]$. The argument never applies $\sigma$ to an exponential.

For each distinct $x_T$ with $T\in S$, choose a nonzero $q\in\mathbb Z[X]$ vanishing there. If $q$ has degree $r$ and leading coefficient $a$, then $a^{r-1}q(X/a)$ is monic with integer coefficients and root $a x_T$. Taking $b$ to be the product of these leading coefficients makes every $b x_T$ an algebraic integer.

This same $b\ne0$ works for every $g\in\mathbb Z[X]$. Write $d=\deg g$, taking $d=0$ for the zero polynomial. Then $b^d g(X/b)$ has integer coefficients. Its values at $b x_T$ are algebraic integers, and their sum is rational. Hence `clear_denominators` gives

$$k=b^d\sum_{T\in S}g(x_T)\in\mathbb Z.$$

## An integer too small to be nonzero

Remove all factors of $X$ from each annihilating polynomial and multiply the results to obtain $f$. Then $f(0)\ne0$, and $f(x_T)=0$ for every $T\in S$ because $x_T\ne0$.

Write $D=\deg f$. Yuyang Zhao’s [`exp_polynomial_approx` in Mathlib](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/Transcendental/Lindemann/AnalyticalPart.lean#L169-L174) gives a constant $c$ such that for every prime $p>|f(0)|$ there are $n\in\mathbb Z$ with $p\nmid n$ and $g\in\mathbb Z[X]$ of natural degree $d\le pD$ satisfying

$$
|n e^{x_T}-p g(x_T)|\le \frac{c^p}{(p-1)!}
\qquad(T\in S).
$$

Sum the errors and multiply by $b^d$. The two identities above and the triangle inequality give

$$
\begin{aligned}
|b^d n m+p k|&=\left|b^d\sum_{T\in S}\left(n e^{x_T}-p g(x_T)\right)\right|\\
&\le |S|\frac{(|b|^D |c|)^p}{(p-1)!}.
\end{aligned}
$$

For $p>\max(|b|,m)$ the integer on the left is nonzero modulo $p$, so its absolute value is at least one. The right side tends to zero as primes grow. This contradiction proves [`exp_sum_ne_neg_nat`](../lean/Lindemann/Estimate.lean).

The [earlier proof](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/FixedLoop/Cyclotomic.lean#L56-L82) used polynomial transfer along a Galois orbit scaling the loop period $2\pi i$.
