"""Exact finite controls for the weight-two velocity reduction. Python 3.10+, standard library.

The Lean sources distinguish conditional proofs from an unverified closing file. This script
runs no Lean. It is a finite control
of the elementary identities they formalize, it compares the statement texts that must agree
(OpenAI's structure and its copy, each Comparator challenge and its solution), and it binds the
recorded logs and Lean sources in one SHA-256 manifest. A manifest cannot authenticate a build.

  python -B approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/replay.py --check
"""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT), str(HERE)]
from shared.catalan import enclosure  # noqa: E402  (ENC-0001 rational enclosure of G)
from oai_audit import QUOTES, code_only  # noqa: E402  (statements of openai/math, checked there against the source)


def arctan_inverse(n: int, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose arctan(1/n) by consecutive partial sums of its alternating series."""
    total = Fraction(0)
    for j in range(terms):
        total += Fraction((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    after = total + Fraction((-1) ** terms, (2 * terms + 1) * n ** (2 * terms + 1))
    return min(total, after), max(total, after)


def pi_enclosure(terms: int = 30) -> tuple[Fraction, Fraction]:
    """Machin: pi = 16 arctan(1/5) - 4 arctan(1/239)."""
    a_low, a_high = arctan_inverse(5, terms)
    b_low, b_high = arctan_inverse(239, terms)
    return 16 * a_low - 4 * b_high, 16 * a_high - 4 * b_low


def odd_partial(terms: int) -> Fraction:
    """sum_{j<terms} (-1)^j/(2j+1)^2, the imaginary part of the partial sums of Li_2(i)."""
    return sum((Fraction((-1) ** j, (2 * j + 1) ** 2) for j in range(terms)), Fraction(0))


def even_partial(terms: int) -> Fraction:
    """sum_{1<=j<=terms} (-1)^j/(2j)^2, the real part of the partial sums of Li_2(i)."""
    return sum((Fraction((-1) ** j, (2 * j) ** 2) for j in range(1, terms + 1)), Fraction(0))


def decimal(value: Fraction, digits: int = 12, *, upper: bool = False) -> str:
    """Round bounds outwards, including for negative endpoints."""
    scaled = value * 10 ** digits
    whole, remainder = divmod(scaled.numerator, scaled.denominator)
    if upper and remainder:
        whole += 1
    sign = "-" if whole < 0 else ""
    text = str(abs(whole)).rjust(digits + 1, "0")
    return f"{sign}{text[:-digits]}.{text[-digits:]}"


def lean_manifest() -> list[str]:
    """SHA-256 of every file under lean/, except Lake's build directory and the link to openai/math.

    Line endings are normalized to LF first, so a checkout that converts them gives the same digests."""
    paths = []
    for directory, subdirectories, files in os.walk(HERE / "lean"):
        subdirectories[:] = sorted(name for name in subdirectories if name not in {".lake", "OAI"})
        paths.extend(Path(directory) / name for name in files if name != "OAI")
    crlf, lf = b"\r\n", b"\n"
    return [f"{hashlib.sha256(path.read_bytes().replace(crlf, lf)).hexdigest()}  {path.relative_to(HERE).as_posix()}"
            for path in sorted(paths)]


def squeeze(text: str) -> str:
    return " ".join(text.split())


def statement_copy() -> list[str]:
    """The copy in Statement.lean repeats OpenAI's structure, and proof.md quotes it, character for character."""
    structure, theorem = QUOTES[0][1], QUOTES[1][1]
    assert structure.startswith("structure PolylogVelocity (k : ℕ)")
    copy = structure.replace("structure PolylogVelocity (", "structure PolylogVelocityStatement (", 1)
    copy_theorem = (theorem.replace("@[expose] def PolylogVelocityTheorem", "def PolylogVelocityStatementTheorem", 1)
                    .replace("PolylogVelocity k V", "PolylogVelocityStatement k V"))
    lean = (HERE / "lean/CatalanVelocityOAI/Statement.lean").read_text(encoding="utf-8")
    assert lean.count(copy) == 1 and lean.count(copy_theorem) == 1
    proof = (HERE / "proof.md").read_text(encoding="utf-8")
    assert proof.count(structure) == 1 and proof.count(theorem) == 1
    fields = structure.split("\n", 1)[1]
    return [f"Statement.lean repeats the {len(fields.splitlines())} lines of fields of OpenAI's PolylogVelocity "
            "and the body of PolylogVelocityTheorem verbatim: PASS",
            "proof.md Section 4.1 quotes the same text: PASS"]


def challenge_statements() -> list[str]:
    """Each Comparator challenge theorem is stated, word for word, in its solution module."""
    out = []
    for config in sorted((HERE / "lean/Challenge").glob("*.json")):
        data = json.loads(config.read_text(encoding="utf-8"))
        assert data["permitted_axioms"] == ["propext", "Quot.sound", "Classical.choice"]
        challenge, solution = (squeeze((HERE / "lean" / (data[key].replace(".", "/") + ".lean"))
                                       .read_text(encoding="utf-8"))
                               for key in ("challenge_module", "solution_module"))
        for name in data["theorem_names"]:
            short = name.rsplit(".", 1)[1]
            match = re.search(r"theorem " + re.escape(short) + r" .*? := by sorry", challenge)
            assert match, name
            statement = match.group(0).removesuffix(" by sorry")
            assert solution.count(statement) == 1, name
            out.append(f"{config.name}: {name} has the same statement in challenge and solution: PASS")
    return out


def proof_controls() -> list[str]:
    """Textual checks only. Challenge placeholders and the dry-run axiom are intentional."""
    root = HERE / "lean"
    challenges = {"Reduction": 5, "Converse": 1, "Closed": 4}
    assert {p.stem for p in (root / "Challenge").glob("*.json")} == set(challenges)
    for name, count in challenges.items():
        config = json.loads((root / "Challenge" / (name + ".json")).read_text(encoding="utf-8"))
        assert len(set(config["theorem_names"])) == len(config["theorem_names"]) == count
    for path in [*root.glob("*.lean"), *root.glob("*/*.lean")]:
        if path.parent.name in {".lake", "OAI"}:
            continue
        code = code_only(path.read_text(encoding="utf-8"))
        markers = re.findall(r"\b(?:sorry|sorryAx|admit|axiom|native_decide|skipKernelTC|addDecl)\b", code)
        if path.parent == root / "Challenge":
            assert markers == ["sorry"] * challenges[path.stem], path
        else:
            assert not markers and not re.search(r"(?m)^\s*import\s+Challenge\b", code), path
    standard = {"propext", "Classical.choice", "Quot.sound"}
    velocity = "OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled"
    for filename, count in (("Audit.out", 17), ("AuditOAI.out", 16), ("dryrun.out", 4)):
        log = (root / "logs" / filename).read_text(encoding="utf-8")
        reports = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log)
        assert len(reports) == len({name for name, _ in reports}) == count, filename
        expected = standard | {velocity} if filename == "dryrun.out" else standard
        for name, axioms in reports:
            assert set(map(str.strip, axioms.split(","))) == expected, name
        if filename == "dryrun.out":
            config = json.loads((root / "Challenge/Closed.json").read_text(encoding="utf-8"))
            assert {name for name, _ in reports} == set(config["theorem_names"])
    return ["Text scan: 10 challenge placeholders, none in solution files: PASS",
            "Saved logs: 33 standard axiom lists, 4 stub lists with the extra velocity axiom: PASS",
            "No Lean or Comparator run by this script. The closed proof remains unverified."]


