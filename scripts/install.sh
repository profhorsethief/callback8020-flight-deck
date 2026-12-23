#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 defaultuser@DEVICE_ADDRESS /path/to/your-own-cartridge.rom" >&2
    exit 2
fi
DEVICE="$1"
ROM="$2"
case "$DEVICE" in
    defaultuser@*) ;;
    *) echo "Specify the ordinary Callback login as defaultuser@DEVICE_ADDRESS" >&2; exit 2;;
esac
test -f "$ROM"
test "$(wc -c < "$ROM")" -eq 8192 || {
    echo "Expected an independently obtained 8 KiB raw compatible cartridge image" >&2
    exit 1
}
test -x "$ROOT/build/atari800/src/atari800"
test -x "$ROOT/build/reference/callback-control-reference"

# The local cartridge is staged outside the Git repository and never
# added to the repository or a distributable release archive.
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$STAGE/bin" "$STAGE/assets" "$STAGE/menu"
cp "$ROOT/build/atari800/src/atari800" "$STAGE/bin/atari800-callback-cockpit"
cp "$ROOT/build/reference/callback-control-reference" "$STAGE/bin/"
cp "$ROOT/reference/reference.bmp" "$STAGE/"
THEME="${CALLBACK_COCKPIT_THEME:-original}"

case "$THEME" in
    original) PANELS="$ROOT/assets" ;;
    generic)  PANELS="$ROOT/assets/generic" ;;
    *)
        echo "Invalid cockpit theme: $THEME" >&2
        exit 2
        ;;
esac

echo "Cockpit theme: $THEME"

cp "$PANELS/cockpit-top.bmp" \
   "$PANELS/cockpit-bottom.bmp" "$STAGE/assets/"

cp "$ROOT/assets/font-small.bmp" \
   "$ROOT/assets/font-large.bmp" "$STAGE/assets/"
cp "$ROOT/config/startup.cfg" "$ROOT/config/diagnostic.XCompose" "$STAGE/"
cp "$ROOT/launcher/launch.sh" "$STAGE/"
cp "$ROM" "$STAGE/star-raiders.rom"
cp "$ROOT/menu/"*.desktop "$ROOT/menu/"*.sh "$STAGE/menu/"
cp -R "$ROOT/menu/icons" "$STAGE/menu/"
chmod 755 "$STAGE/launch.sh" "$STAGE/bin/"* "$STAGE/menu/"*.sh
cd "$STAGE"
sha256sum launch.sh bin/* assets/*.bmp reference.bmp \
    star-raiders.rom startup.cfg diagnostic.XCompose menu/*.desktop \
    menu/*.sh menu/icons/*/*.png > SHA256SUMS
sha256sum -c SHA256SUMS
tar -cf - . | ssh "$DEVICE" '
    set -e
    test "$(id -un)" = defaultuser
    ROOT="$HOME/.local/share/callback-star-raiders"
    APP="$ROOT/app-v0.1"
    mkdir -p "$ROOT"
    if [ -e "$APP" ] || [ -L "$APP" ]; then
        echo "An existing app was found; refusing to replace it" >&2
        exit 1
    fi
    STAGE="$(mktemp -d "$ROOT/.public-install.XXXXXX")"
    trap "rm -rf \"$STAGE\"" EXIT
    tar -xf - -C "$STAGE"
    (cd "$STAGE" && sha256sum -c SHA256SUMS)
    mv "$STAGE" "$APP"
    echo "Runtime installed"
'
echo "Registering the app-menu entry and four icon sizes (developer password required)"
ssh -t "$DEVICE" '
    devel-su /bin/sh "$HOME/.local/share/callback-star-raiders/app-v0.1/menu/register-menu.sh"
'
echo "Open Star Raiders in the application menu"
