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
CLAIM_FIELDS = ("statement", "evidence", "rung")
RESEARCH_DOCUMENTS = {".md", ".markdown", ".rst", ".tex", ".typ", ".pdf", ".lean"}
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


def commit_sha(value, where):
    if not isinstance(value, str) or not REVISION.fullmatch(value):
        raise ValueError(f"{where}: expected a full 40-hex commit SHA")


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
        pinned = isinstance(source, dict) and "revision" in source
        object_fields(source, {"path", "locator", "revision"} if pinned else {"path", "locator"}, origin)
        nonempty_text(source["locator"], origin + ".locator")
        if pinned:
            commit_sha(source["revision"], origin + ".revision")
            actual = root / relative_path(source["path"], origin + ".path")
        else:
            actual = evidence_path(root, source["path"], origin + ".path", warnings)
        if actual == manifest.resolve():
            raise ValueError(f"{origin}: the record cannot be its own evidence")
        citation = (actual, source["locator"], source.get("revision", "").lower())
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
        commit_sha(dep["revision"], origin + ".revision")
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
    rows, locations, manifests = [], defaultdict(list), {}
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
            manifests[key] = name
    ambiguous = {key for key, places in locations.items() if len(places) > 1}
    for key in sorted(ambiguous):
        report_problem(f"duplicate ID {key!r} in " + ", ".join(locations[key]), warnings)
    check_predecessors(rows, warnings)
    return rows, ambiguous, manifests


def git(root, *args):
    # Historical checks inspect the local object database, including in partial clones.
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": "", "GIT_NO_REPLACE_OBJECTS": "1"}
    result = subprocess.run(["git", *args], cwd=root, env=env, capture_output=True, check=False)
    if result.returncode:
        reason = result.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(f"git {args[0]} failed: {reason}")
    return result.stdout.decode("utf-8")


class HistoricalFiles:
    """Resolve pinned regular files against the local object database once per check."""

    def __init__(self, root):
        self.root = root
        self.commits = set()
        self.blobs = {}

    def blob(self, revision, path, where):
        revision = revision.lower()
        if revision not in self.commits:
            try:
                object_type = git(self.root, "cat-file", "-t", revision).strip()
            except ValueError as error:
                raise ValueError(f"{where}: historical commit {revision} is unavailable locally") from error
            if object_type != "commit":
                raise ValueError(f"{where}: {revision} names a {object_type}, expected a commit")
            self.commits.add(revision)
        if (revision, path) not in self.blobs:
            entry = git(self.root, "--literal-pathspecs", "ls-tree", "-z", "--full-tree", revision, "--", path)
            metadata, _, filename = entry.removesuffix("\0").partition("\t")
            if filename != path:
                raise ValueError(f"{where}: missing historical path {path!r} at {revision}")
            mode, kind, oid = metadata.split()
            if mode not in {"100644", "100755"} or kind != "blob":
                raise ValueError(f"{where}: {path!r} at {revision} is not a regular file")
            try:
                git(self.root, "cat-file", "-e", oid + "^{blob}")
            except ValueError as error:
                raise ValueError(f"{where}: historical blob for {path!r} at {revision} is unavailable locally") from error
            self.blobs[revision, path] = oid
        return self.blobs[revision, path]

    def working_blob(self, path):
        # Git's stored representation accounts for checkout line endings on each platform.
        return git(self.root, "hash-object", "--path", path, "--", path).strip()


def check_pins(files, records):
    for key, item in records.items():
        for source in item["sources"]:
            if "revision" in source:
                files.blob(source["revision"], source["path"], f"{key} source")
        for dep in item["depends_on"]:
            files.blob(dep["revision"], dep["path"], f"{key} dependency {dep['id']}")


def package(name):
    parts = PurePosixPath(name).parts
    if len(parts) >= 5 and parts[0] == "approaches" and parts[2] == "work":
        return "/".join(parts[:4])
    return None


