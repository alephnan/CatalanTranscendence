"""Check the Dirichlet character and the original reduction from PR 190."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import resource
import sys
import tempfile

HERE = Path(__file__).resolve().parent
# Four library modules for the character alone. For both examples the digest
# covers 150 library modules, ten embedded resources and three PR 190 sources.
CHARACTER = (4, "ee53413b3813b3e41554407af4f465ae5b851ff02a6a7ebcf1e6d9d0026a0c2d")
ALL = (150, "8dd1a04c93b043c88789cc89232bff9d4c9fa89d1d12a31ac1665ae19fd5a975")


def index(work, base, out, character_only):
    from check import VELOCITY
    from proof_inputs import require, sandbox, sha, tree_files
    from sourcebuild import ROOTS, PACK, CORE

    known = {line.split()[0] for line in (base / "index/hashes").read_text().splitlines()}
    require(len(known) == 4650, "Expected the private work directory of a completed check")
    packages = work / PACK
    files = {}
    if not character_only:
        files = {f"CatalanVelocity/{m}.lean": VELOCITY / f"CatalanVelocity/{m}.lean"
                 for m in ("Derivation", "Dilogarithm", "Main")}
        resources = {
            "mathlib/widget/src/penrose": "commutative.dsl commutative.sty monoidal.dsl monoidal.sty square.sub triangle.sub",
            "proofwidgets/widget/js": "htmlDisplay.js htmlDisplayPanel.js penroseDisplay.js exprPresentation.js"}
        for folder, names in resources.items():
            for name in names.split():
                files[f"{folder}/{name}"] = packages / folder / name

    paths = {}
    for prefix in ("Mathlib", "Batteries", "ProofWidgets"):
        package = ROOTS[prefix]
        for rel in tree_files(packages / package):
            if rel.startswith(prefix + "/") and rel.endswith(".lean"):
                paths[rel[:-5].replace("/", ".")] = f"{package}/{rel}"
    inputs = "".join(f"/{PACK}/{rel}\n" for rel in paths.values())
    headers = out.with_name("headers.json")
    with headers.open("w+") as fp:
        sandbox(work, out.parent / "scan", [], dict(LEAN_PATH="/out"),
                "lean", "-j2", "--deps-json", "--stdin", input=inputs, text=True, stdout=fp)
        fp.seek(0)
        info = dict(zip(paths, json.load(fp)["imports"], strict=True))
    todo = ["Mathlib.NumberTheory.LegendreSymbol.ZModChar",
            "Mathlib.NumberTheory.DirichletCharacter.Basic"]
    if not character_only:
        todo.append("Mathlib.Tactic")
    graph = {}
    while todo:
        mod = todo.pop()
        if mod in graph:
            continue
        record = info[mod]
        require(not record["errors"] and record["result"]["isModule"], f"Bad import header {mod}")
        files[paths[mod]] = packages / paths[mod]
        imports = (m["module"] for m in record["result"]["imports"])
        graph[mod] = sorted({m for m in imports if m not in known and m.split(".")[0] not in CORE})
        todo.extend(graph[mod])
    h = hashlib.sha256()
    for rel, path in sorted(files.items()):
        require(not path.is_symlink(), f"Unexpected source symlink: {path}")
        h.update(rel.encode() + b"\0" + bytes.fromhex(sha(path)))
    require((len(graph), h.hexdigest()) == (CHARACTER if character_only else ALL),
            "Unexpected PR 190 or library sources")
    print("Example inputs:", len(files), h.hexdigest(), flush=True)
    out.write_text(json.dumps([ROOTS, graph], sort_keys=True))


def additional_libraries():
    """Inside the sandbox, merge new outputs with links to existing read-only packages."""
    sys.path.insert(0, "/")
    import compile_libraries as lib

    def link_existing(src, dst):
        for p in src.iterdir():
            child = dst / p.name
            if child.is_dir():
                link_existing(p, child)
            else:
                child.symlink_to(p)

    for m in lib.GRAPH:
        lib.objects(m)[0].parent.mkdir(parents=True, exist_ok=True)
    link_existing(Path("/pkgs"), lib.OUT / "packages")
    for i, m in enumerate(TopologicalSorter(lib.GRAPH).static_order(), 1):
        if any(p.is_symlink() for p in lib.objects(m)):
            raise SystemExit(f"Unexpected existing module {m}")
        lib.compile_module(m)
        if i % 10 == 0 or i == len(lib.GRAPH):
            print(i, m, flush=True)


def run(work, output, tmp, source, character_only):
    from check import VELOCITY
    from proof_inputs import LIBS, directory_digest, require, sandbox
    from sourcebuild import COMPILER

    solution = output / "solution"
    require(directory_digest(solution) == (
        7, "257e49b363ea320c808f6f84b3c15af364420de3c041bede9a5b7f62370644fb"),
        "Expected the complete fixed-loop solution")
    base = work / "source-build" if source else work
    packages = base / ("libraries/packages" if source else "cachebuilt/.lake/packages")
    graph = tmp / "libraries.json"
    index(work, base, graph, character_only)
    mounts = [(packages, "/pkgs")]
    sandbox(work, tmp / "added", mounts + [(graph, "/index/libraries.json"),
            (COMPILER, "/compile_libraries.py"), (Path(__file__).resolve(), "/examples.py")],
            dict(LEAN_PATH=LIBS.replace("/pkgs/", "/out/packages/")),
            "python3", "-I", "-B", "/examples.py", "--compile")
    mounts += [(tmp / "added", "/added"), (base / "build", "/built"), (solution, "/solution")]
    search = "/reader:/solution:/built:" + LIBS.replace("/pkgs/", "/added/packages/")
    names = ["Examples/BetaTwo", "Examples/Character"]
    if not character_only:
        mounts.append((solution / "CatalanVelocity/Dilogarithm.olean", "/reader/CatalanVelocity/Dilogarithm.olean"))
        names.extend(["CatalanVelocity/Derivation", "CatalanVelocity/Main", "Examples/Check190"])
    for name in names:
        src = (HERE.parent if name.startswith("Examples/") else VELOCITY) / (name + ".lean")
        print("Checking", name, flush=True)
        dest = tmp / name
        sandbox(work, dest, mounts + [(src, f"/src/{name}.lean")], dict(LEAN_PATH=search),
                "lean", "-j2", "-s65536", "-DautoImplicit=false", "-DwarningAsError=true",
                "-R", "/src", "-o", "/out/result.olean", f"/src/{name}.lean")
        mounts.append((dest / "result.olean", f"/reader/{name}.olean"))
    sandbox(work, tmp / "replay", mounts, dict(LEAN_PATH=search, LEAN_NUM_THREADS="1"),
            "leanchecker", "-v", *(n.replace("/", ".") for n in names))


if __name__ == "__main__":
    if sys.argv[1:] == ["--compile"]:
        additional_libraries()
    else:
        sys.path.insert(0, str(HERE.parent))
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("work", type=Path)
        parser.add_argument("output", type=Path)
        parser.add_argument("--from-source", action="store_true")
        parser.add_argument("--character-only", action="store_true",
                            help="omit the original PR 190 reduction and its extra imports")
        args = parser.parse_args()
        os.umask(0o077)
        low, high = resource.getrlimit(resource.RLIMIT_STACK)
        if low != resource.RLIM_INFINITY and low < 134217728:
            resource.setrlimit(resource.RLIMIT_STACK, (134217728, high))
        with tempfile.TemporaryDirectory(prefix="examples-", dir=args.work.resolve()) as directory:
            run(args.work.resolve(), args.output.resolve(), Path(directory), args.from_source,
                args.character_only)
