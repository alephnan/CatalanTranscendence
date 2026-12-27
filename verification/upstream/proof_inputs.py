"""Public input pins and the offline Linux execution boundary for the proof replays."""
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp

HERE = Path(__file__).resolve().parent
PINS = json.loads((HERE / "pins.json").read_text())
LEAN = HERE.parents[1] / "lean"
IMPORT = re.compile(r"^[ \t]*(?:(?:public|private|meta)[ \t]+)*import[ \t]+"
                    r"(?:all[ \t]+)?([\w.]+)", re.M)
EXTERNAL = {"OAI", "Catalan", "upstream"}
PACKAGES = [p.rsplit("/", 1)[1] for p in PINS["repositories"] if p.startswith("ak/.lake/packages/")]
LIBS = ":".join("/pkgs/" + p + "/.lake/build/lib/lean" for p in PACKAGES)
SRCS = ":".join("/ak/.lake/packages/" + p for p in PACKAGES)
GIT_ENV = dict(PATH=os.environ["PATH"], HOME="/nonexistent", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="/bin/false",
               GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1")

# Only the public download utilities inherit transport settings. The proof sandbox never does.
FETCH_ENV = dict(GIT_ENV)
for _key in ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "NO_PROXY", "no_proxy",
             "CURL_CA_BUNDLE", "GIT_SSL_CAINFO", "SSL_CERT_FILE"):
    if _key in os.environ:
        FETCH_ENV[_key] = os.environ[_key]


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def git(repo, *args):
    return sp.check_output(["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
                            "-C", repo, *args], text=True, env=GIT_ENV).strip()


def tree_files(root):
    tree = git(root, "ls-tree", "-r", "HEAD")
    return {line.split("\t", 1)[1]: line.split()[2] for line in tree.splitlines()}


def modules(*targets):
    """Topological order of local source files, shared by the isolated builds and Comparator."""
    graph, todo = {}, list(targets)
    while todo:
        name = todo.pop()
        if name in graph:
            continue
        body = (LEAN / (name + ".lean")).read_text(encoding="utf-8")
        graph[name] = [n.replace(".", "/") for n in IMPORT.findall(body)
                       if n.split(".")[0] not in EXTERNAL | {"Mathlib"}]
        todo.extend(graph[name])
    return tuple(TopologicalSorter(graph).static_order())


BASE_MODULES = modules("CatalanTranscendence")
MAIN_MODULES = modules("CatalanTranscendence", "WeightTwo")


def check_repo(repo, key):
    spec = PINS["repositories"][key]
    require(git(repo, "rev-parse", "HEAD", "HEAD^{tree}").splitlines() ==
            [spec["commit"], spec["tree"]], "Wrong Git revision or tree for " + key)
    require(not git(repo, "status", "--porcelain", "--untracked-files=no"),
            "Modified tracked files in " + key)


def sources(root, *, historical=False, lake=False):
    """Check pinned revisions and the actual, unnormalised bytes used for compilation."""
    repos = ("ak", "oai-old") if lake else PINS["repositories"]
    for directory in repos:
        check_repo(root / directory, directory)
    if not lake:
        check_libraries(root)
    trees = {k: tree_files(root / k) for k in ("ak", "oai-old")}
    pins = PINS["historical" if historical else "proof"]
    # Keep the strict verifier's reference library set comparable to the original
    # release. Lake only builds the imports the selected target actually needs.
    math = set() if historical else set(PINS["reference_mathlib_roots"])
    if historical:
        todo = ["upstream/WithOpenAI"]
    else:
        imports = {n for name in MAIN_MODULES
                   for n in IMPORT.findall((LEAN / (name + ".lean")).read_text(encoding="utf-8"))}
        math.update(n for n in imports if n.startswith("Mathlib."))
        todo = [n.replace(".", "/") for n in imports if n.split(".")[0] in EXTERNAL]
    graph, oai = {}, {}
    while todo:
        mod = todo.pop()
        if mod in graph:
            continue
        file = mod + ".lean"
        if mod.startswith("OAI/"):
            body = read_blob(root, trees, "oai-old", "lean/" + file)
            oai[file] = body.rstrip("\n")
            if file in trees["ak"]:
                require(read_blob(root, trees, "ak", file).rstrip("\n") == oai[file], "Vendored mismatch in " + file)
        else:
            body = read_blob(root, trees, "ak", file)
        names = IMPORT.findall(body)
        graph[mod] = [n.replace(".", "/") for n in names
                      if n.split(".")[0] in EXTERNAL]
        math.update(n for n in names if n.startswith("Mathlib."))
        todo.extend(graph[mod])
    digest = hashlib.sha256()
    for file, text in sorted(oai.items()):
        digest.update(f"{file}\0{text}\0".encode())
    graph_json = json.dumps(graph, sort_keys=True)
    actual = {
        "modules": len(graph),
        "openai_modules": len(oai),
        "graph": hashlib.sha256(graph_json.encode()).hexdigest(),
        "openai": digest.hexdigest(),
    }
    require(all(pins[key] == value for key, value in actual.items()),
            "Unexpected proof imports. Check the source changes against pins.json.\n" +
            json.dumps(actual, indent=2))
    print(f"Source trees and blobs match. {len(oai)} OpenAI modules and "
          f"{len(graph) - len(oai)} Karthigeyan modules.", flush=True)
    return graph_json, sorted(math)


