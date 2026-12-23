#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
. /etc/os-release
test "$ID" = sailfishos
TARGET="${SAILFISH_TARGET:-SailfishOS-5.1.0.11-aarch64}"
SOURCE="$ROOT/build/atari800"
test -f "$SOURCE/src/sdl/callback-cockpit.h"
cd "$SOURCE"
mb2 -t "$TARGET" build-init
mb2 -t "$TARGET" build-shell ./autogen.sh
mb2 -t "$TARGET" build-shell ./configure \
    --with-video=sdl2 --with-sound=sdl2 --without-opengl \
    --disable-download --disable-netsio --enable-altirra_bios
mb2 -t "$TARGET" build-shell make -j4
test -x src/atari800
file src/atari800
mkdir -p "$ROOT/build/reference"
cp "$ROOT/reference/reference.c" "$ROOT/build/reference/"
cd "$ROOT/build/reference"
mb2 -t "$TARGET" build-init
mb2 -t "$TARGET" build-shell sh -c '
    gcc -std=c99 -O2 -Wall -Wextra -Werror \
        $(pkg-config --cflags sdl2) reference.c \
        -o callback-control-reference \
        $(pkg-config --libs sdl2)
'
file callback-control-reference
echo "Build complete"
