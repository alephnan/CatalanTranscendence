"""Offline build of the additional modules needed for sharp approximation."""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, "/tools")
from build_modules import build_modules, compile_file
import compile_libraries as lib

WEAK = "OAI.NumberTheory.Approximation.Weak"
EXTRA = json.loads(Path("/index/extra.json").read_text())
GRAPH = dict(lib.GRAPH, **EXTRA)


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
        compile_file(cwd, file, obj)


def compile_all(jobs):
    if any(lib.OUT.iterdir()):
        raise SystemExit("Need an empty output directory")
    for name in lib.GRAPH:
        lib.objects(name)[0].parent.mkdir(parents=True, exist_ok=True)
    for name in EXTRA:
        (lib.OUT / "proof" / name.replace(".", "/")).parent.mkdir(parents=True, exist_ok=True)
    lib.overlay(Path("/pkgs"), lib.OUT / "packages")
    lib.overlay(Path("/built"), lib.OUT / "proof")
    start = time.monotonic()
    for count, (name, _) in enumerate(build_modules(GRAPH, jobs, build_one), 1):
        if count % 10 == 0 or count == len(GRAPH):
            print(count, round(time.monotonic() - start, 1), name, flush=True)


if __name__ == "__main__":
    compile_all(int(sys.argv[1]))
