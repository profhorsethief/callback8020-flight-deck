#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE="$ROOT/build/atari800"
UPSTREAM=63a381884175e3cbfc745ff00dfb3d70d928eb50
test ! -e "$SOURCE" && test ! -L "$SOURCE" || {
    echo "Existing build tree: $SOURCE (not overwritten)" >&2
    exit 1
}
mkdir -p "$ROOT/build"
git clone --branch ATARI800_7_2_1 --depth 1 \
    https://github.com/atari800/atari800.git "$SOURCE"
test "$(git -C "$SOURCE" rev-parse HEAD)" = "$UPSTREAM"
git -C "$SOURCE" apply --check "$ROOT/patches/atari800-7.2.1-callback.patch"
git -C "$SOURCE" apply "$ROOT/patches/atari800-7.2.1-callback.patch"
git -C "$SOURCE" diff --check
echo "Pinned Atari800 source patched: PASS"
