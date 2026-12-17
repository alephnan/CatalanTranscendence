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
import functools
import hashlib
import json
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
    # Files behind the paraphrase in proof.md Section 5.
    "MixedTate/ArchVelocity.lean",
    "MixedTate/MZVPaths.lean",
    "MixedTate/OneGeometric.lean",
    "MixedTate/TMatrix/Defs.lean",
    "MixedTate/TMatrix/Sys.lean",
    "Curves/Cobar/ArchSpec.lean",
    "MumfordTate/G/ArchDefs.lean",
    "MumfordTate/G/ArchTheorem.lean",
    "Groups/Affine/Defs.lean",
    "Groups/RSys/Defs.lean",
    "Groups/Velocity/Defs.lean",
    "Groups/Velocity/Lie.lean",
    "Groups/Velocity/Weight.lean",
    "Shared/TatePeriod.lean",
    # Used by the Lean check of Proposition B (lean/CatalanVelocityOAI/Converse.lean).
    "Shared/FieldDerivation.lean",
    # OpenAI's own statement about Dirichlet L-values (source-audit.md Section 2).
    "MixedTate/Dirichlet/Over.lean",
    "MixedTate/OverOne.lean",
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
    # Definitions and statements paraphrased in proof.md Section 5 and source-audit.md Section 3.
    ("MumfordTate/G/ArchTheorem.lean",
     "class ArchTheorem : Prop where\n"
     "  comparison {K : IntermediateField ℚ ℂ} (hk : K ≤ qbar)\n"
     "    {n : Type} [DecidableEq n] [Fintype n]\n"
     "    {X : RSys K HT n} (hx : ArchGeometric K X) :\n"
     "    X.ArchComparison\n"),
    ("MumfordTate/G/ArchDefs.lean",
     "structure ArchComparison (X : RSys K HT n) : Prop where\n"),
    ("MumfordTate/G/ArchDefs.lean",
     "  generic : X.Generic\n"),
    ("MixedTate/OneGeometric.lean",
     "class GeometricGeneric : Prop where\n"
     "  over {K : IntermediateField ℚ ℂ} (h : K ≤ qbar) :\n"
     "    (ArchGeometric K).IsHGeneric id\n"),
    ("Curves/Cobar/ArchSpec.lean",
     "def PathConjugates : Prop :=\n"
     "  ∀ σ : GalC,\n"
     "    OrdinaryPairs qbar\n"
     "      (fun _ _ _ X Y => HConjugate σ X.toSys Y.toSys) σ.toRingHom\n"),
    ("MixedTate/MZVPaths.lean",
     "theorem pathLi_match (hp : PathConjugates) {σ : GalC} {ξ η : ℂˣ}\n"
     "    (he : σ ξ = η) (hq : ξ.val ∈ qbar) (ho : IsOfFinOrder ξ) (d) :\n"
     "    HConjugate σ (TMatrix.step d (pathLi d ξ)).toSys (TMatrix.step d (pathLi d η)).toSys :=\n"),
    ("Groups/RSys/Defs.lean",
     "def jump (σ : GalC) : GL n ℂ :=\n  X.P⁻¹ * twist σ X.P\n"),
    ("Groups/RSys/Defs.lean",
     "def «group» : Subgroup (GL n ℂ) :=\n  zSubgroupClosureOver ℚ (Set.range X.gen)\n"),
    ("Groups/RSys/Defs.lean",
     "def torsor : Set (GL n ℂ) :=\n  {q | X.P⁻¹ * q ∈ X.group}\n"),
    ("Groups/RSys/Defs.lean",
     "def Generic : Prop :=\n  zClosureOver K {X.P} = X.torsor\n"),
    ("Groups/Affine/Defs.lean",
     "def DefinedOver (s : Set X) : Prop :=\n  ∀ σ : GalC, Fixes σ K → MapsTo (twist σ) s s\n"),
    ("Groups/Affine/Defs.lean",
     "def zClosureOver (s : Set X) : Set X :=\n"
     "  zClosure (⋃ σ : GalC, ⋃ (_ : Fixes σ K), twist σ '' s)\n"),
    ("Groups/Velocity/Defs.lean",
     "def velocity : CDer →ₗ[ℂ] Matrix n n ℂ where\n  toFun D := (X.P⁻¹).val * X.P.val.map D\n"),
    ("Groups/Velocity/Lie.lean",
     "theorem Generic.exists_velocity (h : X.Generic) {a : Matrix n n ℂ} (ha : a ∈ lieOf X.group) :\n"
     "    ∃ D : CDer, X.velocity D = a := by\n"),
    ("Groups/Velocity/Weight.lean",
     "theorem Pred.IsHGeneric.velocity_map_weight (hp : p.IsHGeneric h) (φ : ℂ →ₗ[ℚ] ℂ) :\n"
     "    ∃ D : CDer, ∀ {n : Type} [DecidableEq n] [Fintype n] {X : RSys K I n},\n"
     "      p X → X.velocity D = (X.wtInf h).map φ := by\n"),
    ("MixedTate/ArchVelocity.lean",
     "theorem velocity_bridge_tate [GeometricGeneric] [HComparisonTheorem]\n"
     "    (σ : GalC) {k : ℤ} (hk : k ≥ 2) (D : CDer) :\n"
     "    ∃ E : CDer, shortField HGeometric ≤ E.constField ∧\n"
     "      ∀ {n : Type} [DecidableEq n] [Fintype n] {p q : TMatrix n},\n"
     "        p.deg = q.deg → HConjugate σ p.toSys q.toSys →\n"
     "        p.toSys.velocityR E = shiftPart q.deg q.deg k (q.toSys.velocityR D) := by\n"),
    ("MixedTate/TMatrix/Sys.lean",
     "def TMatrix.toSys (p : TMatrix n) : HSys n where\n"
     "  P := p.P\n"
     "  T t := p.P⁻¹ * gradeUnit p.deg ((t.1 * t.2)⁻¹) * p.P\n"),
    ("MixedTate/TMatrix/Defs.lean",
     "def step (d : ℕ) (z : ℂ) : TMatrix (Fin 2) :=\n"
     "  ofMatrix ![(d:ℤ)+1, 0] !![tatePeriod ^ (d+1), z; 0, 1] <| by\n"),
    ("Shared/TatePeriod.lean",
     "def tatePeriod : ℂ := 2 * (Real.pi : ℂ) * Complex.I\n"),
    ("Shared/FieldDerivation.lean",
     "theorem derivation_of_independent {ι : Type*} {x : ι → E}\n"
     "    (hx : AlgebraicIndependent K x) (v : ι → E) :\n"
     "    ∃ D : Derivation K E E, ∀ i, D (x i) = v i := by\n"),
    # OpenAI's own Catalan index and its theorem on Dirichlet L-values (source-audit.md Section 2).
    ("MixedTate/Dirichlet/Index.lean",
     "def val : ℂ := LSeries (fun m => i.χ m) i.n\n"),
    ("MixedTate/Dirichlet/Index.lean",
     "def four : DirichletCharacter ℂ 4 := ZMod.χ₄.ringHomComp (Int.castRingHom ℂ)\n"),
    ("MixedTate/Dirichlet/Index.lean",
     "/-- Index for Catalan's constant. -/\n"
     "def catalan : Nontriv :=\n"
     "  ⟨⟨2, 4, four, le_rfl, by decide, four_isPrimitive,\n"
     "    by simpa using four_neg_one⟩, four_ne_one⟩\n"),
    ("MixedTate/Dirichlet/Index.lean",
     "theorem catalan_hasSum :\n"
     "    HasSum (fun m : ℕ => (-1 : ℂ)^m / (2*m+1)^2) catalan.1.val := by\n"),
    ("MixedTate/Dirichlet/Index.lean",
     "theorem catalan_val_eq :\n"
     "    catalan.1.val = ((∑' m : ℕ, (-1 : ℝ)^m / (2*m+1)^2 : ℝ) : ℂ) := by\n"),
    ("MixedTate/Dirichlet/Over.lean",
     "structure DirichletOver (F : IntermediateField qbar ℂ) : Prop where\n"
     "  all : AlgebraicIndependent F DLIndex.val\n"
     "  nontriv : AlgebraicIndependent ↥(F ⊔ mzvField) (fun i : DLIndex.Nontriv => i.1.val)\n"),
    ("MixedTate/OverOne.lean",
     "def DirichletOverOne : Prop := DirichletOver F1\n"),
    ("MixedTate/Dirichlet/Proof.lean",
     "public theorem DirichletOverOne.assemblyStep (h : PolylogVelocityTheorem) :\n"
     "    DirichletOverOne := by\n"),
    ("Proofs/CommonPeriodFields.lean",
     "theorem OAI.NumberTheory.Transcendence.MixedTate.DirichletOverOne.assembled :\n"
     "    OAI.NumberTheory.Transcendence.MixedTate.DirichletOverOne :=\n"
     "  @OAI.NumberTheory.Transcendence.MixedTate.DirichletOverOne.assemblyStep\n"
     "    (@OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled)\n"),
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
# A module of the proof cone for which outside builds report very large memory use; never attempted here.
REPORTED_HEAVY = "Deep.Absolute.PPOmegaAction"
CONES = (("statement of the velocity theorem", "MixedTate.Dirichlet.Velocity"),
         ("series identification hasSum_pathLi", "MixedTate.Dirichlet.Li"),
         ("DirichletBounds statement", "MixedTate.Dirichlet.ExamplesSpec"),
         ("OpenAI's own conditional step", "MixedTate.Dirichlet.Proof"),
         ("closed velocity theorem", "Proofs.CommonPeriodFields"),
         ("closed DirichletBounds", "Proofs.JointPeriods"),
         ("derivation extension lemma used for Proposition B", "Shared.FieldDerivation"),
         ("statement of OpenAI's theorem on Dirichlet L-values", "MixedTate.OverOne"))
