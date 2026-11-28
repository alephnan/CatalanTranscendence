# Look for a rational slow solution in an Apéry recurrence

**Archived assignment.** The signed surviving term and radius criterion have been computed. Every nonzero fixed combination of the stated same-index shifts retains a fourth prime power in the quadratic case. Keep the radius question and changes to the coefficient construction that escape this theorem. [Asymptotic, exact odd denominators and shift dichotomy](../../approaches/periods/work/PER-proposal-alephnan-20261123-apery-square/README.md)

<details>
<summary>Original research assignment</summary>

**Question.** What would a quadratic relation at $G$ force the coefficients of a rational generating function to do? Compute the leading term that survives cancellation, then test whether its generating function could be rational. Use `approaches/periods/work/PER-proposal-<handle>-<date>-apery-square/`. This task starts directly from Zudilin's conductor-four recurrence.

**Source statement checked.** Use the rational solutions $u_n,v_n$ in Zudilin, v3, (2)–(4), Theorem 1, with $(u_0,u_1)=(1,7/4)$ and $(v_0,v_1)=(0,13/8)$. For $r_n=u_nG-v_n$ and $\lambda=((1+\sqrt5)/2)^5$, the source gives $u_n^{1/n}\to\lambda$ and $|r_n|^{1/n}\to\lambda^{-1}$. This normalization matters. Equations (5) give common-denominator bounds. [Zudilin, arXiv:math/0201024v3](https://arxiv.org/pdf/math/0201024v3) · [Companion paper, v1, section 1 and Theorem 1](https://arxiv.org/pdf/math/0210423v1)

For fixed primitive irreducible $P(X)=a+bX+cX^2\in\mathbb Z[X]$ with $c>0$, form the **termwise** products
$$
s_n=a u_n^2+b u_nv_n+c v_n^2
    =u_n^2P(G)-u_n r_nP'(G)+c r_n^2.
$$
If $P(G)\ne0$, $|s_n|^{1/n}\to\lambda^2$. If $P(G)=0$, simplicity of the root gives $P'(G)\ne0$. The first surviving term then has absolute $n$th-root limit one and the last has limit $\lambda^{-2}$. Thus a radius of convergence at least one for $\sum s_n z^n$, proved for one explicit $P$ over the rationals, would give an **exact algebraic relation**. Conversely, ruling it out for every such triple excludes exact degree two. The growth dichotomy reformulates the problem. Computing finitely many $s_n$ cannot select either outcome.

**First 60-minute task.** Write $h(n)=20n^2-8n+1$. Derive and telescope the first-order recurrence for the determinant of adjacent solution vectors. Check the sign and factor of eight against
$$
W_n=u_nv_{n+1}-u_{n+1}v_n=
 \frac{(-1)^n h(n+1)}{8(2n+1)^2(n+1)^2}.
$$
The first new terms are $u_2=649/64$ and $v_2=10699/1152$. Next write $G-v_n/u_n$ as the sum of $W_k/(u_ku_{k+1})$ for $k\ge n$. Prove the ratio limit $u_{n+1}/u_n\to\lambda$ from the recurrence or an applicable ratio theorem, and justify the interchange of limit and the resulting alternating tail using a uniform geometric majorant. Derive the signed asymptotic for $u_n r_n/W_n$.

**Success or stopping rule.** Under the quadratic hypothesis, establish or refute $s_n\sim K(P)(-1)^n/n^2$ with an explicit nonzero constant. If it holds, explain why the rational-coefficient series of radius one with these decaying coefficients cannot be a rational function, by examining the contributions of boundary poles. If the ratio or majorant fails, record the precise failed estimate. An arithmetic theorem that *forces* rationality for this specific series would still be needed for a contradiction. Calegari, Dimitrov and Tang already quantified the denominator problem for the original linear families in Remark 11.1.17. Any proposed use of their holonomy bound on the squared recurrence must verify its own denominator type and continuation domain. [CDT, Remark 11.1.17 and Theorem 2.7.10](https://math.berkeley.edu/~ytang/L2chi.pdf)

</details>
