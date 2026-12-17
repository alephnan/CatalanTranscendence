"""Reading audit of the pinned openai/math checkout. Python 3.10+, standard library, no Lean run.

It reads files and Git metadata only. Nothing here type-checks a proof. Kernel evidence, where it
exists, is recorded in replay.md.

  python -B -I oai_audit.py /path/to/openai/math            # print the report
  python -B -I oai_audit.py /path/to/openai/math --check    # compare with the saved oai-audit.txt
  python -B -I oai_audit.py /path/to/openai/math --built DIR [--tally-only]
      # also (or only) count the modules that have a compiled .olean file under DIR (Lake's build/lib/lean)
"""
import argparse
from collections import Counter
import hashlib
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PIN = "d8a83e95f2784780115951f4e26343f0de305676"
TREE = "lean/OAI/NumberTheory/Transcendence"
NS = "OAI.NumberTheory.Transcendence"

PINNED = (
    "MixedTate/Dirichlet/Velocity.lean",
    "MixedTate/Dirichlet/Li.lean",
    "MixedTate/Dirichlet/Proof.lean",
    "MixedTate/Dirichlet/ExamplesSpec.lean",
    "MixedTate/Dirichlet/Examples.lean",
    "MixedTate/Dirichlet/Index.lean",
    "Curves/Integrals/LiStep.lean",
    "Shared/CDer.lean",
    "Proofs/CommonPeriodFields.lean",
    "Proofs/JointPeriods.lean",
)

# Statements quoted in proof.md and source-audit.md: (file, text that must occur verbatim).
QUOTES = (
    ("MixedTate/Dirichlet/Velocity.lean",
     "structure PolylogVelocity (k : ℕ) (V : GalC → CDer) : Prop where\n"
     "  one (σ) : F1 ≤ (V σ).constField\n"
     "  mzv (σ τ) : mzvField ≤ (V σ - V τ).constField\n"
     "  formula (σ : GalC) (d : ℕ) {ξ η : ℂˣ} (he : σ ξ = η)\n"
     "      (hq : ξ.val ∈ qbar) (ho : IsOfFinOrder ξ) :\n"
     "    V σ (pathLi d ξ) =\n"
     "      if d+1 = k then 2 * (d+1 : ℂ) *\n"
     "        (pathLi d η - (-1 : ℂ)^(d+1) * conj (pathLi d η)) else 0\n"),
    ("MixedTate/Dirichlet/Velocity.lean",
     "@[expose] def PolylogVelocityTheorem : Prop :=\n  ∀ k, 2 ≤ k → ∃ V, PolylogVelocity k V\n"),
    ("MixedTate/Dirichlet/Velocity.lean",
     "theorem PolylogVelocityTheorem.assemblyStep [FreeLine] [GeometricGeneric] [HComparisonTheorem]\n"
     "    (hs : ShortF1) (hp : PathConjugates) (hr : Hoffman.Realization) :\n"
     "    PolylogVelocityTheorem := by\n"),
    ("MixedTate/Dirichlet/Li.lean",
     "theorem hasSum_pathLi {ξ : ℂˣ} (h : ‖(ξ : ℂ)‖ ≤ 1) (d : ℕ) (hd : 0 < d) :\n"
     "    HasSum (fun k : ℕ => (ξ : ℂ)^k / (k : ℂ)^(d+1)) (pathLi d ξ)"),
    ("Curves/Integrals/LiStep.lean",
     "def pathLi (d : ℕ) (ξ : ℂˣ) : ℂ :=\n  -straight (liPole ξ) (List.replicate d false ++ [true])\n"),
    ("MixedTate/Dirichlet/ExamplesSpec.lean",
     "  catalan : IntegerBound (∑' m : ℕ, (-1 : ℂ)^m / (2*m+1)^2)\n"),
    ("Proofs/CommonPeriodFields.lean",
     f"theorem {NS}.MixedTate.PolylogVelocityTheorem.assembled :\n"
     f"    {NS}.MixedTate.PolylogVelocityTheorem :=\n"
     f"  @{NS}.MixedTate.PolylogVelocityTheorem.assemblyStep\n"
     f"    (@{NS}.Curves.FreeLine.assembled)\n"
     f"    (@{NS}.MixedTate.GeometricGeneric.assembled)\n"
     f"    (@{NS}.MumfordTate.HComparisonTheorem.assembled)\n"
     f"    (@{NS}.MixedTate.ShortF1.assembled)\n"
     f"    (@{NS}.Curves.PathConjugates.assembled)\n"
     f"    (@{NS}.MixedTate.Hoffman.Realization.assembled)\n"),
)