def historical_records(root, commit, base_files, changed, records, manifests):
    # An unchanged manifest already holds its merge-base rows, even when its proof changed.
    history = {key: item for key, item in records.items()
               if manifests[key] in base_files and manifests[key] not in changed}
    for name in sorted(changed & base_files):
        if name != LEGACY and name != f"{package(name)}/knowledge.json":
            continue
        origin = f"{commit}:{name}"
        for item in parse_records(git(root, "show", origin), origin, allow_empty=name == LEGACY):
            if not isinstance(item, dict) or not FIELDS <= item.keys() or not isinstance(item["id"], str):
                raise ValueError(f"{origin}: incomplete historical record")
            history[item["id"]] = item
    return history


def research_document(name, owner):
    path = PurePosixPath(name)
    relative = path.relative_to(owner)
    if relative.as_posix().casefold() in {"readme.md", "claim-review.md"}:
        return False
    if path.suffix.casefold() == ".txt":
        return bool(re.search(r"(?:^|[-_. ])(?:proof|theorem|lemma|proposition)(?:$|[-_. ])", path.stem, re.I))
    return path.suffix.casefold() in RESEARCH_DOCUMENTS


def report_evidence_changes(history, records, changed):
    past_consumers, past_replacements = reverse_links(history.values())
    consumers, replacements = reverse_links(records.values())
    pinned_paths = defaultdict(set)
    for item in history.values():
        pinned_paths[item["id"]].update(source["path"] for source in item["sources"] if "revision" in source)
        for dep in item["depends_on"]:
            pinned_paths[dep["id"]].add(dep["path"])
    for key, old in sorted(history.items()):
        item = records.get(key)
        paths = {source["path"] for source in old["sources"] if "revision" not in source} & changed
        pinned = (pinned_paths[key] & changed) - paths
        reasons = []
        if paths:
            reasons.append("changed previously cited files " + ", ".join(sorted(paths)))
        if pinned:
            reasons.append("changed working copies of pinned inputs " + ", ".join(sorted(pinned)))
        if item and old["sources"] != item["sources"]:
            reasons.append("source citations changed")
        if item and old["depends_on"] != item["depends_on"]:
            reasons.append("dependency uses or pins changed")
        if past_replacements[key] != replacements[key]:
            reasons.append("replacement links changed")
        if reasons:
            downstream = set(descendants(key, past_consumers)) | set(descendants(key, consumers))
            print(f"Recheck {key} ({', '.join(reasons)}). Indexed downstream claims at base or now: "
                  + (", ".join(sorted(downstream)) or "(none)") + ".")


def check_retained_evidence(files, commit, key, previous, current, changed):
    """Each earlier citation must still resolve to its stored proof and locator after replacement."""
    by_locator = defaultdict(list)
    for source in current["sources"]:
        by_locator[source["locator"]].append(source)
    for source in previous["sources"]:
        path = source["path"]
        candidates = by_locator[source["locator"]]
        if source in candidates and ("revision" in source or path not in changed):
            continue
        original = files.blob(source.get("revision", commit), path, key)
        for candidate in candidates:
            name = candidate["path"]
            if "revision" in candidate:
                current_blob = files.blob(candidate["revision"], name, key)
            else:
                current_blob = files.working_blob(name)
            if current_blob == original:
                break
        else:
            raise ValueError(f"{key}: replacement must retain its earlier evidence {path!r} at {source['locator']!r}. "
                             "Keep the original, pin its revision, or cite an unchanged copy at the earlier locator.")


def check_stable_claims(files, commit, history, records, changed):
    for key, old in history.items():
        if key not in records:
            raise ValueError(f"removed stable ID {key!r}. Retain its record and use supersedes for a replacement.")
        # Target, family and routing may evolve. The assertion, evidence class and attained rung travel with the ID.
        altered = [field for field in CLAIM_FIELDS if old[field].split() != records[key][field].split()]
        if altered:
            raise ValueError(f"{key}: changed stable claim fields {', '.join(altered)}. "
                             "Retain the earlier record and add a new ID with supersedes for the revised claim.")
        removed = set(old["supersedes"]) - set(records[key]["supersedes"])
        if removed:
            raise ValueError(f"{key}: retain earlier supersedes links to {', '.join(sorted(removed))}.")
    replaced = {key for item in records.values() for key in item["supersedes"]}
    for key in sorted(replaced & history.keys()):
        check_retained_evidence(files, commit, key, history[key], records[key], changed)


