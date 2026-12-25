"""Public input pins and the offline Linux execution boundary for the two verifiers."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp

HERE = Path(__file__).resolve().parent
PINS = json.loads((HERE / "pins.json").read_text())
CHALLENGE = HERE.parent / "PER-proposal-alephnan-20261216-polylog-velocity/lean/Challenge/Closed.lean"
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


def sources(root):
    """Check pinned revisions and the actual, unnormalised bytes used for compilation."""
    for directory, spec in PINS["repositories"].items():
        repo = root / directory
        require(git(repo, "rev-parse", "HEAD", "HEAD^{tree}").splitlines() ==
                [spec["commit"], spec["tree"]], "Wrong Git revision or tree for " + directory)
        require(not git(repo, "status", "--porcelain", "--untracked-files=no"),
                "Modified tracked files in " + directory)
    require(sha(CHALLENGE) == PINS["challenge"], "Changed Mathlib-only challenge")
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

    trees = {k: tree_files(root / k) for k in ("ak", "oai-old", "checker", "ak/.lake/packages/batteries")}

    def read(repo, file):
        path = root / repo / file
        require(not path.is_symlink(), "Source symlink " + file)
        data = path.read_bytes()
        key = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(trees[repo].get(file) == key, "Git blob mismatch for " + file)
        return data.decode("utf-8")

    for name in (HERE / "l4lmodules").read_text().splitlines():
        key = "ak/.lake/packages/batteries" if name.startswith("Batteries.") else "checker"
        read(key, name.replace(".", "/") + ".lean")
    todo = ["upstream/WithOpenAI"]
    graph, oai, math = {}, {}, set()
    pattern = re.compile(r"^[ \t]*(?:(?:public|private|meta)[ \t]+)*import[ \t]+"
                         r"(?:all[ \t]+)?([\w.]+)", re.M)
    while todo:
        mod = todo.pop()
        if mod in graph:
            continue
        file = mod + ".lean"
        if mod.startswith("OAI/"):
            body = read("oai-old", "lean/" + file)
            oai[file] = body.rstrip("\n")
            if file in trees["ak"]:
                require(read("ak", file).rstrip("\n") == oai[file], "Vendored mismatch in " + file)
        else:
            body = read("ak", file)
        names = pattern.findall(body)
        graph[mod] = [n.replace(".", "/") for n in names
                      if n.split(".")[0] in ("OAI", "Catalan", "upstream")]
        math.update(n for n in names if n.startswith("Mathlib."))
        todo.extend(graph[mod])
    digest = hashlib.sha256()
    for file, text in sorted(oai.items()):
        digest.update(f"{file}\0{text}\0".encode())
    require(len(graph) == 732 and len(oai) == 705 and digest.hexdigest() == PINS["openai"],
            "Unexpected proof closure")
    graph_json = json.dumps(graph, sort_keys=True)
    require(hashlib.sha256(graph_json.encode()).hexdigest() == PINS["graph"], "Changed import graph")
    print("Source trees and blobs match. 705 OpenAI modules and 27 proof modules.", flush=True)
    return graph_json, sorted(math)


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


def directory_digest(base):
    """Bind relative paths and bytes, including split olean parts and any symlinks."""
    digest = hashlib.sha256()
    count = 0
    for p in sorted(base.rglob("*")):
        if p.is_symlink():
            part = b"link:" + os.readlink(p).encode()
        elif p.is_file():
            part = bytes.fromhex(sha(p))
        else:
            continue
        digest.update(p.relative_to(base).as_posix().encode() + b"\0" + part + b"\0")
        count += 1
    return count, digest.hexdigest()
