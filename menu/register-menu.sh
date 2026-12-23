#!/bin/sh
set -eu

same_file() {
    aa="$(sha256sum "$1")" || return 1
    bb="$(sha256sum "$2")" || return 1
    [ "${aa%% *}" = "${bb%% *}" ]
}

test "$(id -u)" -eq 0
APP=/home/defaultuser/.local/share/callback-star-raiders/app-v0.1
MENU="$APP/menu"
cd "$APP"
sha256sum -c SHA256SUMS

check_target() {
    src="$1"
    dst="$2"
    if [ -L "$dst" ]; then
        echo "Refusing to replace symlink: $dst" >&2
        exit 1
    elif [ -e "$dst" ] && ! same_file "$src" "$dst"; then
        echo "Refusing to overwrite different existing file: $dst" >&2
        exit 1
    fi
}

install_target() {
    src="$1"
    dst="$2"
    dir="$(dirname "$dst")"
    mkdir -p "$dir"
    if [ ! -e "$dst" ]; then
        temp="$(mktemp "$dir/.callback-star-raiders.XXXXXX")"
        if ! cp "$src" "$temp" || ! chmod 644 "$temp" || ! mv "$temp" "$dst"; then
            rm -f "$temp"
            echo "Installation failed: $dst" >&2
            exit 1
        fi
    fi
    same_file "$src" "$dst"
    echo "Installed/verified: $dst"
}

# Check all target paths first; register the desktop launcher last.
for SIZE in 86x86 108x108 128x128 172x172; do
    check_target "$MENU/icons/$SIZE/callback-star-raiders.png" \
        "/usr/share/icons/hicolor/$SIZE/apps/callback-star-raiders.png"
done
check_target "$MENU/callback-star-raiders.desktop" \
    /usr/share/applications/callback-star-raiders.desktop

for SIZE in 86x86 108x108 128x128 172x172; do
    install_target "$MENU/icons/$SIZE/callback-star-raiders.png" \
        "/usr/share/icons/hicolor/$SIZE/apps/callback-star-raiders.png"
done
install_target "$MENU/callback-star-raiders.desktop" \
    /usr/share/applications/callback-star-raiders.desktop

echo "=== CALLBACK APPLICATION MENU REGISTERED ==="
