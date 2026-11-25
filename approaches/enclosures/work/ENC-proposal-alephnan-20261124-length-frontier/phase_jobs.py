"""Replay a phase search and save each finished prefix to a resumable journal."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import tempfile

import phase


def parse_job(line, length):
    tag, index, count, *terms = line.split()
    index, count = int(index), int(count)
    if tag != "job" or index < 0 or count < 0 or len(terms) != count*length:
        raise ValueError("invalid job record")
    terms = list(map(int, terms))
    return index, [tuple(terms[i:i+length]) for i in range(0, len(terms), length)]


def run(exe, length, cap, threads, bound, powers, path, *, source_path=None):
    phase.require_decreasing(powers, cap)
    # Bind every record to this source and exact problem, independent of workers.
    source = (source_path or phase.HERE/"phase.cpp").read_bytes()
    power_lines = "\n".join(map(str, powers)) + "\n"
    signature = sha256(source + f"\n{length} {cap} {bound}\n{power_lines}".encode()).hexdigest()
    records = {}
    total = None
    with path.open("a+b") as journal:
        # The operating system releases this lock even if a worker is killed.
        if os.name == "nt":
            import msvcrt
            journal.seek(0)
            msvcrt.locking(journal.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(journal, fcntl.LOCK_EX | fcntl.LOCK_NB)
        journal.seek(0)
        if journal.read(1):
            journal.seek(0)
            if journal.readline() != (signature + "\n").encode():
                raise ValueError("journal belongs to a different source or problem")
            while True:
                offset = journal.tell()
                raw = journal.readline()
                if not raw:
                    break
                if not raw.endswith(b"\n"):
                    journal.truncate(offset)  # An interrupted last write.
                    break
                line = raw.decode()
                if line.startswith("jobs ") and total is None:
                    total = int(line.split()[1])
                    if total < 1:
                        raise ValueError("empty or invalid partition")
                    continue
                index, words = parse_job(line, length)
                if total is None or not 0 <= index < total or index in records:
                    raise ValueError("inconsistent job identifier")
                records[index] = words
        else:
            journal.write((signature + "\n").encode())
            journal.flush()
        if len(records) != total:
            header = f"{length} {cap} {threads} {bound}\n"
            skipped = str(len(records)) + "\n" + " ".join(map(str, records)) + "\n"
            # A file avoids pipe capacity limits for a long list of finished jobs.
            with tempfile.TemporaryFile(mode="w+") as request:
                request.write(header + power_lines + skipped)
                request.seek(0)
                with subprocess.Popen([exe, "--journal"], stdin=request,
                                      stdout=subprocess.PIPE, text=True) as proc:
                    if proc.stdout is None:
                        raise RuntimeError("missing worker output")
                    metadata = proc.stdout.readline()
                    tag, number = metadata.split()
                    if tag != "jobs" or (total is not None and int(number) != total):
                        raise ValueError("worker prefix count disagrees with journal")
                    if total is None:
                        total = int(number)
                        journal.write(metadata.encode())
                        journal.flush()
                    for line in proc.stdout:
                        index, words = parse_job(line, length)
                        if index in records or index >= total:
                            raise ValueError("duplicate or out-of-range completed job")
                        records[index] = words
                        journal.write(line.encode())
                        journal.flush()
                    if proc.wait():
                        raise RuntimeError("worker interrupted; completed jobs are saved")
        if len(records) != total:
            raise ArithmeticError("incomplete prefix coverage")
    words = [word for batch in records.values() for word in batch]
    if len(words) != len(set(words)):
        raise ArithmeticError("duplicate candidate")
    return sorted(words)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    parser.add_argument("cap", type=int)
    parser.add_argument("bits", type=int)
    parser.add_argument("journal", type=Path)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    if args.bits < 1:
        parser.error("threshold bits must be positive")
    with tempfile.TemporaryDirectory() as temp:
        exe = Path(temp)/"phase"
        phase.compile_search(exe)
        values = run(exe, args.length, args.cap, args.threads,
                     (phase.SCALE >> args.bits) + args.length,
                     phase.rounded_powers(), args.journal)
        for word in values:
            print("candidate", *word)
