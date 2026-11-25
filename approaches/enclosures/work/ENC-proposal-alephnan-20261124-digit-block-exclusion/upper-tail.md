# Signed tails beyond degree 256

Let $x=G$, $T=2^{-200}$, normalize the constant coefficient to be positive, and count the units of each coefficient separately. At coefficient length 14 and degree at most 694, **every polynomial with at least seven units in degrees above 256 satisfies $|P(x)|>T$**. This includes the smaller test band $2^{-12288}$. At length 15 the same lower bound holds for every polynomial with exactly six units above degree 460, with no upper degree restriction.

The inputs are the [exact length-frontier certificate, phase algorithm, and signed power enclosures](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier). Its full replay supplies the normalized minima and complete value bands used here. The length-14 conclusion in this note concerns the stated finite degree range. A separate tail bound is needed to turn a finite-degree positive bound into an all-degree one.

## Separating seven and eight units

Suppose $|P(x)|\le T$, exactly $k$ units occur at exponents at least 257, and write
$$
P(X)=H(X)+X^{257}R(X).
$$
Then $H$ has nonzero constant, length $14-k$, and degree at most 256. Its absolute value is at most $kx^{257}+T$. The certified length-five minimum exceeds $14x^{257}+T$, so $k\ge9$ is impossible.

For $k=7,8$ the low search lists every positive-constant head within this band. The phase implementation uses $S=2^{104}$ and certified integers $p_e\le Sx^e\le p_e+1$. Every signed sum of $h$ centered units differs from its true scaled value by at most $h$. An upper bound $U$ for $x^{257}$ therefore gives the integral search radius $\lfloor SkU\rfloor+h+1$, since $ST<1$. The 384-bit intervals retain every head whose lower absolute endpoint is at most $kU+T$. This gives 936 heads at $k=7$ and three at $k=8$. Their canonical list is identified by the hash in the replay.

Set $\beta=H(x)/x^{257}$. For each retained head, divide outward to get integers $a\le S\beta\le b$ and set $c=\lfloor(a+b)/2\rfloor$. Under the proposed bound on $P$, the signed sum $z$ of the $k$ table entries for $R$ must satisfy
$$
 |c+z|\le k+\max(c-a,b-c)+1 .
$$
Indeed the error from scaling the target is bounded by the middle term, rounding the $k$ powers costs at most $k$, and $ST/x^{257}<1$. Search all signed words of length $k$ on exponents $0,\ldots,694-257$. The initial sum is the signed integer $c$ and the constant coefficient of $R$ may have either sign or be zero. No word survives any of the 939 interval tests.

The C++ search selects complete coefficients at increasing exponents. At a prefix with signed sum $v$, next exponent $i$ and $r$ free units, an interval of radius $B$ requires $|v|\le B+rp_i$. At $r=2$ a sorted table checks every admissible pair, including a repeated exponent with equal signs. At $r=1$ two ordered lookups check both signs. For $2\le r\le4$ the pinned outward phase test removes prefixes whose absolute tail cannot meet the interval. Its proof applies to an arbitrary integer starting sum and accounts for the $r$ rounded powers. The replay compares both search modes with dense enumeration at $x=2/3$, including genuine matches at positive, negative, and zero centers.

## Six units above 460 at length 15

Now $\ell(H)=9$ and $|H(x)|\le6x^{461}+T<2^{-55}$. The length-nine band bounds its degree by 406. Appending one power with the opposite sign costs at most
$$
 \frac{1-x}{1+x}|H(x)|<2^{-60}
$$
in absolute residual. This follows by taking the nearer of the two powers bracketing $|H(x)|$ and considering their midpoint. Both bracketing exponents exceed 406. Deleting the last unit of each of the 27 fully tabulated length-ten words in the $2^{-60}$ band and retaining the length-nine bound gives exactly two possible heads. They are
$$
 1-X-X^{31}-X^{44}+X^{67}+X^{175}+X^{179}+X^{342}-X^e,
 \qquad e\in\{405,406\}.
$$

Write $m_9$ for the certified length-nine minimum. The inequalities
$$
 m_9-T>\max(5x^{461}+x^{467},\ 6x^{462})
$$
force all six tail signs to coincide, all their exponents to lie in $461,\ldots,466$, and at least one exponent to be 461. A mixed-sign sum has magnitude at most $5x^{461}$. Exactly 15 exponent multisets have upper magnitude at least $m_9-T$. Each of the 30 head-tail magnitude comparisons has interval separation greater than $9.75\cdot10^{-21}$. Together with the preliminary strict inequalities, this excludes $|P(x)|\le T$ in this case.

Run the Python driver from the repository root with Python 3.10 or later and a C++20 compiler. It locates the pinned package at its ordinary repository path. Pass only the length-15 mode for the smaller exact comparison.
