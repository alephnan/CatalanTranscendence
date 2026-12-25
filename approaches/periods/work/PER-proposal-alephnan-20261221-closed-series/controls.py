"""Counterfeit solution modules. Each must compile, then fail the real check for the right reason."""
import os
from pathlib import Path
import subprocess as sp

imports = "\n".join(line for line in Path("/statement/Challenge/Closed.lean").read_text().splitlines()
                    if line.startswith("import Mathlib."))
target = "Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)"
name = "CatalanFromPeriods.catalan_transcendental"
cases = {
    "hypothesis": (f"theorem {name} (h : {target}) : {target} := h", "wrong series or target"),
    "standin": (f"axiom fake : {target}\ntheorem bridge : {target} := fake\n"
                f"theorem {name} : {target} := bridge", "unexpected axiom: fake"),
    "sorry": (f"theorem {name} : {target} := by sorry", "unexpected axiom: sorryAx"),
    "wrong_number": ("axiom wrong : Transcendental ℚ (1 : ℝ)\n"
                     f"theorem {name} : Transcendental ℚ (1 : ℝ) := wrong", "wrong series or target"),
    "wrong_target": (f"theorem {name} : True := True.intro", "wrong series or target"),
    "axiom": (f"axiom {name} : {target}", "not a theorem: " + name),
}
for kind, (code, expected) in cases.items():
    dest = Path("/out") / kind
    dest.mkdir()
    (dest / "CatalanResult.lean").write_text(imports + "\n" + code + "\n")
    sp.run(["lean", "-j2", "-s65536", "-o", "CatalanResult.olean", "CatalanResult.lean"],
           cwd=dest, check=True)
    env = dict(os.environ, LEAN_PATH=str(dest) + ":/challenge:" + os.environ["LEAN_PATH"])
    proc = sp.run(["/judge", "kernel"], cwd=dest, env=env, capture_output=True, text=True)
    msg = proc.stdout + proc.stderr
    if proc.returncode != 1 or expected not in msg:
        raise SystemExit(f"Invalid control result for {kind}, status {proc.returncode}\n{msg[-1300:]}")
    print(kind, "REJECT", expected, flush=True)
