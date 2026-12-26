"""Rebuild all library imports and the upstream proof without using a Mathlib cache."""

from collections import Counter
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path
import re
import tempfile

from proof_inputs import GIT_ENV, PINS, directory_digest, require, sandbox, sha, sources, tree_files

COMPILER = Path(__file__).with_name("compile_libraries.py")
PACK = "ak/.lake/packages"
ROOTS = {"Mathlib": "mathlib", "Plausible": "plausible", "LeanSearchClient": "LeanSearchClient",
         "ImportGraph": "importGraph", "ProofWidgets": "proofwidgets", "Aesop": "aesop",
         "Qq": "Qq", "Batteries": "batteries", "Cli": "Cli"}
CORE = {"Init", "Std", "Lean", "Lake"}
# All five include_str resources used by the selected modules are tracked by ProofWidgets.
RESOURCES = ["interactiveExpr", "filterDetails", "makeEditLink", "ofRpcMethod", "RefreshComponent"]
# Only used after compilation, for comparison with the 5 parts per module in the release.
REFERENCE = "39ec1f7e539f2dadbaeecd9822a3dcbc82109e3278274c71627856ef767c1a16"


def check_blob(path, blob):
    require(not path.is_symlink(), f"Source symlink: {path}")
    data = path.read_bytes()
    actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    require(actual == blob, f"Git blob mismatch for {path}")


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
    require(len(closure) == 4650, f"Unexpected library count {len(closure)}")
    list(TopologicalSorter(closure).static_order())
    print("Library sources", Counter(m.split(".")[0] for m in closure), flush=True)
    # The upstream compiler checks names in column one. Column two records Git blob IDs.
    (index / "hashes").write_text("".join(f"{m} {blobs[m]}\n" for m in sorted(closure)))
    (index / "graph.json").write_text(graph)
    (index / "libraries.json").write_text(json.dumps([ROOTS, closure], sort_keys=True))
    (index / "inputs.json").write_text(json.dumps({
        "runtime": PINS["runtime"], "compiler": sha(COMPILER), "resources": resources,
    }, sort_keys=True, indent=2) + "\n")


def rebuild(root, directory, jobs, *, resume=False):
    directory.mkdir(exist_ok=True)
    require(not directory.is_symlink(), "Unexpected link for source build")
    index, work, build = (directory / n for n in ("index", "libraries", "build"))
    if resume:
        require(index.is_dir() and not index.is_symlink() and not work.is_symlink()
                and not build.is_symlink(), "Expected a private source build to resume")
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            plan(root, Path(tmp))
            require(directory_digest(Path(tmp)) == directory_digest(index), "Source inputs changed")
    else:
        require(not any(directory.iterdir()), "Use --resume-source to check an existing source build")
        index.mkdir()
        plan(root, index)

    print("Source index:", *directory_digest(index), flush=True)
    sandbox(root, work, [(index, "/index"), (COMPILER, "/compile_libraries.py")], {},
            "python3", "-I", "-B", "/compile_libraries.py", str(jobs))
    packages = work / "packages"
    count, digest = directory_digest(packages)
    print("Library objects:", count, digest, "release match:", digest == REFERENCE, flush=True)
    require(count == 23250, "Missing or unexpected library files")
    require(digest == REFERENCE, "Library outputs do not match the pinned release")
    libs = [(packages, "/pkgs")]
    if not build.exists():
        # Publish upstream objects only after the unmodified #192 compiler succeeds.
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            target = Path(tmp) / "build"
            sandbox(root, target, libs + [(index, "/index")], {},
                    "python3", "-I", "-B", "/tools/compile.py", str(jobs))
            target.rename(build)
    return libs, libs + [(build, "/built")]
