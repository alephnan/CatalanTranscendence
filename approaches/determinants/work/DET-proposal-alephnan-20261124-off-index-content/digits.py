"""Exact row generator from Litsey v7, Lemma 3.2, and finite-field rank.

No N-by-N array of rational moments is needed. Packed integers store vectors
of residues with zero guard bits between adjacent coordinates.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import sys

DESIGN = (58, 9, 3, 5, 3)
PREDECESSOR = Path(__file__).resolve().parent.parent / "DET-proposal-alephnan-20261122-prime-factors"
sys.path.insert(0, str(PREDECESSOR))
from base_matrices import rational_moments


def residue(x, ell):
    return x.numerator * pow(x.denominator, -1, ell) % ell


class Packed:
    """Parallel reduction of nonnegative integer lanes, for a known lane bound."""
    def __init__(self, ell, bound, n, width=None):
        self.ell = ell
        self.shift = (ell * bound).bit_length()
        self.mu = ((1 << self.shift) + ell - 1) // ell
        self.mask_bits = max(1, (bound // ell).bit_length())
        minimum = max((bound * self.mu).bit_length(), self.shift + self.mask_bits,
                      bound.bit_length())
        self.width = ((minimum + 7) // 8 * 8) if width is None else width
        if self.width < minimum or self.width % 8:
            raise ValueError("lane too small")
        self.n = n
        self.ones = ((1 << (n * self.width)) - 1) // ((1 << self.width) - 1)
        self.mask = self.ones * ((1 << self.mask_bits) - 1)
        self.digit = (1 << self.width) - 1

    def reduce(self, x):
        # For 0 <= a <= bound, 0 <= a*mu/2^s - a/ell < 1/ell.
        # Since a/ell has denominator ell, its floor is recovered exactly.
        quotients = ((x * self.mu) >> self.shift) & self.mask
        return x - self.ell * quotients

    def pack(self, entries):
        size = self.width // 8
        return int.from_bytes(b"".join(x.to_bytes(size, "little") for x in entries), "little")

    def unpack(self, x, n):
        size = self.width // 8
        raw = x.to_bytes(size*n, "little")
        return [int.from_bytes(raw[i:i+size], "little") for i in range(0, len(raw), size)]


def diffs(m, ell):
    return [(-1)**j * comb(m, j) % ell for j in range(m+1)]


def packed_rows(index, ell, y=0, design=DESIGN):
    """Original-order rows of ell^2 A^0 + y L modulo ell, assuming a prime input."""
    n, b, q, g, h = (t*index for t in design)
    L = n+b+q
    C = L+g
    H = C+h
    if ell <= 3 or H >= ell*ell or 2*g >= n:
        raise ValueError("odd prime > 3 with H < ell^2 and 2*g < n required")
    # X W P has degree at most H+ell-1; the upper coarse multiplier is M(u-1,J).
    usize = (H+ell-1)//ell+1
    j0, j1 = b//ell, (L-1)//ell
    first, second = rational_moments(max(usize, j1+1, 2))
    coeffs = []
    def arc(i):
        return comb(i,i//2)*pow(2,-i,ell)%ell if i>=0 and i%2==0 else 0
    twist=4*y*(-1)**((ell-1)//2)
    for J in range(j0,j1+1):
        # The support check below rules out u=0. Never read M(-1,J).
        alpha = [0] + [(residue(first[u-1][J],ell)+twist*arc(u-J-1))%ell
                       for u in range(1,usize)]
        beta = [residue(-Fraction(3,2)*second[u][J], ell) for u in range(usize)]
        coeffs.append((alpha,beta))

    if b+q+2*g+1 < ell:
        raise ValueError("this implementation needs min support(X W P) >= ell")
    bound = max(2*usize, q+1, h+1, ell+1, 3) * ell**2
    p = Packed(ell, bound, max(H+ell, L+q, (j1-j0+1)*ell+q)+3)
    width = p.width
    # All polynomials ascend in the original indeterminate t.
    hpoly = p.pack(diffs(h,ell))
    dbase = hpoly << (width*(C-1))
    W = p.pack([(-1)**(j//2)*comb((ell-1)//2,j//2)%ell if not j%2 else 0 for j in range(ell)])
    P0 = p.reduce(dbase*W << width)
    P1 = P0 >> width
    D0, D1 = 0, dbase
    chunk = ell*width
    cmask = (1<<chunk)-1
    qrev = p.pack(reversed(diffs(q,ell)))
    rmask = (1 << (width*(n+q)))-1
    mask_n = (1 << (width*n))-1
    nlanes = H+ell
    plus = ell * ((1<<(nlanes*width))-1)//((1<<width)-1)
    residue_rows = []
    negative = []
    dest = Packed(ell, ell**2, n)
    def compress(z):
        if width == dest.width:
            return z
        # Residues individually fit in a byte (for ell < 256); also handles larger ell.
        raw = z.to_bytes(width//8*n, "little")
        t = bytearray(dest.width//8*n)
        for i in range((ell.bit_length()+7)//8):
            t[i::dest.width//8] = raw[i::width//8]
        return int.from_bytes(t, "little")
    def emit(P, D):
        # Split coefficients into coarse blocks. Lane i denotes fine digit i.
        ap = [(P>>(u*chunk)) & cmask for u in range(usize)]
        bp = [(D>>(u*chunk)) & cmask for u in range(usize)]
        if ap[0]:
            raise ArithmeticError("unimplemented negative moment row is active")
        vals = []
        for alpha,beta in coeffs:
            v = sum(c*a for c,a in zip(alpha,ap)) + sum(c*a for c,a in zip(beta,bp))
            vals.append(p.reduce(v))
        raw = 0
        for v in reversed(vals):
            raw = (raw << chunk) | v
        cut = (raw >> (b%ell*width)) & rmask
        conv = (cut*qrev >> (q*width)) & mask_n
        return compress(p.reduce(conv))
    for m in range(n-g):
        if m==0:
            P,D = P0,D0
        elif m==1:
            P,D = P1,D1
        else:
            P0,P1 = P1,p.reduce(2*(P1>>width)+plus-P0)
            D0,D1 = D1,p.reduce(2*(D1>>width)+plus-D0)
            P,D = P1,D1
        residue_rows.append(emit(P,D))
        if 1<=m<=g:
            negative.append(emit(P,p.reduce(plus-D)))
    # Put the result back into the original order, row r having offset r-g.
    return negative[::-1]+residue_rows, dest


def rank_det(rows, p):
    """Row elimination over F_ell, keeping coordinates packed; no random choices."""
    ell = p.ell
    rows = rows.copy()
    n = len(rows)
    if p.n != n:
        raise ValueError("square matrix required")
    rank, det = 0, 1
    for _col in range(n):
        piv = next((i for i in range(rank,n) if rows[i]&p.digit),None)
        if piv is None:
            det = 0
            for i in range(rank,n):
                rows[i] >>= p.width
            continue
        if piv != rank:
            rows[piv],rows[rank] = rows[rank],rows[piv]
            det = -det
        a = rows[rank] & p.digit
        det = det*a % ell
        inv = pow(a,-1,ell)
        tail = rows[rank] >> p.width
        # Scale the pivot tail once. Then each elimination uses at most ell^2.
        tail = p.reduce(tail*inv)
        for i in range(rank+1,n):
            row = rows[i]
            b = row & p.digit
            rows[i] = p.reduce((row>>p.width)+(ell-b)*tail) if b else row>>p.width
        rank += 1
    return rank, det % ell
