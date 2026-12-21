# Dolphin Duo · Android ARM64

Unofficial dual-screen build of [Dolphin](https://github.com/dolphin-emu/dolphin) with integrated GBA Link. The first candidate targets 2609-398. See [Releases](https://github.com/Krystovirus/Dolphin-Duo/releases) for signed packages.

The patch ports [SapphireRhodonite's Android dual-screen changes](https://github.com/dolphin-emu/dolphin/pull/14745) at 6ea62d8b29ba22e0e2cdc88b4359334a875b6224 to the upstream revision pinned in upstream.txt. Adapted in December 2026 for Android hotkeys, settings search, controller mapping, game cache and display changes. GPL-2.0-or-later for this integration. The Dolphin source tree retains its own [COPYING and per-file licenses](https://github.com/dolphin-emu/dolphin/blob/ff4754bc25541bc47513dd09823c6aee5bc133ac/COPYING).

Use bash build.sh from a clean checkout on Linux with the tools listed in the workflow. No ROMs, BIOS or signing keys are included.
