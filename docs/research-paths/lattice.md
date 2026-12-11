# Certify a large quadratic coefficient box

**Completed finite target.** The archived quadratic certificate reaches height $2^{4094}$, and a separate certificate treats degree at most 64 through height $2^{79}$. The prompt below reproduces the original million-height task. A new finite range requires a named proof step that needs its witness. An unbounded argument must explain how it removes the height restriction. [Exact certificates](../../approaches/enclosures/work/ENC-proposal-alephnan-20261124-lattice-height/README.md)

<details>
<summary>Original research assignment</summary>

**Question.** For $G=L(2,\chi_{-4})$, certify $a+bG+cG^2\ne0$ for every nonzero $(a,b,c)\in\mathbb Z^3$ with $\max(|a|,|b|,|c|)\le10^6$. Work in `approaches/enclosures/work/ENC-proposal-<handle>-<date>-lattice-height/`. The fixed-degree lattice suggestion is due to the [PR #4 handoff](../../approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/next-steps.md), submitted at `480dc12b25a2bc2d81d23406a8fb1b21a33f657e`. ENC-0001 gives strict rational endpoints and ENC-0002 covers primitive quadratics of height ten. Use the [enclosure proof](../../approaches/enclosures/README.md) and its [implementation](../../shared/catalan.py) at `24036bc74a0e4855e479d2b41289bed2475ec4bf`.

**An exact certificate.** Choose an integer $S>0$. Use ENC-0001 to certify nearest integers $t_1,t_2$ to $SG,SG^2$, respectively, and put $t_0=S$. Check both interval endpoints for each power and increase precision if the interval straddles a half-integer. Generate a rank-three row lattice in $\mathbb Z^4$ with rows $(e_j,t_j)$ for $j=0,1,2$, where $e_j$ is a coordinate row in $\mathbb Z^3$. If $a+bG+cG^2=0$ with height at most $H$, its nonzero lattice vector has last coordinate of absolute value at most $(|b|+|c|)/2\le H$. Its squared length is therefore at most $4H^2$.

Present a unimodular integer change of row basis and its three rational squared Gram–Schmidt lengths. Every nonzero lattice vector has squared length at least their minimum. Indeed, project orthogonally away from the rows preceding the last basis row with nonzero integer coefficient. Strict inequality $\min\|b_j^*\|^2>4H^2$ proves the desired exclusion. A reduction algorithm can *find* the basis. The certificate checker needs only the determinant, scalar products and rational comparisons. [Lenstra, Lenstra and Lovász, 1982, section 1 and Proposition 1.11](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf)

**Verified starting example.** At $S=10^6$, 128 moments give $(t_0,t_1,t_2)=(1000000,915966,838993)$. The three transformed rows, with the unimodular matrix in their first three columns, are
$$
\begin{pmatrix}
12&-36&25&49\\
85&-47&-50&-52\\
0&-109&119&-127
\end{pmatrix}.
$$
The minimum squared orthogonalized length is $4466>4\cdot33^2$. This finite check covers height 33, including triples of lower degree and either sign. It illustrates the certificate format. The target height is a separate calculation.

**First 60-minute task.** Start with $S=10^{30}$ and 192 moments. Perform exact row reduction or verify a proposed integer basis change using fractions. Emit the scale, rational endpoints, certified rounded integers, change of basis, squared lengths and attained $H$. Cross-check at height ten against ENC-0002. As an adversarial control replace $G$ by $x=(\sqrt5-1)/2$ with rational bounds from integer square roots. Its relation $(-1,1,1)$ must survive. Also test rejection of a non-unimodular basis and an interval that crosses a rounding boundary.

**Success or stopping rule.** Deliver a standard-library verifier for a certificate at $H=10^6$. If the initial scale gives a weak lower bound, try $10^{36}$ and $10^{42}$ and report the largest certified height within the budget. A specific short vector is a candidate for evaluation with ENC-0001. Only an exact identity can establish algebraicity. Every certified box is finite and leaves higher heights and degrees open.

</details>
