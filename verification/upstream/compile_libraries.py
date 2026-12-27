"""Source-build Mathlib and its dependencies inside the pinned offline sandbox."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time

sys.path.insert(0, "/tools")
from build_modules import build_modules, compile_file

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
    # Supply Lake's package identifier. Imports still come from the original headers.
    setup = Path("/tmp", mod + ".setup.json")
    setup.write_text(json.dumps({"name": mod, "package": pkg, "isModule": False,
                                 "importArts": {}, "plugins": [], "dynlibs": [], "options": {}}))
    t = time.monotonic()
    # Mathlib.Tactic.Says checks suggestions in CI. This affects generated
    # binder names in private proof objects, even for identical statements.
    env = dict(os.environ, CI="true") if pkg == "mathlib" else None
    options = ["--setup", setup, *OPTIONS.get(pkg, [])]
    compile_file(src, mod.replace(".", "/"), obj, options=options, env=env)
    return digest(mod), round(time.monotonic() - t, 2)


def overlay(old, new):
    """Expose existing imports read-only, keeping new module directories writable."""
    for p in old.iterdir():
        if p.name == "ir" and p.parent.name == "build":
            continue
        if not p.is_dir() and not p.name.endswith(PARTS):
            continue
        q = new / p.name
        if q.is_dir():
            overlay(p, q)
        else:
            q.symlink_to(p)


def seed_cache():
    """Copy just the checked release objects into a new, private build tree."""
    if any(OUT.iterdir()):
        raise SystemExit("Cache import needs an empty output directory")
    names = [line.split()[0] for line in Path("/cache-keys").read_text().splitlines()]
    if len(names) != len(set(names)) or not set(names).issubset(GRAPH):
        raise SystemExit("Cache module set differs from the source graph")
    with (OUT / "completed.jsonl").open("x") as log:
        for mod in sorted(names):
            parts = objects(mod)
            parts[0].parent.mkdir(parents=True, exist_ok=True)
            for target in parts:
                source = Path("/cache") / target.relative_to(OUT / "packages")
                if source.is_symlink() or not source.is_file():
                    raise SystemExit(f"Missing cache object: {source}")
                shutil.copyfile(source, target)
            print(json.dumps([mod, digest(mod), 0]), file=log)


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
    with (OUT / "completed.jsonl").open("a") as log:
        for count, (mod, (key, elapsed)) in enumerate(build_modules(todo, jobs, compile_module), len(saved) + 1):
            print(json.dumps([mod, key, elapsed]), file=log, flush=True)
            if count % 25 == 0 or count == len(GRAPH):
                print(count, round(time.monotonic() - start, 1), mod, flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--seed-cache"]:
        seed_cache()
    else:
        build(int(sys.argv[1]))
