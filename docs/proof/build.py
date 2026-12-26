"""Typeset the paper with XeLaTeX, check its links and optionally package the sources."""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
PDF = HERE / "Catalan-transcendence.pdf"
SOURCES = ("proof.tex", "figures.tex", "layout.tex", "edition.tex")
FONTS = ("InstrumentSans-SemiBold.otf", "InstrumentSans-OFL.txt",
         "JetBrainsMono-Regular.ttf", "JetBrainsMono-OFL.txt",
         "SourceSans3-Regular.otf", "SourceSans3-It.otf", "SourceSans3-Semibold.otf",
         "SourceSans3-OFL.txt", "README.md")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def edition():
    source = (HERE / "edition.tex").read_text(encoding="utf-8")
    fields = dict(re.findall(r"^\\newcommand\{\\Paper(\w+)\}\{([^{}]+)\}", source, re.M))
    require(fields.keys() >= {"Title", "Author", "Date", "Version"},
            "Check the four plain-text fields in edition.tex")
    date = datetime.strptime(fields["Date"], "%d %B %Y").replace(tzinfo=timezone.utc)
    return fields, date


def audit(pdf, tex, fields, date):
    document = PdfReader(pdf, strict=True)
    meta = document.metadata
    label = f"Version {fields['Version']}"
    require(meta.author == fields["Author"] and meta.title == fields["Title"]
            and meta.subject.startswith(f"{label}, {fields['Date']}.")
            and meta.creation_date == date, "PDF metadata does not match edition.tex")
    dests = document.named_destinations
    sections = ["start"] + re.findall(r"^\\sectionpage\{([^}]+)\}", tex, re.M)
    actual = [document.get_destination_page_number(dests[tag]) for tag in sections]
    pages = len(document.pages)
    require(actual == list(range(pages)), "A section moved off its intended page")
    links = set()
    names = set(re.findall(r"\\(?:thmref|quantref|target\{\w+\})\{\d+\}\{(\w+)\}", tex))
    require(len(names) == 17, f"Found {len(names)} theorem names in the manuscript")
    for i, page in enumerate(document.pages, 1):
        text = page.extract_text()
        compact = "".join(text.split())
        for value in (fields["Author"], fields["Date"], label):
            require("".join(value.split()) in compact, f"Missing {value} on page {i}")
        for ref in page.get("/Annots", []):
            action = ref.get_object()["/A"]
            if action["/S"] == "/GoTo":
                require(action["/D"] in dests, f"Broken internal link on page {i}")
            else:
                require(action["/S"] == "/URI" and action["/URI"].startswith("https://github.com/"),
                        f"Unexpected link on page {i}")
                links.add(action["/URI"])
        names = {name for name in names if name not in text}
    require(not names, f"Missing or split theorem names: {names}")
    sources = {url.partition("#")[0] for url in links if ".lean" in url}
    require(len(sources) == 98, f"Found {len(sources)} Lean source files")
    require(all(re.fullmatch(r"https://github.com/[^/]+/[^/]+/blob/[a-f0-9]{40}/.+\.lean", url)
                for url in sources), "A Lean source link is missing its pinned revision")
    targets = {url for url in links if ".lean#L" in url}
    require(len(targets) == 17, f"Found {len(targets)} theorem links")
    require(all("0" * 40 not in url for url in links), "Missing proof revision")
    print(f"Verified {pages} sections, edition details, internal links and {len(links)} "
          f"distinct GitHub links, including {len(sources)} Lean files and {len(targets)} theorem anchors.")


def check_fraction():
    """The numerical illustration on page 20 uses only exact rational arithmetic."""
    lower = sum(Fraction((-1)**j, (2*j+1)**2) for j in range(1024))
    upper = lower + Fraction(1, 2049**2)
    near = Fraction(109, 119)
    require(Fraction(113, 100) < 119**3*(near-upper) < 119**3*(near-lower) < Fraction(154, 100),
            "The numerical illustration does not follow from the partial sums")


def inputs():
    files = {name: HERE / name for name in SOURCES}
    for name in FONTS:
        files["fonts/" + name] = HERE / "fonts" / name
    return files


def build(folder, files, fields, date):
    check_fraction()
    (folder / "fonts").mkdir()
    for name, path in files.items():
        shutil.copyfile(path, folder / name)
    env = dict(os.environ, TZ="UTC", SOURCE_DATE_EPOCH=str(int(date.timestamp())),
               FORCE_SOURCE_DATE="1", XDG_CACHE_HOME=str(folder / "cache"),
               TEXMFVAR=str(folder / "texmf"))
    command = ["xelatex", "-halt-on-error", "-interaction=nonstopmode",
               "-no-shell-escape", "proof.tex"]
    for _ in range(2):
        step = subprocess.run(command, cwd=folder, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        log = step.stdout.decode("utf-8", errors="replace")
        require(step.returncode == 0, log[-2400:])
    errors = ("Overfull", "undefined references", "has been referenced but does not exist",
              "Rerun to get", "multiply defined", "Missing character:", "LaTeX Font Warning:")
    for line in (folder / "proof.log").read_text(errors="replace").splitlines():
        require(not any(msg in line for msg in errors), line)
    pdf = folder / "proof.pdf"
    audit(pdf, (folder / "proof.tex").read_text(encoding="utf-8"), fields, date)
    print("SHA-256", hashlib.sha256(pdf.read_bytes()).hexdigest())
    return pdf


def pack(dest, files, date, generated):
    """Put the root document and its inputs at the top level for a LaTeX editor."""
    license_file = HERE / "LICENSE"
    if not license_file.is_file():
        license_file = HERE.parent.parent / "LICENSE"
    entries = {**files, "README.md": HERE / "README.md", "build.py": HERE / "build.py",
               "references.bib": HERE / "references.bib", "LICENSE": license_file,
               PDF.name: generated}
    with ZipFile(dest, "x") as archive:
        for name, path in sorted(entries.items()):
            info = ZipInfo(name, date.timetuple()[:6])
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    print("Wrote", dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="compare bytes with the tracked PDF")
    mode.add_argument("--output", type=Path, help="write a new PDF at this path")
    parser.add_argument("--source-zip", type=Path, help="also write a new editable LaTeX archive")
    args = parser.parse_args()
    fields, date = edition()
    files = inputs()
    with tempfile.TemporaryDirectory(prefix="catalan-pdf-") as tmp:
        generated = build(Path(tmp), files, fields, date)
        if args.check:
            require(generated.read_bytes() == PDF.read_bytes(),
                    "The rebuilt PDF differs. Check the fonts and software versions in README.md.")
            print("Identical to", PDF.name)
        else:
            with generated.open("rb") as src, args.output.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            print("Wrote", args.output)
        if args.source_zip:
            pack(args.source_zip, files, date, generated)


if __name__ == "__main__":
    main()
