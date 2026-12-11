"""Find project claims and check the structure of their evidence records."""

import argparse
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
LEGACY = "docs/knowledge/legacy.json"
PACKAGE_GLOB = "approaches/*/work/*/knowledge.json"
TEXT_FIELDS = ("id", "family", "target", "rung", "evidence", "statement", "delta", "decision", "next")
FIELDS = {*TEXT_FIELDS, "sources", "depends_on", "supersedes"}
RUNGS = {"none", "M0", "M1", "M2", "M3", "M4", "M5"}
EVIDENCE = {"proved here", "source statement checked", "conditional", "finite certificate", "obstructed", "open"}
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
REVISION = re.compile(r"[0-9a-fA-F]{40}")


def object_fields(value, required, where):
    if not isinstance(value, dict):
        raise ValueError(f"{where}: expected an object")
    missing = sorted(required - value.keys())
    extra = sorted(value.keys() - required)
    if missing or extra:
        raise ValueError(f"{where}: missing fields {missing}, unexpected fields {extra}")


def nonempty_text(value, where):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{where}: expected nonempty text")


def identifier(value, where):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{where}: invalid stable ID {value!r}")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def parse_records(contents, where, *, allow_empty=False):
    try:
        records = json.loads(contents.removeprefix("\ufeff"), object_pairs_hook=unique_keys)
    except ValueError as error:
        raise ValueError(f"{where}: {error}") from error
    if not isinstance(records, list):
        raise ValueError(f"{where}: expected a JSON array of records")
    if not records and not allow_empty:
        raise ValueError(f"{where}: expected a nonempty JSON array of records")
    return records


def relative_path(name, where):
    nonempty_text(name, where)
    path = PurePosixPath(name)
    if (not path.parts or path.as_posix() != name or "\\" in name or ":" in name
            or "\0" in name or path.is_absolute() or ".." in path.parts
            or any(part.casefold() == ".git" for part in path.parts)):
        raise ValueError(f"{where}: expected a safe repository-relative file path, got {name!r}")
    return path


def report_problem(message, warnings):
    if warnings is None:
        raise ValueError(message)
    warnings.append(message)


def evidence_path(root, name, where, warnings):
    path = relative_path(name, where)
    actual = (root / path).resolve()
    if not actual.is_relative_to(root):
        raise ValueError(f"{where}: evidence outside repository: {name!r}")
    if any(part.casefold() == ".git" for part in actual.relative_to(root).parts):
        raise ValueError(f"{where}: Git metadata cannot be evidence: {name!r}")
    if not actual.is_file():
        report_problem(f"{where}: missing file {name!r}", warnings)
    return actual


def validate_record(record, root, manifest, where, warnings):
    object_fields(record, FIELDS, where)
    for field in TEXT_FIELDS:
        nonempty_text(record[field], f"{where}.{field}")
    identifier(record["id"], f"{where}.id")
    for field in ("target", "rung"):
        if record[field] not in RUNGS:
            raise ValueError(f"{where}.{field}: expected none or M0 through M5")
    if record["evidence"] not in EVIDENCE:
        raise ValueError(f"{where}.evidence: unknown evidence label {record['evidence']!r}")
    for field in ("sources", "depends_on", "supersedes"):
        if not isinstance(record[field], list):
            raise ValueError(f"{where}.{field}: expected an array")

    if not record["sources"]:
        raise ValueError(f"{where}.sources: at least one evidence source is required")
    owned = False
    sources = set()
    for index, source in enumerate(record["sources"]):
        origin = f"{where}.sources[{index}]"
        object_fields(source, {"path", "locator"}, origin)
        nonempty_text(source["locator"], origin + ".locator")
        actual = evidence_path(root, source["path"], origin + ".path", warnings)
        if actual == manifest.resolve():
            raise ValueError(f"{origin}: the record cannot be its own evidence")
        citation = (actual, source["locator"])
        if citation in sources:
            raise ValueError(f"{origin}: duplicate evidence source and locator")
        sources.add(citation)
        if actual.is_relative_to(manifest.parent.resolve()):
            owned = True
    if manifest != root / LEGACY and not owned:
        raise ValueError(f"{where}.sources: at least one file must belong to this package")

    dependencies = set()
    for index, dep in enumerate(record["depends_on"]):
        origin = f"{where}.depends_on[{index}]"
        object_fields(dep, {"id", "revision", "path", "use"}, origin)
        identifier(dep["id"], origin + ".id")
        if not isinstance(dep["revision"], str) or not REVISION.fullmatch(dep["revision"]):
            raise ValueError(f"{origin}.revision: expected a full 40-hex commit SHA")
        relative_path(dep["path"], origin + ".path")
        nonempty_text(dep["use"], origin + ".use")
        if dep["id"] in dependencies:
            raise ValueError(f"{origin}: duplicate dependency {dep['id']!r}")
        dependencies.add(dep["id"])
    superseded = set()
    for index, previous in enumerate(record["supersedes"]):
        origin = f"{where}.supersedes[{index}]"
        identifier(previous, origin)
        if previous in superseded:
            raise ValueError(f"{origin}: duplicate supersession {previous!r}")
        superseded.add(previous)


