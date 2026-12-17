#!/bin/sh
# Rebuild the Lean certificate of PER-20261216 from this directory.
#
#   sh replay.sh reduction                                     Mathlib only
#   sh replay.sh challenge                                     Comparator challenge statements
#   OPENAI_MATH=/path/to/openai/math sh replay.sh bridge       light OpenAI statement files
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