# Whole-word scans of the raw text, comments included.
RAW_WORDS = ("sorry", "sorryAx", "native_decide", "implemented_by", "unsafe", "extern", "ofReduceBool",
             "reduceBool", "trustCompiler", "skipKernelTC", "addDeclWithoutChecking", "addDecl",
             "run_cmd", "run_elab", "run_meta", "csimp", "unsafeCast", "lcProof", "bv_decide", "axiom",
             "opaque")
DOC_WORDS = ("catalan", "dirichlet", "polylogvelocity", "velocity")
CHAIN_NAMES = ("PolylogVelocity", "DirichletBounds", "DirichletOver", "DLIndex", "IntegerBound")
IDENT = r"[\w.«»'!?₀-₉]+"
# Identifiers of the statement of PolylogVelocity, and the module that must define each of them.
STATEMENT_NAMES = {"GalC": "Groups.Affine.Defs", "CDer": "Shared.CDer", "constField": "Shared.CDer",
                   "F1": "MixedTate.OneField", "mzvField": "MixedTate.MZVField", "qbar": "Basic",
                   "pathLi": "Curves.Integrals.LiStep"}
HEAVY = "Geo.Deligne.AlgHodge"
CONES = (("statement of the velocity theorem", "MixedTate.Dirichlet.Velocity"),
         ("series identification hasSum_pathLi", "MixedTate.Dirichlet.Li"),
         ("DirichletBounds statement", "MixedTate.Dirichlet.ExamplesSpec"),
         ("OpenAI's own conditional step", "MixedTate.Dirichlet.Proof"),
         ("closed velocity theorem", "Proofs.CommonPeriodFields"),
         ("closed DirichletBounds", "Proofs.JointPeriods"))
# Light modules imported by this package's lean/CatalanVelocityOAI/{Statement,Bounds}.lean.
BRIDGE_IMPORTS = ("MixedTate.Dirichlet.Li", "MixedTate.OneField", "MixedTate.MZVField", "Shared.CDer",
                  "Groups.Affine.Defs", "MixedTate.Dirichlet.ExamplesSpec")


def git(repo: Path, *arguments: str) -> str:
    return subprocess.run(("git", "-C", str(repo), *arguments), check=True, capture_output=True,
                          text=True).stdout.strip()


