"""Pack dual multipliers as text and recover the centered integer basis rows."""
import argparse
import base64
import hashlib
import json
import struct
import tempfile
import zlib
from pathlib import Path


MAGIC = "Catalan digit dual certificate v1"


def fail(condition, message):
    if not condition:
        raise ValueError(message)


def digit_columns(source, degree, blocks):
    record = json.loads(Path(source).read_text(encoding="utf-8"))
    width = record["block_bits"]
    fail(isinstance(width, int) and width > 0, "invalid digit width")
    fail(0 < degree <= record["degree"], "requested degree outside digit data")
    fail(0 < blocks <= record["blocks"], "requested block count outside digit data")
    rows = record["block_digits"][:blocks]
    fail(len(rows) == blocks, "missing digit blocks")
    length = (width + 7) // 8
    q = 1 << width
    digest = hashlib.sha256(struct.pack("<III", degree, blocks, width))
    prefix = []
    for row in rows:
        fail(len(row) >= degree + 1 and row[0] == 0, "invalid constant digit")
        chosen = row[1:degree + 1]
        fail(all(isinstance(x, int) and 0 <= x < q for x in chosen), "invalid residue digit")
        digest.update(b"".join(x.to_bytes(length, "little") for x in chosen))
        prefix.append(chosen)
    return width, list(zip(*prefix)), digest.hexdigest()


def centered_w(columns, v, q):
    half = q // 2
    return [(-sum(x * y for x, y in zip(v, col)) + half) % q - half for col in columns]


def basis_rows(path, dim):
    with Path(path).open(encoding="ascii") as handle:
        for number, line in enumerate(handle, 1):
            content = line.strip().strip("[]").strip()
            if not content:
                continue
            row = list(map(int, content.split()))
            fail(len(row) == dim, f"wrong basis row length at line {number}")
            yield row


def pack(args):
    d, m, scale = args.degree, args.blocks, args.scale
    fail(scale > 0, "scale must be positive")
    width, columns, digits_hash = digit_columns(args.digits, d, m)
    q = 1 << width
    vectors = []
    for i, row in enumerate(basis_rows(args.basis, d + m)):
        fail(all(x % scale == 0 for x in row[d:]), f"nonintegral multiplier in row {i}")
        v = [x // scale for x in row[d:]]
        w = centered_w(columns, v, q)
        fail(all((x - y) % q == 0 for x, y in zip(row[:d], w)), f"false congruence in row {i}")
        vectors.append(v)
    fail(vectors, "empty basis")
    bits = max((x if x >= 0 else ~x).bit_length() + 1 for v in vectors for x in v)
    nbytes = (bits + 7) // 8
    raw = b"".join(x.to_bytes(nbytes, "little", signed=True) for v in vectors for x in v)
    metadata = {
        "block_bits": width, "blocks": m, "degree": d, "integer_bytes": nbytes,
        "row_count": len(vectors), "scale": scale,
        "digits_sha256": digits_hash, "multipliers_sha256": hashlib.sha256(raw).hexdigest(),
    }
    coded = base64.b85encode(zlib.compress(raw, level=9)).decode("ascii")
    header = json.dumps(metadata, sort_keys=True, separators=(",", ":"))
    Path(args.certificate).write_text(
        MAGIC + "\n" + header + "\n" + "\n".join(coded[i:i + 100] for i in range(0, len(coded), 100)) + "\n",
        encoding="ascii",
    )


def unpack(args):
    lines = Path(args.certificate).read_text(encoding="ascii").splitlines()
    fail(len(lines) >= 3 and lines[0] == MAGIC, "invalid certificate header")
    meta = json.loads(lines[1])
    d, m, scale = (meta[key] for key in ("degree", "blocks", "scale"))
    nbytes, count = meta["integer_bytes"], meta["row_count"]
    fail(all(isinstance(v, int) and v > 0 for v in (d, m, scale, nbytes, count)),
         "invalid certificate dimensions")
    width, columns, digits_hash = digit_columns(args.digits, d, m)
    fail(meta["block_bits"] == width and meta["digits_sha256"] == digits_hash,
         "the exact digit prefix differs from the certificate")
    payload = base64.b85decode("".join(lines[2:]).encode("ascii"))
    raw = zlib.decompress(payload)
    fail(len(raw) == nbytes * count * m, "truncated multiplier data")
    fail(hashlib.sha256(raw).hexdigest() == meta["multipliers_sha256"], "multiplier digest mismatch")
    path = Path(args.output) if args.output else Path(tempfile.mkdtemp(prefix="catalan-dual-")) / "basis.red"
    q = 1 << width
    offset = 0
    with path.open("w", encoding="ascii") as handle:
        handle.write("[\n")
        for _ in range(count):
            v = [int.from_bytes(raw[i:i + nbytes], "little", signed=True)
                 for i in range(offset, offset + nbytes * m, nbytes)]
            offset += nbytes * m
            w = centered_w(columns, v, q)
            full = w + [scale * x for x in v]
            handle.write("[" + " ".join(map(str, full)) + "]\n")
        handle.write("]\n")
    print(path.resolve())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("pack", help="encode and verify the supplied dual rows")
    create.add_argument("digits")
    create.add_argument("basis")
    create.add_argument("certificate")
    create.add_argument("--degree", required=True, type=int)
    create.add_argument("--blocks", required=True, type=int)
    create.add_argument("--scale", required=True, type=int)
    restore = commands.add_parser("unpack", help="recover centered (w, scale v) rows")
    restore.add_argument("digits")
    restore.add_argument("certificate")
    restore.add_argument("--output")
    args = parser.parse_args()
    (pack if args.action == "pack" else unpack)(args)


if __name__ == "__main__":
    main()
