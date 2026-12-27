"""Check Lean layout, the mathematical baseline and research records using the standard library."""

import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BASELINE_TESTS = (
    "shared.tests.test_catalan",
    "approaches.enclosures.tests.test_scan",
    "approaches.determinants.tests.test_lift",
)


def run(*arguments: str) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, "-B", *arguments]
    print("RUN: python -B", " ".join(arguments), flush=True)
    return subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True,
        encoding="utf-8", timeout=120, check=False,
    )


def check_links() -> int:
    """Check inline Markdown file links, not URL availability or anchor names."""
    count = 0
    failures = []
    ignored = {".git", ".lake", ".venv", "venv", "scratch", "tmp", "node_modules"}
    sources = []
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in ignored]
        sources.extend(Path(folder) / f for f in files if f.endswith(".md"))
    for source in sorted(sources):
        contents = source.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", contents):
            target = match.group(1).strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            candidate = (source.parent / unquote(parsed.path)).resolve()
            count += 1
            if not candidate.is_relative_to(ROOT) or not candidate.exists():
                failures.append(f"{source.relative_to(ROOT)} -> {target}")
    if failures:
        raise RuntimeError("Unresolved local Markdown file links:\n" + "\n".join(failures))
    return count


def main() -> int:
    print(f"Python {sys.version.split()[0]}; platform={sys.platform}", flush=True)
    for arguments in (
        ("-m", "unittest", "discover", "-s", "tests", "-v"),
        ("-m", "unittest", "-v", *BASELINE_TESTS),
        ("scripts/knowledge.py", "check"),
    ):
        checked = run(*arguments)
        print(checked.stdout, end="")
        print(checked.stderr, end="")
        if checked.returncode:
            return checked.returncode

    scan = run("-m", "approaches.enclosures.scan", "--terms", "64", "--height", "10")
    print(scan.stdout, end="")
    print(scan.stderr, end="")
    if scan.returncode:
        return scan.returncode
    expected = (ROOT / "approaches/enclosures/output/ENC-0002.txt").read_text(encoding="utf-8")
    if scan.stdout.strip() != expected.strip():
        raise RuntimeError("ENC-0002 output differs from the saved certificate; investigate before updating it.")

    print("Saved ENC-0002 certificate: exact text match (line endings normalized)")
    print(f"Local Markdown file links: {check_links()} resolved")
    print("PASS: proof layout, baseline replay, claim-index structure and local file links.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
