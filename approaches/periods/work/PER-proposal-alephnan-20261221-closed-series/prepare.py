"""Prepare pinned public sources and caches. Only git and curl contact the network."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
from proof_inputs import PINS, GIT_ENV, FETCH_ENV, SRCS, directory_digest, git, require, sandbox, sha, sources


def acquire(root):
    require(not any(root.iterdir()), "Preparation needs a new empty working directory")
    env = dict(FETCH_ENV)
    env.pop("GIT_NO_LAZY_FETCH")
    for key, source in PINS["repositories"].items():
        repo = root / key
        repo.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["git", "-c", "credential.helper=", "-c", "advice.detachedHead=false", "clone",
               "--quiet", "--no-tags", "--depth=1", "--revision=" + source["commit"]]
        if key == "oai-old":
            cmd += ["--no-checkout", "--filter=blob:none"]
        sp.run([*cmd, "https://github.com/" + source["repo"] + ".git", repo],
               check=True, env=env)
        require(git(repo, "rev-parse", "HEAD^{tree}") == source["tree"], "Unexpected Git tree")
        if key == "oai-old":
            sp.run(["git", "-C", repo, "sparse-checkout", "set", "lean/OAI/NumberTheory/Transcendence",
                    "lean/OAI/NumberTheory/Catalan"], check=True, env=env)
            sp.run(["git", "-C", repo, "checkout", "--detach", source["commit"]], check=True, env=env)
    sp.run(["curl", "-q", "--max-time", "600", "--retry", "2", "--proto", "=https",
            "--proto-redir", "=https", "-fsSL", "-o", root / "lean.tar.zst", PINS["lean"]["url"]],
           env=env, check=True)
    require(sha(root / "lean.tar.zst") == PINS["lean"]["sha256"], "Wrong Lean release")
    sp.run(["tar", "--zstd", "-xf", "lean.tar.zst", "--no-same-owner", "--no-same-permissions",
            "--exclude=*.a", "--exclude=*.ilean", "--exclude=*.c", "--exclude=*.o",
            "--exclude=*/share/*"], cwd=root, check=True)


def dependencies(root, existing, tmp):
    graph, imports = sources(root)
    require(directory_digest(root / "lean-4.34.1-linux")[1] == PINS["runtime"], "Wrong Lean runtime")
    (tmp / "math-roots").write_text("\n".join(imports) + "\n")
    sandbox(root, tmp, [], dict(LEAN_SRC_PATH=SRCS, LEAN_PATH="/out"), "/bin/bash", "-eu", "-c", """
cd /ak/.lake/packages/batteries
mkdir -p /out/Batteries/Tactic /out/Cache
lean -o /out/Batteries/Tactic/OpenPrivate.olean Batteries/Tactic/OpenPrivate.lean
cd /ak/.lake/packages/mathlib
for p in Cache/Lean Cache/IO Cache/Hashing; do lean -o /out/$p.olean $p.lean; done
lean --run /tools/Hashes.lean $(cat /out/math-roots) > /out/hashes
""")
    items = sorted((tmp / "hashes").read_text().splitlines())
    require(len(set(items)) == len(items) == 4650, "Unexpected Mathlib cache closure")
    conf, unpack = [], []
    cache = root / "cache"
    cache.mkdir(exist_ok=True)
    for entry in items:
        mod, file = entry.split()
        require(re.fullmatch(r"[0-9a-f]{16}\.ltar", file), "Malformed Mathlib key")
        conf += [f'url = "https://cache.mathlib.org/mathlib4-master/f/{file}"', f'output = "cache/{file}"']
        unpack.append({"file": "/cache/" + file,
                       "base": "/out/.lake/packages/mathlib" if mod.startswith("Mathlib.") else "/out"})
    if not existing:
        sp.run(["curl", "-q", "--config", "-", "--retry", "3", "--max-time", "45", "--parallel",
                "--parallel-max", "40", "--silent", "--show-error", "--fail", "--remove-on-error",
                "--proto", "=https", "--proto-redir", "=https", "--location"],
               cwd=root, env=FETCH_ENV, input="\n".join(conf) + "\n", text=True, check=True)
    record = "".join(sha(cache / x.split()[1]) + "  cache/" + x.split()[1] + "\n" for x in items)
    require(hashlib.sha256(record.encode()).hexdigest() == PINS["cache"], "Cache archive digest mismatch")
    (tmp / "cache.sha256").write_text(record)
    if not existing:
        (root / "cachebuilt/.lake/packages/mathlib").mkdir(parents=True)
        sandbox(root, root / "cachebuilt", [(cache, "/cache")], dict(RAYON_NUM_THREADS="4"),
                "leantar", "-x", "-j", "-", input=json.dumps(unpack), text=True)
    require(directory_digest(root / "cachebuilt")[1] == PINS["objects"], "Mathlib object digest mismatch")
    (tmp / "graph.json").write_text(graph)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--existing", action="store_true",
                        help="Recheck already downloaded sources, runtime and unpacked caches offline")
    args = parser.parse_args()
    os.umask(0o077)
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if not args.existing:
        acquire(work)
    index = work / "index"
    if args.existing and index.is_dir():
        # Recompute in a clean directory. Never overwrite the index under review.
        with tempfile.TemporaryDirectory(prefix="recheck-", dir=work) as name:
            fresh = Path(name)
            dependencies(work, True, fresh)
            for file in ("math-roots", "graph.json", "cache.sha256"):
                require((index / file).read_bytes() == (fresh / file).read_bytes(),
                        "Saved index mismatch in " + file)
            # Cache.Hashing enumerates a hash map, so compare the full sorted rows.
            require(sorted((index / "hashes").read_text().splitlines()) ==
                    sorted((fresh / "hashes").read_text().splitlines()),
                    "Saved index mismatch in hashes")
    else:
        index.mkdir()
        dependencies(work, args.existing, index)
    print("Verified Lean, source closure and 4650 Mathlib cache files.", flush=True)
