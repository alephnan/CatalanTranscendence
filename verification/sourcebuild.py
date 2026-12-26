"""Build the libraries and upstream proof, optionally starting from a verified release cache."""

from collections import Counter
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re
import tempfile

from proof_inputs import (GIT_ENV, PINS, check_blob, check_cache, directory_digest, require,
                          sandbox, sha, sources, tree_files)

TOOLS = Path(__file__).with_name("upstream")
PACK = "ak/.lake/packages"
ROOTS = {"Mathlib": "mathlib", "Plausible": "plausible", "LeanSearchClient": "LeanSearchClient",
         "ImportGraph": "importGraph", "ProofWidgets": "proofwidgets", "Aesop": "aesop",
         "Qq": "Qq", "Batteries": "batteries", "Cli": "Cli"}
CORE = {"Init", "Std", "Lean", "Lake"}
# All five include_str resources used by the selected modules are tracked by ProofWidgets.
RESOURCES = ["interactiveExpr", "filterDetails", "makeEditLink", "ofRpcMethod", "RefreshComponent"]
# The original release and the three Mathlib modules used only by the current proof.
EXTENSIONS = (
    "Mathlib.Algebra.Polynomial.SumIteratedDerivative",
    "Mathlib.Analysis.Complex.IsIntegral",
    "Mathlib.NumberTheory.Transcendental.Lindemann.AnalyticalPart",
)
LIBRARY_COUNT = 4650 + len(EXTENSIONS)
REFERENCE = (23250, "39ec1f7e539f2dadbaeecd9822a3dcbc82109e3278274c71627856ef767c1a16")
EXTENSION_OBJECTS = (5 * len(EXTENSIONS), "e8222e8767d9f5a2e68765c923cda45a3e4839ca76039a416099bec722ed1850")


def plan(root, index):
    GIT_ENV["GIT_OPTIONAL_LOCKS"] = "0"
    graph, roots = sources(root)
    require(directory_digest(root / "lean-4.34.1-linux")[1] == PINS["runtime"],
            "Lean toolchain mismatch")
    pkgs = root / PACK
    blobs, paths, resources = {}, {}, {}
    for prefix, pkg in ROOTS.items():
        tree = tree_files(pkgs / pkg)
        for rel, blob in tree.items():
            if rel.endswith(".lean") and (rel == prefix + ".lean" or rel.startswith(prefix + "/")):
                mod = rel[:-5].replace("/", ".")
                paths[mod] = f"/{PACK}/{pkg}/{rel}"
                blobs[mod] = blob
        if pkg == "proofwidgets":
            for name in RESOURCES:
                rel = f"widget/js/{name}.js"
                check_blob(pkgs / pkg / rel, tree[rel])
                resources[f"{pkg}/{rel}"] = sha(pkgs / pkg / rel)

    # Parse the original source headers with Lean's Lake parser. This loads no library objects.
    args = "\n".join(paths.values()) + "\n"
    with tempfile.TemporaryDirectory(dir=index) as tmp:
        with (Path(tmp) / "headers.json").open("w+") as f:
            sandbox(root, Path(tmp), [], {"LEAN_PATH": "/out"}, "lean", "--deps-json", "--stdin",
                    input=args, text=True, stdout=f)
            f.seek(0)
            headers = dict(zip(paths, json.load(f)["imports"], strict=True))
    todo, closure = list(roots), {}
    while todo:
        mod = todo.pop()
        if mod in closure:
            continue
        require(re.fullmatch(r"[a-zA-Z0-9_.']+", mod) and mod in paths, f"Unknown module {mod}")
        record = headers[mod]
        require(not record["errors"] and record["result"]["isModule"], f"Bad header: {mod}")
        check_blob(root / paths[mod][1:], blobs[mod])
        imports = sorted({x["module"] for x in record["result"]["imports"]
                          if x["module"].split(".", 1)[0] not in CORE})
        closure[mod] = imports
        todo.extend(imports)
    require(len(closure) == LIBRARY_COUNT and set(EXTENSIONS).issubset(closure),
            f"Unexpected library set ({len(closure)} modules)")
    list(TopologicalSorter(closure).static_order())
    print("Library sources", Counter(m.split(".")[0] for m in closure), flush=True)
    # The upstream compiler checks names in column one. Column two records Git blob IDs.
    (index / "hashes").write_text("".join(f"{m} {blobs[m]}\n" for m in sorted(closure)))
    (index / "graph.json").write_text(graph)
    (index / "libraries.json").write_text(json.dumps([ROOTS, closure], sort_keys=True))
    compilers = ["compile_libraries.py", "compile.py", "build_modules.py"]
    (index / "inputs.json").write_text(json.dumps({
        "runtime": PINS["runtime"], "compilers": {f: sha(TOOLS / f) for f in compilers}, "resources": resources,
    }, sort_keys=True, indent=2) + "\n")


