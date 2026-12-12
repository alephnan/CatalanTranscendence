# The effect of carrying the polar denominator through a prime

## 1. Rate check and statements

**Proved here, author manuscript.** Let $G=L(2,\chi_{-4})=\sum_{i\ge0}(-1)^i/(2i+1)^2$, for the primitive odd character modulo four. Write $\mu(x)$ for the infimum of real $u$ for which $|x-a/b|>b^{-u}$ for all integers $a$ and all sufficiently large positive integers $b$. Our two applications of the same first-digit calculation give

$$
 \begin{aligned}
 \mu(G)&\le 64125792/695983<92.138,\\
 \mu(G-c\pi^2)&\le 2607750500/10981803<237.462
                  &&(c\in\mathbb Q).
 \end{aligned}
$$

In fact, writing $H_*=\max(|a|,|b|,|c|)$ for an integer triple, the second application gives
$$
  |a+b\pi^2+cG|>H_*^{-\omega}
  \qquad\text{for every }\omega>2596768697/10981803
$$
at all sufficiently large $H_*$ depending only on $\omega$. In particular $1,\pi^2,G$ are linearly independent over $\mathbb Q$, by considering multiples of any purported relation. This proof is independent of the first application.

The criterion uses polynomial minors of degree at most $ds$, with $s$ the scale in the table. At each required rational specialization at least one permitted minor is nonzero. We pay log clearing cost at most $(\Lambda+o(1))s^2$ and use log decay at least $(D-o(1))s^2$ throughout the disk of radius $\exp(-\rho s)$ about the appropriate value. We need a positive gap $\eta=D-\Lambda$ and an exponent strictly greater than $d\rho/\eta$. For the triple estimate the threshold is $d\rho/\eta-1$, with an additional interpolation step and a separate argument when $c=0$.

| Application | $s$ | $d$ | $\rho$ | $D$ | $\Lambda$ | $\eta$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Single value](m1/proof.md) | $N=n/56$ | 54 | 249.37808 | 6458.45611 | 6312.29968 | 146.15643 |
| [Uniform](m2/proof.md) | $n=126N$ | $107/126$ | 4.38687 | 2.02603420 | 2.01034591 | .01568829 |

All logarithms are natural. Here $N$ runs through the positive integers. The different scales reflect the conventions of the two proofs. The uniform estimate uses a degree bound in **both variables together**. The clearing rates include the cost of passing to integral coefficients. They hold before any additional reduction to primitive integer polynomials.

Here are checks of the actual primitive normalization at three sizes per family. Each entry is divided by $n^2$ in this comparison. For the rational determinant $R$ and the signed multiplier $f$ giving the primitive polynomial $fR$ with positive leading coefficient, the columns report $-\log|R|$, $\log|f|$ and $-\log|fR|$ at the specified argument. The uniform controls use $G-(11/13)\pi^2/16$.

| Test | $n$ | Decay | Cost | Net |
| --- | ---: | ---: | ---: | ---: |
| Single | 14 | 1.9252166 | 1.5892162 | .3360004 |
| Single | 28 | 1.9109230 | 1.7300396 | .1808834 |
| Single | 56 | 1.9886069 | 1.8507896 | .1378173 |
| Uniform | 16 | 1.7876821 | 1.8457788 | −.0580967 |
| Uniform | 32 | 1.8991983 | 1.9189217 | −.0197233 |
| Uniform | 63 | 1.9660499 | 1.9665446 | −.0004947 |

The [single](m1/controls.md) and [uniform](m2/finite.md) records give the shapes, exact interval procedures and coefficient conventions. Only the third single test uses the exact design. The three uniform examples have negative net decay. The decision to proceed in both cases rests on the asymptotic inequalities in the first table. They give no effective starting index.

## 2. The common arithmetic problem

The inputs include a rational function $P$ with a pole at $-1$ of order at most $w$. At an odd prime $p$ put $s_p=(p-1)/2$. The earlier first-digit calculation for polynomial inputs works by collecting the coefficients of
$$
                       t(1-t^2)^{s_p} P(t)
$$
in each residue class of exponents. For $w>s_p$ this expression can have a pole. Simply truncating a series at zero loses information at infinity, precisely where the coefficient of $G$ comes from.

[The moment evaluation](digits.md) gives the rational array $M^0$, the two endpoint coefficient functionals and the polar initial conditions. [The Laurent lemma](laurent.md) shows how to retain the denominator. Over $\mathbb F_p$, multiply the expression by $(1+t^p)^\sigma$, $\sigma=\lceil(w-s_p)/p\rceil$, group the resulting polynomial, and divide by $(1+y)^\sigma$ in the reduced variable $y=t^p$. Thus each residue has a rational function $R_a$ instead of a polynomial. At label $pJ+a$ the initial digit of $p^2 M^0$ is the reduced moment on $R_a/y$. The proof checks the two polar constants and the passage across residue zero. It also recovers **both** endpoint functionals from the same $R_a$. When $p>2w$ we continue to use the paired columns and next digit in [§4 of the common calculation](digits.md#4-paired-columns-and-the-next-digit).

This allows large pole orders even when a considerable part of the prime sum lies below $2w$. Both designs lower the nominal growth of the first input at infinity while retaining positive vanishing orders at one. The arithmetic gains alone do not prove the exponents. They have to be combined with a nonzero minor at the evaluation point and a suitable analytic estimate for the changed orders.

## 3. How to check each application

1. For the single value the contact condition fixes a polynomial component to the required order. Follow [the rank proof](m1/rank.md), [the dyadic calculation](m1/digits.md), [the filtered residue counts](m1/corank.md) and [the prime integral](m1/arithmetic.md). Compare [the four local frames](m1/analytic.md) and [the trial](m1/surface.md) with [the determinant bound](energy.md). At each rational argument we can retain a minor with at most two row and column deletions. [The last step](m1/proof.md) clears its denominator on the disk.
2. For the uniform result the contact conditions themselves are columns. See [the five-component rank proof](m2/rank.md), [the contact reductions](m2/digits.md), [the three residual orders](m2/arithmetic.md), [the five local frames](m2/matrix.md) and [their trial](m2/surface.md). This time the rank bound permits up to six deletions, retaining all contacts. [Removing the redundant slope factor](m2/uniform.md) allows specialization at slope zero. Interpolation in the slope then converts a bound at each fixed real slope on an interval into one bound on the coefficients. This avoids assuming a uniform starting index in the fixed-slope calculation.

Each argument uses [the volume inequality](energy.md) for a determinant of Taylor conditions. Its perturbation estimate is needed for the disk. The small prime $2$, the pole at $-1$ and the endpoint coefficients each have separate roles in the proof.

Neither the uniform linear estimate nor the single-value bound excludes an algebraic degree greater than one. At a quadratic argument a direct norm comparison would also have to pay for the value of the polynomial at the other conjugate. No such estimate is proved here. See [scope and credits](scope.md) and [the claim review](README.md) for review status.
