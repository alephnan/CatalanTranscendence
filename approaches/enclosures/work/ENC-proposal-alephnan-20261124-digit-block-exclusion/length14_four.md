# Four high units suffice for the sharp length-14 minimum

For a normalized integer polynomial of coefficient length 14 having at least four units at exponents greater than 256, the unique minimum of $|P(G)|$ is attained by the degree-736 polynomial in the [length-15 component record](length15_components.json). Its magnitude is about $2.0102809588920444\times10^{-30}$. Thus any globally better length-14 polynomial must have degree at most 615 and at most three units at exponents above 256.

Degree at least 616 and the case of five or more high units follow from the [previous component certificate](length15_components.md). For exactly four high units through degree 615, write $P=H+X^{257}R$. The head $H$ has coefficient length 10 and degree at most 256. The tail $R$ has coefficient length 4 and degree at most 358. At the same tolerance $2^{-98}$, the exact interval search retained 460,414,778 heads. No four-unit tail matched any of them. The [record](length14_four.json) gives the finite counts.

If a length-15 polynomial with at least five high units satisfies $|P(G)|\le2^{-107}$, delete its highest unit. The length-14 remainder still has at least four high units, so the same comparison with $G^{780}$ gives highest exponent at most 779. For length 17 with at least seven high units and $|P(G)|\le2^{-200}$, deleting the three highest gives third-largest exponent at most 791, counting with multiplicity. In the latter comparison, $3G^{792}+2^{-200}$ lies strictly below the length-14 minimum.

With the component files present, the [driver](length14_four.py) builds their native search, runs its dense controls, enumerates the entire four-unit case from scratch, and recomputes the exponent bound. For separate checkouts pass the component directory with `--components` and the pinned PR #54 directory with `--frontier`.

~~~sh
python -B length14_four.py
~~~
