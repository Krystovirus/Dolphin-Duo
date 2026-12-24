#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  ""|--check) ;;
  *) echo 'Usage: bash build.sh [--check]' >&2; exit 2 ;;
esac
ref=$(cat upstream.txt)
[[ $ref =~ ^[0-9a-f]{40}$ ]]
code=$(cat version-code.txt)
name=$(cat version-name.txt)
here=$PWD
src=duo-catalog-src
git init -q "$src"
git -C "$src" fetch --no-tags --depth=1 https://github.com/GamesExObscura/DolphinX.git c47bdabe704fa09329eb975c4cfa25b73354de7a
git -C "$src" -c core.autocrlf=false checkout FETCH_HEAD -- Data/Sys/DolphinX/Profiles/widescreen Data/Sys/DolphinX/Gecko-code-credits.txt Data/Sys/DolphinX/code-attribution.json Data/Sys/GameSettings/GSWE64.ini
mkdir upstream
cd upstream
git init -q
git remote add origin https://github.com/dolphin-emu/dolphin.git
git fetch --depth 1 --no-tags origin "$ref"
git checkout -q --detach FETCH_HEAD
test "$(git rev-parse HEAD)" = "$ref"
git apply --check ../duo.patch
git apply ../duo.patch
python3 ../configure.py "$code" "$name"
python3 ../culling.py .
python3 ../test_culling.py .
python3 ../test_scan.py .
bash "$here/checks/run.sh"
if [[ ${1:-} == --check ]]; then
    echo "Patch and host tests passed for $ref. APK compilation skipped."
    exit 0
fi
git -c submodule.Externals/Qt.update=none -c submodule.Externals/FFmpeg-bin.update=none submodule update --init --recursive --depth 1 --jobs 6 -- ':!Externals/Qt' ':!Externals/FFmpeg-bin'
git submodule status --recursive > "$here/submodules.txt"
cd Source/Android
bash gradlew --max-workers=3 --console=plain :app:compileReleaseKotlin
bash gradlew --max-workers=3 --console=plain :app:assembleRelease
cd "$here"
mkdir out
cp upstream/Source/Android/app/build/outputs/apk/release/*unsigned.apk out/Dolphin-Duo-unsigned.apk
python3 verify.py out/Dolphin-Duo-unsigned.apk
python3 culling.py --verify out/Dolphin-Duo-unsigned.apk
cp submodules.txt upstream.txt version-code.txt version-name.txt out/
(cd out && sha256sum *.apk > SHA256SUMS)