def report() -> str:
    if not __debug__:
        raise SystemExit("replay requires Python assertions enabled")
    out = []

    # Lemma 3: two and three terms of the alternating series, against ENC-0001.
    lower = Fraction(1) - Fraction(1, 9)
    upper = lower + Fraction(1, 25)
    assert (lower, upper) == (Fraction(8, 9), Fraction(209, 225))
    g_low, g_high = enclosure(60)
    assert lower <= g_low <= g_high <= upper
    out.append("Lemma 3: 8/9 <= G <= 209/225 contains the ENC-0001 enclosure with 60 terms: PASS")
    out.append(f"  ENC-0001(60) = [{decimal(g_low, 16)}, {decimal(g_high, 16, upper=True)}]")

    # Lemma 2.2: Im Li_2(i) = G. Consecutive odd partial sums bracket the limit.
    m = 400
    im_low, im_high = odd_partial(2 * m), odd_partial(2 * m + 1)
    assert im_low <= g_low <= g_high <= im_high
    out.append(f"Lemma 2.2: Im Li_2(i) in [{decimal(im_low)}, {decimal(im_high, upper=True)}] contains ENC-0001: PASS")

    # Lemma 2.3: Re Li_2(i) = -pi^2/48, so Li_2(i) + Li_2(-i) = -pi^2/24.
    re_low, re_high = even_partial(2 * m + 1), even_partial(2 * m)
    pi_low, pi_high = pi_enclosure()
    assert pi_high - pi_low < Fraction(1, 10 ** 30)
    target_low, target_high = -pi_high ** 2 / 48, -pi_low ** 2 / 48
    assert re_low <= target_low <= target_high <= re_high
    out.append(f"Lemma 2.3: Re Li_2(i) in [{decimal(re_low)}, {decimal(re_high, upper=True)}] contains -pi^2/48 in "
               f"[{decimal(target_low)}, {decimal(target_high, upper=True)}]: PASS")

    # Check the right-hand sides on formal coordinates. A derivation kills rational samples.
    for p, g in ((Fraction(-1, 5), Fraction(9, 10)), (Fraction(3, 7), Fraction(-2, 11)), (target_low, g_low)):
        a, b = (p, g), (p, -g)                               # (real, imaginary)
        d_a = (4 * (a[0] - b[0]), 4 * (a[1] - b[1]))         # D(a) = 4(a - conj a)
        d_b = (4 * (b[0] - a[0]), 4 * (b[1] - a[1]))         # D(b) = 4(b - conj b)
        diff, total = (d_a[0] - d_b[0], d_a[1] - d_b[1]), (d_a[0] + d_b[0], d_a[1] + d_b[1])
        assert diff == (0, 16 * g) and total == (0, 0)       # D(2iG) = 16iG and D(-pi^2/24) = 0
        assert diff[1] / 2 == 8 * g                          # D(G) = 8G after dividing by 2i
    out.append("Theorem A: formal RHS difference 16 i g, sum 0, coefficient 8 g on 3 samples: PASS")
    out.append(f"  margin 8 G >= {8 * lower} > 0")

    # Statement texts that must agree.
    out.extend(statement_copy())
    out.extend(challenge_statements())
    out.extend(proof_controls())

    # Package policy and source binding.
    words = len(re.findall(r"\S+", (HERE / "README.md").read_text(encoding="utf-8")))
    assert words <= 400, words
    out.append(f"README.md: {words} words (limit 400): PASS")
    out.append("Files under lean/ (SHA-256):")
    out.extend("  " + line for line in lean_manifest())
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the saved output.txt")
    arguments = parser.parse_args()
    text = report()
    if arguments.check:
        saved = (HERE / "output.txt").read_text(encoding="utf-8")
        if saved != text:
            print(text)
            raise SystemExit("output.txt differs from the recomputed controls")
        print(text, end="")
        print("PASS: recomputed controls match output.txt")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
