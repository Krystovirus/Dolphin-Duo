# SPDX-License-Identifier: GPL-2.0-or-later
"""Import only named GameCube widescreen definitions from pinned data."""
import hashlib
import json
import re
import shutil
from pathlib import Path

DIGEST = 'aff40e0274797a61b3fa5201f22281e8f66fa62bae01b0fd5ca95ebdaadd9a74'
EDGE = set("""G6ME69 GARE5H GBQE78 GD6EB2 GG5E52 GL5E4F GMFE69 GMPE01 GNEE78
GOAE52 GP5E01 GR8E69 GRQE41 GVKE52 GW7E69 GXME52""".split())
REV = {'GALE01': 1, 'GIHE78': 1, 'GM8E01': 2, 'GPOE8P': 1}
MANUAL = {'GEOE08', 'GK4E01', 'GKBEAF', 'GZ3E70'}
EXTRA = {
    # Ralf, https://www.gc-forever.com/forums/viewtopic.php?t=3510
    'GMXP70': ('Ralf', False, '043F0674 00000001'),
    # https://wiki.dolphin-emu.org/forum/Metroid_Prime_(GC)/embed
    'GM8P01': ('Ralf', False, '0400C754 38A00356'),
    'GM8E01': ('gamemasterplc, SuperSamus, Parax', True, """C237D530 00000005
91C1FFFC 3DC03FAA
61CEAAAB 91C1FFF8
C261FFF8 ED330272
81C1FFFC ED6A4824
60000000 00000000
043452A8 C342CB78
045AE898 40000000"""),
    # gamemasterplc, https://www.gc-forever.com/forums/viewtopic.php?t=5241
    'G2ME01': ('gamemasterplc', True, """C230256C 00000002
3DC04000 91C20000
C3420000 00000000
C236D684 00000004
3DC03FAA 61CEAAAB
91C20000 C2620000
ED330272 ED6A4824
60000000 00000000"""),
}


def definitions(path):
    kind = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith(("*", "#")):
            continue
        if line.startswith("["):
            kind = line[1:-1]
            current = None
        elif kind in ("Gecko", "ActionReplay"):
            if line.startswith("$"):
                current = []
                yield kind, line[1:], current
            else:
                assert current is not None, path
                current.append(line)


def install(stock, root, dx):
    files = sorted((dx / "Profiles/widescreen").glob("*.ini"))
    credits = [dx / "Gecko-code-credits.txt", dx / "code-attribution.json"]
    supplement = dx.parent / "GameSettings/GSWE64.ini"
    digest = hashlib.sha256()
    for path in files + credits + [supplement]:
        digest.update(path.name.encode() + b'\0' + path.read_bytes() + b'\0')
    assert digest.hexdigest() == DIGEST and len(files) == 481
    output = root.parent / "DuoCredits"
    output.mkdir(exist_ok=True)
    for path in credits:
        shutil.copyfile(path, output / path.name)
    imported = []
    profiles = dict(stock)
    for rev in (0, 1):
        profiles["GMSJ01", rev] = ("Gecko", "16:9 Widescreen")
    profiles["GONE69", 0] = ("ActionReplay", "Widescreen Hack Culling")

    def add(game, revision, kind, body, source, edge, titles):
        assert re.fullmatch(r"[DGP][A-Z0-9]{5}", game)
        assert body and all(re.fullmatch(r"[a-fA-F0-9]{8} +[a-fA-F0-9]{8}", line) for line in body), game
        title = "Duo 16:9" + (" + visibility" if edge else "") + " - " + source
        dest = root / f"{game}r{revision}.ini"
        existing = dest.read_text(encoding="utf-8") if dest.exists() else ""
        assert "$" + title not in existing
        dest.write_text(existing + f"\n[{kind}]\n$" + title + "\n" + "\n".join(body) + "\n",
                        encoding="utf-8", newline="\n")
        key = (game, revision)
        if game not in MANUAL and (edge or key not in profiles):
            profiles[key] = (kind, title)
        imported.append([game, revision, kind, title, titles])

    for path in files:
        game = path.stem
        blocks = list(definitions(path))
        if game == "GSWE64":
            blocks = [b for b in definitions(supplement) if b[1].partition("[")[0].strip() == "16:9 Widescreen"]
            assert len(blocks) == 1
        if not blocks:
            continue
        kinds = {b[0] for b in blocks}
        assert len(kinds) == 1 and all(b[2] for b in blocks)
        # Compound profiles retain the order of the source's display fixes.
        add(game, REV.get(game, 0), kinds.pop(), [line for _, _, lines in blocks for line in lines],
            "DolphinX", game in EDGE, [title for _, title, _ in blocks])
    for game, (author, edge, data) in EXTRA.items():
        add(game, 0, "Gecko", data.splitlines(), author, edge, ["16:9"])
    assert all("visibility" in profiles[g, 0][1] for g in EDGE)
    auto = [[g, r, k, n] for (g, r), (k, n) in sorted(profiles.items())]
    print("Imported", len(imported), "profiles.", len(auto), "automatic selections.")
    (output / "index.json").write_text(json.dumps(dict(automatic=auto, imported=imported),
                                                  indent=1) + "\n", encoding="utf-8")


def catalog(root):
    data = json.loads((root.parent / "DuoCredits/index.json").read_text(encoding="utf-8"))
    return {(game, rev): (kind, title) for game, rev, kind, title in data["automatic"]}
