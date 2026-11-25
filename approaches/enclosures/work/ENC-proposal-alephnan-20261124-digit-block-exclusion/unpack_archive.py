"""Recover the canonical 4,177 words in the published degree-659 length-13 band."""
import argparse
import base64
from hashlib import sha256
from pathlib import Path
import struct
import zlib

from archive_four import EXPECTED


def recover(source,destination):
    payload=base64.b85decode(b''.join(source.read_bytes().split()))
    raw=zlib.decompress(payload)
    if len(raw)!=4177*13*2:raise ValueError('incorrect decompressed length')
    words=list(struct.iter_unpack('<13h',raw))
    if words!=sorted(set(words)):raise ValueError('invalid order or duplicate')
    canonical=[' '.join(map(str,w))+'\n' for w in words]
    if sha256(''.join(canonical).encode()).hexdigest()!=EXPECTED:
        raise ValueError('the archived-list commitment differs from the predecessor')
    destination.write_text(''.join('candidate '+row for row in canonical))
    print('recovered 4177 predecessor words with canonical SHA256',EXPECTED)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('destination',type=Path)
    args=p.parse_args();recover(args.source,args.destination)
