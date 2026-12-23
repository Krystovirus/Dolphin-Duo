#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail
cd "$(dirname "$0")"
test "$(grep -c '^python3 ../configure.py ' build.sh)" = 1
driver=$(mktemp ./.build-profiles.XXXXXX)
trap 'rm -f -- "$driver"' EXIT
sed '/^python3 \.\.\/configure\.py /a python3 ../profiles.py .
/^bash .*checks\/run\.sh/i python3 ../test_profiles.py .' build.sh > "$driver"
grep -Fxq 'python3 ../profiles.py .' "$driver"
grep -Fxq 'python3 ../test_profiles.py .' "$driver"
bash "$driver" "$@"
if [[ ${1:-} != --check ]]; then
    python3 profiles.py --verify out/Dolphin-Duo-unsigned.apk
fi
