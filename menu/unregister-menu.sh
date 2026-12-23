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

remove_if_match() {
    src="$1"
    dst="$2"
    if [ -f "$dst" ] && [ ! -L "$dst" ] && same_file "$src" "$dst"; then
        rm -f "$dst"
        echo "Removed: $dst"
    elif [ -e "$dst" ] || [ -L "$dst" ]; then
        echo "Preserved changed file: $dst"
    fi
}
remove_if_match "$MENU/callback-star-raiders.desktop" /usr/share/applications/callback-star-raiders.desktop
for SIZE in 86x86 108x108 128x128 172x172; do
    remove_if_match "$MENU/icons/$SIZE/callback-star-raiders.png" \
        "/usr/share/icons/hicolor/$SIZE/apps/callback-star-raiders.png"
done
echo "Menu removal complete; user runtime, ROM, configuration and development trees preserved"
