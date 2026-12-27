"""Require the isolated checker to reject modified statements and an opaque axiom."""
import os
from pathlib import Path
import re
import subprocess
import sys

# Each mutation changes one target in a complete temporary solution.
CASES = {
    "Results": (11, [
        ("shifted denominator", "2 * j + 1", "2 * j + 3", "catalan_transcendental"),
        ("extra π hypothesis", "theorem one_pi_sq_catalan_linearIndependent :",
         "theorem one_pi_sq_catalan_linearIndependent (_ : Irrational (Real.pi ^ 2)) :",
         "one_pi_sq_catalan_linearIndependent"),
    ]),
    "Approximation": (6, [
        ("wrong exponent", " = 2", " = 3", "catalan_irrationality_exponent"),
        ("weakened quantifier", "∀ᶠ H : ℝ", "∃ᶠ H : ℝ", "catalan_polynomial_approximation"),
        ("wrong dimension", "Nat.choose (2 + d)", "Nat.choose (3 + d)", "pi_catalan_polynomial_approximation"),
    ]),
}


def cases(module, text):
    expected, edits = CASES[module]
    text = text.replace("namespace Expected", """namespace CatalanTranscendence
axiom counterfeit : False
opaque bridge : False := counterfeit""").replace("end Expected", "end CatalanTranscendence")
    fake, count = re.subn(r"^theorem (\w+) \(_ :(.*?)\)\s*:\s*True := True.intro\n\n",
                          r"theorem \1 :\2 := False.elim bridge\n\n", text,
                          flags=re.MULTILINE | re.DOTALL)
    if count != expected:
        raise SystemExit("Check the control generator against Specification.lean")
    for label, old, new, target in edits:
        if old not in fake:
            raise SystemExit(f"Update the {label} control")
        yield label, fake.replace(old, new, 1), "wrong statement: CatalanTranscendence." + target
    yield "opaque proof dependency", fake, "unexpected axiom: CatalanTranscendence.counterfeit"


if __name__ == "__main__":
    module = sys.argv[1]
    env = dict(os.environ, LEAN_PATH="/statement:" + os.environ["LEAN_PATH"] + ":/out")
    for label, source, error in cases(module, Path("/project/Specification.lean").read_text()):
        Path(f"/out/{module}.lean").write_text(source)
        subprocess.run(["lean", "-j2", "-s65536", "-o", module + ".olean", module + ".lean"],
                       cwd="/out", check=True)
        result = subprocess.run(["/judge", "kernel"], env=env, cwd="/out", stdin=subprocess.DEVNULL,
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if not result.returncode or error not in result.stdout:
            raise SystemExit(f"Control failed ({label}): {result.stdout}")
        print(f"Rejected {label} ({error})", flush=True)
