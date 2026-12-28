#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the generated Android selection and display code using isolated host doubles."""
from pathlib import Path
import subprocess
import sys
import tempfile
from culling import catalog
from widecodes import definitions

root = Path(sys.argv[1]).resolve()
source = root / "Source/Core"
manager = (source / "Core/ConfigManager.cpp").read_text(encoding="utf-8")
select = manager[manager.index("namespace DuoProfiles\n{"):].split("#endif", 1)[0]
video = (source / "VideoCommon/VideoConfig.cpp").read_text(encoding="utf-8")
display = video[video.index("  const auto duo_mode ="):].split("#endif", 1)[0]
profiles = catalog(root / "Data/Sys/GameSettings")
assert ("GALE01", 1) in profiles
assert profiles["GALE01", 2][0] == "Gecko"
assert profiles["G8ME01", 0][1].endswith("Normal HUD")
assert all(k[0][0] in "GDP" and len(k[0]) == 6 for k in profiles)
assert len({g for g, _ in profiles}) == 539
assert sum("visibility" in n or "Culling" in n for _, n in profiles.values()) == 19
assert ("G4SP01", 0) not in profiles and ("GMXP70", 0) in profiles
for (game, rev), (system, title) in profiles.items():
    matches = []
    for stem in (game, f"{game}r{rev}"):
        ini = root / "Data/Sys/GameSettings" / (stem + ".ini")
        if ini.exists():
            for kind, name, lines in definitions(ini):
                if kind == "Gecko":
                    name = name.partition("[")[0].strip()
                if (kind, name) == (system, title):
                    matches.append(lines)
    assert len(matches) == 1 and matches[0], (game, rev, title)
