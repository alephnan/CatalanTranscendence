"""Offline build of the additional modules needed for sharp approximation."""
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from graphlib import TopologicalSorter
import json
from pathlib import Path
import subprocess
import sys
import time

sys.path.insert(0, "/")
import compile_libraries as lib

WEAK = "OAI.NumberTheory.Approximation.Weak"
EXTRA = json.loads(Path("/index/extra.json").read_text())
GRAPH = dict(lib.GRAPH, **EXTRA)


def overlay(old, new):
    """Fill in the missing subtrees with links to read-only imports in the sandbox."""
    for p in old.iterdir():
        # The cache also contains C files, hashes, traces and editor data.
        # Both layouts must expose the same set of links for the object digest.
        if p.name == "ir" and p.parent.name == "build":
            continue
        if not p.is_dir() and not p.name.endswith(lib.PARTS):
            continue
        q = new / p.name
        if q.is_dir():
            overlay(p, q)
        else:
            q.symlink_to(p)


def build_one(name):
    if name in lib.GRAPH:
        if any(p.is_symlink() for p in lib.objects(name)):
            raise SystemExit(f"Library name collision: {name}")
        lib.compile_module(name)
    else:
        file = name.replace(".", "/")
        obj = lib.OUT / "proof" / (file + ".olean")
        if obj.is_symlink():
            raise SystemExit(f"Proof name collision: {name}")
        cwd = "/supplement" if name == WEAK else "/oai/lean"
        cmd = ["lean", "-j2", "-s65536", "-o", obj, file + ".lean"]
        p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        msg = p.stdout.decode(errors="replace")
        if p.returncode or not obj.is_file() or "sorryAx" in msg or "declaration uses" in msg and "sorry" in msg:
            raise SystemExit(f"Failure in {name}\n{msg[-2000:]}")
    return name


def compile_all(jobs):
    if any(lib.OUT.iterdir()):
        raise SystemExit("Need an empty output directory")
    for name in lib.GRAPH:
        lib.objects(name)[0].parent.mkdir(parents=True, exist_ok=True)
    for name in EXTRA:
        (lib.OUT / "proof" / name.replace(".", "/")).parent.mkdir(parents=True, exist_ok=True)
    overlay(Path("/pkgs"), lib.OUT / "packages")
    overlay(Path("/built"), lib.OUT / "proof")
    order = TopologicalSorter(GRAPH)
    order.prepare()
    ready, running = [], set()
    start, count = time.monotonic(), 0
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        while order.is_active():
            ready.extend(order.get_ready())
            while ready and len(running) < jobs:
                running.add(pool.submit(build_one, ready.pop()))
            done, running = wait(running, return_when=FIRST_COMPLETED)
            for future in done:
                name = future.result()
                count += 1
                order.done(name)
                if count % 10 == 0 or count == len(GRAPH):
                    print(count, round(time.monotonic() - start, 1), name, flush=True)


if __name__ == "__main__":
    compile_all(int(sys.argv[1]))