def check_changes(root, base, records, manifests, archive):
    if not base.strip():
        raise ValueError("--base requires a nonempty Git revision")
    target = git(root, "rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip()
    try:
        commit = git(root, "merge-base", target, "HEAD").strip()
    except ValueError as error:
        raise ValueError(f"no shared base with {target} in local history; fetch the common ancestor before checking changes") from error
    tracked = git(root, "diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-only", "-z", commit, "--").split("\0")
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z", "--", "approaches").split("\0")
    changed = set(tracked) | set(untracked)
    base_files = set(git(root, "ls-tree", "-r", "--name-only", "-z", commit, "--", "approaches", LEGACY).split("\0"))
    history = historical_records(root, commit, base_files, changed, records, manifests)
    report_evidence_changes(history, records, changed)
    check_stable_claims(archive, commit, history, records, changed)

    packages = {package(name) for name in changed if package(name)}
    if packages:
        files = git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "approaches")
        surviving = {package(name) for name in files.split("\0") if package(name) in packages and (root / name).is_file()}
        for path in sorted(surviving):
            if not (root / path / "knowledge.json").is_file():
                raise ValueError(f"{path}: changed research package requires knowledge.json")

    editions = defaultdict(set)
    for key, item in records.items():
        for source in item["sources"]:
            editions[manifests[key], source["path"]].add(source.get("revision"))
    documents, other_files = [], defaultdict(list)
    for name in sorted(changed - base_files):
        owner = package(name)
        if not owner or not (root / name).is_file():
            continue
        manifest = f"{owner}/knowledge.json"
        cited = editions[manifest, name]
        if name == manifest or None in cited:
            continue
        if cited:
            live = archive.working_blob(name)
            if any(archive.blob(pin, name, manifest) == live for pin in sorted(cited)):
                continue
        if research_document(name, owner):
            documents.append(f"{name}: new research document needs a source citation in {manifest}.")
        else:
            other_files[owner].append(PurePosixPath(name).relative_to(owner).as_posix())
    for owner, paths in other_files.items():
        print(f"Inspect added files without a direct claim citation in {owner} for new results ({', '.join(paths)}).")
    if documents:
        raise ValueError("\n".join(documents) + " Add each to an existing claim it supports or record the new claim.")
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
    check.add_argument("--base", help="check claim identity and evidence changes since the common ancestor with this revision")
    check.add_argument("--pins", action="store_true", help="check pinned source and dependency files in local Git history")
    args = parser.parse_args(argv)
    root = Path(root).resolve()
    try:
        warnings = None if args.command == "check" else []
        rows, ambiguous, manifests = load_catalog(root, warnings)
        if warnings:
            print("Warning: the catalog has incomplete or ambiguous records. Lookup results may be partial.", file=sys.stderr)
            for warning in dict.fromkeys(warnings):
                print("  " + warning, file=sys.stderr)
        records = {item["id"]: item for item in rows if item["id"] not in ambiguous}
        if args.command == "check":
            archive = HistoricalFiles(root)
            if args.base is not None:
                base = check_changes(root, args.base, records, manifests, archive)
                print(f"Changed research packages and stable IDs checked against shared base {base}.")
            if args.pins:
                check_pins(archive, records)
            print(f"Knowledge records checked: {len(records)} (structure and evidence paths).")
            if args.pins:
                print("Historical dependency commits and pinned source editions checked at their regular file paths.")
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
                print("No matching records in the index. Search historical packages and open PRs for other results.")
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
            print("Coverage is limited to indexed claims. Search historical packages and open PRs for other uses.")
        return 0
    except (OSError, ValueError) as error:
        print(f"Knowledge check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
