# Two real growth bounds

Take $(a,b,m,d,e)=(24,26,7,34,36)r$ in
[the series proof](forms.md), so $(A,B,D,E,s)=(17,19,27,29,13)r$.
Put $\ell(t)=t\log|t|$ for $t\ne0$ and $\ell(0)=0$. The odd
extension of $\ell$ here handles reciprocal half-integer products.

For $0\le n\le40r$, Stirling's formula in (12) gives
$\log V_n=r F(n/r)+O(\log(r+1))$ uniformly, where
$$
 \begin{aligned}
 F(u)={}&\ell(13)+\ell(24+u)+\ell(26+u)+\ell(7+u)\\
        &-\ell(u)-\ell(34+u)-\ell(36+u).
 \end{aligned}
$$
The sign of $F'(u)$ for $u>0$ is the sign of
$$
 (24+u)(26+u)(7+u)-u(34+u)(36+u)
    =-13u^2-250u+4368 .
$$
Thus the maximum is at its unique positive root $u_0\in(11,12)$.

To control the tail put $t=n+1$, $u=t/r$. For $n\ge40r$,
$$
 \frac{V_{n+1}}{V_n}
 \le\frac{(24+u)(26+u)(7+u)}{u(34+u)(36+u)}
 \le 1-\frac{3r}{t}\le (1+1/t)^{-3r}.
$$
The first inequality increases $m+n+1/2$ to $m+t$ and decreases
$d+n+3/2,e+n+3/2$ to $d+t,e+t$. For the second, the denominator
is at most $4u^3$ and its excess over the numerator at least $13u^2$.
The last follows by convexity. Multiplication bounds the tail starting
at $40r$ by
$V_{40r}\sum_{n\ge40r}((40r+1)/(n+1))^{3r}=O(V_{40r})$
by integral comparison. We have proved
$$
  \log|xG-y|\le r F(u_0)+O(\log(r+1)).
$$

For $0\le j\le27r$, (9) similarly gives
$\log|u_j|=r J(j/r)+O(\log(r+1))$, with
$$
 \begin{aligned}
 J(v)={}&\ell(13)+\ell(17-v)+\ell(19-v)+\ell(7+v)\\
        &-\ell(v)-\ell(27-v)-\ell(29-v).
 \end{aligned}
$$
Indeed $\log|O_k|=k\log r+r\ell(k/r)-k+O(\log(r+1))$
uniformly for integer $k=O(r)$ of either sign by $O_{-k}=(-1)^k/O_k$
for $k\ge0$. The terms in $\log r$ cancel and the linear terms
cancel as well, exactly as for the factorials in $V_n$ up to
bounded index shifts.

In the open intervals $0<v<17$ and $19<v<27$, the sign of
$J'(v)$ is that of
$$
  (7+v)(27-v)(29-v)-v(17-v)(19-v)
       =-13v^2+68v+5481 .
$$
In $17<v<19$ the product $(7+v)(27-v)(29-v)$ is at least
$24\cdot8\cdot10$ and $v|17-v||19-v|\le19$, so $J'(v)>0$.
By continuity the maximum is at the unique positive root
$v_0\in(23,24)$ of the last quadratic. Hence
$$
 \log|x|\le r J(v_0)+O(\log(r+1))
$$
by (10), even allowing arbitrary cancellation of signs.

The rational bounds in [charts.py](charts.py) give
$F(u_0)<-35.2213$ and $J(v_0)<30.7143$.
The function `positive_root` encloses each root by integer square
root, and `real_bounds` uses monotonicity of $t\log t$ for
$t\ge1$ and oddness. After reducing a logarithm to $1\le x\le2$
by powers of two, put $z=(x-1)/(x+1)$. The 16-term sum of
$2z^{2k+1}/(2k+1)$, starting at $k=0$, has remainder between
zero and $2z^{33}/(33(1-z^2))$.
