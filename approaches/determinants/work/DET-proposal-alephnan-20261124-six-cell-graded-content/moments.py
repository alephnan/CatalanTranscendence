"""Literal rational-moment and first Smith-layer reconstruction modulo p^2."""
import sys
from fractions import Fraction as F
from time import monotonic as now
from math import comb
import numpy as np
from field import rank_fast
from digits import packed_rows

def check_storage(N,p):
    """These literal generators are scoped to parameters with exact fixed-width products."""
    q=p*p
    if 78*N >= q or q >= 2**16 or 2*(q-1)**2 >= 2**31:
        raise ValueError("need H<p^2, uint16 residues and safe int32 products")
    if (58*N+1)*(q-1)**2 >= 2**53:
        raise ValueError("dense products exceed exact binary64 integer range")


def reduceQ(x,mod):
    return (x.numerator%mod)*pow(x.denominator,-1,mod)%mod

def moment_rows(N,p):
    check_storage(N,p)
    A,B,C,L,H=(k*N for k in (22,9,75,70,78))
    p2=p*p
    m=[F(0)]*H
    left=[F(0)]*H
    right=[F(0)]*L
    m[0],left[1]=F(2),F(2)
    for i in range(2,H):
        m[i]=F(i,i+1)*m[i-2]
        left[i]=((i-1)*left[i-2]+m[i-2]+m[i-1])/i
        if i<L:
            right[i]=((i-2)*right[i-2]+F(2,i-1))/(i-1)
    m1=[reduceQ(p*x,p2) for x in m]
    m2=[reduceQ(p2*x,p2) for x in m]
    left2=[reduceQ(p2*x,p2) for x in left]
    prev=np.array([reduceQ(p2*x,p2) for x in right],dtype=np.int32)
    inv1=np.array([pow(j//p,-1,p2) if not j%p else 0 for j in range(1,L)],dtype=np.int32)
    inv2=np.array([pow(j,-1,p2) if j%p else 0 for j in range(1,L)],dtype=np.int32)
    mat=np.empty((H-A,L-B),dtype=np.uint16)
    for i in range(1,H):
        prev[1:]=(prev[:-1]-(m1[i-1]*inv1+m2[i-1]*inv2))%p2
        prev[0]=left2[i]
        if i>=A:
            mat[i-A,:]=prev[B:]
    return mat

def z_rows(N,p):
    check_storage(N,p)
    A,B,L,H=(k*N for k in (22,9,70,78))
    p2=p*p
    harm=[0]
    harm2=[0]
    for k in range(1,H):
        if k%p:
            harm.append((harm[-1]+p*pow(k,-1,p2))%p2)
            harm2.append(harm2[-1])
        else:
            x=pow(k//p,-1,p2)
            harm.append((harm[-1]+x)%p2)
            harm2.append((harm2[-1]+x*x)%p2)
    hc=np.asarray(harm[B:L],dtype=np.int32)
    sh=np.array([((pow(k//p,-1,p2) if k%p==0 else p*pow(k,-1,p2))%p2) if k else 0
                 for k in range(-H,H+1)],dtype=np.int32)
    mat=np.empty((H-A,L-B),dtype=np.uint16)
    for i in range(A,H):
        scalar=sh[H+i-L+1:H+i-B+1][::-1]
        vals=((harm[i]-hc)*scalar)%p2
        if B<=i<L:
            vals[i-B]=(-harm2[i])%p2
        mat[i-A,:]=vals
    return mat

def filter_rows(M,h,q):
    r,n=M.shape
    w=5
    assert (h+1)*(q-1)**2 < 1<<(8*w)
    weight=0
    for j in range(h+1):
        weight=weight<< (8*w) | ((-1)**j * comb(h,j) % q)
    # The forward difference reverses the filter in the packed convolution.
    blob=np.zeros((n,w),dtype=np.uint8)
    out=np.empty((r,n-h),dtype=np.uint16)
    powers=np.array([1<<(8*i) for i in range(w)],dtype=np.uint64)
    for j,row in enumerate(M):
        blob[:,:2]=np.array(row,dtype='<u2',order='C').view(np.uint8).reshape(n,2)
        big=int.from_bytes(blob,'little')*weight
        raw=np.frombuffer(big.to_bytes((n+h)*w,'little'),dtype=np.uint8).reshape(n+h,w)
        out[j,:]=(raw[h:n,:]@powers) % q
    return out

def cheb_part(N,p,M,linear):
    d,n=53*N,58*N
    q=p*p
    h=3*N
    # First differences in the raw columns, then the raw power rows.
    col_filtered=filter_rows(M,h,q)
    row_filtered=filter_rows(col_filtered.T,h,q).T[::-1,:]
    del col_filtered
    assert row_filtered.shape==(d,n)
    Tlist=[np.zeros(((d+1-parity)//2,(d+1-parity)//2),dtype=np.float64)
           for parity in range(2)]
    pm=np.array([1],dtype=np.int32)
    p0=np.array([0,linear],dtype=np.int32)
    Tlist[0][0,0]=1; Tlist[1][0,0]=linear
    for j in range(2,d):
        p1=np.empty(j+1,dtype=np.int32)
        p1[0]=0; p1[1:]=2*p0; p1[:-2]-=pm
        p1%=q
        Tlist[j%2][j//2,:j//2+1]=p1[j%2::2]
        pm,p0=p0,p1
    part=np.empty((d,n),dtype=np.uint16)
    for k in range(2):
        product=Tlist[k]@np.array(row_filtered[k::2,:],dtype=np.float64,order='C')
        np.remainder(product,q,out=product)
        part[k::2,:]=product
        del product
    return part

def constant_matrix(N,p):
    g,n=5*N,58*N
    q=p*p
    t=now()
    M=moment_rows(N,p)
    print('M moments',M.shape,now()-t,file=sys.stderr,flush=True)
    T=cheb_part(N,p,M,1)
    del M
    print('M projected',T.shape,now()-t,file=sys.stderr,flush=True)
    Z=z_rows(N,p)
    print('Z moments',Z.shape,now()-t,file=sys.stderr,flush=True)
    U=cheb_part(N,p,Z,2)
    del Z
    print('Z projected',U.shape,now()-t,file=sys.stderr,flush=True)
    fac=3*pow(2,-1,q)%q
    out=np.empty((n,n),dtype=np.uint16)
    out[g,:]=T[0,:]
    out[g+1:,:]=(T[1:,:].astype(np.int32)-fac*U[:-1,:].astype(np.int32))%q
    out[:g,:]=(T[g:0:-1,:].astype(np.int32)+fac*U[g-1::-1,:].astype(np.int32))%q
    return out

def compare_digits(A,N,p,y=0):
    rows,lanes=packed_rows(N,p,y)
    b=lanes.width//8
    from hashlib import sha256
    s=sha256()
    for i,v in enumerate(rows):
        by=np.frombuffer(v.to_bytes(A.shape[1]*b,'little'),dtype=np.uint8)[::b]
        if not np.array_equal(A[i,:]%p,by):
            raise ArithmeticError(('literal moments vs digit formula',N,p,i))
        s.update(by.tobytes())
    return s.hexdigest()

def smith_first(A,p,rank,row_perm,columns,block=64):
    q=p*p
    if (block+1)*(q-1)**2 >= 2**53:
        raise ValueError('matrix product exceeds exact integer capacity')
    mark=set(columns); n=len(A)
    cp=list(columns)+[i for i in range(n) if i not in mark]
    B=np.array(A[row_perm[:,None],np.array(cp)[None,:]],dtype=np.float64,order='C')
    unit=1
    for j in range(0,rank,block):
        e=min(j+block,rank)
        L=np.empty((n-j,e-j),dtype=np.float64)
        U=np.empty((e-j,n-e),dtype=np.float64)
        for k in range(j,e):
            unit=unit*int(B[k,k])%p
            inv=pow(int(B[k,k]),-1,q)
            product=B[k,e:] if k==j else B[k,e:]-L[k-j,:k-j]@U[:k-j,:]
            U[k-j,:]=np.remainder(np.remainder(product,q)*inv,q)
            B[k,k+1:e]=np.remainder(B[k,k+1:e]*inv,q)
            b=B[k+1:,k]
            L[k+1-j:,k-j]=b
            B[k+1:,k+1:e]-=b[:,None]*B[k,k+1:e]
            np.remainder(B[k+1:,k+1:e],q,out=B[k+1:,k+1:e])
        B[e:,e:]-=L[e-j:,:]@U
        np.remainder(B[e:,e:],q,out=B[e:,e:])
    residual=B[rank:,rank:].astype(np.int32)
    assert np.all(residual%p==0)
    s,_,_=rank_fast(np.array(residual//p,dtype=np.float32),p)
    # det(original)/p^corank modulo p is the signed unit product times
    # the divided residual determinant. The sign uses both permutations.
    def sign(perm):
        seen=set(); parity=0
        for i in range(len(perm)):
            if i in seen: continue
            j=i; length=0
            while j not in seen:
                seen.add(j); length+=1; j=int(perm[j])
            parity+=length-1
        return (-1)**parity
    return s,residual//p,unit*sign(row_perm)*sign(cp)%p



def leading_matrix(N,p):
    check_storage(N,p)
    q=p*p; h=3*N; d,n,g=53*N,58*N,5*N
    s=16*N
    a=[0]*(s+d)
    binom=1
    z=1; inv4=pow(4,-1,q)
    for j in range((s+d+1)//2):
        a[2*j]=binom*z%q
        binom=(2*(2*j+1)*binom)//(j+1)
        z=z*inv4%q
    w=[(-1)**j * comb(2*h,j)%q for j in range(2*h+1)]
    f=np.convolve(np.array(a,dtype=np.int64),np.array(w,dtype=np.int64))[:s+d]%q
    space=np.pad(f,(n,0))
    out=np.empty((n,n),dtype=np.uint16)
    for i in range(d):
        out[i,:]=space[s+i+1:s+i+n+1][::-1]
    M=z_rows(N,p)[(70-22)*N:,:]
    E=filter_rows(filter_rows(M,h,q).T,h,q).T
    assert E.shape==(g,n)
    out[d:,:]=E
    return out



def slope_matrix(N,p):
    """Independent of the digit formula: 4*[t^(i-j)](1-t^2)^(-1/2)."""
    check_storage(N,p)
    A,B,L,H=(k*N for k in (22,9,70,78))
    q=p*p
    a=np.zeros(H-B,dtype=np.uint16)
    central=1
    inv4=pow(4,-1,q)
    z=1
    for k in range((len(a)+1)//2):
        a[2*k]=4*central*z%q
        central=2*(2*k+1)*central//(k+1)
        z=z*inv4%q
    space=np.pad(a,(L,0))                # negative series indices contribute zero
    raw=np.empty((H-A,L-B),dtype=np.uint16)
    for i in range(A,H):
        raw[i-A]=space[i+1:L+i-B+1][::-1]
    t=cheb_part(N,p,raw,1)
    g=5*N
    return np.concatenate((t[g:0:-1],t))
