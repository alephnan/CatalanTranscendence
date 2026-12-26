"""Check Comparator accepts a proof and rejects a changed type and an extra axiom."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

from stage import CONFIG, require


def controls(work, tools, stage, netblock):
    runner = Path(__file__).resolve().with_name("run.sh")
    source = stage / "project"
    config = source / "Challenge/Closed.json"
    sample = json.loads(config.read_text())
    require({k: v for k, v in sample.items() if k != "theorem_names"} == CONFIG,
            "Unexpected challenge configuration")
    sample["theorem_names"] = ["sample"]
    success = "Your solution is okay!"
    for label, solution, expected in [
        ("good", "theorem sample : True := True.intro", success),
        ("type", "theorem sample (h : True) : True := h",
         "Challenge and solution theorem statement do not match: 'sample'"),
        ("axiom", "axiom additional : True\ntheorem sample : True := additional",
         "Illegal axiom detected: 'additional'"),
    ]:
        folder = stage / "controls" / label
        project = folder / "project"
        folder.mkdir(parents=True)
        for sub in (project / "Challenge", project / "CatalanVelocityOAI",
                    project / ".lake", folder / "selected"):
            sub.mkdir(parents=True)
        for name in ["lakefile.toml", "lake-manifest.json", "lean-toolchain"]:
            shutil.copyfile(source / name, project / name)
        (project / "Challenge/Closed.json").write_text(json.dumps(sample))
        (project / "Challenge/Closed.lean").write_text("theorem sample : True := by sorry\n")
        (project / "CatalanVelocityOAI/Closed.lean").write_text(solution + "\n")
        result = subprocess.run(["bash", runner, work, tools, folder, netblock],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        (folder / "output.log").write_text(result.stdout)
        require((result.returncode == 0) == (label == "good") and expected in result.stdout
                and (success in result.stdout) == (label == "good"), result.stdout)
        print(f"{label} control passed ({expected})", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("work", "tools", "stage", "netblock"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    controls(args.work, args.tools, args.stage, args.netblock)
