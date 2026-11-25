# One distribution law makes the normalized coefficients periodic

Write $\Theta=z\,d/dz$, let $p\ge2$ be an integer, and let $D(z)=\sum_{n\ge1}a_nz^n$ be a G-function with coefficients in a number field $K\subset\mathbb C$. Suppose that $a_{pn}=p^{-2}a_n$ for every sufficiently large $n$. Then $b_n=n^2a_n$ is eventually periodic, with a period prime to $p$. Its periodic part satisfies $b^{\rm per}_{pn}=b^{\rm per}_n$ at every index. If the initial distribution holds at every index, $b=b^{\rm per}$ everywhere. This statement allows finitely many exceptional indices and does not assume a complex radius of at least one.

For exact distribution the coefficient condition is equivalent to
$$
 \sum_{\omega^p=1} D(\omega z)=p^{-1}D(z^p)
$$
near zero. The integer $p$ will be an odd prime in our application.

## Moving the singularities

Let $R=\Theta^2D$, $U_p\sum b_nz^n=\sum b_{pn}z^n$. Then $U_pR=R+E$ for a polynomial $E$. It follows by iteration that $U_{p^k}R=R+E_k$, again with polynomial error. The zero series can be handled immediately. Otherwise $R$ is a G-function and its minimal differential equation has only finitely many singularities. At each finite singularity it is regular singular with rational local exponents, by the André–Chudnovsky–Katz theorem. Differentiating preserves the G-function properties. [Beukers, *E-functions and G-functions*, Theorem 5.1.1, February 2008](https://swc-math.github.io/aws/2008/08BeukersNotesDraft.pdf)

Let $\Sigma$ be the nonzero finite singular points of that differential equation. For any $k$, the identity of germs
$$
 R(w)=p^{-k}\sum_{z^{p^k}=w}R(z)-E_k(w)                                      \tag{1}
$$
shows that a nonzero singular point $\alpha$ of any continuation of $R$ must satisfy $\alpha\in\{\xi^{p^k}:\xi\in\Sigma\}$. Indeed start at a sufficiently small $w\ne0$ that all roots on the right are in the disk of convergence. Continue a path for the proposed branch while avoiding $0$, $\Sigma$ and the $p^k$-powers of $\Sigma$ in its interior. Detours around extra ordinary points preserve the selected continuation. If $\alpha$ is outside the last set, every lifted branch on the right solves its differential equation at an ordinary point above $\alpha$. The root map there is unramified. The right side therefore extends holomorphically to $\alpha$.

If $\Sigma$ is empty there is no such $\alpha$. Otherwise for infinitely many $k$ the same $\xi\in\Sigma$ must satisfy $\alpha=\xi^{p^k}$. Comparing two powers makes $\xi$ a root of unity. Taking sufficiently large $k$ removes every prime divisor of its order which divides $p$. Hence the Taylor series of $R$ is holomorphic in the open unit disk and each of its unit-circle singularities is a root of unity of order prime to $p$.

## Removing fractional powers and logarithms

Take the finite set $S$ of points on the unit circle where the branch from the open disk does not extend holomorphically. The same root filter with $k=1$ gives $S\subseteq S^p$. As both are finite, the power map permutes $S$. For any $\xi\in S$ it is the unique element of $S$ above $\xi^p$. Write $F_\xi(t)=R(\xi e^{-t})$ near $t=0$ on the side $\operatorname{Re} t>0$. All other terms above $\xi^p$ are regular, so (1) gives
$$
 F_{\xi^p}(pt)-p^{-1}F_\xi(t)\quad\text{holomorphic at }0.
$$
Going around a cycle gives $F_\xi(Lt)-L^{-1}F_\xi(t)$ holomorphic, with $L=p^s>1$.

A convergent Frobenius expansion in this coordinate groups as
$\sum_{\nu\in h^{-1}\mathbb Z,\ \nu\ge\nu_0} t^\nu P_\nu(\log t)$ for some positive integer $h$, with bounded log degrees. This follows from regular singularity, rational exponents and the local coordinate change with a nonzero linear term. Coefficients in this expansion are unique, by comparing the least exponent and then the highest log power on the positive ray. For each $\nu$ the corresponding polynomial of the difference is
$$
 L^\nu P_\nu(v+\log L)-L^{-1}P_\nu(v).
$$
When $\nu\notin\mathbb Z_{\ge0}$ this must vanish. Comparison of the top coefficient forces either $P_\nu=0$ or $\nu=-1$. At $\nu=-1$ translation invariance of a polynomial forces it to be constant. At every $\nu\in\mathbb Z_{\ge0}$ the difference must be log-free. Since $L^\nu\ne L^{-1}$, its highest log coefficient again forces $P_\nu$ to be constant. Thus every singularity in $S$ is a simple pole of this branch.

Subtract its principal parts, in the form $B_\xi/(1-z/\xi)$. The remainder is holomorphic across the whole unit circle. Using compactness and gluing the local extensions to the original disk gives a disk of radius $>1$. Hence
$$
 b_n=\sum_{\xi\in S} B_\xi\,\xi^{-n}+O(r^{-n})\qquad (r>1).
$$
This includes $S=\varnothing$ with an empty sum. Let $M$ be a common multiple of the pole orders as roots of unity, prime to $p$ (take $M=1$ for the empty set). Whenever $n$ exceeds every exceptional index, $b_{p^j n}=b_n$. Taking $j\to\infty$ through multiples of the multiplicative order of $p$ modulo $M$ gives exact equality of $b_n$ with the periodic sum. For $M=1$ all $j$ may be used. Its entries lie in $K$ because each is an actual coefficient at a sufficiently large index. The exact relation for all residue classes follows by taking large representatives. If the given distribution has no initial exceptions, the same limit works from every $n\ge1$.

This proof starts with a G-function and establishes rationality of $\Theta^2D$ up to the finitely supported coefficient discrepancies, which themselves give a polynomial. Rational Hecke eigenfunctions and hypergeometric eigenfunctions were previously studied in their respective classes. No historical priority claim is needed here. [Coelho, de Oliveira and Robins, arXiv:2406.15744](https://arxiv.org/abs/2406.15744) · [Moll, Robins and Soodhalter, arXiv:0808.3615](https://arxiv.org/abs/0808.3615)
