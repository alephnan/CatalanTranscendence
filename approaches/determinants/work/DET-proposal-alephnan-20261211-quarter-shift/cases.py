"""Inputs to the four certificates. All decimals here denote rationals."""

from dataclasses import dataclass
from fractions import Fraction as Q


@dataclass(frozen=True)
class Case:
    weights: tuple[int, int, int]
    # Numerators over 1000 in the order delta, g, h, alpha.
    rates: tuple[int, int, int, int]
    # Auxiliary locations delta_0 and g_0, also over 1000.
    trial: tuple[int, int]
    # Centres for A, B, J and x_m. The verifier proves existence nearby.
    centres: tuple[str, str, str, str]
    # Lower D, upper Lambda, upper rho, exponent.
    limits: tuple[str, str, str, str]

    @property
    def parameters(self):
        return tuple(Q(n, 1000) for n in self.rates)

    @property
    def slope(self):
        u, v, w = self.weights
        assert u and w and u + v + w == 0
        return abs((u + Q(v, 2) + Q(w, 6)) / (8*u))


CASES = (
    Case((1, -3, 2), (99, 7, 111, 75), (99, 7),
         ("-0.230997595443914", "0.366809299559740", "-0.103772704", "0.808121414"),
         ("3.31244", "3.27833", "7.14250", "209.4")),
    Case((3, -1, -2), (74, 0, 117, 87), (74, 0),
         ("-0.241046114897483", "0.374459777673780", "-0.110061709", "0.813132224"),
         ("3.45891", "3.39118", "7.27140", "107.4")),
    Case((1, -4, 3), (1, 100, 115, 50), (6, 75),
         ("-0.291572348837784", "0.377892113283886", "-0.159768738", "0.779311659"),
         ("3.56290", "3.49918", "7.35930", "115.5")),
    Case((1, 0, -1), (64, 0, 172, 83), (64, 172),
         ("-0.318316617089713", "0.384727738864038", "-0.196707615", "0.798485202"),
         ("3.62681", "3.19494", "7.58779", "17.57")),
)