# Light modules imported by this package's lean/CatalanVelocityOAI/{Statement,Bounds,Dirichlet,Converse}.lean.
BRIDGE_IMPORTS = ("MixedTate.Dirichlet.Li", "MixedTate.OneField", "MixedTate.MZVField", "Shared.CDer",
                  "Groups.Affine.Defs", "MixedTate.Dirichlet.ExamplesSpec", "Shared.FieldDerivation",
                  "MixedTate.OverOne")


def git(repo: Path, *arguments: str) -> str:
    result = subprocess.run(("git", "-C", str(repo), *arguments), check=True, capture_output=True,
                            text=True)
    # Some Git versions exit zero if any line matched even when other blobs were unreadable.
    # A partial scan cannot support the claim that no other file names these declarations.
    if arguments[0] == "grep" and result.stderr.strip():
        raise SystemExit("incomplete git grep at the pinned checkout: " + result.stderr.splitlines()[0])
    return result.stdout.strip()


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


@functools.lru_cache(maxsize=None)
def module_facts(lean_root: Path, module: str):
    """The import lines and the line count of a local module; None when `lean_root` has no such file."""
    path = lean_root.joinpath(*module.split(".")).with_suffix(".lean")
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    return tuple(header_imports(text)), text.count("\n")


def import_cone(lean_root: Path, start: str) -> tuple[dict[str, int], Counter]:
    """Local modules reachable from `start` through import lines, with line counts; external roots."""
    local, external, stack = {}, Counter(), [start]
    seen = set()
    while stack:
        module = stack.pop()
        if module in seen:
            continue
        seen.add(module)
        facts = module_facts(lean_root, module)
        if facts is None:
            external[module.split(".")[0]] += 1
            continue
        local[module] = facts[1]
        stack.extend(facts[0])
    return local, external


