#!/usr/bin/env bash
# Build both tools in a new, private directory outside the checkout.
set -euo pipefail
umask 077
work=$(realpath "${1:?Usage: bash build.sh WORK NEW_TOOL_DIR}")
tc="$work/lean-4.34.1-linux"
test -x "$tc/bin/lean"
mkdir "${2:?Supply a new directory for the build}"
cd "$2"
mkdir tools rust cargo tmp
export TMPDIR="$PWD/tmp" CARGO_HOME="$PWD/cargo" CARGO_TARGET_DIR="$PWD/target"
export PATH="$PWD/rust/bin:$tc/bin:$PATH" GIT_TERMINAL_PROMPT=0
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
if [[ -n "${SSL_CERT_FILE:-}" ]]; then export CARGO_HTTP_CAINFO="$SSL_CERT_FILE"; fi

clone_audit_dependency() {
    git -c credential.helper= -c core.hooksPath=/dev/null clone --quiet --no-tags \
        --depth=1 --revision="$2" "https://github.com/$1.git" "$4"
    test "$(git -C "$4" rev-parse HEAD)" = "$2"
    test "$(git -C "$4" rev-parse HEAD^{tree})" = "$3"
    test -z "$(git -C "$4" status --porcelain --untracked-files=no)"
}
clone_audit_dependency leanprover/lean4export 076e8e57707e813375e8f9da8bf989799ace9680 \
    453ea26e6e04de481ae90be77bf1677e6759465c lean4export
clone_audit_dependency ammkrn/nanoda_lib 7aa17cf6d5aca6a298db935f5a317076db2d1e25 \
    cf94c44954e71bc4085c49337491d23f49513b08 nanoda

# Checksums from the official 2026-12-24 Rust release manifest.
for component in rustc rust-std cargo; do
    archive="$component-1.101.0-x86_64-unknown-linux-gnu.tar.xz"
    curl -q --fail --silent --show-error --proto '=https' --max-time 180 --retry 2 \
        --remove-on-error -o "$archive" "https://static.rust-lang.org/dist/2026-12-24/$archive"
done
sha256sum -c - <<'SUMS'
b5e760944612c80f23247460dbbdfc76974274644e15aed2689652877f4ee8f2  nanoda/Cargo.lock
e4b015cbd2cc8abd44ab79e97f813e9f6053069ef1cb3093829d2f25e1a6baed  rustc-1.101.0-x86_64-unknown-linux-gnu.tar.xz
6114df92459b012144a6cdefd7779549344a115cb145d55541a51cba7719b3b4  rust-std-1.101.0-x86_64-unknown-linux-gnu.tar.xz
3e345d27736d3fd84da125f6d9023c493bceaa3a8a6d5007cb3988a28fbca20e  cargo-1.101.0-x86_64-unknown-linux-gnu.tar.xz
SUMS
for component in rustc rust-std cargo; do
    dir="$component-1.101.0-x86_64-unknown-linux-gnu"
    tar -xf "$dir.tar.xz"
    while IFS= read -r part; do cp -a "$dir/$part"/. rust/; done < "$dir/components"
done
cargo fetch --locked --manifest-path nanoda/Cargo.toml

# Compilation needs no further network access.
rustc -Vv
cargo -V
cargo build --offline --locked --release -j1 --manifest-path nanoda/Cargo.toml --bin nanoda_bin
cp target/release/nanoda_bin tools/
export LEAN_SYSROOT="$tc" LEAN_NUM_THREADS=1 LEAN_PATH="$PWD/tools"
lean --version
for f in Export Main; do
    lean -j1 -s65536 -R lean4export -o tools/"$f".olean -c tools/"$f".c lean4export/"$f".lean
    gcc -fPIC -O2 -I"$tc/include" -c tools/"$f".c -o tools/"$f".o
done
gcc -o tools/lean4export tools/Main.o tools/Export.o -L"$tc/lib/lean" \
    -lleanshared -lInit_shared -lm -ldl -lpthread
sha256sum tools/lean4export tools/nanoda_bin