def code_only(text: str) -> str:
    """Remove nested block comments, line comments and string literals. Newlines are kept."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        if text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            if text[i] == "\n":
                out.append("\n")
            i += 1
        elif text.startswith("--", i):
            while i < n and text[i] != "\n":
                i += 1
        elif text[i] == '"':
            i += 1
            while i < n and text[i] != '"':
                if text[i] == "\n":
                    out.append("\n")
                i += 2 if text[i] == "\\" else 1
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def header_imports(text: str) -> list[str]:
    imports = []
    for line in code_only(text).split("\n"):
        line = line.strip()
        if not line or line == "module" or line.startswith("prelude"):
            continue
        match = re.match(r"(?:(?:public|private|meta)\s+)*import\s+(?:all\s+)?(" + IDENT + ")", line)
        if not match:
            break
        imports.append(match.group(1))
    return imports


def import_cone(lean_root: Path, start: str) -> tuple[dict[str, int], Counter]:
    """Local modules reachable from `start` through import lines, with line counts; external roots."""
    local, external, stack = {}, Counter(), [start]
    seen = set()
    while stack:
        module = stack.pop()
        if module in seen:
            continue
        seen.add(module)
        path = lean_root.joinpath(*module.split(".")).with_suffix(".lean")
        if not path.is_file():
            external[module.split(".")[0]] += 1
            continue
        text = path.read_text(encoding="utf-8")
        local[module] = text.count("\n")
        stack.extend(header_imports(text))
    return local, external


def import_graph(lean_root: Path, starts) -> dict[str, list[str]]:
    """Local modules reachable from `starts`, each with the local modules it imports."""
    graph, stack = {}, list(starts)
    while stack:
        module = stack.pop()
        if module in graph:
            continue
        path = lean_root.joinpath(*module.split(".")).with_suffix(".lean")
        if not path.is_file():
            continue
        imports = header_imports(path.read_text(encoding="utf-8"))
        graph[module] = [m for m in imports if lean_root.joinpath(*m.split(".")).with_suffix(".lean").is_file()]
        stack.extend(graph[module])
    return graph


def line_count(lean_root: Path, module: str) -> int:
    return lean_root.joinpath(*module.split(".")).with_suffix(".lean").read_text(encoding="utf-8").count("\n")


def dependents(graph: dict[str, list[str]], target: str) -> set[str]:
    """Modules of the graph that import `target` directly or transitively, `target` included."""
    reverse = {}
    for module, imports in graph.items():
        for imported in imports:
            reverse.setdefault(imported, []).append(module)
    seen, stack = set(), [target]
    while stack:
        module = stack.pop()
        if module in seen or module not in graph:
            continue
        seen.add(module)
        stack.extend(reverse.get(module, ()))
    return seen


def namespace_at(text: str, position: int) -> str:
    scope = []
    for line in re.finditer(r"^(namespace|end)\s+(" + IDENT + r")\s*$", text[:position], re.M):
        if line.group(1) == "namespace":
            scope.append(line.group(2))
        elif scope and scope[-1].split(".")[-1] == line.group(2).split(".")[-1]:
            scope.pop()
    return ".".join(scope)


def assembled_index(tree: Path) -> dict[str, dict]:
    """Every declaration `<Name>.assembled` under the tree, with the `.assembled` names in its body."""
    declaration = re.compile(r"^(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|public)\s+)*"
                             r"(?:theorem|lemma|def|instance)\s+(" + IDENT + r")\.assembled"
                             r"(?:\.\{[^}]*\})?(?![\w.])", re.M)
    boundary = re.compile(r"\n(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|public)\s+)*"
                          r"(?:theorem|lemma|def|instance|structure|class|abbrev|end|namespace|section)\b")
    index = {}
    for path in sorted(tree.rglob("*.lean")):
        text = path.read_text(encoding="utf-8")
        if ".assembled" not in text:
            continue
        matches = list(declaration.finditer(text))
        for position, match in enumerate(matches):
            stop = matches[position + 1].start() if position + 1 < len(matches) else len(text)
            body = text[match.end():stop]
            cut = boundary.search(body)
            if cut:
                body = body[:cut.start()]
            scope = []
            for line in re.finditer(r"^(namespace|end)\s+(" + IDENT + r")\s*$", text[:match.start()], re.M):
                if line.group(1) == "namespace":
                    scope.append(line.group(2))
                elif scope and scope[-1].split(".")[-1] == line.group(2).split(".")[-1]:
                    scope.pop()
            name = ".".join(scope + [match.group(1)])
            if name in index:
                raise SystemExit(f"duplicate assembled declaration {name}")
            index[name] = {"file": path.relative_to(tree).as_posix(), "scope": scope,
                           "inputs": [d.lstrip("@") for d in
                                      re.findall("(" + IDENT + r")\.assembled(?![\w])", body)]}
    return index


def closure(index: dict[str, dict], target: str) -> tuple[dict[str, dict], list]:
    def resolve(name: str, scope: list[str]):
        for depth in range(len(scope), -1, -1):
            candidate = ".".join(scope[:depth] + [name])
            if candidate in index:
                return candidate
        return None

    seen, unresolved, stack = {}, [], [target]
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen[name] = index[name]
        for raw in index[name]["inputs"]:
            found = resolve(raw, index[name]["scope"])
            if found is None:
                unresolved.append((name, raw))
            elif found not in seen:
                stack.append(found)
    return seen, unresolved


def report(repo: Path) -> str:
    out = []
    lean_root, tree = repo / "lean", repo / TREE

    head = git(repo, "rev-parse", "HEAD")
    out.append(f"checkout HEAD: {head}")
    out.append(f"pinned commit: {PIN}  match: {'PASS' if head == PIN else 'FAIL'}")
    out.append(f"commit date: {git(repo, 'log', '-1', '--format=%cI', PIN)}")
    out.append(f"commits reachable from the pin: {git(repo, 'rev-list', '--count', PIN)}")
    dirty = git(repo, "status", "--porcelain", "--", "lean")
    out.append(f"tracked files under lean/ unmodified: {'PASS' if not dirty else 'FAIL'}")
    out.append(f"toolchain: {(lean_root / 'lean-toolchain').read_text(encoding='utf-8').strip()}")

    out.append("")
    out.append("pinned files (SHA-256, Git blob, commits that touched the file up to the pin):")
    for name in PINNED:
        path = tree / name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        blob = git(repo, "rev-parse", f"{PIN}:{TREE}/{name}")
        history = git(repo, "log", "--format=%H", PIN, "--", f"{TREE}/{name}").split()
        out.append(f"  {name}\n    sha256 {digest}\n    blob   {blob}\n    commits {' '.join(history)}")

    out.append("")
    out.append("verbatim statements:")
    for name, quote in QUOTES:
        text = (tree / name).read_text(encoding="utf-8")
        count = text.count(quote)
        line = text[:text.index(quote)].count("\n") + 1 if count else 0
        first = quote.strip().split("\n")[0][:70]
        out.append(f"  {'PASS' if count == 1 else 'FAIL'}  {name}:{line}  {first}")

    out.append("")
    statement_cone = import_graph(lean_root, [f"{NS}.MixedTate.Dirichlet.Velocity"])
    out.append(f"identifiers of the PolylogVelocity statement: declarations with that final name component in the "
               f"{len(statement_cone)} modules of the cone of MixedTate.Dirichlet.Velocity (comments removed):")
    declaration = re.compile(
        r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|public|noncomputable|scoped|local)\s+)*"
        r"(def|abbrev|structure|class|inductive|theorem|lemma|opaque|instance|alias|notation|macro|syntax|export)"
        r"\s+((?:" + IDENT + r"\.)?(" + "|".join(STATEMENT_NAMES) + r"))(?![\w.'])", re.M)
    found = {name: [] for name in STATEMENT_NAMES}
    for module in sorted(statement_cone):
        text = code_only(lean_root.joinpath(*module.split(".")).with_suffix(".lean").read_text(encoding="utf-8"))
        for match in declaration.finditer(text):
            found[match.group(3)].append((module.removeprefix(NS + "."), text[:match.start()].count("\n") + 1,
                                          match.group(1), match.group(2), namespace_at(text, match.start())))
    for name, expected in STATEMENT_NAMES.items():
        bare = [hit for hit in found[name] if hit[3] == name]
        verdict = "PASS" if len(bare) == 1 and bare[0][0] == expected else "FAIL"
        out.append(f"  {verdict}  {name}: " + "; ".join(
            f"{module}:{line} {kind} {full} in namespace {scope.removeprefix(NS + '.') if scope != NS else '(tree root)'}"
            for module, line, kind, full, scope in found[name]))
    header = (tree / "MixedTate/Dirichlet/Velocity.lean").read_text(encoding="utf-8")
    opens = [line.strip() for line in header[:header.index("structure PolylogVelocity")].split("\n")
             if re.match(r"(namespace|end|open|section)\b", line.strip())]
    out.append("  namespace and open commands of Velocity.lean before the structure: " + " | ".join(opens))

    out.append("")
    files = sorted(tree.rglob("*.lean"))
    texts = {path: path.read_text(encoding="utf-8") for path in files}
    out.append(f"tree {TREE}: {len(files)} .lean files, {sum(t.count(chr(10)) for t in texts.values())} lines")
    out.append("whole-word scans over the tree (raw text / with comments and strings removed), hits (files):")
    stripped = {path: code_only(text) for path, text in texts.items()}
    for word in RAW_WORDS:
        pattern = re.compile(r"(?<![\w.])" + re.escape(word) + r"(?![\w])")
        raw = [(len(pattern.findall(text)), path) for path, text in texts.items()]
        code = [(len(pattern.findall(text)), path) for path, text in stripped.items()]
        out.append(f"  {word:24s} raw {sum(c for c, _ in raw):5d} ({sum(1 for c, _ in raw if c):4d})"
                   f"   code {sum(c for c, _ in code):5d} ({sum(1 for c, _ in code if c):4d})")
    axioms = re.compile(r"^\s*(?:(?:private|protected|public|noncomputable|unsafe)\s+)*axiom\s", re.M)
    out.append(f"  axiom declarations in code: {sum(len(axioms.findall(t)) for t in stripped.values())}")
    opaque = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|public|noncomputable)\s+)*opaque\s", re.M)
    out.append(f"  opaque declarations in code: {sum(len(opaque.findall(t)) for t in stripped.values())}"
               " (not inspected by this script)")

    out.append("")
    out.append("import cones (local modules / source lines / external roots):")
    cones = {}
    for label, short in CONES:
        module = f"{NS}.{short}"
        local, external = import_cone(lean_root, module)
        cones[module] = local
        outside = sorted(m for m in local if not m.startswith(NS + "."))
        out.append(f"  {label}: {module.removeprefix(NS + '.')}\n"
                   f"    {len(local)} modules, {sum(local.values())} lines, external {dict(sorted(external.items()))},"
                   f" local modules outside the tree: {outside}")
    closed = cones[f"{NS}.Proofs.CommonPeriodFields"]
    hits = Counter()
    for module in closed:
        text = code_only(lean_root.joinpath(*module.split(".")).with_suffix(".lean").read_text(encoding="utf-8"))
        for word in ("sorry", "native_decide", "implemented_by", "unsafe", "extern"):
            hits[word] += len(re.findall(r"(?<![\w.])" + word + r"(?![\w])", text))
        hits["axiom declarations"] += len(axioms.findall(text))
    out.append("  code-only scan restricted to the cone of Proofs.CommonPeriodFields: "
               + ", ".join(f"{word} {hits[word]}" for word in
                           ("sorry", "native_decide", "implemented_by", "unsafe", "extern", "axiom declarations")))

    bridge = import_graph(lean_root, [f"{NS}.{short}" for short in BRIDGE_IMPORTS])
    out.append(f"  modules imported by this package's Statement.lean and Bounds.lean, with their cones: "
               f"{len(bridge)} modules, {sum(line_count(lean_root, m) for m in bridge)} lines; "
               f"of these in the cone of Velocity: {len(set(bridge) & set(statement_cone))}")
    heavy = f"{NS}.{HEAVY}"
    proof_graph = import_graph(lean_root, [f"{NS}.Proofs.CommonPeriodFields"])
    behind_statement = dependents(statement_cone, heavy)
    behind_proof = dependents(proof_graph, heavy)
    out.append(f"  modules that import {HEAVY} directly or transitively, itself included:")
    out.append(f"    in the cone of MixedTate.Dirichlet.Velocity: {len(behind_statement)}: "
               + ", ".join(sorted(m.removeprefix(NS + '.') for m in behind_statement)))
    out.append(f"    in the cone of Proofs.CommonPeriodFields: {len(behind_proof)} of {len(proof_graph)}"
               f" (bridge modules among them: {len(set(bridge) & behind_proof)})")

    out.append("")
    index = assembled_index(tree)
    by_file = Counter(entry["file"] for entry in index.values())
    out.append(f"`.assembled` declarations under the tree: {len(index)} in {len(by_file)} files")
    for label, target in (("PolylogVelocityTheorem", f"{NS}.MixedTate.PolylogVelocityTheorem"),
                          ("ArchTheorem", f"{NS}.MumfordTate.ArchTheorem"),
                          ("DirichletOverOne", f"{NS}.MixedTate.DirichletOverOne"),
                          ("DirichletBounds", f"{NS}.MixedTate.DirichletBounds")):
        nodes, unresolved = closure(index, target)
        leaves = sum(1 for entry in nodes.values() if not entry["inputs"])
        spread = Counter(entry["file"] for entry in nodes.values())
        out.append(f"  closure of {label}.assembled: {len(nodes)} declarations (target included), "
                   f"{leaves} without inputs, {len(unresolved)} unresolved, {len(spread)} files")
        if label == "PolylogVelocityTheorem":
            for name, count in sorted(spread.items(), key=lambda item: (-item[1], item[0])):
                out.append(f"    {count:4d}  {name}")
            direct = [raw.removeprefix(NS + ".") for raw in index[target]["inputs"]]
            out.append(f"    direct inputs: {', '.join(direct)}")
            arch, _ = closure(index, f"{NS}.MumfordTate.ArchTheorem")
            out.append(f"    of which below MumfordTate.ArchTheorem: {len(set(nodes) & set(arch))}")

    out.append("")
    out.append("documentation coverage (case-insensitive substring hits):")
    documents = [("lean/docs/382.md", lean_root / "docs" / "382.md"),
                 ("lean/formalization.yaml", lean_root / "formalization.yaml"),
                 ("CONTENTS.md", repo / "CONTENTS.md"), ("history.md", repo / "history.md")]
    for label, path in documents:
        text = path.read_text(encoding="utf-8").casefold()
        out.append(f"  {label}: " + ", ".join(f"{word} {text.count(word)}" for word in DOC_WORDS))
    challenges = sorted((lean_root / "ComparatorChallenges").glob("*"))
    named = sorted(path.name for path in challenges if path.is_file()
                   and any(name in path.read_text(encoding="utf-8", errors="replace") for name in CHAIN_NAMES))
    catalan = sorted(path.name for path in challenges if path.is_file()
                     and "catalan" in path.read_text(encoding="utf-8", errors="replace").casefold())
    out.append(f"  lean/ComparatorChallenges: {sum(1 for p in challenges if p.suffix == '.json')} JSON files; "
               f"files naming {'/'.join(CHAIN_NAMES)}: {named}; files mentioning Catalan: {catalan}")
    sources = sorted(repo.glob("preprints/*-December-11-2026/build/main.tex"))
    mentions = {path.parts[-3]: path.read_text(encoding="utf-8", errors="replace").casefold().count("catalan")
                for path in sources}
    out.append(f"  preprints dated December 11, 2026 with build/main.tex: {len(sources)}; "
               f"'catalan' hits in total: {sum(mentions.values())}")
    labels = ("thm:dirichlet", "cor:algebraic")
    for label in labels:
        found = sorted(path.parts[-3] for path in sources
                       if "\\label{" + label + "}" in path.read_text(encoding="utf-8", errors="replace"))
        out.append(f"  \\label{{{label}}} (cited by the Lean docstrings) in those sources: {found}")
    return "\n".join(out) + "\n"


def built_report(repo: Path, built: Path) -> str:
    """Which modules of each cone have a compiled .olean file under `built`. This reads file names only."""
    lean_root = repo / "lean"
    heavy = f"{NS}.{HEAVY}"

    def compiled(module: str) -> bool:
        return built.joinpath(*module.split(".")).with_suffix(".olean").is_file()

    out = ["modules with a compiled .olean file (compiled / in the cone):"]
    groups = [(short, import_graph(lean_root, [f"{NS}.{short}"])) for _, short in CONES]
    groups.insert(0, ("imports of this package's Statement.lean and Bounds.lean",
                      import_graph(lean_root, [f"{NS}.{short}" for short in BRIDGE_IMPORTS])))
    for short, graph in groups:
        done = sorted(m for m in graph if compiled(m))
        missing = sorted(set(graph) - set(done))
        behind = dependents(graph, heavy)
        lines = sum(line_count(lean_root, m) for m in done)
        out.append(f"  {short}: {len(done)} / {len(graph)} modules, {lines} source lines compiled")
        if missing:
            other = [m for m in missing if m not in behind]
            out.append(f"    not compiled: {len(missing)}, of which {len(missing) - len(other)} import {HEAVY}"
                       f" (itself included) and {len(other)} do not")
            if len(missing) <= 12:
                out.append("    " + ", ".join(m.removeprefix(NS + ".") for m in missing))
            elif other and len(other) <= 40:
                out.append("    not compiled and not behind it: " + ", ".join(m.removeprefix(NS + ".") for m in other))
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path, help="path to a checkout of openai/math at the pinned commit")
    parser.add_argument("--check", action="store_true", help="compare with the saved oai-audit.txt")
    parser.add_argument("--built", type=Path, help="Lake library directory (build/lib/lean) to count .olean files in")
    parser.add_argument("--tally-only", action="store_true", help="with --built: print only the count of .olean files")
    arguments = parser.parse_args()
    repo = arguments.checkout.resolve()
    if arguments.tally_only:
        if not arguments.built or arguments.check:
            parser.error("--tally-only needs --built and excludes --check")
        head = git(repo, "rev-parse", "HEAD")
        if head != PIN or git(repo, "status", "--porcelain", "--", "lean"):
            raise SystemExit(f"checkout is at {head} or modified, expected an unmodified {PIN}")
        print(built_report(repo, arguments.built.resolve()), end="")
        return 0
    text = report(repo)
    print(text, end="")
    if "FAIL" in text:
        raise SystemExit("a pinned fact failed")
    if arguments.check:
        if (HERE / "oai-audit.txt").read_text(encoding="utf-8") != text:
            raise SystemExit("oai-audit.txt differs from the recomputed audit")
        print("PASS: recomputed audit matches oai-audit.txt")
    if arguments.built:
        print()
        print(built_report(repo, arguments.built.resolve()), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
