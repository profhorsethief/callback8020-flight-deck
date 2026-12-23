#!/bin/sh
set -eu

# The app itself always runs as the ordinary Callback user.
test "$(id -un)" = defaultuser
APP="$(cd "$(dirname "$0")" && pwd)"
STATE="$HOME/.local/share/callback-star-raiders/state-v0.1"
umask 077
mkdir -p "$STATE"

# Avoid duplicate game processes when the menu icon is selected twice.
# Older installations without flock can still run the app.
if command -v flock >/dev/null 2>&1; then
    exec 9>"$STATE/launch.lock"
    flock -n 9 || exit 0
fi

if [ -f "$STATE/launch.log" ]; then
    mv -f "$STATE/launch.log" "$STATE/launch.previous.log"
fi
exec > "$STATE/launch.log" 2>&1

echo "=== CALLBACK STAR RAIDERS v0.1.1 LAUNCH ==="
date
cd "$APP"
sha256sum -c SHA256SUMS

# Rediscover the physical keypad after reboot; never open arbitrary
# other input devices or use an exclusive device grab.
KEYPAD=""
for NODE in /sys/class/input/event*; do
    if [ -r "$NODE/device/name" ] &&
        [ "$(cat "$NODE/device/name")" = mtk-kpd ] &&
        [ -r "/dev/input/$(basename "$NODE")" ]; then
        KEYPAD="/dev/input/$(basename "$NODE")"
        break
    fi
done
if [ -z "$KEYPAD" ]; then
    echo "Callback keypad mtk-kpd not readable; game not started"
    exit 1
fi
echo "Callback keypad: $KEYPAD"

export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-../../display/wayland-0}"
export XCOMPOSEFILE="$APP/diagnostic.XCompose"
export LC_ALL=en_US.utf8
export SDL_VIDEODRIVER=wayland
export SDL_RENDER_DRIVER=software
export LD_PRELOAD="libgcc_s.so.1${LD_PRELOAD:+:$LD_PRELOAD}"

if [ ! -e "$STATE/atari800.cfg" ]; then
    cp "$APP/startup.cfg" "$STATE/atari800.cfg"
fi

echo "=== STARTUP REFERENCE ==="
STATUS=0
"$APP/bin/callback-control-reference" "$APP/reference.bmp" || STATUS=$?
echo "Reference exit status: $STATUS"
if [ "$STATUS" -eq 2 ]; then
    echo "Launch cancelled"
    exit 0
elif [ "$STATUS" -ne 0 ]; then
    echo "Reference failed; game not started"
    exit "$STATUS"
fi

echo "=== GAME START ==="
cd "$STATE"
export CALLBACK_FIRE_EVDEV="$KEYPAD"
export CALLBACK_KEYPAD_MAP=1
export CALLBACK_COCKPIT_DIR="$APP/assets"

# No flight-test timeout: the normal app runs until closed.
exec "$APP/bin/atari800-callback-cockpit" \
    -config "$STATE/atari800.cfg" \
    -atari -ntsc \
    -cart "$APP/star-raiders.rom" \
    -cart-type 1 \
    -windowed -win-width 480 -win-height 340 \
    -stretch full -fit-screen width \
    -image-aspect real -host-aspect-ratio 3:4 \
    -sound
