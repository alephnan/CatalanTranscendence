"""Export the eleven named theorem and specification pairs, then check the export with nanoda."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import time

TARGETS = [
    "catalan_transcendental", "catalan_hasSum", "catalan_aeval_ne_zero",
    "catalan_transcendental_over_qbar_pi", "catalan_sub_rat_mul_pi_sq_transcendental",
    "catalan_sub_rat_mul_pi_sq_irrational", "pi_transcendental",
    "pi_catalan_algebraicIndependent", "pi_catalan_algebraicIndependent_over_qbar",
    "one_pi_sq_catalan_linearIndependent", "weight_two_at_i",
]
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
META = {
    "format": {"version": "3.1.0"},
    "exporter": {"name": "lean4export", "version": "3.1.0"},
    "lean": {"version": "4.34.1", "githash": "5045d0056413266e57c625dcd7c365b10e377c52"},
}


def require(condition, why):
    if not condition:
        raise SystemExit(why)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def encode(kind, name):
    """The same JSON encoding of a declaration kind and structural name as Audit.lean."""
    return json.dumps([kind, name], separators=(",", ":"), ensure_ascii=False).encode() + b"\n"


def compare_manifest(manifest, declarations, targets):
    """Match the complete declaration lists, accounting for the specification wrappers."""
    wrappers = {encode("thm", ("Expected", t.split(".")[-1])) for t in targets}
    require(wrappers <= declarations, "Specification wrappers missing from export")
    replayed = b"".join(sorted(declarations - wrappers))
    require(manifest.read_bytes() == replayed, "Rust export differs from the two replay manifests")
    print(f"Verified {len(declarations) - len(wrappers)} names and kinds plus {len(wrappers)} wrappers",
          flush=True)
    return hashlib.sha256(replayed).hexdigest()


def inspect(path, targets):
    """Check names structurally and compare IDs in a single interned expression table."""
    names = [()]
    theorems = {tuple(s.split(".")): s for s in targets}
    specs = {("Expected", name[-1]): s for name, s in theorems.items()}
    types, wrappers, axioms = {}, {}, set()
    declared = {}

    def record(kind, declaration):
        name = names[declaration["name"]]
        require(name not in declared, f"Duplicate declaration {name}")
        declared[name] = kind
        return name

    with path.open("rb") as f:
        require(json.loads(next(f)) == {"meta": META}, "Unexpected export metadata")
        for line in f:
            # The pinned exporter prints compact JSON with sorted keys.
            if line.startswith(b'{"in":'):
                obj = json.loads(line)
                require(obj["in"] == len(names), "Out-of-order name")
                item = obj["str"] if "str" in obj else obj["num"]
                suffix = item["str"] if "str" in item else item["i"]
                names.append(names[item["pre"]] + (suffix,))
            elif line.startswith(b'{"thm":'):
                d = json.loads(line)["thm"]
                name = record("thm", d)
                if name in theorems or name in specs:
                    require(not d["levelParams"] and type(d["value"]) is int, f"Invalid theorem {name}")
                    if name in theorems:
                        types[theorems[name]] = d["type"]
                    else:
                        wrappers[specs[name]] = d["type"]
            elif line.startswith(b'{"axiom":'):
                ax = json.loads(line)["axiom"]
                name = record("axiom", ax)
                require(not ax["isUnsafe"] and name not in axioms, f"Bad axiom {name}")
                axioms.add(name)
            elif line.startswith(b'{"inductive":'):
                block = json.loads(line)["inductive"]
                for kind in ("types", "ctors", "recs"):
                    for item in block[kind]:
                        record(kind, item)
            elif line.startswith((b'{"def":', b'{"opaque":', b'{"quot":')):
                for kind, item in json.loads(line).items():
                    record(kind, item)
    require(set(types) == set(wrappers) == set(targets), "Missing theorem or specification")
    require(axioms == {tuple(s.split(".")) for s in AXIOMS}, f"Unexpected axiom set {axioms}")

    # Each isolated statement has type T → True. Keep only those binder records.
    ids = set(wrappers.values())
    binders, truth = {}, None
    true_prefix = b'{"const":{"name":' + str(names.index(("True",))).encode() + b',"us":[]},'
    with path.open("rb") as f:
        for line in f:
            if line.startswith(true_prefix):
                truth = json.loads(line)["ie"]
            elif line.startswith(b'{"forallE":'):
                idx = int(line.rsplit(b":", 1)[1].split(b"}", 1)[0])
                if idx in ids:
                    obj = json.loads(line)
                    binders[obj["ie"]] = obj["forallE"]
    require(truth is not None and set(binders) == ids, "Missing specification arrow or True")
    for target in targets:
        arrow = binders[wrappers[target]]
        require(arrow["body"] == truth and arrow["type"] == types[target], f"Wrong statement for {target}")
    return {encode(kind, name) for name, kind in declared.items()}, types


def config(targets, jobs):
    return {
        "export_file_path": "proof.ndjson",
        "num_threads": jobs, "stack_size_bytes": 134217728,
        "permitted_axioms": AXIOMS, "unpermitted_axiom_hard_error": True,
        "unsafe_permit_all_axioms": False,
        "nat_extension": True, "string_extension": True,
        "pp_declars": targets, "unknown_pp_declar_hard_error": True,
        "pp_to_stdout": True, "pp_options": {"notation": False, "proofs": False, "width": 120},
        "print_axioms": True, "print_success_message": True,
    }


def environment(tc, libs, out):
    return dict(PATH=f"{tc}/bin:/usr/bin:/bin", LD_LIBRARY_PATH=f"{tc}/lib/lean:{tc}/lib",
                LEAN_SYSROOT=str(tc), LEAN_NUM_THREADS="1", LEAN_PATH=os.pathsep.join(map(str, libs)),
                HOME=str(out), TMPDIR=str(out), LC_ALL="C.UTF-8")


def export_args(module, targets):
    return [module, "Specification", "--", *targets, *("Expected." + t.split(".")[-1] for t in targets)]


def verify(work, output, rust, out, jobs, module, targets, *, from_source=False, manifest=None):
    tc = work / "lean-4.34.1-linux"
    upstream = work / "source-build" if from_source else work
    packages = upstream / ("libraries/packages" if from_source else "cachebuilt/.lake/packages")
    libs = [output / "statement", *sorted(packages.glob("*/.lake/build/lib/lean")),
            upstream / "build", output / "solution"]
    require((upstream / "build").is_dir() and packages.is_dir(), "Missing upstream build or packages")
    env = environment(tc, libs, out)
    out.mkdir(parents=True)
    export, checker = rust / "tools/lean4export", rust / "tools/nanoda_bin"
    objects = [p for d in ("solution", "statement") for p in (output / d).rglob("*.olean*")]
    inputs = {str(p.relative_to(output)): digest(p) for p in objects}
    require("statement/Specification.olean" in inputs and
            "solution/" + module.replace(".", "/") + ".olean" in inputs, "Missing check.py objects")
    receipt = {"meta": META, "inputs": inputs, "axioms": AXIOMS, "from_source": from_source,
               "sha256": {p.name: digest(p) for p in (export, checker)}}

    def run(cmd, stdout, stderr):
        print("Running", *cmd, flush=True)
        start = time.monotonic()
        with (out / stdout).open("xb") as dest, (out / stderr).open("xb") as err:
            proc = subprocess.run(cmd, env=env, cwd=out, stdin=subprocess.DEVNULL, stdout=dest, stderr=err)
        elapsed = time.monotonic() - start
        receipt[cmd[0].name + "_seconds"] = round(elapsed, 2)
        warnings = (out / stderr).read_text(errors="replace")
        require(proc.returncode == 0 and not warnings, f"{cmd[0]} status {proc.returncode}\n{warnings[-2000:]}")
        print(f"{cmd[0].name} finished in {elapsed:.1f} s", flush=True)

    run([export, *export_args(module, targets)], "proof.ndjson", "export.stderr")
    proof = out / "proof.ndjson"
    declarations, matched = inspect(proof, targets)
    count = len(declarations)
    if manifest is not None:
        inputs["declarations.jsonl"] = compare_manifest(manifest, declarations, targets)
    receipt["sha256"]["export_names_and_kinds"] = hashlib.sha256(b"".join(sorted(declarations))).hexdigest()
    receipt.update(declarations=count, export_bytes=proof.stat().st_size, matched_expression_ids=matched)
    receipt["sha256"][proof.name] = digest(proof)
    print(f"Matched {len(matched)} statements. Found exactly {AXIOMS}, {count} declarations", flush=True)
    cfg = out / "config.json"
    cfg.write_text(json.dumps(config(targets, jobs), indent=2) + "\n")
    receipt["sha256"][cfg.name] = digest(cfg)
    run([checker, "config.json"], "nanoda.log", "nanoda.stderr")
    log = (out / "nanoda.log").read_text()
    require(log.rstrip().endswith(f"Checked {count} declarations with no errors"), log[-1200:])
    require(digest(proof) == receipt["sha256"][proof.name], "The export changed during verification")
    receipt["sha256"]["nanoda.log"] = digest(out / "nanoda.log")
    receipt["peak_child_rss_kib_linux"] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(log.rstrip())
    print("PASS. Export SHA-256", receipt["sha256"][proof.name])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("work", "output", "rust", "out"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=1)
    parser.add_argument("--from-source", action="store_true",
                        help="use the dependencies of a check.py --from-source run")
    args = parser.parse_args()
    os.umask(0o077)
    old, high = resource.getrlimit(resource.RLIMIT_STACK)
    if old != resource.RLIM_INFINITY and old < 134217728:
        resource.setrlimit(resource.RLIMIT_STACK, (134217728, high))
    verify(args.work.resolve(), args.output.resolve(), args.rust.resolve(), args.out.resolve(), args.jobs,
           "WeightTwo", ["CatalanTranscendence." + n for n in TARGETS], from_source=args.from_source,
           manifest=args.output.resolve() / "declarations.jsonl")
