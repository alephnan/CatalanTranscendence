"""Check the archived Taylor-transfer citation map against Git objects."""

import csv
import difflib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
BASE = "8e50019bc59c395b04e60c07185ce56965639647"
EARLY = "33d24ee9c3bbf806f7750468172ec5da28035d5d"
HEAD55 = "c522c75a030044e72f0db776f30f9023692465c7"
ARCHIVE55 = "ff7d7f97fa96e3cc3152f13491749e486b392da3"
HEAD59 = "18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29"
ARCHIVE59 = "a375227d07614cea9ab99e0314b726efc1d31626"
WORK = "approaches/periods/work/"
CHARACTERS = WORK + "PER-proposal-alephnan-20261124-endpoint-characters"
TRANSFER = "PER-proposal-alephnan-20261125-short-lifts/transfer.md"
REPO_URL = "https://github.com/alephnan/CatalanTranscendence"
OLD_FILE = f"{REPO_URL}/blob/{EARLY}/{CHARACTERS}/"
OLD_DIRECTORY = f"{REPO_URL}/tree/{EARLY}/{CHARACTERS}"
LINK = re.compile(r"\]\(([^)\s]+)\)")


def git(*args):
    result = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(f"git {' '.join(args)}\n{result.stderr.strip()}")
    return result.stdout


def source_tree(revision):
    files = {}
    for entry in git("ls-tree", f"{revision}:{CHARACTERS}").splitlines():
        metadata, name = entry.split("\t", 1)
        mode, kind, sha = metadata.split()
        if kind == "blob":
            files[name] = sha
    return files


def discover(early):
    matches = git(
        "grep", "--no-color", "-n", "-F", "-e", EARLY, "-e", TRANSFER,
        BASE, "--", ":(glob)approaches/**/*.md",
    )
    sites = []
    for line in matches.splitlines():
        _, path, number, body = line.split(":", 3)
        old_link = False
        for href in LINK.findall(body):
            target = href.split("#", 1)[0]
            if target.endswith("/" + TRANSFER):
                sites.append(("transfer", path, int(number), "transfer.md"))
            if target == OLD_DIRECTORY:
                sites.append(("directory", path, int(number), "."))
                old_link = True
            elif target.startswith(OLD_FILE):
                name = target[len(OLD_FILE):]
                kind = "present" if name in early else "absent"
                sites.append((kind, path, int(number), name))
                old_link = True
        if EARLY in body and not old_link:
            sites.append(("mention", path, int(number), "-"))
    return sites


def compare_sites(sites):
    with (PACKAGE / "citations.tsv").open(encoding="utf-8", newline="") as stream:
        expected = [
            (r["kind"], r["path"], int(r["line"]), r["target"])
            for r in csv.DictReader(stream, delimiter="\t")
        ]
    if sorted(sites) != sorted(expected):
        def render(items):
            return ["\t".join(map(str, item)) for item in sorted(items)]

        difference = difflib.unified_diff(
            render(expected), render(sites), "citations.tsv", "Git", lineterm=""
        )
        raise ValueError("\n".join(difference))


def check():
    early = source_tree(EARLY)
    submitted = source_tree(HEAD55)
    archived = source_tree(ARCHIVE55)
    baseline = source_tree(BASE)
    sites = discover(early)
    compare_sites(sites)
    counts = Counter(kind for kind, _, _, _ in sites)
    print(f"{len(sites)} citation records across {len({row[1] for row in sites})} files")
    print(", ".join(f"{counts[k]} {k}" for k in sorted(counts)))

    targets = {name for kind, _, _, name in sites if kind in {"absent", "present"}}
    targets.add("low-contact.md")  # The #59 README cites the directory for this result.
    if "low-contact.md" in early:
        raise ValueError("the all-index source unexpectedly exists at the early revision")
    for name in sorted(targets):
        sha = submitted.get(name)
        if not sha or sha != archived.get(name) or sha != baseline.get(name):
            raise ValueError(f"submitted, archived or base #55 source differs for {name}")
        if name in early and early[name] != sha:
            raise ValueError(f"the earlier {name} has different contents")
        status = "preserve early pin" if name in early else "use completed #55"
        print(f"{name} {sha}  {status}")

    proof = WORK + TRANSFER
    for revision in (HEAD59, ARCHIVE59, BASE):
        if git("rev-parse", "--verify", f"{revision}:{proof}").strip() != (
            "7001f3e067ddb7d0f3d0c8030aa7d6f5cc9a7a98"
        ):
            raise ValueError(f"unexpected transfer source at {revision}")
    witness = json.loads(git("show", f"{EARLY}:{CHARACTERS}/witnesses-12.json"))
    endpoint = witness["cubic"]["A"][0]
    terms = [(i, a % 5) for i, a in enumerate(endpoint) if a % 5]
    if len(endpoint) != 16 or terms != [(0, 1), (5, 1), (15, 1)]:
        raise ValueError(f"unexpected #65 historical endpoint {terms}")
    print("transfer.md 7001f3e067ddb7d0f3d0c8030aa7d6f5cc9a7a98")
    print("#65 old factor A(0,X) mod 5 = 1 + X^5 + X^15")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
