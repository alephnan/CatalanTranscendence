"""Determine exactly which additional libraries and proof files are needed."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROOF = HERE.parent
sys.path.insert(0, str(PROOF))
sys.path.insert(0, str(PROOF / "upstream"))
from proof_inputs import (BASE_MODULES, FETCH_ENV, IMPORT, LEAN, LIBS,
                          PINS, check_blob, directory_digest, modules, require, sandbox, sha, tree_files)
from sourcebuild import ROOTS, PACK, CORE, LIBRARY_COUNT

APPROX_MODULES = modules("Approximation")
# Mathlib modules, OpenAI modules, digest of their combined source bytes.
SUPPLEMENT = (45, 166, "f023da8985398c7baa1c04e88a878e1144278b6634302f3834e9186c6864ac82")
WEAK = "OAI.NumberTheory.Approximation.Weak"
REL = "lean/" + WEAK.replace(".", "/") + ".lean"
WEAK_SUM = "a7095a92e56272e9835e9d6be61c8d2b40c3f0b76ae7ef5e23df2c49091eb74b"


def get_weak(work, target):
    """One more file from the same commit, outside the original sparse checkout."""
    env = dict(FETCH_ENV)
    env.pop("GIT_NO_LAZY_FETCH")
    ref = PINS["repositories"]["oai-old"]["commit"]
    data = subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", "-c", "credential.helper=",
                                    "-C", work / "oai-old", "show", f"{ref}:{REL}"], env=env)
    require(hashlib.sha256(data).hexdigest() == WEAK_SUM, "Unexpected weak approximation source")
    target.write_bytes(data)


def plan(work, base, out):
    out.mkdir()
    weak = out / "Weak.lean"
    get_weak(work, weak)
    proofs = {m.replace("/", ".") for m in json.loads((base / "index/graph.json").read_text())}
    libs = {line.split()[0] for line in (base / "index/hashes").read_text().splitlines()}
    require(len(proofs) == PINS["proof"]["modules"] and len(libs) == LIBRARY_COUNT,
            "Unexpected base graph")
    known = proofs | libs
    paths = {}
    actual = {}
    for prefix, pkg in ROOTS.items():
        directory = Path(PACK) / pkg
        for rel, blob in tree_files(work / directory).items():
            if rel.endswith(".lean") and rel.startswith(prefix + "/"):
                name = rel[:-5].replace("/", ".")
                paths[name] = "/" + str(directory / rel)
                actual[name] = (work / directory / rel, blob)
    for rel, blob in tree_files(work / "oai-old").items():
        if rel.endswith(".lean") and (rel.startswith("lean/OAI/NumberTheory/Transcendence/") or rel == REL):
            name = rel[5:-5].replace("/", ".")
            paths[name] = "/oai/" + rel if rel != REL else "/Weak.lean"
            actual[name] = (work / "oai-old" / rel if rel != REL else weak, blob)
    files = "".join(p + "\n" for p in paths.values())
    with (out / "headers").open("w+") as fp:
        sandbox(work, out / "scan", [(weak, "/Weak.lean")], dict(LEAN_PATH="/out"),
                "lean", "-j2", "--deps-json", "--stdin", input=files, text=True, stdout=fp)
        fp.seek(0)
        headers = dict(zip(paths, json.load(fp)["imports"], strict=True))
    roots = {n for mod in set(APPROX_MODULES) - set(BASE_MODULES)
             for n in IMPORT.findall((LEAN / (mod + ".lean")).read_text(encoding="utf-8"))
             if n.startswith(("OAI.", "Mathlib."))}
    todo, graph, h = list(roots - known), {}, hashlib.sha256()
    while todo:
        name = todo.pop()
        if name in graph:
            continue
        require(re.fullmatch(r"[a-zA-Z0-9_.']+", name) and name in headers, f"Unknown module {name}")
        record = headers[name]
        require(not record["errors"] and record["result"]["isModule"], f"Unexpected header {name}")
        check_blob(*actual[name])
        deps = {m["module"] for m in record["result"]["imports"] if m["module"].split(".")[0] not in CORE}
        graph[name] = sorted(deps - known)
        todo.extend(graph[name])
    for name in sorted(graph):
        h.update(name.encode() + b"\0" + bytes.fromhex(sha(actual[name][0])) + b"\0")
    added = {k: v for k, v in graph.items() if not k.startswith("OAI.")}
    extra = {k: v for k, v in graph.items() if k not in added}
    manifest = (len(added), len(extra), h.hexdigest())
    print("Supplementary inputs", *manifest, flush=True)
    require(manifest == SUPPLEMENT, "Unexpected additional imports")
    (out / "libraries.json").write_text(json.dumps([ROOTS, added], sort_keys=True))
    (out / "extra.json").write_text(json.dumps(extra, sort_keys=True))


def build(work, packages, upstream, index, out, jobs):
    mounts = [(packages, "/pkgs"), (upstream, "/built"), (index, "/index"),
              (index / "Weak.lean", "/supplement/" + REL[5:]), (HERE / "compile_extra.py", "/compile_extra.py")]
    sandbox(work, out, mounts, dict(LEAN_PATH=LIBS.replace("/pkgs/", "/out/packages/") + ":/out/proof"),
            "python3", "-I", "-B", "/compile_extra.py", str(jobs))
    print("Supplementary objects", *directory_digest(out), flush=True)
