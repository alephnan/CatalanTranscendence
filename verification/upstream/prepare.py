"""Prepare pinned public sources and caches. Only git and curl contact the network."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
from proof_inputs import LEAN, PINS, FETCH_ENV, SRCS, directory_digest, git, require, sandbox, sha, sources


def fetch_repo(root, key, *, lake=False):
    """Fetch one detached revision into a new directory, even on Git before clone --revision."""
    repo, spec = root / key, PINS["repositories"][key]
    repo.parent.mkdir(parents=True, exist_ok=True)
    require(not repo.exists() and not repo.is_symlink(), f"Refusing to overwrite {repo}")
    env = dict(FETCH_ENV)
    env.pop("GIT_NO_LAZY_FETCH")
    with tempfile.TemporaryDirectory(dir=repo.parent) as tmp:
        checkout = Path(tmp) / "checkout"

        def run(*args):
            sp.run(["git", "-c", "credential.helper=", "-c", "core.hooksPath=/dev/null",
                    "-C", checkout, *args], check=True, env=env)

        checkout.mkdir()
        run("init", "--quiet")
        run("remote", "add", "origin", "https://github.com/" + spec["repo"] + ".git")
        options = []
        if key == "oai-old":
            parts = ["Transcendence", "Catalan"]
            if lake:
                parts.append("Approximation")
            run("sparse-checkout", "set", "--cone", *("lean/OAI/NumberTheory/" + x for x in parts))
            options = ["--filter=blob:none"]
        run("fetch", "--quiet", "--no-tags", "--depth=1", *options, "origin", spec["commit"])
        require(git(checkout, "rev-parse", "FETCH_HEAD^{tree}") == spec["tree"], "Unexpected Git tree")
        run("checkout", "--quiet", "--detach", spec["commit"])
        checkout.rename(repo)


def prepare_lake():
    """Use the same two proof sources as the isolated replay, without running their Lake files."""
    root = LEAN.parent / ".lake/upstream"
    for key in ("ak", "oai-old"):
        if not (root / key).exists():
            print("Fetching", PINS["repositories"][key]["repo"], flush=True)
            fetch_repo(root, key, lake=True)
    sources(root, lake=True)
    require((root / "oai-old/lean/OAI/NumberTheory/Approximation/Weak.lean").is_file(),
            "Missing the supplementary weak approximation source")
    print("Proof inputs ready. Run lake build from the repository root.")


def acquire(root):
    require(not any(root.iterdir()), "Preparation needs a new empty working directory")
    for key in PINS["repositories"]:
        fetch_repo(root, key)
    sp.run(["curl", "-q", "--max-time", "600", "--retry", "2", "--proto", "=https",
            "--proto-redir", "=https", "-fsSL", "-o", root / "lean.tar.zst", PINS["lean"]["url"]],
           env=FETCH_ENV, check=True)
    require(sha(root / "lean.tar.zst") == PINS["lean"]["sha256"], "Wrong Lean release")
    sp.run(["tar", "--zstd", "-xf", "lean.tar.zst", "--no-same-owner", "--no-same-permissions",
            "--exclude=*.a", "--exclude=*.ilean", "--exclude=*.c", "--exclude=*.o",
            "--exclude=*/share/*"], cwd=root, check=True)


def dependencies(root, existing, tmp):
    # Use the original 4,650-module release for cache keys, including old work directories.
    # sourcebuild.plan independently checks the current proof and its additional imports.
    graph, imports = sources(root, historical=True)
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


def prepare_index(work, *, existing):
    """Publish a complete cache index or compare it with the one under review."""
    index = work / "index"
    with tempfile.TemporaryDirectory(prefix="prepare-", dir=work) as name:
        fresh = Path(name) / "index"
        fresh.mkdir()
        dependencies(work, existing, fresh)
        if not index.exists():
            fresh.rename(index)
            return
        for file in ("math-roots", "graph.json", "cache.sha256"):
            require((index / file).read_bytes() == (fresh / file).read_bytes(),
                    "Saved index mismatch in " + file)
        # Cache.Hashing enumerates a hash map, so compare the full sorted rows.
        require(sorted((index / "hashes").read_text().splitlines()) ==
                sorted((fresh / "hashes").read_text().splitlines()),
                "Saved index mismatch in hashes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, nargs="?", help="private directory for the isolated replay")
    parser.add_argument("--lake", action="store_true",
                        help="prepare the two proof repositories under .lake for local development")
    parser.add_argument("--existing", action="store_true",
                        help="Recheck already downloaded sources, runtime and unpacked caches offline")
    args = parser.parse_args()
    os.umask(0o077)
    if args.lake:
        require(not args.work and not args.existing, "Use --lake by itself")
        prepare_lake()
        raise SystemExit(0)
    require(args.work, "Supply a private directory or use --lake")
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if not args.existing:
        acquire(work)
    prepare_index(work, existing=args.existing)
    print("Verified Lean, source closure and 4650 Mathlib cache files.", flush=True)
