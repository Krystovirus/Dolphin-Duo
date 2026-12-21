# SPDX-License-Identifier: GPL-2.0-or-later
"""Resolve Dolphin master once, without editing the repository's published pins."""
import tempfile
import os
from pathlib import Path
import re
import subprocess

UPSTREAM = "https://github.com/dolphin-emu/dolphin.git"


def candidate(old, previous, run, remote, compare):
    if not re.fullmatch(r"[a-f0-9]{40}", old):
        raise ValueError("Invalid upstream pin")
    match = re.fullmatch(r"([a-f0-9]{40})\trefs/heads/master\n?", remote)
    if not match:
        raise ValueError("Unexpected upstream master response")
    new = match[1]
    if new != old:
        if not compare(old, new):
            raise ValueError("Upstream diverged from the reviewed pin. Review before updating.")
    code = previous + run
    if not (0 < previous < code < 2100000000):
        raise ValueError("Invalid Android version code")
    return new, str(code), f"master-{new[:10]}-duo.{run}"


def compare_git(base, head):
    # Keep the history check independent of REST quotas and check the exact SHA.
    # Limit history downloads. An out-of-range pin requires a manual review.
    with tempfile.TemporaryDirectory() as repo:
        def git(*args):
            subprocess.run(["git", *args], cwd=repo, check=True, timeout=120)
        git("init", "--bare", "-q")
        git("fetch", "--quiet", "--no-tags", "--depth=4096", "--filter=tree:0", UPSTREAM, head)
        git("merge-base", "--is-ancestor", base, head)
        return True


def main():
    files = [Path(p + ".txt") for p in ("upstream", "version-code", "version-name")]
    old, code, name = (p.read_text("ascii").strip() for p in files)
    remote = subprocess.check_output(
        ["git", "ls-remote", "--exit-code", UPSTREAM,
         "refs/heads/master"], text=True, timeout=60)
    values = candidate(old, int(code), int(os.environ["GITHUB_RUN_NUMBER"]), remote, compare_git)
    print(f"Reviewed base {old} ({name}) -> master {values[0]} ({values[2]})")
    if old == values[0]:
        print("Master is still at the pinned revision. No upstream changes.")
    for path, value in zip(files, values):
        path.write_text(value + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
