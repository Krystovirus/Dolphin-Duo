#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Android host preferences for Dolphin Duo. Run on a fresh configured Duo tree."""
from pathlib import Path
import collections
from widecodes import install, catalog
import os
import zipfile
import re
import sys
import xml.etree.ElementTree as ET

# Exact stock display names, including AR titles carrying an author suffix.
NAMES = (
    "Proper 16:9 Widescreen Support",
    "16:9 Aspect Ratio Fix - Normal HUD",
    "16:9 Widescreen v2",
    "16:9 Widescreen",
    "16:9 Aspect Ratio Fix",
    "16:9 Aspect Ratio",
    "Widescreen",
    "16:9",
    "(2007/02/07 02:47:24) Widescreen",
    "(2007/02/06 20:29:25) Widescreen",
)


def stock(root):
    result = {}
    files = sorted(root.glob("G*.ini"))
    for file in files:
        match = re.fullmatch(r"(G[A-Z0-9]{5})(?:r(\d+))?", file.stem)
        if not match:
            continue
        game, rev = match.groups()
        # If any revision-specific INI exists, require an explicit one.
        if rev is None and any(root.glob(game + "r[0-9]*.ini")):
            continue
        key = (game, int(rev or 0))
        choices = []
        section = ""
        for line in file.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line.startswith("["):
                section = line
            if section not in ("[Gecko]", "[ActionReplay]") or not line.startswith("$"):
                continue
            name = line[1:]
            if section == "[Gecko]":
                name = name.partition("[")[0].strip()
            if name.partition('[')[0].strip() in NAMES:
                choices.append((section[1:-1], name))
        if choices:
            system, name = min(choices, key=lambda x: (x[0] != "Gecko", NAMES.index(x[1].partition('[')[0].strip())))
            if choices.count((system, name)) == 1:
                assert key not in result, key
                result[key] = (system, name)
    return result


def update(file, before, after):
    text = file.read_text(encoding="utf-8")
    if text.count(before) != 1:
        raise RuntimeError(f"Unexpected Duo source: {file}: {before!r}")
    file.write_text(text.replace(before, after), encoding="utf-8", newline="\n")


POLICY = r'''// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once

#include <string_view>

namespace DuoProfiles
{
struct Profile
{
  std::string_view id;
  unsigned revision;
  std::string_view system;
  std::string_view name;
};

constexpr Profile catalog[] = {
@CATALOG@
};

constexpr const Profile* Find(std::string_view id, unsigned revision)
{
  for (const auto& entry : catalog)
  {
    if (entry.id == id && entry.revision == revision)
      return &entry;
  }
  return nullptr;
}

enum class Mode : int { Manual, Wide, Profile, UserCode };

constexpr bool Eligible(bool gamecube, bool enabled, bool stereo, bool synced, bool movie,
                        bool hardcore)
{
  return gamecube && enabled && !stereo && !synced && !movie && !hardcore;
}

static_assert(Eligible(true, true, false, false, false, false));
static_assert(!Eligible(false, true, false, false, false, false));
static_assert(!Eligible(true, false, false, false, false, false));
static_assert(!Eligible(true, true, true, false, false, false));
static_assert(!Eligible(true, true, false, true, false, false));
static_assert(!Eligible(true, true, false, false, true, false));
static_assert(!Eligible(true, true, false, false, false, true));

constexpr Mode Choose(bool cheats, bool active_code, bool manual_wide,
                      bool user_override, bool available)
{
  if (cheats && active_code)
    return manual_wide ? Mode::UserCode : Mode::Manual;
  if (user_override)
    return Mode::Manual;
  return cheats && available ? Mode::Profile : Mode::Wide;
}

static_assert(Find("GALE01", 2)->system == "Gecko");
static_assert(Find("GALE01", 0)->system == "Gecko");
static_assert(Find("GALE01", 1)->system == "Gecko");
static_assert(Find("GALE01", 3) == nullptr);
static_assert(Find("GALJ01", 2) == nullptr);
static_assert(Find("G8ME01", 0)->name == "16:9 Aspect Ratio Fix - Normal HUD");
static_assert(Find("GZLE01", 1) == nullptr);
static_assert(Find("SF8E01", 0) == nullptr);
static_assert(Choose(false, false, false, false, true) == Mode::Wide);
static_assert(Choose(true, false, false, false, false) == Mode::Wide);
static_assert(Choose(true, false, false, false, true) == Mode::Profile);
static_assert(Choose(true, true, true, false, true) == Mode::UserCode);
static_assert(Choose(true, true, false, false, true) == Mode::Manual);
static_assert(Choose(true, false, false, true, true) == Mode::Manual);
}  // namespace DuoProfiles
'''

