"""Build the exact proof graph with Lean only. Called inside the offline sandbox."""
import json
import os
from pathlib import Path
import sys
import time

sys.path.insert(0, "/tools")
from build_modules import build_modules, compile_file

out = Path("/out")
graph = json.loads(Path("/index/graph.json").read_text())
packages = sorted(Path("/pkgs").glob("*/.lake/build/lib/lean"))
available = {p.relative_to(b).as_posix()[:-6].replace("/", ".")
             for b in packages for p in b.rglob("*.olean")}
expected = {line.split()[0] for line in Path("/index/hashes").read_text().splitlines()}
# The historical replay has only its 4,650-module cache ledger. For the main
# proof, also match the full source graph checked by sourcebuild.plan.
libraries = Path("/index/libraries.json")
if libraries.is_file():
    if expected != set(json.loads(libraries.read_text())[1]):
        raise SystemExit("Inconsistent library index")
elif len(expected) != 4650:
    raise SystemExit("Unexpected historical library count")
if available != expected:
    raise SystemExit("Mathlib object path mismatch")
if list(Path("/pkgs").rglob("*.so")) or list(Path("/pkgs").rglob("*.lean")):
    raise SystemExit("Unexpected shared library or source in Mathlib cache")
if any(out.iterdir()):
    raise SystemExit("Proof build requires an empty output directory")
os.environ["LEAN_PATH"] = os.pathsep.join([str(out)] + [str(p) for p in packages])


def compile_module(name):
    obj = out / (name + ".olean")
    root = "/oai/lean" if name.startswith("OAI/") else "/ak"
    msg = compile_file(root, name, obj, log=out / (name + ".log"), timeout=480)
    if name == "upstream/WithOpenAI":
        print(msg, flush=True)


if __name__ == "__main__":
    start = time.monotonic()
    for count, (name, _) in enumerate(build_modules(graph, int(sys.argv[1]), compile_module), 1):
        print(count, round(time.monotonic() - start, 1), name, flush=True)