def check_predecessors(rows, warnings):
    order = TopologicalSorter()
    keys = {item["id"] for item in rows}
    for record in rows:
        key = record["id"]
        parents = [dep["id"] for dep in record["depends_on"]] + record["supersedes"]
        for parent in parents:
            if parent not in keys:
                report_problem(f"{key}: unknown predecessor {parent!r}", warnings)
        order.add(key, *parents)
    try:
        order.prepare()
    except CycleError as error:
        report_problem("cycle in predecessors: " + " -> ".join(error.args[1]), warnings)


def load_catalog(root, warnings=None):
    """Strict by default. Discovery keeps usable records and reports omissions."""
    rows, locations = [], defaultdict(list)
    for manifest in [root / LEGACY, *sorted(root.glob(PACKAGE_GLOB))]:
        name = manifest.relative_to(root).as_posix()
        try:
            if not manifest.is_file() or manifest.is_symlink() or not manifest.resolve().is_relative_to(root):
                raise ValueError(f"{name}: missing or unsafe knowledge record")
            items = parse_records(manifest.read_text(encoding="utf-8"), name, allow_empty=name == LEGACY)
        except (OSError, RuntimeError, ValueError) as error:
            report_problem(f"{error} (manifest omitted)", warnings)
            continue
        for index, item in enumerate(items):
            where = f"{name}[{index}]"
            key = item.get("id") if isinstance(item, dict) else None
            if isinstance(key, str) and IDENTIFIER.fullmatch(key):
                locations[key].append(where)
                where += f" ({key})"
            try:
                validate_record(item, root, manifest, where, warnings)
            except (OSError, RuntimeError, ValueError) as error:
                report_problem(f"{error} (record omitted)", warnings)
                continue
            rows.append(item)
    ambiguous = {key for key, places in locations.items() if len(places) > 1}
    for key in sorted(ambiguous):
        report_problem(f"duplicate ID {key!r} in " + ", ".join(locations[key]), warnings)
    check_predecessors(rows, warnings)
    return rows, ambiguous


def git(root, *args):
    # Historical checks inspect the local object database, including in partial clones.
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": "", "GIT_NO_REPLACE_OBJECTS": "1"}
    result = subprocess.run(["git", *args], cwd=root, env=env, capture_output=True, check=False)
    if result.returncode:
        reason = result.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(f"git {args[0]} failed: {reason}")
    return result.stdout.decode("utf-8")


def check_pins(root, records):
    commits, files = set(), set()
    for key, item in records.items():
        for dep in item["depends_on"]:
            revision, path = dep["revision"].lower(), dep["path"]
            where = f"{key} dependency {dep['id']}"
            if revision not in commits:
                try:
                    object_type = git(root, "cat-file", "-t", revision).strip()
                except ValueError as error:
                    raise ValueError(f"{where}: historical commit {revision} is unavailable locally") from error
                if object_type != "commit":
                    raise ValueError(f"{where}: {revision} names a {object_type}, expected a commit")
                commits.add(revision)
            if (revision, path) in files:
                continue
            entry = git(root, "--literal-pathspecs", "ls-tree", "-z", "--full-tree", revision, "--", path)
            metadata, _, filename = entry.removesuffix("\0").partition("\t")
            if filename != path:
                raise ValueError(f"{where}: missing historical path {path!r} at {revision}")
            mode, kind, oid = metadata.split()
            if mode not in {"100644", "100755"} or kind != "blob":
                raise ValueError(f"{where}: {path!r} at {revision} is not a regular file")
            try:
                git(root, "cat-file", "-e", oid + "^{blob}")
            except ValueError as error:
                raise ValueError(f"{where}: historical blob for {path!r} at {revision} is unavailable locally") from error
            files.add((revision, path))


def package(name):
    parts = PurePosixPath(name).parts
    if len(parts) >= 5 and parts[0] == "approaches" and parts[2] == "work":
        return "/".join(parts[:4])
    return None


def check_changes(root, base, records):
    if not base.strip():
        raise ValueError("--base requires a nonempty Git revision")
    target = git(root, "rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip()
    try:
        commit = git(root, "merge-base", target, "HEAD").strip()
    except ValueError as error:
        raise ValueError(f"no shared base with {target} in local history; fetch the common ancestor before checking changes") from error
    tracked = git(root, "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", commit, "--").split("\0")
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", "approaches").split("\0")
    changed = set(tracked) | set(untracked)
    packages = {package(name) for name in changed if package(name)}
    if packages:
        files = git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "approaches")
        surviving = {package(name) for name in files.split("\0") if package(name) in packages and (root / name).is_file()}
        for path in sorted(surviving):
            if not (root / path / "knowledge.json").is_file():
                raise ValueError(f"{path}: changed research package requires knowledge.json")

    # A correction may move an ID or supersede it. A change must keep it discoverable.
    base_files = git(root, "ls-tree", "-r", "--name-only", "-z", commit, "--", "approaches", LEGACY)
    for name in sorted(changed.intersection(base_files.split("\0")) - {""}):
        if name != LEGACY and name != f"{package(name)}/knowledge.json":
            continue
        for item in parse_records(git(root, "show", f"{commit}:{name}"), f"{commit}:{name}", allow_empty=name == LEGACY):
            if not isinstance(item, dict) or not isinstance(item.get("id"), str):
                raise ValueError(f"{commit}:{name}: cannot identify a historical record")
            if item["id"] not in records:
                raise ValueError(f"{name}: removed stable ID {item['id']!r}; retain its record and use supersedes for a replacement")
    return commit