def import_graph(lean_root: Path, starts) -> dict[str, list[str]]:
    """Local modules reachable from `starts`, each with the local modules it imports."""
    graph, stack = {}, list(starts)
    while stack:
        module = stack.pop()
        if module in graph:
            continue
        facts = module_facts(lean_root, module)
        if facts is None:
            continue
        graph[module] = [m for m in facts[0] if module_facts(lean_root, m) is not None]
        stack.extend(graph[module])
    return graph


def line_count(lean_root: Path, module: str) -> int:
    return module_facts(lean_root, module)[1]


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
    declaration = re.compile(r"^(?P<attributes>(?:@\[[^\]]*\]\s*)*)(?:(?:private|protected|public)\s+)*"
                             r"(?P<kind>theorem|lemma|def|instance)\s+(?P<name>" + IDENT + r")\.assembled"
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
            name = ".".join(scope + [match.group("name")])
            if name in index:
                raise SystemExit(f"duplicate assembled declaration {name}")
            index[name] = {"file": path.relative_to(tree).as_posix(), "scope": scope,
                           "kind": match.group("kind"), "attributes": " ".join(match.group("attributes").split()),
                           "line": text[:match.start("kind")].count("\n") + 1,
                           "inputs": [d.lstrip("@") for d in
                                      re.findall("(" + IDENT + r")\.assembled(?![\w])", body)]}
    return index


def resolve(index: dict[str, dict], name: str, scope: list[str]):
    for depth in range(len(scope), -1, -1):
        candidate = ".".join(scope[:depth] + [name])
        if candidate in index:
            return candidate
    return None


def closure(index: dict[str, dict], target: str) -> tuple[dict[str, dict], list]:
    seen, unresolved, stack = {}, [], [target]
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen[name] = index[name]
        for raw in index[name]["inputs"]:
            found = resolve(index, raw, index[name]["scope"])
            if found is None:
                unresolved.append((name, raw))
            elif found not in seen:
                stack.append(found)
    return seen, unresolved


def consumers(index: dict[str, dict], target: str) -> set[str]:
    """Declarations of the index whose closure contains `target`; `target` itself is left out."""
    users = {}
    for name, entry in index.items():
        for raw in entry["inputs"]:
            found = resolve(index, raw, entry["scope"])
            if found is not None:
                users.setdefault(found, set()).add(name)
    seen, stack = set(), [target]
    while stack:
        for user in users.get(stack.pop(), ()):
            if user not in seen:
                seen.add(user)
                stack.append(user)
    return seen - {target}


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
            found[match.group(3)].append((module.removeprefix(NS + "."), text[:match.start(1)].count("\n") + 1,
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
    mentions = [(path.relative_to(tree).as_posix(), number, line.strip())
                for path, text in sorted(texts.items()) if "catalan" in text.casefold()
                for number, line in enumerate(text.split("\n"), 1) if "catalan" in line.casefold()]
    out.append(f"every line of the tree with the substring 'catalan' (any case): {len(mentions)} lines in "
               f"{len({name for name, _, _ in mentions})} files")
    for name, number, line in mentions:
        out.append(f"  {name}:{number}  {line[:110]}")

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
    out.append(f"  modules imported by this package's Statement.lean, Bounds.lean, Dirichlet.lean and Converse.lean, "
               f"with their cones: "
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
    named = f"{NS}.{REPORTED_HEAVY}"
    out.append(f"  {REPORTED_HEAVY} ({line_count(lean_root, named)} lines; outside reports of its memory use are "
               f"in source-audit.md Section 7): in the cone of Proofs.CommonPeriodFields: "
               f"{'yes' if named in proof_graph else 'no'}; in the cone of MixedTate.Dirichlet.Velocity: "
               f"{'yes' if named in statement_cone else 'no'}; imports {HEAVY}: "
               f"{'yes' if named in behind_proof else 'no'}")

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
    velocity = f"{NS}.MixedTate.PolylogVelocityTheorem"
    family = [velocity] + sorted(consumers(index, velocity))
    out.append(f"`.assembled` declarations whose closure contains PolylogVelocityTheorem.assembled: "
               f"{len(family) - 1}; with the theorem itself:")
    for name in family:
        entry = index[name]
        out.append(f"  {entry['kind']} {name.removeprefix(NS + '.')}.assembled  {entry['file']}:{entry['line']}"
                   f"  attributes: {entry['attributes'] or 'none'}")
    declaring = sorted({index[name]["file"] for name in family})
    command = re.compile(r"^(?:@\[[^\]]*\]\s*)*((?:(?:public|private|protected|meta|noncomputable|scoped|local)\s+)*"
                         r"[A-Za-z_#]\w*)", re.M)
    for name in declaring:
        words = Counter(" ".join(word.split()) for word in command.findall(stripped[tree / name]))
        indexed = sum(1 for entry in index.values() if entry["file"] == name)
        complete = set(words) <= {"module", "import", "public import", "public section", "theorem"} \
            and words["theorem"] == indexed
        out.append(f"  {'PASS' if complete else 'FAIL'}  {name}: every command at column 0 is an import, "
                   f"`public section` or an indexed theorem: {dict(sorted(words.items()))}, indexed {indexed}")
    bare = re.compile(r"(?<![\w.«])assembled(?![\w])")
    loose = sorted(path.relative_to(tree).as_posix() for path, text in stripped.items() if bare.search(text))
    out.append(f"  files of the tree with the bare word `assembled` in code (no `<Name>.` before it): {loose}")
    names = "|".join(sorted({name.split(".")[-1] for name in family}))
    hits = git(repo, "grep", "-c", "-E", f"(^|[^A-Za-z0-9_])({names})\\.assembled", PIN, "--", "lean")
    found = dict(line.removeprefix(PIN + ":").rsplit(":", 1) for line in hits.split("\n") if line)
    expected = {f"{TREE}/{name}" for name in declaring}
    out.append(f"  {'PASS' if set(found) == expected else 'FAIL'}  files under lean/ at the pin with a line naming "
               f"`({names}).assembled`: " + ", ".join(f"{path.removeprefix(TREE + '/')} ({count} lines)"
                                                      for path, count in sorted(found.items())))
    configs = []
    for path in sorted((lean_root / "ComparatorChallenges").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        solution = data.get("solution_module", "")
        if solution == NS or solution.startswith(NS + "."):
            configs.append((path.name, solution, data.get("theorem_names", [])))
    out.append(f"  Comparator configurations whose solution module lies in the tree: {len(configs)}; "
               f"solution cone (modules), and whether it holds Proofs.CommonPeriodFields / Proofs.JointPeriods / "
               f"{HEAVY}:")
    closed_names = {name + ".assembled" for name in family}
    for name, solution, theorems in configs:
        cone = import_graph(lean_root, [solution])
        flags = " / ".join("yes" if f"{NS}.{short}" in cone else "no"
                           for short in ("Proofs.CommonPeriodFields", "Proofs.JointPeriods", HEAVY))
        named = sorted(set(theorems) & closed_names)
        out.append(f"    {name}: {solution.removeprefix(NS + '.') or '(tree root)'} ({len(cone)})  {flags}"
                   f"  theorems: {', '.join(t.removeprefix(NS + '.') for t in theorems)}"
                   + (f"  AMONG THE DECLARATIONS ABOVE: {named}" if named else ""))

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
    groups.insert(0, ("imports of this package's Statement.lean, Bounds.lean, Dirichlet.lean and Converse.lean",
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
