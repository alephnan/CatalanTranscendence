"""Run the exporter and Rust checker on separate disposable fixtures."""
import argparse
import json
from pathlib import Path
import subprocess as sp
import tempfile

from replay import compare_manifest, config, encode, environment, export_args, inspect, require, verify

SOLUTION = """theorem A.first : True := Classical.choice (show Nonempty True from ⟨True.intro⟩)
theorem A.second : True = True := propext Iff.rfl
theorem A.third : Quot.mk (fun (_ _ : Nat) => True) 0 = Quot.mk (fun (_ _ : Nat) => True) 1 :=
  Quot.sound True.intro
theorem A.wrong (_ : True) : True := True.intro
axiom A.unwanted : True
theorem A.bad : True := A.unwanted
"""
SPEC = """theorem Expected.first (_ : True) : True := True.intro
theorem Expected.second (_ : True = True) : True := True.intro
theorem Expected.third
    (_ : Quot.mk (fun (_ _ : Nat) => True) 0 = Quot.mk (fun (_ _ : Nat) => True) 1) : True := True.intro
theorem Expected.wrong (_ : True) : True := True.intro
theorem Expected.bad (_ : True) : True := True.intro
"""


def test(work, rust, root, *, from_source=False):
    tc, tools = work / "lean-4.34.1-linux", rust / "tools"
    env = environment(tc, [root / "solution", root / "statement"], root)
    for sub, name, source in [("solution", "Fixture", SOLUTION), ("statement", "Specification", SPEC)]:
        d = root / sub
        d.mkdir()
        (d / f"{name}.lean").write_text(source)
        sp.run(["lean", "-j1", "-o", f"{name}.olean", f"{name}.lean"], cwd=d, env=env, check=True)
    good = ["A.first", "A.second", "A.third"]
    verify(work, root, rust, root / "good", 1, "Fixture", good, from_source=from_source)
    proof = root / "proof.ndjson"
    # The small fixture uses no main proof objects. Derive a test list, then change
    # the kind of one declaration without changing the count or any of the names.
    declarations, _ = inspect(root / "good/proof.ndjson", good)
    wrappers = {encode("thm", ("Expected", t.split(".")[-1])) for t in good}
    manifest = root / "declarations.jsonl"
    manifest.write_bytes(b"".join(sorted(declarations - wrappers)))
    compare_manifest(manifest, declarations, good)
    changed = declarations - {encode("thm", ("A", "first"))}
    changed.add(encode("def", ("A", "first")))
    require(len(changed) == len(declarations), "Invalid declaration control")
    try:
        compare_manifest(manifest, changed, good)
    except SystemExit as e:
        require("differs from the two replay manifests" in str(e), f"Unexpected error {e}")
        print("Rejected altered declaration kind")
    else:
        raise SystemExit("Unexpected manifest acceptance")

    def reject(targets, expected):
        (root / "config.json").write_text(json.dumps(config(targets, 1)))
        proc = sp.run([tools / "nanoda_bin", "config.json"], env=env, cwd=root, text=True, capture_output=True)
        msg = proc.stdout + proc.stderr
        require(proc.returncode != 0 and expected in msg, f"Expected rejection {expected!r}: {msg[-800:]}")
        print("Rejected by nanoda", expected)

    for suffix, reason in [("wrong", "Wrong statement for A.wrong"), ("bad", "Unexpected axiom set")]:
        targets = good + ["A." + suffix]
        with proof.open("wb") as dest:
            sp.run([tools / "lean4export", *export_args("Fixture", targets)], cwd=root, env=env,
                   stdout=dest, check=True)
        try:
            inspect(proof, targets)
        except SystemExit as e:
            require(reason in str(e), f"Unexpected error {e}")
            print("Rejected by export audit", reason)
        else:
            raise SystemExit("Unexpected acceptance")
    reject(good + ["A.bad"], 'unpermitted axiom "A.unwanted"')
    data = (root / "good/proof.ndjson").read_text().splitlines()
    proof.write_text("\n".join(data) + "\n")
    reject(good + ["A.missing"], "A.missing")
    last = json.loads(data[-1])
    last["thm"]["value"] = last["thm"]["type"]
    data[-1] = json.dumps(last)
    proof.write_text("\n".join(data) + "\n")
    reject(good, "assertion failed: self.def_eq(u, v)")
    print("PASS controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("rust", type=Path)
    parser.add_argument("--from-source", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=args.rust.resolve()) as tmp:
        test(args.work.resolve(), args.rust.resolve(), Path(tmp), from_source=args.from_source)
