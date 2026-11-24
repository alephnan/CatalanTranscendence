"""Exact bounded-integer block elimination; BLAS is never used to estimate rank."""
from pathlib import Path
import sys
import numpy as np

WORK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / 'DET-proposal-alephnan-20261124-off-index-content'))
from digits import packed_rows

# The LU, triangular solve and invariant-certificate routines below are specialized.
p, B = 151, 96

def rank_fast(A,p,block=96):
    """Destructive exact elimination over F_p, with original row/column pivot indices."""
    if A.dtype not in (np.float32, np.float64) or (block+1)*(p-1)**2 >= 2**(24 if A.dtype==np.float32 else 53):
        raise ValueError("no exact accumulator guarantee for rank kernel")
    n,m=A.shape
    rank=0
    rperm=np.arange(n)
    cpiv=[]
    inv=np.array([0]+[pow(x,-1,p) for x in range(1,p)],dtype=A.dtype)
    for col in range(0,m,block):
        end=min(m,col+block)
        B=np.empty((n,end-col),dtype=A.dtype)
        U=np.empty((end-col,m-end),dtype=A.dtype)
        k=0
        for j in range(col,end):
            piv=np.flatnonzero(A[rank:,j])
            if not piv.size:
                continue
            ii=rank+int(piv[0])
            if ii!=rank:
                A[[rank,ii],j:]=A[[ii,rank],j:]
                rperm[[rank,ii]]=rperm[[ii,rank]]
                B[[rank,ii],:k]=B[[ii,rank],:k]
            fact=inv[int(A[rank,j])]
            if k and end<m:
                # Explicit sum over the block; exact integers bounded by
                # block * (p-1)^2, so IEEE float32 is exact in this run.
                u=A[rank,end:]-B[rank,:k]@U[:k,:]
            else:
                u=A[rank,end:]
            U[k,:]=np.remainder(u,p)*fact
            np.remainder(U[k,:],p,out=U[k,:])
            A[rank,j+1:end]*=fact
            np.remainder(A[rank,j+1:end],p,out=A[rank,j+1:end])
            below=A[rank+1:,j]
            B[rank+1:,k]=below
            A[rank+1:,j+1:end]-=below[:,None]*A[rank,j+1:end]
            np.remainder(A[rank+1:,j+1:end],p,out=A[rank+1:,j+1:end])
            rank+=1
            k+=1
            cpiv.append(j)
        if k and end<m:
            A[rank:,end:]-=B[rank:,:k]@U[:k,:]
            np.remainder(A[rank:,end:],p,out=A[rank:,end:])
    return rank,rperm,cpiv

def digit_matrix(n,l,y):
    rows,lanes=packed_rows(n,l,y)
    assert lanes.width%8==0 and l<=256
    a=np.zeros((58*n,58*n),dtype=np.float32)
    for i,v in enumerate(rows):
        raw=v.to_bytes(58*n*(lanes.width//8),'little')
        a[i,:]=np.frombuffer(raw,dtype='uint8')[::lanes.width//8]
    return a



def factor(A):
    """Store L with unit pivots on its diagonal and U with implicit ones."""
    n=len(A)
    inv=[0]+[pow(j,-1,p) for j in range(1,p)]
    for j in range(0,n,B):
        e=min(j+B,n)
        U=np.empty((e-j,n-e),A.dtype)
        for k in range(j,e):
            f=inv[int(A[k,k])]
            assert f
            prod=A[k,e:] if k==j else A[k,e:]-A[k,j:k]@U[:k-j,:]
            U[k-j,:]=np.remainder(np.remainder(prod,p)*f,p)
            A[k,k+1:e]=np.remainder(A[k,k+1:e]*f,p)
            A[k+1:,k+1:e]-=A[k+1:,k,None]*A[k,k+1:e]
            np.remainder(A[k+1:,k+1:e],p,out=A[k+1:,k+1:e])
        A[e:,e:]-=A[e:,j:e]@U
        np.remainder(A[e:,e:],p,out=A[e:,e:])
        A[j:e,e:]=U
    return A

def solve(F,V,transposed=False):
    n=len(F)
    V=V.copy()
    inv=[pow(int(v),-1,p) for v in F.diagonal()]
    lower=F.T if transposed else F
    for j in range(0,n,B):
        e=min(j+B,n)
        for k in range(j,e):
            if not transposed:
                V[k,:]=np.remainder(V[k,:]*inv[k],p)
            V[k+1:e,:]-=lower[k+1:e,k,None]*V[k,:]
            np.remainder(V[k+1:e,:],p,out=V[k+1:e,:])
        V[e:,:]-=lower[e:,j:e]@V[j:e,:]
        np.remainder(V[e:,:],p,out=V[e:,:])
    for end in range(n,0,-B):
        start=max(0,end-B)
        for k in range(end-1,start-1,-1):
            if transposed:
                V[k,:]=np.remainder(V[k,:]*inv[k],p)
            V[start:k,:]-=lower[start:k,k,None]*V[k,:]
            np.remainder(V[start:k,:],p,out=V[start:k,:])
        V[:start,:]-=lower[:start,start:end]@V[start:end,:]
        np.remainder(V[:start,:],p,out=V[:start,:])
    return V
