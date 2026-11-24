"""Schur/Krylov proof over F_151(Y), plus left/right polynomial kernel growth.

Column spaces are generated deterministically and independently checked by a
second augmented rank, not inferred from ranks at field specializations.
"""
from hashlib import sha256
import sys
import numpy as np
from field import digit_matrix, rank_fast, factor, solve, B, p


def digest(a, dtype):
    return sha256(a.astype(dtype).tobytes(order="C")).hexdigest()


def closure(A11, E11, lu, raw, output, transposed):
    # In the normalized pencil H=A11^{-1} E11 and V=A11^{-1} raw.
    # For the transposed pencil, A11, E11 are already transposed.
    v = solve(lu, raw, transposed)
    size = len(A11)
    basis = np.empty((size, size), np.float32)
    piv = []
    growth = []
    while True:
        before = len(piv)
        # Eliminate the old span using the unit-lower-triangular pivot minor.
        for j in range(0, before, B):
            e = min(before, j + B)
            idx = piv[j:e]
            shape = basis[idx, j:e]
            coeff = v[idx, :].copy()
            for k in range(e - j):
                coeff[k+1:] = (coeff[k+1:] - shape[k+1:, k, None] * coeff[k]) % p
            v = (v - basis[:, j:e] @ coeff) % p
        # Add an independent subset of this frontier, in its original order.
        for k in range(v.shape[1]):
            candidates = np.flatnonzero(v[:, k])
            if candidates.size:
                i = int(candidates[0])
                j = len(piv)
                piv.append(i)
                basis[:, j] = (v[:, k] * pow(int(v[i, k]), -1, p)) % p
                v[:, k+1:] = (v[:, k+1:] - basis[:, j, None] * v[i, k+1:]) % p
        after = len(piv)
        growth.append(after - before)
        if after == before:
            break
        # Each added column is an original Krylov vector plus older vectors.
        # H applied to the older span is contained in the current span.
        v = solve(lu, (E11 @ basis[:, before:after]) % p, transposed)
    q = basis[:, :len(piv)].astype(np.uint8)
    del basis
    assert np.array_equal(np.triu(q[piv, :]), np.eye(len(piv)))
    assert not np.any((output @ q) % p)
    aq = ((A11 @ q) % p).astype(np.float32)
    eq = ((E11 @ q) % p).astype(np.float32)
    aug = np.concatenate((aq, eq, raw.astype(np.float32)), axis=1)
    rank, _, _ = rank_fast(aug, p)
    assert rank == len(piv)
    assert all(a >= b for a,b in zip([raw.shape[1]] + growth, growth))
    # g_k := rank[V,...,H^kV] - rank[V,...,H^{k-1}V]; g_-1=q.
    # g_{k-1}-g_k is dim of new polynomial generators of exact degree k.
    prev = raw.shape[1]
    mult = {}
    for k, g in enumerate(growth):
        if prev != g:
            mult[k] = prev-g
        prev = g
    assert sum(mult.values()) == raw.shape[1]
    assert sum(k*v for k,v in mult.items()) == rank
    return dict(dimension=rank, augmented_shape=list(aug.shape),
                growth=growth, minimal_degrees=mult,
                basis_sha256=digest(q, "u1"), pivots_sha256=digest(np.array(piv), "<u2"))


def generic_certificate():
    a = digit_matrix(101,p,0)
    elin = (digit_matrix(101,p,1) - a) % p
    rank, rr, cc = rank_fast(a.copy(),p)
    mark = set(cc)
    cols = np.array(cc + [i for i in range(len(a)) if i not in mark])
    a = a[rr[:,None],cols]
    e = elin[rr[:,None],cols]
    del elin
    a11 = a[:rank,:rank].astype(np.float64)
    e11 = e[:rank,:rank].astype(np.float64)
    lu = factor(a11.copy())
    x = solve(lu,a[:rank,rank:].astype(np.float64))
    z = solve(lu,a[rank:,:rank].T.astype(np.float64),True).T
    assert np.array_equal((a11 @ x) % p,a[:rank,rank:])
    assert np.array_equal((z @ a11) % p,a[rank:,:rank])
    assert np.array_equal((z @ a[:rank,rank:]) % p,a[rank:,rank:])
    raw = (e[:rank,rank:] - e11 @ x) % p
    w = (e[rank:,:rank] - z @ e11) % p
    corner = (e[rank:,rank:] - e[rank:,:rank] @ x - z @ raw) % p
    assert not np.any(corner)
    del a, e
    right = closure(a11,e11,lu,raw,w,False)
    print('Right closure confirmed:',right['dimension'],right['minimal_degrees'],file=sys.stderr,flush=True)
    left = closure(a11.T,e11.T,lu,w.T.copy(),raw.T.copy(),True)
    print('Left closure confirmed:',left['dimension'],left['minimal_degrees'],file=sys.stderr,flush=True)
    return dict(index=101, prime=p, size=len(rr), rank_at_zero=rank,
                pivot_rows_sha256=digest(rr,"<u2"), pivot_columns_sha256=digest(np.array(cc),"<u2"),
                direct_schur_corner_nonzeros=0, right=right,left=left)


if __name__ == '__main__':
    from pathlib import Path
    import argparse, json, sys
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--emit',action='store_true')
    cmd = arg.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    data=json.dumps(generic_certificate(),indent=2)+'\n'
    if cmd.emit: print(data,end='')
    else:
        assert data==(Path(__file__).parent/'generic.json').read_text()
        print('Matched generic certificate and both kernel-degree distributions.')
