"""Direct three-order jets of Litsey's complete prime-index N=2 determinant."""
from math import comb
from exact import HERE, module_at, plus, require, roots, times


def eliminate(left, slope, x, prime, modulus, solve=False):
    """Unit-pivot elimination over Z/p^k, optionally solving the slope columns."""
    n=len(left)
    rows=[[(a+x*b)%modulus for a,b in zip(r,s)]+(s[:] if solve else []) for r,s in zip(left,slope)]
    determinant=1
    width=len(rows[0])
    for i in range(n):
        pivot=next((j for j in range(i,n) if rows[j][i]%prime),None)
        if pivot is None:
            return None,None
        if pivot!=i:
            rows[i],rows[pivot]=rows[pivot],rows[i]
            determinant=-determinant
        r=rows[i]
        determinant=determinant*r[i]%modulus
        inverse=pow(r[i],-1,modulus)
        for j in range(i+1,n):
            v=rows[j]
            ratio=(v[i]*inverse)%modulus
            if ratio:
                v[i+1:]=[(a-ratio*b)%modulus for a,b in zip(v[i+1:],r[i+1:])]
    if not solve:
        return determinant,None
    out=[[0]*n for _ in range(n)]
    for i in range(n-1,-1,-1):
        r=rows[i]
        accum=r[n:width]
        for k in range(i+1,n):
            if r[k]:
                accum=[(a-r[k]*b)%modulus for a,b in zip(accum,out[k])]
        inv=pow(r[i],-1,modulus)
        out[i]=[(v*inv)%modulus for v in accum]
    return determinant,out


def interpolate(nodes, values, modulus):
    out = [0]
    basis = [1]
    differences = values[:]
    for i in range(len(nodes)):
        out=[v%modulus for v in plus(out,basis,differences[0])]
        differences=[(differences[k+1]-differences[k])*pow(nodes[k+i+1]-nodes[k],-1,modulus)%modulus
                     for k in range(len(differences)-1)]
        basis=[v%modulus for v in times(basis,[-nodes[i],1])]
    return out


def prime_jet():
    rebuild=module_at('pinned_real_pencil','DET-proposal-signed-conjugate-followup','pencil.py')
    n = 116
    degree = 106
    prime = 1009
    exponent = 4
    modulus = prime**exponent
    left,slope=rebuild.pencil(2,range(n),range(n))
    left=[[roots.residue(v,modulus) for v in r] for r in left]
    slope=[[roots.residue(v,modulus) for v in r] for r in slope]
    # This auxiliary prime splits Q(sqrt(2)). Lift each embedding to p^4.
    z=next(v for v in range(prime) if v*v%prime==2)
    for _ in range(2):
        z=(z-(z*z-2)*pow(2*z,-1,modulus))%modulus
    require(z*z%modulus==2,'lifted square root')
    nodes = []
    values = []
    for x in range(prime):
        value,_=eliminate(left,slope,x,prime,modulus)
        if value is not None:
            nodes.append(x)
            values.append(value)
        if len(nodes)==degree+1:
            break
    require(len(nodes)==degree+1,'enough nonsingular interpolation points')
    coefficients=interpolate(nodes,values,modulus)
    direct=[]
    for x in (z,-z):
        value,B=eliminate(left,slope,x,prime,modulus,solve=True)
        require(value is not None,'split-place constant determinant is a unit')
        trace=sum(B[i][i] for i in range(n))%modulus
        trace2=sum(B[i][j]*B[j][i] for i in range(n) for j in range(n))%modulus
        jet=[value,value*trace%modulus,value*(trace*trace-trace2)*pow(2,-1,modulus)%modulus]
        for j,expected in enumerate(jet):
            derived=sum(comb(k,j)*coefficients[k]*pow(x,k-j,modulus) for k in range(j,degree+1))%modulus
            require(derived==expected,'two independent jet evaluations disagree')
        direct.append(jet)
    add = pow(2,-1,modulus)
    sub = pow(2*z,-1,modulus)
    coordinates=[[(x+y)*add%modulus,(x-y)*sub%modulus] for x,y in zip(*direct)]
    return {'normalization':'original rational Delta_2, reduced at the auxiliary prime',
            'matrix_size':n,'degree':degree,'prime':prime,'exponent':exponent,'modulus':modulus,
            'range_of_107_unit_determinant_nodes':[nodes[0],nodes[-1]],'split_root':z,
            'Hasse_orders_zero_one_two_in_basis_one_sqrt2':coordinates,
            'all_coefficients_ascending_mod_modulus':coefficients}


def main():
    from argparse import ArgumentParser
    import json

    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    rendered = json.dumps(prime_jet(), indent=2) + '\n'
    if args.emit:
        print(rendered, end='')
        return
    require(rendered == (HERE / 'prime-jet.json').read_text(), 'prime jet certificate changed')
    print('Verified three Hasse coordinates of the original 116-square determinant at sqrt(2) modulo 1009^4.')


if __name__ == '__main__':
    main()