INCLUDES = '''#ifdef __ANDROID__
#include "Core/ActionReplay.h"
#include "Core/Config/DuoProfiles.h"
#include "Core/Config/GraphicsSettings.h"
#include "Core/Config/SessionSettings.h"
#include "Core/GeckoCodeConfig.h"
#include "Core/Movie.h"
#include "Core/NetPlayProto.h"
#include "VideoCommon/OnScreenDisplay.h"
#include "VideoCommon/VideoConfig.h"
#endif
'''

# The static LoadLocalGameIni(id, revision) used by editors stays unmodified.
# Select existing named options on the disposable copy used for this launch.
HOST = r'''#ifdef __ANDROID__
namespace DuoProfiles
{
static void Select(Common::IniFile& local, const std::string& id, u16 revision)
{
  auto& system = Core::System::GetInstance();
  const bool gc = id.size() == 6 && !system.IsWii() && !system.IsTriforce();
  const bool enabled = Config::Get(Config::GFX_DUO_PROFILES);
  if (!Eligible(gc, enabled, Config::Get(Config::GFX_STEREO_MODE) != StereoMode::Off,
                Config::Get(Config::SESSION_CODE_SYNC_OVERRIDE) || NetPlay::IsNetPlayRunning(),
                system.GetMovie().IsRecordingInput() || system.GetMovie().IsPlayingInput(),
                AchievementManager::GetInstance().IsHardcoreModeActive()))
    return;

  const bool cheats = Config::AreCheatsEnabled();
  const Profile* entry = Find(id, revision);
  bool active = false;
  bool manual_wide = false;
  bool user_override = false;
  unsigned matches = 0;
  if (cheats || entry)
  {
    const auto global = SConfig::LoadDefaultGameIni(id, revision);
    const auto inspect = [&](const auto& code, std::string_view kind, bool has_data) {
      if (code.enabled)
      {
        active = true;
        auto name = code.name;
        Common::ToLower(&name);
        manual_wide |= name.find("16:9") != std::string::npos ||
                       name.find("widescreen") != std::string::npos;
      }
      if (entry && entry->system == kind && entry->name == code.name)
      {
        ++matches;
        user_override |= code.user_defined || !has_data;
      }
    };
    for (const auto& code : Gecko::LoadCodes(global, local))
      inspect(code, "Gecko", !code.codes.empty());
    for (const auto& code : ActionReplay::LoadCodes(global, local))
      inspect(code, "ActionReplay", !code.ops.empty());

    if (entry)
    {
      std::vector<std::string> disabled;
      local.GetLines(std::string(entry->system) + "_Disabled", &disabled, false);
      user_override |= std::ranges::find(disabled, "$" + std::string(entry->name)) != disabled.end();
    }
  }

  // Only enable the engine for this session when no unrelated selections can run.
  const bool isolated = !cheats && entry && matches == 1 && !active && !user_override &&
                        Config::GetActiveLayerForConfig(Config::MAIN_ENABLE_CHEATS) ==
                            Config::LayerType::Base;
  if (isolated)
    Config::SetCurrent(Config::MAIN_ENABLE_CHEATS, true);

  const bool native = id == "GUGE69" || id == "GUGP69" || id == "GUGD69" ||
                      id == "GUGF69" || id == "G2NJ13";
  const Mode mode = native && !(cheats && active) ? Mode::UserCode :
      Choose(cheats || isolated, active, manual_wide, user_override, matches == 1);
  std::string_view label = "manual settings";
  if (mode == Mode::Profile && entry)
  {
    local.SetLines(std::string(entry->system) + "_Enabled", {"$" + std::string(entry->name)});
    label = entry->system == "Gecko" ? "Gecko 16:9" : "Action Replay 16:9";
  }
  else if (mode == Mode::UserCode)
    label = native ? "Native 16:9 - enable in game" : "manual 16:9 code";
  else if (mode == Mode::Wide)
    label = entry && !cheats ? "Duo Wide (cheats off)" : "Duo Wide";

  // The stock European Assault AR profile fixes culling only.
  const bool edges_only = mode == Mode::Profile && id == "GONE69";
  if (edges_only)
    label = "Duo Wide + AR culling";
  else if (mode == Mode::Profile && entry->name.find("visibility") != std::string_view::npos)
    label = entry->system == "Gecko" ? "Gecko 16:9 + visibility" : "AR 16:9 + visibility";
  Config::SetCurrent(Config::SESSION_DUO_MODE, static_cast<int>(edges_only ? Mode::Wide : mode));
  const auto status = fmt::format("Duo GC | {} r{} | {}", id, revision, label);
  INFO_LOG_FMT(CORE, "{}", status);
  OSD::AddMessage(status, OSD::Duration::NORMAL);
}
}  // namespace DuoProfiles
#endif

'''

