"""Stage the PR 190 challenge or compare the eleven current theorem names directly."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil

HISTORICAL = {
    "Closed.lean": "69f3874e4fb681449290f89f423781dc1cee1e99a82031b4789d71fe6ab5642b",
    "Closed.json": "164cd37db6822e44be8d41bded07d34738e1beae80f6bd55d2dce84e23196448",
}
MODULES = ["FixedLoop/Transfer", "FixedLoop/Coefficients", "FixedLoop/Periods",
           "FixedLoop/Cyclotomic", "CatalanTranscendence"]
LAKE = """name = "HistoricalCheck"
version = "0.1.0"
moreLeanArgs = ["-j1", "-s65536"]

[[lean_lib]]
name = "Challenge"

[[lean_lib]]
name = "CatalanVelocityOAI"
"""


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def wrapper(statement, cfg):
    text = statement[statement.index("namespace CatalanVelocity"):]
    names = re.findall(r"^theorem (\w+)", text, re.MULTILINE)
    require(len(names) == 4 and ["CatalanVelocity." + n for n in names] == cfg["theorem_names"],
            "Unexpected challenge targets")
    for name, args in zip(names, ["", "", " c", ""]):
        text = text.replace(":= by\n  sorry", ":=\n  CatalanTranscendence." + name + args, 1)
    require("sorry" not in text and text.count("CatalanTranscendence.") == 4, "Missing alias")
    return ("import CatalanTranscendence\n\n"
            "/- Preserve the historical fourth hypothesis. The new proof does not require it. -/\n"
            + text)


def statement_fixture(destination, cfg, spec, digest, expected):
    # Strip just the T → True wrapper from each Mathlib specification. The
    # resulting type-only challenge lives in the temporary Lake project.
    require(sha(spec) == digest, "Unexpected specification")
    text = spec.read_text()
    header, body = text.split("namespace Expected")
    names = re.findall(r"^theorem (\w+)", body, re.MULTILINE)
    body, count = re.subn(r"^theorem (\w+) \(_ :(.*?)\) :\s+True := True\.intro$",
                          r"theorem \1 :\2 := by sorry", body, flags=re.MULTILINE | re.DOTALL)
    require(count == len(set(names)) == len(names) == expected and "True.intro" not in body,
            f"Expected {expected} distinct statement wrappers")
    imports = "\n".join(line for line in header.splitlines() if line.startswith("import Mathlib."))
    fixture = imports + "\n\nnamespace CatalanTranscendence" + body.replace(
        "end Expected", "end CatalanTranscendence")
    (destination / "Closed.lean").write_text(fixture)
    cfg["theorem_names"] = ["CatalanTranscendence." + n for n in names]
    (destination / "Closed.json").write_text(json.dumps(cfg, indent=2) + "\n")


def fixed_loop(destination, cfg):
    spec = Path(__file__).resolve().parents[1] / "Specification.lean"
    statement_fixture(destination, cfg, spec,
                      "b6e4cfad05d3d4359c013cb77cb87483525cb9828467005a732b350ba693bcc2", 11)
    return "import WeightTwo\n", MODULES + ["CatalanVelocity/Dilogarithm", "WeightTwo"]


def stage(work, challenge, solution, out, prepare_case=None, redirects=None):
    out.mkdir(parents=True)
    project = out / "project"
    destination = project / "Challenge"
    aliases = project / "CatalanVelocityOAI"
    links = project / ".lake/build/lib/lean"
    for d in (destination, aliases, links):
        d.mkdir(parents=True)
    for filename, expected in HISTORICAL.items():
        shutil.copyfile(challenge / filename, destination / filename)
        require(sha(destination / filename) == expected, f"Changed historical {filename}")
    cfg = json.loads((destination / "Closed.json").read_text())
    if prepare_case:
        source, modules = prepare_case(destination, cfg)
    else:
        source = wrapper((destination / "Closed.lean").read_text(), cfg)
        modules = MODULES
    (aliases / "Closed.lean").write_text(source)
    (project / "lakefile.toml").write_text(LAKE)
    (project / "lean-toolchain").write_text("leanprover/lean4:v4.34.1\n")
    (project / "lake-manifest.json").write_text(json.dumps({
        "version": "1.2.0", "packagesDir": ".lake/packages", "packages": [],
        "name": "HistoricalCheck", "lakeDir": ".lake", "fixedToolchain": False}) + "\n")
    selected = out / "selected"
    for mod in modules:
        name = mod + ".olean"
        file = selected / name
        file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(solution / name, file)
    for folder in (selected, project):
        for file in sorted(folder.rglob("*")):
            if file.is_file():
                print(sha(file), file.relative_to(out))
    # Landrun gives the Lake build a minimal environment. Use the project library
    # directory for imports that are already compiled. These links resolve inside bwrap.
    packages = work / "cachebuilt/.lake/packages"
    mounts = [(selected, Path("/checked")), (work / "build", Path("/built"))]
    mounts.extend((p, Path("/pkgs") / p.relative_to(packages))
                  for p in sorted(packages.glob("*/.lake/build/lib/lean")))
    for host, guest in mounts:
        for file in sorted(host.iterdir()):
            if file.is_dir() or ".olean" in file.name or ".ir" in file.name:
                target = (redirects or {}).get(file.name, guest / file.name)
                (links / file.name).symlink_to(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("work", "challenge", "solution", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--current", action="store_true", help="check the eleven current declarations")
    args = parser.parse_args()
    os.umask(0o077)
    stage(args.work.resolve(), args.challenge.resolve(), args.solution.resolve(), args.out.resolve(),
          fixed_loop if args.current else None)
