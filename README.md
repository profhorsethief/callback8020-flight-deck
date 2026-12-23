# Callback 8020 Flight Deck

An unofficial open-source Callback 8020 adaptation layer for the Atari800
emulator. Designed for users who already possess a compatible Star Raiders
cartridge image.

## Features

- Physical D-pad steering and center-button fire using the native keypad.
- Direct numeric keypad commands with no mode cycling.
- Aspect-preserving 480×640 portrait composition and separate live readouts.
- Green Flight Deck typography and a startup control guide.
- Native application-menu launcher, local settings and diagnostic logs.

The original game is run by Atari800; this project does not reimplement the
game or distribute the cartridge image. This project is not affiliated with
Atari, the game publisher, or the manufacturer of the Callback.

## Status: v0.1 source-release candidate

The original personal build has been accepted on a Callback 8020 running
Sailfish OS 5.3.0.22, built with the Sailfish 5.1.0.11 aarch64 Platform SDK.
The fresh GitHub checkout, SDK build and isolated runtime installation
have passed validation. Fresh-device menu registration and other OS
versions or device variants are not yet validated.

## What is included

The pinned Atari800 7.2.1 source patch adds the Callback keypad adapter and
the cockpit renderer. The startup guide is a separate small SDL2 program.
The package includes the original cockpit artwork supplied by
@profhorsethief, optional generic panels, generated font atlases,
and launcher icons.

## Build from source

Requirements: Linux development host, Git, Bash, GCC/autotools in the Sailfish
Platform SDK, an initialized aarch64 SDK tooling/target, SDL2 development
files and Atari800 build dependencies. The tested SDK target name was
SailfishOS-5.1.0.11-aarch64; set SAILFISH_TARGET if your installed target
uses another name. The direct installation below requires device developer
mode and SSH access as defaultuser.

Outside the SDK:

    bash scripts/fetch-source.sh

Enter your installed Sailfish Platform SDK chroot, then from the project
directory:

    bash scripts/build.sh

The upstream version is pinned to tag ATARI800_7_2_1,
commit 63a381884175e3cbfc745ff00dfb3d70d928eb50.
The build enables the upstream Altirra OS/BASIC option rather than bundling
a proprietary Atari BIOS file. The first public binary release will also
review and preserve the precise upstream firmware notices.

## Install (candidate; requires fresh-device validation)

Return to the normal Linux host shell. Supply your own legally obtained
compatible raw 8 KiB cartridge dump (not included), and your own device
address. Keep the ROM outside the Git directory.

    bash scripts/install.sh defaultuser@DEVICE_ADDRESS /absolute/path/to/your-own-cartridge.rom

The installer stages the ROM privately and transfers it only to the
designated device. It refuses to overwrite an existing v0.1 runtime.
Developer/root privileges register only the one launcher entry and four
icon sizes; the emulator runs as defaultuser. Sailjail is disabled for this
individual local application to permit the tested direct keypad read.
No global sandbox settings or input permissions are changed.

The app uses the native mtk-kpd keypad name, checks asset integrity, displays
the reference guide, then starts the emulator. F1/F2 retain their existing
system roles. State and logs live in the user's local data directory.

### Cockpit artwork options

The original artwork is installed by default. To install the generic
cockpit instead, use:

    CALLBACK_COCKPIT_THEME=generic bash scripts/install.sh defaultuser@DEVICE_ADDRESS /absolute/path/to/your-own-cartridge.rom

Both options use the same green instrument typography.
No emulator recompilation is required.

The original cockpit artwork, including its photograph, is included
with permission. No additional license for third-party material in
those panels is asserted.

The included BMP panels are 480×140 each. Users may substitute artwork they
are authorized to use by replacing the development asset BMPs before
installation. Generate the provided generic panels again with
python3 assets/generate-panels.py (Pillow required).
Do not distribute copyrighted artwork or ROMs with this repository.

## Controls

| Key | Function |
|---|---|
| D-pad | Steer |
| Center | Fire |
| Left softkey / right softkey | Select / Start |
| 1 / 3 | Decelerate / Accelerate |
| 2 | Shields |
| 4 / 6 | Front / rear view |
| 5 | Attack computer |
| 7 / 8 | Galactic chart / sector scan |
| 9 | Hyperwarp |
| * | Select target |
| 0 | Stop |
| # | Tracking |

The reference waits for 12 seconds or for release of the right softkey.

## Licensing and attribution

Atari800 was originally written by David Firth and is maintained by the
Atari800 Development Team. The upstream project is licensed under the GNU
General Public License, version 2 or later. See COPYING and the original
upstream notices in UPSTREAM-README.txt.

The recommended license for the Callback-specific source and generic assets
is GPL-2.0-or-later, compatible with Atari800. The repository owner must
confirm adoption of that license before making this candidate public.
The reference's rasterized DejaVu labels retain their corresponding font
notices under licenses/.

No cartridge ROM, proprietary firmware, personal settings, captured
framebuffers or telemetry RAM files are included. For binary releases,
provide the complete corresponding source, including the exact upstream
revision, patches, build/installation scripts and required license notices,
in accordance with the applicable licenses.
