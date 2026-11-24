"""Use a full short basis to certify a finite-degree coefficient-length bound."""
from pathlib import Path
import sys

from outlier import full_basis, read_rows


def check(path):
    degree, width, blocks, scale = 256, 256, 48, 32
    q = 1 << width
    rows = read_rows(path, degree, degree, blocks, q, scale)
    selected = full_basis(rows, degree, blocks, "bounded-degree rank")
    if not selected:
        raise ValueError("insufficient independent rows")
    norms = [(max(map(abs, row[0][:degree])), sum(map(abs, row[0][degree:]))) for row in selected]
    def passes(length):
        return all((length-1)*a + (length//2)*b < q for a,b in norms)
    length = 7_521_661_779
    if not passes(length):
        raise ValueError("a row exceeds the claimed budget")
    print(f"degree <= {degree}, coefficient length <= {length}, height box <= {length//(degree+1)}")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