def check_index(root, index):
    with tempfile.TemporaryDirectory(dir=index.parent) as tmp:
        plan(root, Path(tmp))
        require(directory_digest(Path(tmp)) == directory_digest(index), "Source inputs changed")


def check_packages(packages):
    """Check the release and additional objects separately in either build mode."""
    prefixes = tuple("mathlib/.lake/build/lib/lean/" + m.replace(".", "/") + "." for m in EXTENSIONS)
    release, extra = [], []
    for path in packages.rglob("*"):
        relative = path.relative_to(packages).as_posix()
        (extra if relative.startswith(prefixes) else release).append(path)
    for label, files, expected in (("Release", release, REFERENCE), ("Additional", extra, EXTENSION_OBJECTS)):
        manifest = directory_digest(packages, files=files)
        print(label, "library objects:", *manifest, flush=True)
        require(manifest == expected, f"{label} library objects differ from the pinned manifest")


def seed_cache(root, work, mounts):
    check_cache(root)
    cache = [(root / "cachebuilt/.lake/packages", "/cache"), (root / "index/hashes", "/cache-keys")]
    with tempfile.TemporaryDirectory(dir=work.parent) as tmp:
        seed = Path(tmp) / "libraries"
        sandbox(root, seed, mounts + cache, {},
                "python3", "-I", "-B", "/tools/compile_libraries.py", "--seed-cache")
        require(directory_digest(seed / "packages") == REFERENCE, "Unexpected cache object parts")
        seed.rename(work)


def rebuild(root, directory, jobs, *, resume=False, cache=False):
    directory.mkdir(exist_ok=True)
    require(not directory.is_symlink(), "Unexpected link for source build")
    index, work, build = (directory / n for n in ("index", "libraries", "build"))
    outputs = (index, work, build)
    require(not any(p.is_symlink() for p in outputs), "Unexpected link in source build")
    if resume and any(p.exists() for p in outputs):
        require(index.is_dir(), "Cannot reuse build outputs without a source index")
        check_index(root, index)
    else:
        require(resume or not any(directory.iterdir()), "Use --resume to check an existing build")
        # An interrupted plan must never leave a partial index at its final path.
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            staged = Path(tmp) / "index"
            staged.mkdir()
            plan(root, staged)
            staged.rename(index)

    print("Source index:", *directory_digest(index), flush=True)
    tools = [(index, "/index")]
    if cache or (resume and not work.exists() and (root / "cachebuilt").is_dir()):
        seed_cache(root, work, tools)
    sandbox(root, work, tools, {}, "python3", "-I", "-B", "/tools/compile_libraries.py", str(jobs))
    packages = work / "packages"
    check_packages(packages)
    libs = [(packages, "/pkgs")]
    if not build.exists():
        # Publish upstream objects only after the isolated compiler succeeds.
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            target = Path(tmp) / "build"
            sandbox(root, target, libs + tools, {},
                    "python3", "-I", "-B", "/tools/compile.py", str(jobs))
            target.rename(build)
    return libs, libs + [(build, "/built")]
