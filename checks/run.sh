#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
# Run after applying duo.patch, using JDK 17+ and kotlinc.
set -euo pipefail
cd "$(dirname "$0")"/..
src=upstream/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/dualscreen
tmp=$(mktemp -d)
trap 'rm -f -- "$tmp/Bridge.kt" "$tmp/check.jar"; rmdir -- "$tmp"' EXIT
sed 's/external fun setVisibleDevice(deviceNumber: Int)/fun setVisibleDevice(deviceNumber: Int) { nativeDevices.add(deviceNumber) }/' "$src/GbaHostBridge.kt" > "$tmp/Bridge.kt"
kotlinc checks/*.kt "$src/ExternalDisplayManager.kt" "$src/GbaInputFocusManager.kt" "$tmp/Bridge.kt" -nowarn -include-runtime -d "$tmp/check.jar"
java -jar "$tmp/check.jar"
