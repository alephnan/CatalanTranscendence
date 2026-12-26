"""Check that plausible changes to the approximation statements are rejected."""
import os
from pathlib import Path
import re
import subprocess


def cases(text):
    text = text.replace("namespace Expected", """namespace CatalanTranscendence
axiom counterfeit : False
opaque bridge : False := counterfeit""").replace("end Expected", "end CatalanTranscendence")
    fake, n = re.subn(r"^theorem (\w+) \(_ :(.*?)\)\s*:\s*True := True.intro\n\n",
                      r"theorem \1 :\2 := False.elim bridge\n\n", text,
                      flags=re.MULTILINE | re.DOTALL)
    if n != 6:
        raise SystemExit("The specification has changed")
    for before, after, target in [
        (" = 2", " = 3", "catalan_irrationality_exponent"),
        ("∀ᶠ H : ℝ", "∃ᶠ H : ℝ", "catalan_polynomial_approximation"),
        ("Nat.choose (2 + d)", "Nat.choose (3 + d)", "pi_catalan_polynomial_approximation"),
    ]:
        yield fake.replace(before, after, 1), "wrong statement: CatalanTranscendence." + target
    yield fake, "unexpected axiom: CatalanTranscendence.counterfeit"


if __name__ == "__main__":
    env = dict(os.environ, LEAN_PATH="/statement:" + os.environ["LEAN_PATH"] + ":/out")
    for source, error in cases(Path("/project/Specification.lean").read_text()):
        Path("/out/Approximation.lean").write_text(source)
        subprocess.run(["lean", "-j2", "-s65536", "-o", "Approximation.olean", "Approximation.lean"],
                       cwd="/out", check=True)
        p = subprocess.run(["/judge", "kernel"], env=env, stdin=subprocess.DEVNULL,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if not p.returncode or error not in p.stdout:
            raise SystemExit(f"Expected {error}, got\n{p.stdout}")
        print("Rejected control:", error, flush=True)
