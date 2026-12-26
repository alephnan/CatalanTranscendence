"""Challenge the real checker using deliberately false *temporary* solutions."""
from pathlib import Path
import os
import re
import subprocess as sp


def counterfeit(source):
    # Match all eleven statements. Each fake proof hides an extra assumption behind an opaque.
    source = source.replace("namespace Expected", """namespace CatalanTranscendence

axiom counterfeit : False
opaque bridge : False := counterfeit""").replace("end Expected", "end CatalanTranscendence")
    source, count = re.subn(r"^theorem (\w+) \(_ :(.*?)\) : True := True.intro\n\n",
                            r"theorem \1 :\2 := False.elim bridge\n\n", source,
                            flags=re.MULTILINE | re.DOTALL)
    if count != 11:
        raise SystemExit("Check the control generator against Specification.lean")
    return source


def check(judge, spec, output):
    original = counterfeit(spec.read_text())
    first = "catalan_transcendental"
    last = "one_pi_sq_catalan_linearIndependent"
    for label, source, message in [
        ("shifted denominator", original.replace("2 * j + 1", "2 * j + 3", 1),
         "wrong statement: CatalanTranscendence." + first),
        ("extra π hypothesis", original.replace("theorem " + last + " :",
         "theorem " + last + " (_ : Irrational (Real.pi ^ 2)) :"),
         "wrong statement: CatalanTranscendence." + last),
        ("opaque proof dependency", original, "unexpected axiom: CatalanTranscendence.counterfeit"),
    ]:
        name = "WeightTwo"
        (output / (name + ".lean")).write_text(source)
        sp.run(["lean", "-j2", "-s65536", "-o", name + ".olean", name + ".lean"],
               cwd=output, check=True)
        env = dict(os.environ, LEAN_PATH="/statement:" + os.environ["LEAN_PATH"] + f":{output}")
        result = sp.run([judge, "kernel"], env=env, cwd=output,
                        text=True, stdout=sp.PIPE, stderr=sp.STDOUT)
        if result.returncode == 0 or message not in result.stdout:
            raise SystemExit(f"Control failed ({label}): {result.stdout}")
        print(f"Rejected {label} ({message})", flush=True)


if __name__ == "__main__":
    check("/judge", Path("/project/Specification.lean"), Path("/out"))
