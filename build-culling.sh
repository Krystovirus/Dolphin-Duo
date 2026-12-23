#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
cd "$(dirname "$0")"
test "$(grep -c '^python3 ../configure.py ' build.sh)" = 1
src=duo-catalog-src
git init -q "$src"
git -C "$src" fetch --no-tags --depth=1 https://github.com/GamesExObscura/DolphinX.git c47bdabe704fa09329eb975c4cfa25b73354de7a
git -C "$src" -c core.autocrlf=false checkout FETCH_HEAD -- Data/Sys/DolphinX/Profiles/widescreen Data/Sys/DolphinX/Gecko-code-credits.txt Data/Sys/DolphinX/code-attribution.json Data/Sys/GameSettings/GSWE64.ini
driver=$(mktemp ./.build-culling.XXXXXX)
trap 'rm -f -- "$driver"' EXIT
sed '/^python3 \.\.\/configure\.py /a python3 ../culling.py .
/^bash .*checks\/run\.sh/i python3 ../test_culling.py .' build.sh > "$driver"
grep -Fxq 'python3 ../culling.py .' "$driver"
grep -Fxq 'python3 ../test_culling.py .' "$driver"
bash "$driver" "$@"
if [[ ${1:-} != --check ]]; then
    python3 culling.py --verify out/Dolphin-Duo-unsigned.apk
fi
