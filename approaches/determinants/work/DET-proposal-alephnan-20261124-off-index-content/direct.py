"""A literal rational-boundary check at large index, without the digit formula."""
from fractions import Fraction as F
from math import comb
from digits import residue


def scaled_moments(H, ell):
    """Exact §2 boundaries; scale by ell or ell^2 before reducing, never after."""
    m = [F(0)]*H
    left = [F(0)]*H
    right = [F(0)]*H
    m[0], left[1] = F(2), F(2)
    for i in range(2,H):
        m[i] = F(i,i+1)*m[i-2]
        left[i] = ((i-1)*left[i-2]+m[i-2]+m[i-1])/i
        right[i] = ((i-2)*right[i-2]+F(2,i-1))/(i-1)
    sm = [residue(ell*x,ell) for x in m]
    sl = [residue(ell**2*x,ell) for x in left]
    sr = [residue(ell**2*x,ell) for x in right]
    inv = [0]+[pow(i,-1,ell) for i in range(1,H//ell+1)]
    def first(i,j):
        d=i-j
        v=sl[d] if d>=0 else sr[-d]
        # In M(i,j)=M(i-1,j-1)-m_{i-1}/j, only positive multiples of ell
        # in the second index can survive after the ell^2 scaling mod ell.
        lo=max(0,j-i)//ell+1
        return (v-sum(sm[d+k*ell-1]*inv[k] for k in range(lo,j//ell+1)))%ell
    def second(i,j):
        # For the companion rows sampled below i>j, avoiding the diagonal.
        if i<=j:
            raise ValueError("expect i>j")
        if (i-j)%ell:
            return 0
        return sum(inv[k] for k in range(j//ell+1,i//ell+1))*inv[(i-j)//ell]%ell
    return first,second


def spot_checks(N,ell,y,rows,lanes):
    """Rows g and g±1 in the actual ordering; every unshortened binomial filter."""
    C,H,b,q,g = (i*N for i in (75,78,9,3,5))
    first,second = scaled_moments(H,ell)
    weights=[(-1)**j*comb(q,j)%ell for j in range(q+1)]
    # Direct arcsine coefficients: no finite-field digit/reflection identity.
    arc=[comb(j,j//2)*pow(2,-j,ell)%ell if j%2==0 else 0 for j in range(H)] if y else []
    tests=[]
    for m,k in ((0,0),(0,23*N),(1,7*N+1),(-1,7*N+1),(1,48*N),(-1,48*N)):
        Pdeg=C-1-abs(m)
        total=0
        for a,ra in enumerate(weights): # h=q for this design
            if ra:
                for v,rv in enumerate(weights):
                    if rv:
                        j=b+k+v
                        value=first(Pdeg+a,j)
                        if y and Pdeg+a>=j:
                            value+=4*y*arc[Pdeg+a-j]
                        if m:
                            value-=m*3*pow(2,-1,ell)*second(C-1+a,j)
                        total+=ra*rv*value
        actual=total%ell
        packed=(rows[g+m]>>(lanes.width*k))&lanes.digit
        if actual!=packed:
            raise ArithmeticError(("literal rational-boundary check",N,ell,m,k,actual,packed))
        tests.append([g+m,k,actual])
    return tests
