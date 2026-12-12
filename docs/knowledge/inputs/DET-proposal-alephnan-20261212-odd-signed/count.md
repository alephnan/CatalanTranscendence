# Counting the saved poles

Use [the exact bound (11)](rank.md), with
$\tau=a/p$, $u=\{\tau\}$, $z=\min(u,1-u)$ and
$h=r/p\in[0,1)$. Then
$$
 m_r=\lfloor2\tau+h\rfloor,\qquad
 N_r=\lceil3\tau-h\rceil,\qquad
 |I_r|-|J_r|=2\lfloor\tau+h\rfloor-\lfloor2\tau+h\rfloor.             \tag{16}
$$
Indeed a negative label $kp+r$ has $-k\ge1$ and $-k\le2\tau+h$
in the union, with $-k\le\tau+h$ for $I$. The common
nonnegative labels have $0\le k<3\tau-h$.

The total excess row count $H^++L^+$ is $p z$. Also
$R=\sum_{s>b}|I_s|-H^+$. The length of the high parts
of the interval $[0,y)$ in units of a period one is
$(y-d(y))/2$ with $d(y)=\operatorname{dist}(y,\mathbb Z)$.
Reflecting the negative part of $I$ exchanges high and low
except at endpoints. Counting on each full or partial period
with error $O(1)$ per period gives
$$
 \sum_{s>b}|I_s|
       = n/2+(p/2)(d(\tau)-d(3\tau))+O(1+n/p).
$$
Consequently the bound before $E$ in (11) is
$$
        2n+R-L^+=5n/2-(p/2)(d(\tau)+d(3\tau))+O(1+n/p).             \tag{17}
$$

## 1. The two cases

When $0\le u<1/2$, write $\tau=m+z$ with $m$ integral.
The excess rows occupy $h\in[1-z,1)$ and the excess columns
$h\in[1-2z,1-z)$. Thus $L^+=0$, and we can use (13).
On high excesses $m_r=2m+1$, and on balanced low residues
$m_r=2m$. Choose
$$
                  N=3m+\lfloor3z\rfloor .
$$
Let $\delta=\{3z\}$. By (16), a high excess matches for
$h\ge\delta$ and a balanced low residue matches for
$h<\delta$.

When $1/2<u<1$, write $\tau=m-z$ with $m\ge1$ integral.
The excess columns occupy $[0,z)$ and the excess rows
$[z,2z)$. Thus $H^-=0$, and we use (15). The low excesses
have $m_r=2m-1$ and the balanced high residues have $m_r=2m$.
Choose
$$
                  N=3m-\lfloor3z\rfloor\ \ge 1.
$$
In the reflected variable $h'=1-h$, a low excess matches
for $h'>\delta$ and a balanced high residue matches for
$h'\le\delta$. Indeed $N_r=3m-\lfloor 3z+h\rfloor$.

As $p$ is odd the case $u=1/2$ does not occur. The integral
case $u=0$ gives no excess and $E=0$. In either case above
the indicated matching choices are allowed. In particular
in the second case the high count $N-1$ is nonnegative.
All reflected endpoints and the case $\delta=0$ affect
continuous length calculations by at most $O(1)$ labels.

## 2. Lengths

In the first case $H^-/p$, and in the second $L^+/p$,
equals $\min(z,1/2-z)+O(1/p)$. In the first variable $h$
or its reflected version in the second case, the unmatched
excesses are the part of $[\max(1/2,1-2z),1)$ below $\delta$.
The unmatched balanced residues are the part of
$[0,\min(1/2,1-2z))$ above $\delta$. Thus (13) or (15)
gives $E=p\,g(z)+O(1)$ where
$$
 g(z)=\left(
      \min(z,1/2-z)
       -(\delta-\max(1/2,1-2z))_+
       -(\min(1/2,1-2z)-\delta)_+
       \right)_+ .
$$
In $0\le z\le1/4$ this gives $(4z-1/2)_+$ through $1/6$,
then $z$ through $1/5$, then $1-4z$.
In $1/4\le z\le1/3$ the result is zero.
Above $1/3$ it gives $(4z-3/2)_+$ through $2/5$,
then $1/2-z$. These are precisely the vertices in
[the main bound](proof.md). Together with (17) this proves (5).
