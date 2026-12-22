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
    hud = duo.replace('GFX_DUO_WIDE', 'GFX_DUO_WIDE_HUD').replace('DuoWide', 'DuoWideHud').replace('duo_wide', 'duo_wide_hud')
    edit(file, anchor, duo+'\n'+hud+'\n'+anchor)

video = 'Source/Core/VideoCommon/'
field = '  bool bWidescreenHack = false;'
edit(video+'VideoConfig.h', field, field+'\n  bool duo_wide_hud = false;')
# Follow the same centered HUD principle as Duo Panorama (Dolphin-Duo d1a469c).
# Both scale and offset must be corrected. Orthographic passes can also be effects.
matrix = video+'VertexShaderManager.cpp'
edit(matrix, '    m_projection_matrix[0] = rawProjection[0];', '''    const float hud_x = g_ActiveConfig.duo_wide_hud ? g_ActiveConfig.fAspectRatioHackW : 1.f;
    const float hud_y = g_ActiveConfig.duo_wide_hud ? g_ActiveConfig.fAspectRatioHackH : 1.f;
    m_projection_matrix[0] = rawProjection[0] * hud_x;''')
for dst, index, dimension in [(3, 1, 'x'), (5, 2, 'y'), (7, 3, 'y')]:
    expr = f'    m_projection_matrix[{dst}] = rawProjection[{index}]'
    edit(matrix, expr+';', expr+' * hud_'+dimension+';')
config = video+'VideoConfig.cpp'
flag = '  const bool old_widescreen_hack = g_ActiveConfig.bWidescreenHack;'
edit(config, flag, flag+'\n  const bool old_duo_hud = g_ActiveConfig.duo_wide_hud;')
edit(config, '  if (old_widescreen_hack != g_ActiveConfig.bWidescreenHack)',
     '''  if (old_widescreen_hack != g_ActiveConfig.bWidescreenHack ||
      old_duo_hud != g_ActiveConfig.duo_wide_hud)''')

# Only override the effective host presentation options. Leave saved settings intact.
after = '  stereo_mode = Config::Get(Config::GFX_STEREO_MODE);'
edit('Source/Core/VideoCommon/VideoConfig.cpp', after, after+'''
#ifdef __ANDROID__
  duo_wide_hud = false;
  if (Config::Get(Config::GFX_DUO_WIDE) && stereo_mode == StereoMode::Off)
  {
    // Presenter adjusts the perspective for the actual surface, including native wide games.
    duo_wide_hud = Config::Get(Config::GFX_DUO_WIDE_HUD);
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
    hud_title, hud_help = (
        ('Duo Wide — пропорции интерфейса', 'Только с Duo Wide. Сохраняет форму двумерных индикаторов. Выключите, если по краям появились полосы или пропали эффекты.')
        if locale == 'values-ru' else
        ('Duo Wide — proportional HUD', 'Requires Duo Wide. Keeps 2D indicators in proportion. Turn off if borders appear or effects disappear.')
    )
    changes[path] = f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="duo_wide">{title}</string>
    <string name="duo_wide_description">{help_text}</string>
    <string name="duo_wide_hud">{hud_title}</string>
    <string name="duo_wide_hud_description">{hud_help}</string>
</resources>
'''

for path, data in changes.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode('utf-8'))
print('Duo Wide applied to', len(changes), 'files')
