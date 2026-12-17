#!/bin/sh
# Rebuild the Lean certificate of PER-20261216 from this directory.
#
#   sh replay.sh reduction                                     Mathlib only
#   sh replay.sh challenge                                     Comparator challenge statements
#   OPENAI_MATH=/path/to/openai/math sh replay.sh bridge       light OpenAI statement files
#   OPENAI_MATH=/path/to/openai/math sh replay.sh dryrun       Velocity.lean, Closed.lean against stubs
#   OPENAI_MATH=/path/to/openai/math sh replay.sh velocity     OpenAI's own structure (434 modules)
#   OPENAI_MATH=/path/to/openai/math sh replay.sh closed       OpenAI's proof cone (3,665 modules)
#
# Needs Lean 4.34.1 with Lake on PATH (elan reads lean-toolchain). Lake fetches Mathlib at the pinned
# revision on the first run. `lake exe cache get` downloads compiled Mathlib files instead of
# building them. Which stages were run for this package, and with which result, is in ../replay.md.
set -eu
cd "$(dirname "$0")"
PIN=d8a83e95f2784780115951f4e26343f0de305676

link_openai() {
  : "${OPENAI_MATH:?set OPENAI_MATH to a checkout of openai/math}"
  head=$(git -C "$OPENAI_MATH" rev-parse HEAD)
  [ "$head" = "$PIN" ] || { echo "openai/math is at $head, expected $PIN" >&2; exit 1; }
  [ -e OAI ] || ln -s "$OPENAI_MATH/lean/OAI" OAI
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
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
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

for stage in "$@"; do
  case "$stage" in
    reduction)
      lake build CatalanVelocity
      lake env lean Audit.lean | diff - logs/Audit.out
      ;;
    challenge)
      lake build Challenge
      ;;
    bridge)
      link_openai
      lake build CatalanVelocityOAI
      lake env lean AuditOAI.lean | diff - logs/AuditOAI.out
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
      ;;
    *)
      echo "unknown stage: $stage" >&2
      exit 2
      ;;
  esac
  echo "PASS: $stage"
done
