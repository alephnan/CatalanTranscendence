"""Check the examples, optionally also the archived PR 190 reduction."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VELOCITY = HERE.parent / "approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/lean"
# Four library modules for the character. With the PR 190 reduction the digest
# covers 150 library modules, ten embedded resources and three PR 190 sources.
CHARACTER = (4, "ee53413b3813b3e41554407af4f465ae5b851ff02a6a7ebcf1e6d9d0026a0c2d")
ALL = (150, "8dd1a04c93b043c88789cc89232bff9d4c9fa89d1d12a31ac1665ae19fd5a975")


def index(work, base, out, character_only):
    from proof_inputs import require, sandbox, sha, tree_files
    from sourcebuild import ROOTS, PACK, CORE, LIBRARY_COUNT

    known = {line.split()[0] for line in (base / "index/hashes").read_text().splitlines()}
    require(len(known) == LIBRARY_COUNT, "Expected the private work directory of a completed check")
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
    sys.path.insert(0, "/tools")
    import compile_libraries as lib

    for m in lib.GRAPH:
        lib.objects(m)[0].parent.mkdir(parents=True, exist_ok=True)
    lib.overlay(Path("/pkgs"), lib.OUT / "packages")
    for i, m in enumerate(TopologicalSorter(lib.GRAPH).static_order(), 1):
        if any(p.is_symlink() for p in lib.objects(m)):
            raise SystemExit(f"Unexpected existing module {m}")
        lib.compile_module(m)
        if i % 10 == 0 or i == len(lib.GRAPH):
            print(i, m, flush=True)


def run(work, output, tmp, character_only):
    from check import LEAN, LIBS, checked_inputs, compile_lean, sandbox

    base, packages = checked_inputs(work, output)
    solution = output / "solution"
    graph = tmp / "libraries.json"
    index(work, base, graph, character_only)
    mounts = [(packages, "/pkgs")]
    sandbox(work, tmp / "added", mounts + [(graph, "/index/libraries.json"),
            (Path(__file__).resolve(), "/examples.py")],
            dict(LEAN_PATH=LIBS.replace("/pkgs/", "/out/packages/")),
            "python3", "-I", "-B", "/examples.py", "--compile")
    mounts += [(tmp / "added", "/added"), (base / "build", "/built"), (solution, "/solution")]
    search = "/reader:/solution:/built:" + LIBS.replace("/pkgs/", "/added/packages/")
    names = ["Examples/BetaTwo", "Examples/Character", "Examples/Dirichlet",
             "Examples/FiniteSums", "Examples/NearFraction"]
    if not character_only:
        names.extend(["CatalanVelocity/Dilogarithm", "CatalanVelocity/Derivation",
                      "CatalanVelocity/Main", "Check190"])
    reader = tmp / "reader"
    reader.mkdir()
    mounts.append((reader, "/reader"))
    for name in names:
        if name == "Check190":
            src = HERE / "legacy/Check190.lean"
        else:
            src = (LEAN if name.startswith("Examples/") else VELOCITY) / (name + ".lean")
        compile_lean(work, reader, mounts, search, name, src=src)
    compile_lean(work, reader, mounts, search, "ExampleAudit", src=HERE / "ExampleAudit.lean")
    sandbox(work, tmp / "replay", mounts, dict(LEAN_PATH=search, LEAN_NUM_THREADS="1"),
            "leanchecker", "-v", *(n.replace("/", ".") for n in names))


if __name__ == "__main__":
    if sys.argv[1:] == ["--compile"]:
        additional_libraries()
    else:
        sys.path.insert(0, str(HERE / "upstream"))
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("work", type=Path)
        parser.add_argument("output", type=Path)
        parser.add_argument("--legacy", action="store_true",
                            help="include the original PR 190 reduction and its extra imports")
        args = parser.parse_args()
        from check import configure_process
        configure_process()
        with tempfile.TemporaryDirectory(prefix="examples-", dir=args.work.resolve()) as directory:
            run(args.work.resolve(), args.output.resolve(), Path(directory), not args.legacy)
