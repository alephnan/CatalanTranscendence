"""Generate or check the finite exact certificate from the repository root."""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
sys.path.insert(0, str(ROOT))

from approaches.determinants.lift import primitive_lift
from family import evaluate, matrix_value, normalize, rational_coefficients
from shared.catalan import enclosure, polynomial_interval

RESULT_ID = "DET-proposal-alephnan-20261122-jshift"
BASE_COMMIT = "4e055b2307af540269a929af59a4357740319a2b"
DEPENDENCIES = {
    "shared/catalan.py": "1fb285e1a947e624dbaa0fae11925d95e20126b0",
    "approaches/determinants/lift.py": "f7e8cc58127efe34697e877f6525287600ec539a",
}
ARGUMENTS = (Fraction(-1, 2), Fraction(0), Fraction(3, 4))
CERTIFICATE = PACKAGE / "certificate.json"


def check_dependencies() -> None:
    for path, expected in DEPENDENCIES.items():
        # The repository enforces LF for Python; accept a CRLF working copy.
        data = (ROOT / path).read_text(encoding="utf-8").encode("utf-8")
        header = b"blob " + str(len(data)).encode("ascii") + b"\0"
        actual = hashlib.sha1(header + data).hexdigest()
        if actual != expected:
            raise ValueError(f"dependency differs from pinned base: {path}")


def polynomial_record(coefficients: tuple[int, ...], bounds: tuple) -> dict:
    low, high = polynomial_interval(coefficients, bounds)
    norm = sum(abs(value) for value in coefficients)
    if low > 0:
        score = (norm * low, norm * high)
        status = "positive"
    elif high < 0:
        score = (-norm * high, -norm * low)
        status = "negative"
    else:
        score = (Fraction(0), norm * max(abs(low), abs(high)))
        status = "unresolved"
    return {
        "primitive_coefficients_ascending": list(coefficients),
        "degree": len(coefficients) - 1,
        "height": max(abs(value) for value in coefficients),
        "l1_norm": norm,
        "value_interval": [str(low), str(high)],
        "absolute_score_interval": [str(value) for value in score],
        "status": status,
    }


def generate() -> dict:
    check_dependencies()
    terms = 64
    while True:
        bounds = enclosure(terms)
        rows = []
        for k in range(9):
            raw = rational_coefficients(k)
            primitive, denominator, content = normalize(raw)
            checks = []
            for x in ARGUMENTS:
                original = matrix_value(k, x)
                if evaluate(raw, x) != original:
                    raise ValueError(f"raw determinant mismatch at k={k}, X={x}")
                if evaluate(primitive, x) != Fraction(denominator, content) * original:
                    raise ValueError(f"normalization mismatch at k={k}, X={x}")
                checks.append({"x": str(x), "raw_determinant": str(original)})
            new = polynomial_record(primitive, bounds)
            old = polynomial_record(primitive_lift(k), bounds)
            new_score = [Fraction(value) for value in new["absolute_score_interval"]]
            old_score = [Fraction(value) for value in old["absolute_score_interval"]]
            comparison = "unresolved"
            if new_score[0] > old_score[1]:
                comparison = "new_score_larger"
            elif new_score[1] < old_score[0]:
                comparison = "new_score_smaller"
            rows.append({
                "k": k,
                "raw_coefficients_ascending": [str(value) for value in raw],
                "denominator_lcm": denominator,
                "integer_content": content,
                "positive_normalization_scale": str(Fraction(denominator, content)),
                "matrix_cross_checks": checks,
                "second_family": new,
                "DET-0002_same_index": old,
                "comparison": comparison,
            })
        unresolved = sum(
            row[key]["status"] == "unresolved"
            for row in rows for key in ("second_family", "DET-0002_same_index")
        )
        if not unresolved or terms >= 512:
            break
        terms *= 2
    return {
        "schema_version": 1,
        "result_id": RESULT_ID,
        "base_commit": BASE_COMMIT,
        "dependency_git_blobs_lf": DEPENDENCIES,
        "coefficient_order": "ascending powers",
        "normalization": "primitive integers; positive leading coefficient",
        "index_range_inclusive": [0, 8],
        "terms": terms,
        "G_interval": [str(value) for value in bounds],
        "rows": rows,
        "summary": {
            "polynomials": 18,
            "sign_certified": 18 - unresolved,
            "unresolved": unresolved,
            "matrix_cross_checks": 27,
            "new_score_larger": sum(row["comparison"] == "new_score_larger" for row in rows),
            "new_score_smaller": sum(row["comparison"] == "new_score_smaller" for row in rows),
            "comparison_unresolved": sum(row["comparison"] == "unresolved" for row in rows),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with saved certificate.json")
    args = parser.parse_args()
    result = generate()
    if args.check:
        expected = json.loads(CERTIFICATE.read_text(encoding="utf-8"))
        if result != expected:
            print("FAIL: saved certificate differs from exact replay", file=sys.stderr)
            return 1
        print("PASS: saved certificate exactly matches replay")
        print(json.dumps(result["summary"], sort_keys=True))
    else:
        print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["summary"]["unresolved"] == 0 else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
