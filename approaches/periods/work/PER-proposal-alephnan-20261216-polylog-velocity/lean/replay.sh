#!/bin/sh
# Rebuild the Lean certificate of PER-20261216 from this directory.
#
#   sh replay.sh reduction                                     Mathlib only
#   sh replay.sh challenge                                     Comparator challenge statements
#   sh replay.sh recheck                                       second kernel pass, after reduction
#   sh replay.sh recheck-fresh                                 the same from scratch, Mathlib included
#   sh replay.sh recheck-control                               the checker must reject a forged theorem
#   OPENAI_MATH=/path/to/openai/math sh replay.sh bridge       light OpenAI statement files
#   OPENAI_MATH=/path/to/openai/math sh replay.sh recheck-bridge        second kernel pass, after bridge
#   OPENAI_MATH=/path/to/openai/math sh replay.sh recheck-bridge-fresh  the same from scratch
#   OPENAI_MATH=/path/to/openai/math sh replay.sh dryrun       Velocity.lean, Closed.lean against stubs
#   OPENAI_MATH=/path/to/openai/math sh replay.sh velocity     OpenAI's own structure (434 modules)
#   OPENAI_MATH=/path/to/openai/math sh replay.sh closed       OpenAI's proof cone (3,665 modules)
#
# Needs Lean 4.34.1 with Lake on PATH (elan reads lean-toolchain). Lake fetches Mathlib at the pinned
# revision on the first run. `lake exe cache get` downloads compiled Mathlib files instead of
# building them. Which stages were run for this package, and with which result, is in ../replay.md.
set -eu
# Resolve a relative checkout from the caller's directory before changing directory.
case "${OPENAI_MATH:-}" in
  ""|/*) ;;
  *) OPENAI_MATH="$PWD/$OPENAI_MATH" ;;
esac
cd "$(dirname "$0")"
PIN=d8a83e95f2784780115951f4e26343f0de305676

# One temporary directory per run, removed at exit.
tmp=
scratch() {
  [ -n "$tmp" ] || { tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT; }
}

link_openai() {
  : "${OPENAI_MATH:?set OPENAI_MATH to a checkout of openai/math}"
  head=$(git -C "$OPENAI_MATH" rev-parse HEAD)
  [ "$head" = "$PIN" ] || { echo "openai/math is at $head, expected $PIN" >&2; exit 1; }
  dirty=$(git -C "$OPENAI_MATH" status --porcelain --untracked-files=all --ignored -- lean/OAI)
  [ -z "$dirty" ] || { echo "openai/math has local changes under lean/OAI" >&2; exit 1; }
  source_dir=$(CDPATH= cd -P "$OPENAI_MATH/lean/OAI" && pwd -P)
  if [ -e OAI ] || [ -L OAI ]; then
    [ -L OAI ] && [ -d OAI ] && [ "$(CDPATH= cd -P OAI && pwd -P)" = "$source_dir" ] ||
      { echo "existing OAI link or directory does not match the pinned checkout" >&2; exit 1; }
  else
    ln -s "$source_dir" OAI
  fi
}

# Dry run. Compile CatalanVelocityOAI/Velocity.lean and CatalanVelocityOAI/Closed.lean, unmodified,
# against stubs of the two OpenAI modules they import. The stub of the statement module takes
# OpenAI's section header, namespace and `open` lines (lines 18-23 of the pinned file) and the
# declarations `PolylogVelocity` and `PolylogVelocityTheorem` (lines 81-92), over five light modules
# of OpenAI's own import cone. The stub of the proof module declares
# `PolylogVelocityTheorem.assembled` as an axiom. Everything is written to a temporary directory.
# This is NOT a replay: no heavy OpenAI module is compiled, and the axiom stands for OpenAI's proof.
# It needs the bridge stage first.
dry_run() {
  lib=.lake/build/lib/lean
  src=OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean
  v=OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity
  c=OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields
  [ -e "$lib/CatalanVelocityOAI/Statement.olean" ] || { echo "run the bridge stage first" >&2; exit 1; }
  sed -n '82p' "$src" | grep -q '^structure PolylogVelocity ' || { echo "unexpected text at $src:82" >&2; exit 1; }
  sed -n '91p' "$src" | grep -q 'def PolylogVelocityTheorem ' || { echo "unexpected text at $src:91" >&2; exit 1; }
  scratch
  mkdir -p "$tmp/src/$(dirname "$v")" "$tmp/src/$(dirname "$c")"
  {
    cat <<'EOF'
module

public import OAI.NumberTheory.Transcendence.Curves.Integrals.LiStep
public import OAI.NumberTheory.Transcendence.MixedTate.OneField
public import OAI.NumberTheory.Transcendence.MixedTate.MZVField
public import OAI.NumberTheory.Transcendence.Shared.CDer
public import OAI.NumberTheory.Transcendence.Groups.Affine.Defs

/-! STUB for a dry run. Not OpenAI's module: its header and statement text over light imports.
The two namespaces below exist in OpenAI's import cone. They are declared empty here so that
OpenAI's `open` line elaborates. -/

namespace OAI.NumberTheory.Transcendence.MumfordTate
end OAI.NumberTheory.Transcendence.MumfordTate
namespace OAI.NumberTheory.Transcendence.MixedTate.Hoffman
end OAI.NumberTheory.Transcendence.MixedTate.Hoffman

EOF
    sed -n '18,23p' "$src"
    echo
    sed -n '81,92p' "$src"
    echo
    echo 'end OAI.NumberTheory.Transcendence.MixedTate'
  } > "$tmp/src/$v.lean"
  cat > "$tmp/src/$c.lean" <<'EOF'
module

public import OAI.NumberTheory.Transcendence.MixedTate.Dirichlet.Velocity

/-! STUB for a dry run. Not OpenAI's module: the name and type of OpenAI's closed declaration,
with an axiom in place of OpenAI's proof. -/

public section

axiom OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled :
    OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem
EOF
  # Links to the compiled light modules, so that the stubs can sit beside them.
  for root in OAI CatalanVelocityOAI; do
    (cd "$lib" && find "$root" ! -type d) > "$tmp/files"
    sed 's#/[^/]*$##' "$tmp/files" | sort -u | while read -r d; do mkdir -p "$tmp/out/$d"; done
    while read -r f; do ln -s "$PWD/$lib/$f" "$tmp/out/$f"; done < "$tmp/files"
  done
  mkdir -p "$tmp/out/$(dirname "$c")"
  # Never write through a link into the real build directory.
  rm -f "$tmp/out/$v".* "$tmp/out/$c".* "$tmp/out/CatalanVelocityOAI/Velocity".* \
    "$tmp/out/CatalanVelocityOAI/Closed".*
  path="$tmp/out:$(lake env printenv LEAN_PATH)"
  compile() {
    LEAN_PATH="$path" lean -DautoImplicit=false --root="$1" \
      -o "$tmp/out/$2.olean" -i "$tmp/out/$2.ilean" "$1/$2.lean"
  }
  compile "$tmp/src" "$v"
  compile "$PWD" CatalanVelocityOAI/Velocity
  compile "$tmp/src" "$c"
  compile "$PWD" CatalanVelocityOAI/Closed > "$tmp/dryrun.out"
  diff "$tmp/dryrun.out" logs/dryrun.out
}

# Second pass through the Lean kernel with `leanchecker`, the checker shipped with the toolchain.
# It reads the compiled file of a module and replays the declarations of that module in the kernel,
# on top of the module's imports. One module at a time: the checker runs its targets in parallel
# and each run holds the imports in memory. The modules must have been built.
recheck() {
  for m in "$@"; do
    lake env leanchecker "$m"
    echo "rechecked: $m"
  done
}

# Control for the recheck stages. A module with a theorem of `False`, whose proof term has the wrong
# type and was added with the kernel check switched off, compiles, and `#print axioms` lists no
# axiom for it. `leanchecker` must reject it. Everything is written to a temporary directory.
recheck_control() {
  scratch
  mkdir -p "$tmp/control/src" "$tmp/control/out"
  cat > "$tmp/control/src/NegControl.lean" <<'EOF'
import Lean
open Lean

run_cmd Elab.Command.liftCoreM do
  let decl := Declaration.thmDecl
    { name := `NegControl.bad, levelParams := [], type := mkConst ``False, value := mkConst ``True.intro }
  withOptions (fun o => debug.skipKernelTC.set o true) (addDecl decl)

#print axioms NegControl.bad
EOF
  lake env sh -c 'LEAN_PATH="$1/out:$LEAN_PATH" lean --root="$1/src" -o "$1/out/NegControl.olean" "$1/src/NegControl.lean"' \
    sh "$tmp/control" > "$tmp/control/compile.out"
  grep -q "does not depend on any axioms" "$tmp/control/compile.out" ||
    { echo "control: unexpected compiler output" >&2; exit 1; }
  if lake env sh -c 'LEAN_PATH="$1/out:$LEAN_PATH" leanchecker NegControl' sh "$tmp/control" \
      > "$tmp/control/check.out" 2>&1; then
    echo "control: leanchecker accepted a forged declaration" >&2; exit 1
  fi
  grep -q "declaration type mismatch" "$tmp/control/check.out" ||
    { echo "control: unexpected checker output" >&2; cat "$tmp/control/check.out" >&2; exit 1; }
}

for stage in "$@"; do
  case "$stage" in
    reduction)
      lake build CatalanVelocity
      scratch
      lake env lean Audit.lean > "$tmp/Audit.out"
      diff "$tmp/Audit.out" logs/Audit.out
      ;;
    challenge)
      lake build Challenge
      ;;
    recheck)
      recheck CatalanVelocity.Derivation CatalanVelocity.Dilogarithm CatalanVelocity.Main
      ;;
    recheck-fresh)
      # Replays every declaration that CatalanVelocity.Main depends on, those of Mathlib and of
      # Lean's own library included, into an empty kernel environment. Slow.
      lake env leanchecker --fresh -v CatalanVelocity.Main
      ;;
    recheck-control)
      recheck_control
      ;;
    bridge)
      link_openai
      lake build CatalanVelocityOAI
      scratch
      lake env lean AuditOAI.lean > "$tmp/AuditOAI.out"
      diff "$tmp/AuditOAI.out" logs/AuditOAI.out
      ;;
    recheck-bridge)
      link_openai
      recheck CatalanVelocityOAI.Statement CatalanVelocityOAI.Bounds CatalanVelocityOAI.Dirichlet \
        CatalanVelocityOAI.Converse
      ;;
    recheck-bridge-fresh)
      # As recheck-fresh, for everything the four compiled bridges depend on: the reduction, the
      # OpenAI modules they import, Mathlib and Lean's own library.
      link_openai
      lake env leanchecker --fresh -v CatalanVelocityOAI
      ;;
    dryrun)
      link_openai
      dry_run
      ;;
    velocity)
      link_openai
      lake build CatalanVelocityOAI.Velocity
      ;;
    closed)
      link_openai
      lake build CatalanVelocityOAI.Closed
      # Require the real declaration and the four wrappers to report only standard axioms.
      # This audit does not replace fresh kernel replay or statement comparison.
      scratch
      cat > "$tmp/AuditClosed.lean" <<'EOF'
import CatalanVelocityOAI.Closed
#print axioms OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled
#print axioms CatalanVelocity.catalan_transcendental
#print axioms CatalanVelocity.catalan_transcendental_over_qbar_pi
#print axioms CatalanVelocity.catalan_sub_rat_mul_pi_sq_irrational
#print axioms CatalanVelocity.one_pi_sq_catalan_linearIndependent
EOF
      lake env lean --root="$tmp" "$tmp/AuditClosed.lean" > "$tmp/AuditClosed.out"
      cat "$tmp/AuditClosed.out"
      python3 -B -I - "$tmp/AuditClosed.out" <<'PY'
from pathlib import Path
import json
import re
import sys

expected = set(json.loads(Path("Challenge/Closed.json").read_text(encoding="utf-8"))["theorem_names"])
expected.add("OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled")
out = Path(sys.argv[1]).read_text(encoding="utf-8")
reports = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", out)
if len(reports) != 5 or {name for name, _ in reports} != expected:
    raise SystemExit("missing or unexpected closed axiom report")
for name, axioms in reports:
    if set(map(str.strip, axioms.split(","))) != {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit(f"unexpected axioms for {name}")
PY
      ;;
    *)
      echo "unknown stage: $stage" >&2
      exit 2
      ;;
  esac
  if [ "$stage" = dryrun ]; then
    echo "PASS: dryrun against stubs only (velocity is an axiom)"
  else
    echo "PASS: $stage"
  fi
done