VIDEO = '''  const auto duo_mode = static_cast<DuoProfiles::Mode>(Config::Get(Config::SESSION_DUO_MODE));
  if ((duo_mode == DuoProfiles::Mode::Profile || duo_mode == DuoProfiles::Mode::UserCode) &&
      stereo_mode == StereoMode::Off)
  {
    bWidescreenHack = false;
    aspect_mode = AspectMode::ForceWide;
    bCropToAspectRatio = false;
    bCropCustom = false;
  }
  else if ((duo_mode == DuoProfiles::Mode::Wide || Config::Get(Config::GFX_DUO_WIDE)) &&
           stereo_mode == StereoMode::Off)'''

LABELS = {
    "values": (
        "Automatic 16:9 profiles for GameCube (experimental)",
        "Selects a disc-specific Gecko or AR code at launch, enabling the cheat engine for this session if needed. Falls back to Duo Wide. Some games still hide objects at the edges. Manual codes take priority.",
    ),
    "values-ru": (
        "Автопрофили 16:9 для GameCube (экспериментальная функция)",
        "Выбирает код Gecko или AR по версии диска. При необходимости включает читы на время игры. Без профиля используется Duo Wide. Объекты по краям могут исчезать. Ручные коды имеют приоритет.",
    ),
}


def apply():
    root = Path("Data/Sys/GameSettings")
    install(stock(root), root, Path("../duo-catalog-src/Data/Sys/DolphinX"))
    profiles = catalog(root)
    assert len(profiles) == 546 and ("GALE01", 1) in profiles
    print(len(profiles), "automatic profiles:", collections.Counter(x[0] for x in profiles.values()))
    rows = [f'    {{"{game}", {rev}, "{system}", "{name}"}},'
            for (game, rev), (system, name) in sorted(profiles.items())]
    core = Path("Source/Core/Core")
    config = core / "Config"
    android = Path("Source/Android/app")
    app = android / "src/main"
    settings = app / "java/org/dolphinemu/dolphinemu/features/settings"
    (config / "DuoProfiles.h").write_text(POLICY.replace("@CATALOG@", "\n".join(rows)), encoding="utf-8")
    update(config / "GraphicsSettings.h", "extern const Info<bool> GFX_DUO_WIDE;",
           "extern const Info<bool> GFX_DUO_WIDE;\nextern const Info<bool> GFX_DUO_PROFILES;")
    update(config / "GraphicsSettings.cpp", "const Info<bool> GFX_DUO_WIDE",
           'const Info<bool> GFX_DUO_PROFILES{{System::GFX, "Settings", "DuoProfiles"}, true};\n'
           "const Info<bool> GFX_DUO_WIDE")
    update(config / "SessionSettings.h", "extern const Info<bool> SESSION_USE_FMA;",
           "extern const Info<int> SESSION_DUO_MODE;\nextern const Info<bool> SESSION_USE_FMA;")
    update(config / "SessionSettings.cpp", "const Info<bool> SESSION_USE_FMA",
           'const Info<int> SESSION_DUO_MODE{{System::Session, "GFX", "DuoProfileMode"}, 0};\n'
           "const Info<bool> SESSION_USE_FMA")
    manager = core / "ConfigManager.cpp"
    update(manager, '#include "Core/ConfigManager.h"', '#include "Core/ConfigManager.h"\n\n' + INCLUDES)
    anchor = "Common::IniFile SConfig::LoadLocalGameIni() const"
    update(manager, anchor, HOST + anchor)
    update(manager, "  return LoadLocalGameIni(GetGameID(), m_revision);",
           """  const auto id = GetGameID();
  const auto revision = GetRevision();
  auto local = LoadLocalGameIni(id, revision);
#ifdef __ANDROID__
  if (m_disc_booted_from_game_list)
    DuoProfiles::Select(local, id, revision);
#endif
  return local;""")
    video = core.parent / "VideoCommon/VideoConfig.cpp"
    anchor = '#include "Core/Config/GraphicsSettings.h"'
    update(video, anchor, anchor + '\n#ifdef __ANDROID__\n#include "Core/Config/DuoProfiles.h"\n'
           '#include "Core/Config/SessionSettings.h"\n#endif')
    update(video, "  if (Config::Get(Config::GFX_DUO_WIDE) && stereo_mode == StereoMode::Off)", VIDEO)
    boolean = settings / "model/BooleanSetting.kt"
    # Keep explicit preferences. Only the absent-key defaults change.
    update(boolean, '"RecursiveISOPaths",\n        false', '"RecursiveISOPaths",\n        true')
    update(config / "UISettings.cpp", '"RecursiveISOPaths"}, false};', '"RecursiveISOPaths"}, true};')
    anchor = '    GFX_DUO_WIDE(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, "DuoWide", false),'
    update(boolean, anchor, anchor.replace("DUO_WIDE", "DUO_PROFILES").replace("DuoWide", "DuoProfiles").replace("false", "true") + "\n" + anchor)
    update(boolean, "            MAIN_ENABLE_CHEATS,", "            MAIN_ENABLE_CHEATS,\n            GFX_DUO_PROFILES,")
    presenter = settings / "ui/SettingsFragmentPresenter.kt"
    switch = """        sl.add(
            SwitchSetting(
                context,
                BooleanSetting.GFX_DUO_WIDE,
                R.string.duo_wide,
                R.string.duo_wide_description
            )
        )"""
    update(presenter, switch, switch.replace("DUO_WIDE", "DUO_PROFILES").replace("duo_wide", "duo_profiles") + "\n" + switch)
    for locale, (title, help_text) in LABELS.items():
        path = app / "res" / locale / "duo_wide.xml"
        update(path, "</resources>", f'    <string name="duo_profiles">{title}</string>\n'
               f'    <string name="duo_profiles_description">{help_text}</string>\n</resources>')
        assert len(ET.parse(path).findall("./string")) == 4


if __name__ == "__main__":
    if sys.argv[1] == "--verify":
        with zipfile.ZipFile(sys.argv[2]) as apk:
            dex = b"".join(apk.read(n) for n in apk.namelist() if re.fullmatch(r"classes\d*\.dex", n))
            elf = apk.read("lib/arm64-v8a/libmain.so")
            assert b"DuoProfiles" in dex and b"DuoProfiles" in elf and b"DuoProfileMode" in elf
            assert b"DuoWideHud" not in dex and b"DuoWideHud" not in elf
            root = Path("upstream/Data/Sys/GameSettings")
            expected = catalog(root)
            for path in (root.parent / "DuoCredits").iterdir():
                assert apk.read("assets/Sys/DuoCredits/" + path.name) == path.read_bytes()
            for (game, rev), (system, title) in expected.items():
                data = b""
                for stem in (game + ".ini", f"{game}r{rev}.ini"):
                    path = root / stem
                    if path.exists():
                        ini = apk.read("assets/Sys/GameSettings/" + stem)
                        assert ini == path.read_bytes()
                        data += ini
                assert ("$" + title).encode() in data, game
            print("APK includes", len(expected), "GameCube profile candidates")
    else:
        os.chdir(sys.argv[1])
        apply()
