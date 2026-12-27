"""Build the checker in an isolated process without any Mathlib or proof objects."""
from pathlib import Path
import subprocess as sp

local = ["ProofDependencies", "ProofAudit", "Audit"]
objects = []
for name in Path("/tools/l4lmodules").read_text().splitlines() + local:
    source = "/ak/.lake/packages/batteries" if name.startswith("Batteries.") else "/checker"
    if name in local:
        source = "/project"
    rel = name.replace(".", "/")
    prefix = Path("/out", rel)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    c_file, obj = prefix.with_suffix(".c"), prefix.with_suffix(".o")
    sp.run(["lean", "-j2", "-s65536", "-o", prefix.with_suffix(".olean"),
            "-c", c_file, rel + ".lean"], cwd=source, check=True)
    sp.run(["gcc", "-O2", "-fPIC", "-I/lean/include", "-c", c_file, "-o", obj], check=True)
    objects.append(obj)
sp.run(["gcc", "-o", "/out/judge", *sorted(objects), "-L/lean/lib/lean",
        "-lleanshared", "-lInit_shared", "-lm", "-ldl", "-lpthread"], check=True)