test = r'''
#include <algorithm>
#include <cassert>
#include <cctype>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include "Core/Config/DuoProfiles.h"
using u16 = unsigned short;
using namespace std::string_literals;
enum class AspectMode { Auto, ForceWide, Stretch };
enum class StereoMode { Off, On };
namespace Common {
struct IniFile {
  std::map<std::string,std::vector<std::string>> sections;
  void SetLines(std::string s, std::vector<std::string> v) { sections[s]=v; }
  void GetLines(std::string s, std::vector<std::string>* v, bool) const {
    if (sections.count(s)) *v=sections.at(s);
  }
};
void ToLower(std::string* name) { for (char& c:*name) c=std::tolower(c); }
}
struct Code {
  std::string name;
  bool enabled = false, user_defined = false;
  std::vector<int> codes{1}, ops{1};
};
std::vector<Code> gecko, ar;
namespace Gecko { auto LoadCodes(auto&,auto&) { return gecko; } }
namespace ActionReplay { auto LoadCodes(auto&,auto&) { return ar; } }
struct SConfig { static Common::IniFile LoadDefaultGameIni(auto,auto) {return {};} };
namespace Config {
bool GFX_DUO_PROFILES=true, SESSION_CODE_SYNC_OVERRIDE=false, GFX_DUO_WIDE=false, cheats=true;
int SESSION_DUO_MODE=0;
bool& MAIN_ENABLE_CHEATS=cheats;
enum class LayerType { Base, LocalGame };
LayerType layer=LayerType::Base;
auto GetActiveLayerForConfig(bool) {return layer;}
void SetCurrent(bool& key,bool value){key=value;}
StereoMode GFX_STEREO_MODE=StereoMode::Off;
bool AreCheatsEnabled() {return cheats;}
auto Get(auto key) {return key;}
void SetCurrent(int& key,int value) {key=value;}
}
namespace Core {
struct System {
  bool wii=false,triforce=false,record=false,play=false,hardcore=false;
  static System& GetInstance() {static System s; return s;}
  bool IsWii() {return wii;}
  bool IsTriforce() {return triforce;}
  auto& GetMovie() {return *this;}
  bool IsRecordingInput() {return record;}
  bool IsPlayingInput() {return play;}
  bool IsHardcoreModeActive() {return hardcore;}
};
}
using AchievementManager=Core::System;
namespace NetPlay { bool net=false; bool IsNetPlayRunning() { return net; } }
namespace fmt { auto format(auto,auto,auto,auto label) {return label;} }
#define INFO_LOG_FMT(...)
namespace OSD { enum Duration { NORMAL }; void AddMessage(auto,auto) {} }
@SELECT@
using DuoProfiles::Mode;
void check(Mode expected, std::string id="GALE01", u16 rev=2, Common::IniFile local={}) {
  Config::SESSION_DUO_MODE=0;
  auto original=local.sections;
  DuoProfiles::Select(local,id,rev);
  const auto display_mode = expected==Mode::Profile && id=="GONE69" ? Mode::Wide : expected;
  assert(Config::SESSION_DUO_MODE==static_cast<int>(display_mode));
  if (expected==Mode::Profile) {
    auto entry=DuoProfiles::Find(id,rev);
    assert(entry);
    original[std::string(entry->system)+"_Enabled"]={"$"+std::string(entry->name)};
  }
  assert(local.sections==original);
  expected=display_mode;
  auto stereo_mode=Config::GFX_STEREO_MODE;
  bool bWidescreenHack=true,bCropCustom=true,bCropToAspectRatio=true;
  auto aspect_mode=AspectMode::Auto;
@DISPLAY@
  if (expected==Mode::Profile || expected==Mode::UserCode)
    assert(!bWidescreenHack && aspect_mode==AspectMode::ForceWide && !bCropCustom && !bCropToAspectRatio);
  else if (expected==Mode::Wide)
    assert(bWidescreenHack && aspect_mode==AspectMode::Stretch && !bCropCustom && !bCropToAspectRatio);
  else
    assert(bWidescreenHack && aspect_mode==AspectMode::Auto && bCropCustom && bCropToAspectRatio);
}
int main() {
  using namespace Config;
  for (auto entry:DuoProfiles::catalog) {
    ar.clear(); gecko.clear();
    (entry.system=="Gecko"?gecko:ar).push_back({std::string(entry.name)});
    check(Mode::Profile,std::string(entry.id),entry.revision);
  }
  ar.clear();
  auto name=std::string(DuoProfiles::Find("GALE01",2)->name);
  gecko={{name}};
  check(Mode::Profile);
  GFX_DUO_WIDE=true; check(Mode::Profile); GFX_DUO_WIDE=false;
  check(Mode::Wide,"GALE01",1);
  for (auto id:{"GUGE69","GUGP69","GUGD69","GUGF69","G2NJ13"})
    check(Mode::UserCode,id,0);
  check(Mode::Wide,"GUGJ13",0);
  check(Mode::Wide,"GMXP70"); check(Mode::Wide,"G4SP01");
  auto& sys=Core::System::GetInstance();
  sys.wii=true; check(Mode::Manual,"SF8E01"); check(Mode::Manual); sys.wii=false;
  sys.triforce=true; check(Mode::Manual); sys.triforce=false;
  GFX_DUO_PROFILES=false; check(Mode::Manual); GFX_DUO_PROFILES=true;
  cheats=false; check(Mode::Profile); assert(cheats);
  cheats=false; layer=LayerType::LocalGame; check(Mode::Wide); assert(!cheats);
  layer=LayerType::Base;
  ar={{"Other setting",true}}; check(Mode::Wide); assert(!cheats); ar.clear();
  check(Mode::Wide,"G4SP01"); assert(!cheats); cheats=true;
  for (auto flag:{&sys.record,&sys.play,&sys.hardcore,&NetPlay::net,&SESSION_CODE_SYNC_OVERRIDE}) {
    *flag=true; check(Mode::Manual); *flag=false;
  }
  GFX_STEREO_MODE=StereoMode::On; check(Mode::Manual); GFX_STEREO_MODE=StereoMode::Off;
  Common::IniFile disabled;
  disabled.SetLines("Gecko_Disabled", {"$"+name});
  check(Mode::Manual,"GALE01",2,disabled);
  gecko.push_back({name,false,true}); check(Mode::Manual);
  gecko={{name,true}}; check(Mode::UserCode);
  gecko={{"Other setting",true}}; check(Mode::Manual);
  gecko.clear(); check(Mode::Wide);
  std::cout << "PASS " << std::size(DuoProfiles::catalog) << " catalog entries, fallback, exclusions, manual codes and display modes\n";
}
'''
with tempfile.TemporaryDirectory() as tmp:
    cpp = Path(tmp) / "test.cpp"
    cpp.write_text(test.replace("@SELECT@", select).replace("@DISPLAY@", display), encoding="utf-8")
    exe = Path(tmp) / "test.exe"
    subprocess.run(["g++", "-std=c++20", "-I", str(source), str(cpp), "-o", str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
