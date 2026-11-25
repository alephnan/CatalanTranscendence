"""Shared exact arithmetic for the finite controls in this package."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval


def module_at(name, directory, filename='replay.py'):
    spec = spec_from_file_location(name, HERE.parent / directory / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


linear = module_at('existing_exact_det', 'DET-proposal-alephnan-20261122-growing-root-rates')
base = module_at('existing_moments', 'DET-proposal-alephnan-20261122-prime-factors', 'base_matrices.py')
roots = module_at('existing_pencil_residues', 'DET-proposal-alephnan-20261124-pencil-roots')


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def plus(a, b, scale=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + scale*(b[i] if i < len(b) else 0)
            for i in range(n)]


def times(a, b):
    out = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def monomial(k):
    return [0] * k + [1]


def weight(u):
    return [(-1)**i*comb(u, i) for i in range(u+1)]


def arc(k):
    return Q(comb(k, k//2), 2**k) if k >= 0 and k % 2 == 0 else Q(0)


def transform(f):
    return [sum(f[j]*arc(j-i-1) for j in range(i+1, len(f)))
            for i in range(len(f)-1)] or [0]


def circular(j, u):
    return [Q(comb(i+u, u)*comb(j-i+u-1, u-1), comb(j+u, u)) for i in range(j+1)]


def beta(a, b):
    return Q(1, a*comb(a+b-1, b-1))


def jacobi(i, L, h):
    # Rodrigues with Leibniz, after dividing out t^L(1-t)^h.
    out = [0] * (i+1)
    for j in range(i+1):
        term = times(monomial(i-j), weight(j))
        factor = Q((-1)**j*comb(L+i, j)*comb(h+i, i-j), comb(L+h+2*i, i))
        out = plus(out, term, factor)
    require(out[-1] == 1, 'monicity of Jacobi row')
    return out


def poly_record(coeff):
    left, right = enclosure(400)
    scale = 10**100
    bounds = Q(left*scale//1,scale), Q(-(-right*scale//1),scale)
    low, high = polynomial_interval(coeff, bounds)
    require(low > 0 or high < 0, 'Catalan sign not resolved')
    magnitude = min(abs(low),abs(high))
    exponent = ((magnitude.numerator.bit_length()-magnitude.denominator.bit_length())*30103)//100000
    while magnitude < Q(10)**exponent:
        exponent -= 1
    while magnitude >= Q(10)**(exponent+1):
        exponent += 1
    unit = Q(10)**(exponent-8)
    interval = f'[{low//unit},{-(-high//unit)}]*10^{exponent-8}'
    return {'ascending_primitive': coeff, 'degree': len(coeff)-1, 'height': max(map(abs, coeff)),
            'length': sum(map(abs, coeff)), 'rational_interval_at_G': interval}


def pencil_rows(design, changed):
    n,b,q,g,h = design
    d = n-g
    L = n+b+q
    C = L+g
    H = C+h
    first, second = base.rational_moments(H)
    row = lambda f: dict(base.row_form(f,C-1,h))
    if changed:
        pairs = [(row(f), row(transform(f)), Q(-3,2)) for f in (circular(i,h) for i in range(d))]
        for i in range(g):
            c = times(monomial(L), times(weight(h),jacobi(i,L,h)))
            pairs.append(({}, dict(enumerate(c)), Q(1)))
    else:
        t = base.chebyshev_rows(d-1, 1)
        u = base.chebyshev_rows(d-1, 2)
        pairs = [(row(t[abs(r-g)]), row(u[abs(r-g)-1]) if r!=g else {},
                  Q(3,2) if r<g else Q(-3,2)) for r in range(n)]
    columns = [times(monomial(b), times(weight(q), circular(k,q) if changed else monomial(k)))
               for k in range(n)]
    A, S = [], []
    for f, companion, c in pairs:
        rat, slope = [], []
        for col in columns:
            rat.append(sum(w*v*first[i][j] for i,w in f.items() for j,v in enumerate(col) if w and v)
                       + c*sum(w*v*second[i][j] for i,w in companion.items()
                               for j,v in enumerate(col) if w and v))
            slope.append(sum(w*v*4*arc(i-j) for i,w in f.items() for j,v in enumerate(col) if w and v))
        A.append(rat)
        S.append(slope)
    return A,S


def at(pencil, x):
    A,S = pencil
    return linear.det_q([[a+x*s for a,s in zip(row,w)] for row,w in zip(A,S)])


def weighted_checks():
    orthogonal = commutators = beta_count = 0
    for u in range(1,6):
        for j in range(14):
            f = circular(j,u)
            weighted = times(f,weight(u))
            for k in range(j+1):
                inner = sum(x*y for x,y in zip(weighted, times(monomial(k), weight(u))))
                expected = 0 if k<j else Q(comb(j+2*u,u),comb(j+u,u))
                require(inner == expected, 'weighted circular Gram entry')
                orthogonal += 1
            require(sum(f) == Q(comb(j+2*u,j),comb(j+u,j)), 'weight at one')
            comm = plus(transform(weighted),times(weight(u),transform(f)), -1)
            rhs = [0]
            for ell in range(u):
                integrand = times(weight(u-1-ell),f)
                rhs = plus(rhs,weight(ell),-sum(x*arc(i) for i,x in enumerate(integrand)))
            require(not any(plus(comm,rhs,-1)), 'divided-difference commutator')
            commutators += 1
    for L in (4,9,17):
        for h in range(1,5):
            for i in range(6):
                f = jacobi(i,L,h)
                for v in range(1,15):
                    val = sum(x*beta(L+v+j,h+1) for j,x in enumerate(f))
                    asserted = Q(comb(v-1,i),comb(L+h+2*i,i))*beta(L+v,h+i+1)
                    require(val == asserted, 'shifted Jacobi moment')
                    beta_count += 1
    pilots = []
    for design in ((5,1,1,1,1),(7,2,1,2,2),(8,1,2,2,1)):
        n,b,q,g,h = design
        d = n-g
        original, changed = (pencil_rows(design,flag) for flag in (False, True))
        multiplier = (-1)**(g*d)*3**g*2**(comb(d-1,2)+comb(g,2))
        values = []
        for x in list(range(d+1)) + [Q(1,3), Q(-4,5), Q(7,2)]:
            v = at(original,x)
            require(v == multiplier*at(changed,x), 'full row/column transformation')
            values.append(v)
        poly = linear.interpolate(values[:d+1])
        for x,v in zip((Q(1,3), Q(-4,5), Q(7,2)),values[d+1:]):
            require(linear.evaluate(poly,x) == v, 'pilot interpolation')
        pilots.append({'design': list(design), 'restoring_multiplier':multiplier,
                       'matched_determinants':len(values), **poly_record(linear.primitive(poly))})
    return {'circular_gram_entries':orthogonal, 'commutators':commutators, 'Jacobi_moments':beta_count,
            'complete_pencils':pilots}
