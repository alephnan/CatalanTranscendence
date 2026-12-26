"""Source-build Mathlib and its dependencies inside the pinned offline sandbox."""

from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

OUT = Path("/out")
ROOTS, GRAPH = json.loads(Path("/index/libraries.json").read_text())
PARTS = (".olean", ".olean.server", ".olean.private", ".ir", ".ir.sig")
# Match the Lean options in the pinned mathlib/lakefile.lean and batteries/lakefile.toml.
OPTIONS = {
    "mathlib": [
        "-Dpp.unicode.fun=true", "-DautoImplicit=false", "-DmaxSynthPendingDepth=3",
        "-Dweak.linter.unreachableTactic=false", "-Dweak.linter.mathlibStandardSet=true",
        "-Dweak.linter.style.header=true", "-Dweak.linter.checkInitImports=true",
        "-Dweak.linter.allScriptsDocumented=true", "-Dweak.linter.pythonStyle=true",
        "-Dweak.linter.style.longFile=1500",
    ],
    "batteries": ["-Dlinter.missingDocs=true"],
}


def lib(pkg):
    return OUT / "packages" / pkg / ".lake/build/lib/lean"


def objects(mod):
    base = lib(ROOTS[mod.split(".")[0]])
    return [base / (mod.replace(".", "/") + end) for end in PARTS]


def digest(mod):
    h = hashlib.sha256()
    for f in objects(mod):
        h.update(hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()


def compile_module(mod):
    pkg = ROOTS[mod.split(".")[0]]
    src = Path("/ak/.lake/packages") / pkg
    obj = objects(mod)[0]
    obj.parent.mkdir(exist_ok=True, parents=True)
    # Supply Lake's package identifier. Imports still come from the original headers.
    setup = Path("/tmp", mod + ".setup.json")
    setup.write_text(json.dumps({"name": mod, "package": pkg, "isModule": False,
                                 "importArts": {}, "plugins": [], "dynlibs": [], "options": {}}))
    cmd = ["lean", "-j2", "-s65536", "--setup", setup, *OPTIONS.get(pkg, []),
           "-o", obj, mod.replace(".", "/") + ".lean"]
    t = time.monotonic()
    # Mathlib.Tactic.Says checks suggestions in CI. This affects generated
    # binder names in private proof objects, even for identical statements.
    env = dict(os.environ, CI="true") if pkg == "mathlib" else None
    p = subprocess.run(cmd, cwd=src, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode or b"declaration uses `sorry`" in p.stdout:
        raise SystemExit(f"Failure in {mod}\n{p.stdout.decode(errors='replace')[-3000:]}")
    return mod, digest(mod), round(time.monotonic() - t, 2)


def previous():
    # The only writable inputs on resume are checked before any compiler starts.
    allowed = {p for mod in GRAPH for p in objects(mod)}
    journal = OUT / "completed.jsonl"
    for p in OUT.rglob("*"):
        if p.is_symlink() or not (p.is_dir() or (p.is_file() and (p in allowed or p == journal))):
            raise SystemExit(f"Unexpected library artifact: {p}")
    saved = {}
    if journal.exists():
        for line in journal.read_text().splitlines(keepends=True):
            if line.endswith("\n"):  # A killed process may leave an unfinished final line.
                mod, key, _ = json.loads(line)
                if mod not in GRAPH or mod in saved or key != digest(mod):
                    raise SystemExit(f"Invalid library receipt for {mod}")
                saved[mod] = key
        with journal.open("r+b") as f:
            f.truncate(f.read().rfind(b"\n") + 1)
    for mod in saved:
        if not all(d in saved for d in GRAPH[mod]):
            raise SystemExit(f"Missing receipt for an import of {mod}")
    return saved


def build(jobs):
    start = time.monotonic()
    os.environ["LEAN_PATH"] = os.pathsep.join(str(lib(p)) for p in sorted(ROOTS.values()))
    saved = previous()
    todo = {m: [d for d in deps if d not in saved] for m, deps in GRAPH.items() if m not in saved}
    print(f"Validated {len(saved)} completed modules. Building {len(todo)}.", flush=True)
    priority = defaultdict(int)
    for m in reversed(list(TopologicalSorter(todo).static_order())):
        for d in todo[m]:
            priority[d] = max(priority[d], priority[m] + 1)
    order = TopologicalSorter(todo)
    order.prepare()
    ready, running, count = [], set(), len(saved)
    with (OUT / "completed.jsonl").open("a") as log, ThreadPoolExecutor(max_workers=jobs) as pool:
        while order.is_active():
            ready.extend(order.get_ready())
            ready.sort(key=priority.__getitem__)
            while ready and len(running) < jobs:
                running.add(pool.submit(compile_module, ready.pop()))
            done, running = wait(running, return_when=FIRST_COMPLETED)
            for future in done:
                mod, key, elapsed = future.result()
                print(json.dumps([mod, key, elapsed]), file=log, flush=True)
                order.done(mod)
                count += 1
                if count % 25 == 0 or count == len(GRAPH):
                    print(count, round(time.monotonic() - start, 1), mod, flush=True)
    if count != len(GRAPH):
        raise SystemExit(f"Built {count} of {len(GRAPH)}")


if __name__ == "__main__":
    build(int(sys.argv[1]))
