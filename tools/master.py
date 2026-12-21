# SPDX-License-Identifier: GPL-2.0-or-later
"""Resolve Dolphin master once, without editing the repository's published pins."""
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen


def candidate(old, previous, run, remote, compare):
    if not re.fullmatch(r"[a-f0-9]{40}", old):
        raise ValueError("Invalid upstream pin")
    match = re.fullmatch(r"([a-f0-9]{40})\trefs/heads/master\n?", remote)
    if not match:
        raise ValueError("Unexpected upstream master response")
    new = match[1]
    if new != old:
        data = compare(old, new)
        if data.get("status") != "ahead" or data.get("merge_base_commit", {}).get("sha") != old:
            raise ValueError("Upstream diverged from the reviewed pin. Review before updating.")
    code = previous + run
    if not (0 < previous < code < 2100000000):
        raise ValueError("Invalid Android version code")
    return new, str(code), f"master-{new[:10]}-duo.{run}"


def compare_git(base, head):
    url = f"https://api.github.com/repos/dolphin-emu/dolphin/compare/{base}...{head}?per_page=1"
    with urlopen(url, timeout=30) as reply:
        return json.load(reply)


def main():
    files = [Path(p + ".txt") for p in ("upstream", "version-code", "version-name")]
    old, code, name = (p.read_text("ascii").strip() for p in files)
    remote = subprocess.check_output(
        ["git", "ls-remote", "--exit-code", "https://github.com/dolphin-emu/dolphin.git",
         "refs/heads/master"], text=True, timeout=60)
    values = candidate(old, int(code), int(os.environ["GITHUB_RUN_NUMBER"]), remote, compare_git)
    print(f"Reviewed base {old} ({name}) -> master {values[0]} ({values[2]})")
    if old == values[0]:
        print("Master is still at the pinned revision. No upstream changes.")
    for path, value in zip(files, values):
        path.write_text(value + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