def check_blob(path, expected):
    """Verify the exact bytes of a regular Git source before the compiler sees it."""
    require(not path.is_symlink() and path.is_file(), f"Missing source or symlink: {path}")
    data = path.read_bytes()
    key = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    require(key == expected, f"Git blob mismatch for {path}")
    return data


def read_blob(root, trees, repo, file):
    return check_blob(root / repo / file, trees[repo].get(file)).decode("utf-8")


def check_libraries(root):
    require(sha(HERE / "l4lmodules") == PINS["lean4lean_modules"], "Changed checker module list")
    for directory in ("ak", "oai-old/lean", "ak/.lake/packages/mathlib"):
        require((root / directory / "lean-toolchain").read_text().strip() ==
                "leanprover/lean4:v" + PINS["lean"]["version"], "Wrong toolchain in " + directory)
    for directory in ("ak", "oai-old/lean", "ak/.lake/packages/mathlib", "checker"):
        entries = json.loads((root / directory / "lake-manifest.json").read_text())["packages"]
        locked = {x["name"]: x["rev"] for x in entries}
        names = (PACKAGES if directory == "ak" else ["batteries"] if directory == "checker"
                 else ["mathlib"] if directory == "oai-old/lean" else PACKAGES[1:])
        for name in names:
            require(locked[name] == PINS["repositories"]["ak/.lake/packages/" + name]["commit"],
                    f"Dependency mismatch for {name} in {directory}")

    trees = {k: tree_files(root / k) for k in ("checker", "ak/.lake/packages/batteries")}
    for name in (HERE / "l4lmodules").read_text().splitlines():
        key = "ak/.lake/packages/batteries" if name.startswith("Batteries.") else "checker"
        read_blob(root, trees, key, name.replace(".", "/") + ".lean")


def sandbox(root, out, mounts, variables, *cmd, **kwargs):
    """Only the selected output directory is writable. Drop credentials and deny network syscalls."""
    out.mkdir(exist_ok=True, parents=True)
    base = [(root / "lean-4.34.1-linux", "/lean"), (root / "ak", "/ak"),
            (root / "oai-old", "/oai"), (HERE, "/tools")]
    env = dict(PATH="/lean/bin:/usr/bin:/bin", LD_LIBRARY_PATH="/lean/lib/lean:/lean/lib",
               LEAN_SYSROOT="/lean", HOME="/tmp", LC_ALL="C.UTF-8", LEAN_NUM_THREADS="2",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
    env.update(variables)
    opts = ["bwrap", "--clearenv", "--die-with-parent", "--unshare-pid", "--proc", "/proc",
            "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib",
            "/lib", "--symlink", "usr/lib64", "/lib64", "--dev", "/dev", "--tmpfs", "/tmp"]
    for path, dest in base + mounts:
        opts.extend(["--ro-bind", str(path), dest])
    opts.extend(["--bind", str(out), "/out", "--chdir", "/ak"])
    for k, v in env.items():
        opts.extend(["--setenv", k, v])
    sp.run([*opts, "/usr/bin/python3", "-I", "-B", "/tools/netblock.py", *cmd],
           check=True, env={"PATH": "/usr/bin:/bin"}, **kwargs)


def directory_digest(base, *, files=None):
    """Bind relative paths and bytes, including split olean parts and any symlinks."""
    digest = hashlib.sha256()
    count = 0
    for p in sorted(base.rglob("*") if files is None else files):
        if p.is_symlink():
            part = b"link:" + os.readlink(p).encode()
        elif p.is_file():
            part = bytes.fromhex(sha(p))
        elif p.is_dir():
            continue
        else:
            raise SystemExit(f"Unexpected file type in manifest: {p}")
        digest.update(p.relative_to(base).as_posix().encode() + b"\0" + part + b"\0")
        count += 1
    return count, digest.hexdigest()


def check_upstream(build, graph, manifest):
    """Verify the module set and every object part, excluding compiler logs."""
    require(build.is_dir() and not build.is_symlink(), f"Expected a completed build at {build}")
    modules, digest, count = set(), hashlib.sha256(), 0
    for path in sorted(build.rglob("*")):
        require(not path.is_symlink(), f"Unexpected symlink: {path}")
        if path.is_dir():
            continue
        require(path.is_file(), f"Unexpected compiler artifact: {path}")
        if path.suffix == ".log":
            continue
        rel = path.relative_to(build).as_posix()
        if path.suffix == ".olean":
            modules.add(rel[:-6])
        digest.update(rel.encode() + b"\0" + bytes.fromhex(sha(path)) + b"\0")
        count += 1
    require(modules == graph and (count, digest.hexdigest()) == manifest,
            f"Upstream object mismatch: {len(modules)} modules, {count} files, {digest.hexdigest()}")
    print(f"Verified {len(modules)} modules, {count} files, {digest.hexdigest()}", flush=True)


def check_cache(root):
    """Check the original release cache before using it to populate a source build."""
    require(sha(root / "index/graph.json") == PINS["historical"]["graph"], "Wrong cache index")
    require(sha(root / "index/cache.sha256") == PINS["cache"], "Wrong cache ledger")
    require(directory_digest(root / "cachebuilt")[1] == PINS["objects"], "Wrong Mathlib cache bytes")
