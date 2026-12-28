# SPDX-License-Identifier: GPL-2.0-or-later
"""Configure a separate ARM64 application. Only run inside a fresh Dolphin checkout."""
from pathlib import Path
import shutil, re, sys, os, xml.etree.ElementTree as ET
code, version = sys.argv[1:]
if not (code.isdecimal() and 0 < int(code) < 2100000000 and re.fullmatch(r'[\w.-]{1,60}', version)):
    raise SystemExit('Invalid Duo version')
app = Path('Source/Android/app')
gradle = app / 'build.gradle.kts'
data = gradle.read_text('utf-8')
def change(old, new):
    global data
    if data.count(old) != 1:
        raise SystemExit(f'Unexpected Android Gradle file near {old!r}. Review the upstream change.')
    data = data.replace(old, new)
change('applicationId = "org.dolphinemu.dolphinemu"', 'applicationId = "io.github.krystovirus.dolphinduo"')
change('versionCode = getBuildVersionCode()', 'versionCode = ' + code)
change('versionName = getGitVersion()', 'versionName = "' + version + '"')
change('"app_name_suffixed", "Dolphin Emulator"', '"app_name_suffixed", "Dolphin Duo"')
# Preview builds must never install over the release app or each other.
if version.endswith("-preview") or version.startswith("master-"):
    master = version.startswith("master-")
    suffix = "dev" + version.split("-")[1] if master else "preview" + version.split("-")[0]
    label = "Duo Master " + version.split("-")[1][:7] if master else "Dolphin Duo " + version.split("-")[0] + " Test"
    change('applicationId = "io.github.krystovirus.dolphinduo"',
           f'applicationId = "io.github.krystovirus.dolphinduo.{suffix}"')
    change('"app_name_suffixed", "Dolphin Duo"', f'"app_name_suffixed", "{label}"')
change('abiFilters += listOf("arm64-v8a", "x86_64")','abiFilters += listOf("arm64-v8a")')
change('ndkVersion = "30.0.15729638"', 'ndkVersion = "30.0.16248370"')
change('version = "3.25.0+"','version = "3.31.6"')
change('"-DCMAKE_BUILD_TYPE=RelWithDebInfo"', '''"-DCMAKE_BUILD_TYPE=Release",
                    "-DENABLE_TESTS=OFF", "-DUSE_MGBA=ON",
                    "-DENABLE_CCACHE=ON"''')
change('//targets("main"', 'targets("main"')
if not shutil.which("ccache"): change("-DENABLE_CCACHE=ON", "-DENABLE_CCACHE=OFF")
manifest = (app/'src/main/AndroidManifest.xml').read_text('utf8')
if manifest.count('$'+'{applicationId}.') < 2 or 'org.dolphinemu.dolphinemu.' in manifest:
    raise SystemExit('Check Android authorities before packaging')
java = app/'src/main/java/org/dolphinemu/dolphinemu'
# Keep Dolphin's own imports unchanged. NetPlay and optional NAND imports may move.
presenter = (java/'ui/main/MainPresenter.kt').read_text('utf8')
imports = [line for line in presenter.splitlines() if line.startswith("import ")]
if len(set(imports)) != len(imports) or any(
    imports.count("import org.dolphinemu.dolphinemu." + name) != 1
    for name in ("activities.EmulationActivity", "features.dualscreen.GbaBootManager",
                 "features.netplay.ui.NetplaySetupActivity")
):
    raise SystemExit("Check MainPresenter imports after applying the Android patch")
if "GbaBootManager.launchGameBoyPlayer(activity, path)" not in presenter:
    raise SystemExit("Missing Game Boy Player launch path")
def require(path,*symbols):
    data = Path(path).read_text('utf8')
    for s in symbols:
        if s not in data:
            raise SystemExit(f'Missing {s} in {path}')
require(java/'features/dualscreen/ExternalDisplayManager.kt','DISPLAY_CATEGORY_PRESENTATION','GBA_SCREEN','InvalidDisplayException')
require(java/'features/dualscreen/GbaHostBridge.kt','fun onFrame','fun onGameChanged','fun onCoreStopped')
require(java/'features/settings/ui/SettingsFragmentPresenter.kt','addGbaLinkSettings','addGbaPadSubSettings','getGbaPad','gba_bios_path')
require(java/'activities/EmulationActivity.kt','externalDisplayManager.start()', 'externalDisplayManager.stop()', 'GbaBootManager.continueAfterBiosCheck')
require('Source/Android/jni/MainAndroid.cpp','return CreateAndroidGBAHost')
require('Source/Android/jni/AndroidCommon/IDCache.cpp','features/dualscreen/GbaHostBridge','"onFrame"')
require('Source/Android/jni/CMakeLists.txt','AndroidGBAHost.cpp')
require('Source/Core/Core/HW/SI/SI_Device.cpp','SIDEVICE_GC_GBA_EMULATED')
actions = re.findall(r'const val MENU_ACTION_(\w+) = (\d+)',(java/'activities/EmulationActivity.kt').read_text('utf8'))
if len({n for k,n in actions}) != len(actions) or not {'TOGGLE_GBA_SCREEN','GBA_PACKS','RESET'} <= {k for k,n in actions}:
    raise SystemExit('Review menu action IDs')
for file in (app/'src/main/res').glob('layout*/fragment_emulation.xml'):
    ET.parse(file)
for name in ['strings','arrays']:
    ET.parse(app/f'src/main/res/values/{name}.xml')
# Validate the Android profile on pinned and upstream check-only builds.
settings = java/'features/settings'
require(settings/'model/BooleanSetting.kt', 'GFX_DUO_WIDE(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, "DuoWide", false)')
require(settings/'ui/SettingsFragmentPresenter.kt', 'BooleanSetting.GFX_DUO_WIDE,', 'R.string.duo_wide_description')
require('Source/Core/Core/Config/GraphicsSettings.cpp', 'GFX_DUO_WIDE{{System::GFX, "Settings", "DuoWide"}, false}')
require('Source/Core/VideoCommon/VideoConfig.cpp', 'Config::Get(Config::GFX_DUO_WIDE) && stereo_mode == StereoMode::Off')
for locale in ('values', 'values-ru'):
    strings = ET.parse(app/'src/main/res'/locale/'duo_wide.xml').getroot()
    if [node.get('name') for node in strings] != ['duo_wide', 'duo_wide_description']:
        raise SystemExit(f'Review Duo Wide resources for {locale}')
gradle.write_text(data,'utf8')
print('Duo checks passed',code,version)
