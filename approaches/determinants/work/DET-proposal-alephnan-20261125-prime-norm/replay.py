"""Verify exact coefficient heights, local lifts and finite algebraic jet controls."""
import argparse
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, prod
from exact import HERE, linear, plus, poly_record, require, roots, times, weighted_checks


def binary_substitute(f, a, b, c, d):
    """Homogeneous substitution (aX+b,cX+d), coefficients in ascending order."""
    powers = [[1]]
    for _ in range(len(f)-1):
        powers.append(times(powers[-1],[d,c]))
    out = [0]
    top = [1]
    for i, v in enumerate(f):
        out = plus(out, times(top, powers[-1-i]), v)
        top = times(top, [b,a])
    return out


def crt(residues, moduli):
    modulus = prod(moduli)
    return sum(x*(modulus//q)*pow(modulus//q,-1,q) for x,q in zip(residues,moduli)) % modulus


def base_lift():
    # The input has three reductions, each from a full 58-square base pencil.
    A,S = roots.actual_base()
    conditions = [(0,673),(1,421),(-1,577)]
    fixed = []
    for sign,q in conditions:
        witness = roots.irreducibility(A,S,sign,q)
        fixed.append(witness['constant_one_coefficients_ascending_mod_prime'])
    moduli = [q for _,q in conditions]
    modulus = prod(moduli)
    target = [crt(c,moduli) for c in zip(*fixed)]
    # Successive convergents of [0;2,2,...] = sqrt(2)-1.
    a0, q0, a1, q1 = 0, 1, 1, 2
    while q0 < 2**18:
        a0,q0,a1,q1 = a1,q1,2*a1+a0,2*q1+q0
    delta = a0*q1-a1*q0
    require(abs(delta) == 1, 'convergent substitution invertible')
    m = len(target)-1
    in_basis = binary_substitute(target,-a1*delta,a0*delta,-q1*delta,q0*delta)
    h = [crt([v,2 if i==0 else int(i==m)], [modulus,4]) for i,v in enumerate(in_basis)]
    while gcd(*h) != 1:
        h[1] += 4*modulus
    require(h[-1]%2 and h[0]%4==2 and not any(x%2 for x in h[:-1]), 'Eisenstein binary form')
    R = binary_substitute(h,q0,-a0,q1,-a1)
    require(gcd(*R)==1 and R[-1]>0 and len(R)==54, 'global primitive degree and sign')
    require(all((v-w)%modulus==0 for v,w in zip(R,target)), 'all coefficients in raw target class')
    inverse = binary_substitute(R,-a1*delta,a0*delta,-q1*delta,q0*delta)
    require(inverse==h, 'inverse transformation exact')
    radius = Q(1,q0**2)
    E = max(Q(1,q0)+q0*radius,Q(1,q1)+q1*radius)
    sup = sum(h)*E**m
    require(sup < Q(1,2**800), 'exact complex-disk bound')
    # The remainder on X^2+2X-1 supplies a separate nonzero resultant check.
    u,v = 0,0
    for x in reversed(R):
        u,v = x+v,u-2*v
    norm = u*u-2*u*v-v*v
    require(norm != 0, 'nonzero specialization at the quadratic')
    return {'witness_signs_and_primes':[list(x) for x in conditions], 'direct_modular_determinants':174,
            'base_normalization':'constant one at each witness prime', 'modulus':modulus,
            'convergents':[[a0,q0],[a1,q1]], 'disk_radius':str(radius), 'disk_sup_less_than':'2^-800',
            'Eisenstein_prime_in_binary_basis':2, 'quadratic_signed_resultant':norm, **poly_record(R)}


def powers_mod_poly(f,n):
    t = len(f)-1
    out = [[1]+[0]*(t-1)]
    for _ in range(n):
        v = out[-1]
        out.append([x-v[-1]*c for x,c in zip([0]+v[:-1],f[:-1])])
    return out


def matrix_image(matrix,mod):
    return {tuple(sum(a*b for a,b in zip(row,v))%mod for row in matrix)
            for v in product(range(mod),repeat=len(matrix[0]))}


def jets():
    cases = [(1,[-2,0,1],8), (4,[-12,0,1],48), (2,[-12,0,0,1],27*12**2),
             (3,[-54,0,0,0,1],4**4*54**3), (2,[-48,0,0,0,0,1],5**5*48**4)]
    total = 0
    images = []
    for a,f,discriminant in cases:
        t = len(f)-1
        for J in range(1,5):
            d = t*J
            for m in (d-1,d+2):
                pw = powers_mod_poly(f,d)
                matrix = [[a**(m-k)*comb(k,j)*pw[k-j][i] if k>=j else 0
                           for k in range(d)] for j in range(J) for i in range(t)]
                exact = abs(linear.det_int(matrix))
                expected = a**(m*d-comb(d,2))*discriminant**comb(J,2)
                require(exact==expected, 'confluent determinant or leading-coefficient dilation')
                total += 1
                if d<=4 and m==d-1:
                    for mod in (2,3,4,5):
                        image = matrix_image(matrix,mod)
                        require(len(image)*exact>=mod**d, 'index bound after modular specialization')
                        if gcd(exact,mod)==1:
                            require(len(image)==mod**d,'unramified surjectivity')
                        images.append([a,t,J,mod,len(image)])
    return {'exact_field_indices':total,'small_modular_images_a_t_J_M_size':images}


def nonnegative_quadratic(x,y):
    """Exact sign of x+y sqrt(2)."""
    if y==0:
        return x>=0
    if x>=0:
        return y>0 or x*x>=2*y*y
    return y>0 and 2*y*y>=x*x


def in_box(u,v,S,T):
    return all(nonnegative_quadratic(x,y) for x,y in ((S-u,-v),(S+u,v),(T-u,v),(T+u,-v)))


def quadratic_fibers():
    modulus = 16
    tests = [(Q(1,32),35,(17,-12)),(Q(7,10),24,(-12,8))]
    rows = []
    for S,T,selected in tests:
        bound = int((S+T)/2)+1
        feasible = {(u,v) for u in range(-bound,bound+1) for v in range(-bound,bound+1)
                    if in_box(u,v,S,T)}
        residues = {(u%modulus,v%modulus) for u,v in feasible}
        require(len(residues)==len(feasible) and selected in feasible, 'quadratic unique lift')
        require(4*S*T < modulus**2, 'norm uniqueness condition')
        rows.append({'S':str(S),'T':T,'M':modulus,'admissible_residues':len(residues),
                     'total_residues':modulus**2,'selected_lift':list(selected)})
    return {'example_polynomial':poly_record([9,-12,4]),'two_Hasse_coordinates':rows}


def log_interval(n):
    if n==0:
        return Q(0),Q(0)
    # Range reduction keeps |z| <= 1/3 in 2*atanh(z), with a geometric tail.
    def series(x):
        z = (x-1)/(x+1)
        total = sum(2*z**(2*j+1)/(2*j+1) for j in range(48))
        tail = 2*z**97/(97*(1-z*z))
        return total,total+tail
    e = n.bit_length()-1
    lo,hi = series(Q(n,2**e))
    a,b = series(Q(2))
    return lo+e*a,hi+e*b


def constants():
    # Each expression is affine in log(integer). Keep one common rational center
    # and use a uniform error dominated by the sum of all absolute weights.
    def scalar(n):
        lo,hi = log_interval(n)
        require(hi-lo < Q(1,10**40), 'rational logarithm precision')
        return (lo+hi)/2
    def g(x):
        return x*scalar(x)

    def F(x):
        return x*x*(scalar(x)/2-Q(1,4))

    def I(x):
        return (F(x)+F(x+6)-F(6)-2*(F(x+3)-F(3)))/2
    B = g(73)-g(70)-g(3)
    J = (F(83)-F(73))/2-(F(78)-F(73))-(F(8)-F(3))+5*g(3)
    c = 1417*scalar(2)+I(53)+I(58)-5*B-J
    # F terms have scalar weights <= 83^2/2. Fewer than 40 terms, all
    # prefactors <= 5, so 10^-33 is a strict outward radius for c.
    error = Q(1,10**33)
    require(Q('911.78586199') < c-error < c+error < Q('911.78586200'),'height constant')
    rho,eta = Q('278.376313578'),Q('54.68745')
    cutoff = 53*rho/2-eta
    require(cutoff==Q('7322.284859817') and c+error+6393<7305<cutoff, 'strict height comparison')
    base = Q(29061,7)+eta
    rows=[]
    for t in range(2,6):
        gap = base-(t-1)*(c+error)
        require(gap>0 and t*gap/rho<53,'positive depth in the determinant degree')
        rows.append([t,int(100*gap/rho),int(gap**2/(2*rho))])
    return {'rational_height_interval':['911.78586199','911.78586200'],
            'cutoff':str(cutoff),'depth_lower_hundredths_and_cubic_exponent_lower':rows}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true')
    args=parser.parse_args()
    evidence={'weighted_height':weighted_checks(), 'actual_base_residue_lift':base_lift(),
              'jets':jets(),'quadratic_enumeration':quadratic_fibers(),'constants':constants()}
    rendered=json.dumps(evidence,indent=2)+'\n'
    if args.emit:
        print(rendered,end='')
    else:
        require(rendered==(HERE/'certificate.json').read_text(), 'certificate disagrees')
        print('Verified 525 Gram entries, 70 commutators, 1008 shifted Jacobi moments, three full pencil transformations,')
        print('174 original 58-square base determinants, a primitive degree-53 lift, 40 exact jet indices,')
        print('quadratic residue boxes, and rational enclosures for the height and sparsity exponents.')


if __name__=='__main__':
    main()
