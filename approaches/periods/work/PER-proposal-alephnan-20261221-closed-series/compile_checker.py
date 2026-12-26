"""Build the pinned independent checker and the local comparison program offline."""
from pathlib import Path
import subprocess as sp

files = Path("/tools/l4lmodules").read_text().splitlines()
objects = []
for name in files + ["Judge"]:
    relative = name.replace(".", "/")
    if name == "Judge":
        base = "/legacy"
    elif name.startswith("Batteries."):
        base = "/ak/.lake/packages/batteries"
    else:
        base = "/checker"
    out = Path("/out") / relative
    out.parent.mkdir(parents=True, exist_ok=True)
    c_file = str(out) + ".c"
    obj = str(out) + ".o"
    sp.run(["lean", "-j2", "-s65536", "-o", str(out) + ".olean", "-c", c_file,
            relative + ".lean"], cwd=base, check=True)
    sp.run(["gcc", "-O2", "-fPIC", "-I/lean/include", "-c", c_file, "-o", obj], check=True)
    objects.append(obj)
sp.run(["gcc", "-o", "/out/judge", *sorted(objects), "-L/lean/lib/lean",
        "-lleanshared", "-lInit_shared", "-lm", "-ldl", "-lpthread"], check=True)