def searchable(record):
    words = [record[key] for key in TEXT_FIELDS] + record["supersedes"]
    for entry in record["sources"] + record["depends_on"]:
        words.extend(entry.values())
    return " ".join(words).casefold()


def reverse_links(rows):
    consumers, replacements = defaultdict(set), defaultdict(set)
    for item in rows:
        for dep in item["depends_on"]:
            consumers[dep["id"]].add(item["id"])
        for previous in item["supersedes"]:
            replacements[previous].add(item["id"])
    return consumers, replacements


def check_ambiguity(keys, ambiguous):
    conflicts = set(keys) & ambiguous
    if conflicts:
        raise ValueError("ambiguous record IDs affect this lookup: " + ", ".join(sorted(conflicts)))


def descendants(key, reverse):
    found, todo = {key}, list(reverse[key])
    while todo:
        current = todo.pop()
        if current not in found:
            found.add(current)
            todo.extend(reverse[current])
    return sorted(found - {key})


def main(argv=None, *, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("find", help="match all terms across claim text and evidence").add_argument("terms", nargs="*")
    sub.add_parser("show", help="show a complete claim record").add_argument("id")
    sub.add_parser("impact", help="list downstream claims and replacements").add_argument("id")
    check = sub.add_parser("check", help="validate catalog structure and optional historical evidence")
    check.add_argument("--base", help="require records in packages changed since the common ancestor with this revision")
    check.add_argument("--pins", action="store_true", help="check dependency files in local Git history")
    args = parser.parse_args(argv)
    root = Path(root).resolve()
    try:
        warnings = None if args.command == "check" else []
        rows, ambiguous = load_catalog(root, warnings)
        if warnings:
            print("Warning: the catalog has incomplete or ambiguous records. Lookup results may be partial.", file=sys.stderr)
            for warning in dict.fromkeys(warnings):
                print("  " + warning, file=sys.stderr)
        records = {item["id"]: item for item in rows if item["id"] not in ambiguous}
        if args.command == "check":
            if args.base is not None:
                base = check_changes(root, args.base, records)
                print(f"Changed research packages and stable IDs checked against shared base {base}.")
            if args.pins:
                check_pins(root, records)
            print(f"Knowledge records checked: {len(records)} (structure and evidence paths).")
            if args.pins:
                print("Historical dependency commits and regular file paths checked.")
            return 0

        consumers, replacements = reverse_links(rows)
        if args.command == "find":
            terms = [term.casefold() for term in args.terms]
            matches = set()
            for item in rows:
                haystack = searchable(item)
                if all(term in haystack for term in terms):
                    matches.add(item["id"])
            named = {key for key in ambiguous if all(term in key.casefold() for term in terms)}
            notices = {other for key in matches for other in replacements[key]}
            check_ambiguity(matches | named | notices, ambiguous)
            for key in sorted(matches):
                item = records[key]
                notice = ""
                if replacements[key]:
                    notice = " [replacement recorded by " + ", ".join(sorted(replacements[key])) + "]"
                print(f"{key} [{item['evidence']} | target {item['target']} | rung {item['rung']}]{notice} {item['statement']}")
            if not matches:
                print("No matching records.")
        else:
            check_ambiguity([args.id], ambiguous)
            # Incoming links can survive while the prerequisite's own record is being moved.
            referenced = args.id in consumers or args.id in replacements
            if args.id not in records and (args.command != "impact" or not referenced):
                raise ValueError(f"unknown record {args.id!r}; use find to list IDs")
            if args.command == "show":
                notices = sorted(replacements[args.id])
                check_ambiguity(notices, ambiguous)
                if notices:
                    print("Replacement recorded by " + ", ".join(notices) + ". Check its scope and the review ledger.", file=sys.stderr)
                print(json.dumps(records[args.id], indent=2, ensure_ascii=False))
                return 0
            impact = [
                ("Transitive dependent claims", descendants(args.id, consumers)),
                ("Later replacements", descendants(args.id, replacements)),
            ]
            if args.id in records:
                impact.append(("Directly supersedes", records[args.id]["supersedes"]))
            check_ambiguity((key for _, values in impact for key in values), ambiguous)
            for label, values in impact:
                print(f"{label}: {', '.join(values) or '(none)'}")
            if args.id not in records:
                print("Directly supersedes: unknown (record unavailable)")
        return 0
    except (OSError, ValueError) as error:
        print(f"Knowledge check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
