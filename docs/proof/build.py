"""Build the illustrated proof twice through pdfTeX and check the navigation."""
import argparse
from fractions import Fraction
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from pypdf import PdfReader

from figures import draw

HERE = Path(__file__).resolve().parent
PDF = HERE / "Catalan-transcendence.pdf"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def audit(pdf, tex):
    document = PdfReader(pdf, strict=True)
    dests = document.named_destinations
    pages = len(document.pages)
    require(pages == 25, f"Expected 25 pages, found {pages}")
    sections = ["start"] + re.findall(r"^\\sectionpage\{([^}]+)\}", tex, re.M)
    actual = [document.get_destination_page_number(dests[tag]) for tag in sections]
    require(actual == list(range(pages)), "A section moved off its intended page")
    links = set()
    for i, page in enumerate(document.pages, 1):
        for ref in page.get("/Annots", []):
            action = ref.get_object()["/A"]
            if action["/S"] == "/GoTo":
                require(action["/D"] in dests, f"Broken internal link on page {i}")
            else:
                require(action["/S"] == "/URI" and action["/URI"].startswith("https://github.com/"),
                        f"Unexpected link on page {i}")
                links.add(action["/URI"])
    sources = {url.partition("#")[0] for url in links if ".lean" in url}
    require(len(sources) == 98, f"Found {len(sources)} Lean source files")
    require(all(re.fullmatch(r"https://github.com/[^/]+/[^/]+/blob/[a-f0-9]{40}/.+\.lean", url)
                for url in sources), "A Lean source link is missing its pinned revision")
    targets = {url for url in links if ".lean#L" in url}
    require(len(targets) == 17, f"Found {len(targets)} theorem links")
    require(all("0" * 40 not in url for url in links), "Missing proof revision")
    print(f"Verified {pages} sections, internal links and {len(links)} distinct GitHub links, "
          f"including {len(sources)} Lean files and {len(targets)} theorem anchors.")


def check_fraction():
    """The numerical illustration on page 20 uses only exact rational arithmetic."""
    lower = sum(Fraction((-1)**j, (2*j+1)**2) for j in range(1024))
    upper = lower + Fraction(1, 2049**2)
    near = Fraction(109, 119)
    require(Fraction(113, 100) < 119**3*(near-upper) < 119**3*(near-lower) < Fraction(154, 100),
            "The numerical illustration does not follow from the partial sums")


def build(folder):
    check_fraction()
    draw(folder)
    tex = (HERE / "proof.tex").read_text(encoding="utf-8")
    (folder / "proof.tex").write_text(tex, encoding="utf-8")
    env = dict(os.environ, TZ="UTC", SOURCE_DATE_EPOCH="1798156800")
    command = ["pdflatex", "-halt-on-error", "-interaction=nonstopmode",
               "-no-shell-escape", "proof.tex"]
    for _ in range(2):
        step = subprocess.run(command, cwd=folder, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        log = step.stdout.decode("utf-8", errors="replace")
        require(step.returncode == 0, log[-2400:])
    errors = ("Overfull", "undefined references", "has been referenced but does not exist",
              "Rerun to get", "multiply defined", "Missing character:")
    for line in (folder / "proof.log").read_text(errors="replace").splitlines():
        require(not any(msg in line for msg in errors), line)
    pdf = folder / "proof.pdf"
    audit(pdf, tex)
    print("SHA-256", hashlib.sha256(pdf.read_bytes()).hexdigest())
    return pdf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="compare bytes with the tracked PDF")
    mode.add_argument("--output", type=Path, help="write a new PDF at this path")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="catalan-pdf-") as tmp:
        generated = build(Path(tmp))
        if args.check:
            require(generated.read_bytes() == PDF.read_bytes(),
                    "The rebuilt PDF differs. Check the fonts and software versions in README.md.")
            print("Identical to", PDF.name)
        else:
            with generated.open("rb") as src, args.output.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            print("Wrote", args.output)


if __name__ == "__main__":
    main()
