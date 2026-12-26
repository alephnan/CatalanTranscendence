#!/usr/bin/env bash
# Compile unmodified upstream sources in a fresh local directory.
set -euo pipefail
umask 077
work=$(realpath "${1:?Usage: bash build.sh WORK NEW_TOOL_DIR}")
tc="$work/lean-4.34.1-linux"
test -x "$tc/bin/lean"
mkdir "${2:?Supply a new directory for the build}"
cd "$2"
top=$PWD
mkdir bin tmp home objs objs/Comparator objs/Export exporter
export HOME="$top/home" TMPDIR="$top/tmp" PATH="$top/go/bin:$tc/bin:$PATH"
export GIT_TERMINAL_PROMPT=0 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1

clone_checked() {
    git -c credential.helper= -c core.hooksPath=/dev/null clone --quiet --no-tags \
        --depth=1 --revision="$2" "https://github.com/$1.git" "$4"
    test "$(git -C "$4" rev-parse HEAD)" = "$2"
    test "$(git -C "$4" rev-parse HEAD^{tree})" = "$3"
    test -z "$(git -C "$4" status --porcelain)"
}
clone_checked leanprover/comparator d03acab154d269c06e60e4de7e4cc85deebff94b \
    0e1065e165670ee2e0c589a83f94550479b4ede4 comparator
clone_checked leanprover/lean4export 076e8e57707e813375e8f9da8bf989799ace9680 \
    453ea26e6e04de481ae90be77bf1677e6759465c lean4export
clone_checked Zouuup/landrun 69e763080fda1da648f19f3c427fa9321f532e7b \
    f15cf688596483e1823cfa14ad45f1e42b7b8b10 landrun

archive=go1.26.12.linux-amd64.tar.gz
curl -q --fail --silent --show-error --proto '=https' --proto-redir '=https' --location \
    --max-time 180 --retry 2 --remove-on-error -o "$archive" "https://go.dev/dl/$archive"
sha256sum -c - <<'SUMS'
625e6b3f7170876645a980a9c5813c1bba8b3182ba2d06f002b8dcbb599b9f1f  go1.26.12.linux-amd64.tar.gz
eadcc2439fb8654375afdcaf07ebf084cb549ca4ca9220e37edba0f47f602989  landrun/go.sum
SUMS
tar -xzf "$archive"
export GOROOT="$top/go" GOMAXPROCS=1 GOFLAGS=-p=1 GOENV=off GOTOOLCHAIN=local
export GOCACHE="$top/gobuild" GOPATH="$top/gopath" CGO_ENABLED=0 GOTELEMETRY=off
go version
(
    cd landrun
    go mod download
    go mod verify
    test -z "$(git status --porcelain)"
    GOPROXY=off go build -p=1 -trimpath -mod=readonly -o "$top/bin/landrun" ./cmd/landrun
)
# Use the exact local 4.34.1 compiler for both programs. No automatic toolchain switch.
export LEAN_SYSROOT="$tc" LEAN_NUM_THREADS=1 LEAN_PATH="$top/objs"
lean --version
compile_module() {
    local src=$1 path=$2 stem=$3
    (cd "$src" && lean -j1 -s65536 -o "$stem.olean" -c "$stem.c" "$path.lean")
    gcc -fPIC -O2 -I"$tc/include" -c "$stem.c" -o "$stem.o"
}
compile_module lean4export Export/Parse "$top/objs/Export/Parse"
for path in Comparator/Util Comparator/Axioms Comparator/Compare Comparator Main; do
    compile_module comparator "$path" "$top/objs/$path"
done
export LEAN_PATH="$top/exporter"
for path in Export Main; do
    compile_module lean4export "$path" "$top/exporter/$path"
done
ln -s "$tc/lib" lib
link=( -L"$tc/lib/lean" '-Wl,-rpath,$ORIGIN/../lib/lean:$ORIGIN/../lib' -lleanshared -lInit_shared -lm -ldl -lpthread )
gcc -o bin/comparator objs/Main.o objs/Comparator.o objs/Comparator/*.o objs/Export/Parse.o "${link[@]}"
gcc -o bin/lean4export exporter/Main.o exporter/Export.o "${link[@]}"
sha256sum bin/comparator bin/lean4export bin/landrun
