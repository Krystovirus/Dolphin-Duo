# SPDX-License-Identifier: GPL-2.0-or-later
"""Run after the Duo integration on a clean, pinned Android tree."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else 'upstream')
changes = {}

def edit(name, old, new, n=1):
    path = root / name
    data = changes[path] if path in changes else path.read_text('utf-8')
    if data.count(old) != n:
        raise SystemExit(f'Unexpected source in {name} near {old!r}. No changes written.')
    changes[path] = data.replace(old, new)

app = 'Source/Android/app/'
src = app + 'src/main/'
ui = src + 'java/org/dolphinemu/dolphinemu/features/settings/'
gfx = 'Source/Core/Core/Config/GraphicsSettings.'
edit(app+'build.gradle.kts', '"io.github.krystovirus.dolphinduo"', '"io.github.krystovirus.dolphinduo.wide"')
edit(app+'build.gradle.kts', '"Dolphin Duo"', '"Dolphin Duo Wide"')
for file, anchor in [
    (gfx+'h', 'extern const Info<bool> GFX_WIDESCREEN_HACK;'),
    (gfx+'cpp', 'const Info<bool> GFX_WIDESCREEN_HACK{{System::GFX, "Settings", "wideScreenHack"}, false};'),
    (ui+'model/BooleanSetting.kt', '    GFX_WIDESCREEN_HACK(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, "wideScreenHack", false),'),
    (ui+'ui/SettingsFragmentPresenter.kt', '''        sl.add(
            SwitchSetting(
                context,
                BooleanSetting.GFX_WIDESCREEN_HACK,
                R.string.wide_screen_hack,
                R.string.wide_screen_hack_description
            )
        )''')
]:
    duo = anchor.replace('GFX_WIDESCREEN_HACK', 'GFX_DUO_WIDE').replace('wideScreenHack', 'DuoWide').replace('wide_screen_hack', 'duo_wide')
    edit(file, anchor, duo+'\n'+anchor)

# Only override the effective host presentation options. Leave saved settings intact.
after = '  iCropCustomBottom = Config::Get(Config::GFX_CROP_CUSTOM_BOTTOM);'
edit('Source/Core/VideoCommon/VideoConfig.cpp', after, after+'''
#ifdef __ANDROID__
  if (Config::Get(Config::GFX_DUO_WIDE))
  {
    // Presenter adjusts the perspective for the actual surface, including native wide games.
    bWidescreenHack = true;
    aspect_mode = AspectMode::Stretch;
    bCropToAspectRatio = false;
    bCropCustom = false;
  }
#endif''')
for locale, title, help_text in [
    ('values', 'Duo Wide', 'Expand the 3D view to fit the game window. Overrides aspect and cropping while active. HUD, videos and objects near the edges may look wrong.'),
    ('values-ru', 'Duo Wide — расширенный обзор', 'Расширяет обзор в 3D по размеру окна. Временно заменяет настройки пропорций и обрезки. Возможны искажения интерфейса, роликов и пропадание объектов по краям.')
]:
    path = root / src / 'res' / locale / 'duo_wide.xml'
    if path.exists():
        raise SystemExit(f'{path} already exists')
    changes[path] = f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="duo_wide">{title}</string>
    <string name="duo_wide_description">{help_text}</string>
</resources>
'''

for path, data in changes.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode('utf-8'))
print('Duo Wide applied to', len(changes), 'files')
