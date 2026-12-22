# SPDX-License-Identifier: GPL-2.0-or-later
"""After the GBA port, before building. All anchors must be unique."""
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path("Source")
core = root/"Core"
video = core/"VideoCommon"
main = root/"Android/app/src/main"
features = main/"java/org/dolphinemu/dolphinemu/features"

def edit(path, old, new):
    text = path.read_text("utf8")
    if text.count(old) != 1:
        raise SystemExit(f"Review {path}: {old[:80]!r}")
    path.write_text(text.replace(old, new), "utf8")

for path, decl in [
    (core/"Core/Config/GraphicsSettings.h", 'extern const Info<int> GFX_DUO_PANORAMA;'),
    (core/"Core/Config/GraphicsSettings.cpp", 'const Info<int> GFX_DUO_PANORAMA{{System::GFX, "Settings", "DuoPanorama"}, 0};')
]:
    edit(path, '// Graphics.Settings\n', '// Graphics.Settings\n'+decl+'\n')
edit(video/'VideoConfig.h','  bool bWidescreenHack = false;',
     '  int duo_panorama = 0;\n  bool bWidescreenHack = false;')
end = '  vertex_loader_type = Config::Get(Config::GFX_VERTEX_LOADER_TYPE);'
edit(video/'VideoConfig.cpp', end, end+'''
  // Effective values only. Keep the saved per-game/global configuration intact.
  duo_panorama = Config::Get(Config::GFX_DUO_PANORAMA);
  if (duo_panorama < 1 || duo_panorama > 3 || stereo_mode != StereoMode::Off)
    duo_panorama = 0;
  if (duo_panorama)
  {
    aspect_mode = AspectMode::Auto;
    bWidescreenHack = duo_panorama != 3;
    bCropCustom = bCropToAspectRatio = false;
    iEFBScale = EFB_SCALE_AUTO_INTEGRAL;
  }''')
edit(video/'VideoConfig.cpp','  const AspectMode old_aspect_mode =',
     '  const int old_panorama = g_ActiveConfig.duo_panorama;\n  const AspectMode old_aspect_mode =')
edit(video/'VideoConfig.cpp','if (old_aspect_mode != g_ActiveConfig.aspect_mode)',
     'if (old_aspect_mode != g_ActiveConfig.aspect_mode || old_panorama != g_ActiveConfig.duo_panorama)')
header=video/'DuoPanorama.h'
if header.exists(): raise SystemExit('Upstream now ships DuoPanorama.h')
header.write_text('''// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
namespace DuoPanorama
{
// Expand horizontally only. Never zoom a wider title into a narrower screen.
constexpr float Target(float source, int w, int h)
{
  return source > 0 && h > 0 && w > 0 && float(w) / h > source ? float(w) / h : source;
}
constexpr float HudScale(int mode, float horizontal)
{
  return mode == 1 && horizontal > 0 && horizontal < 1 ? horizontal : 1.f;
}
constexpr int EdgeInset(int size)
{
  return size >= 128 ? size / 64 : 0;
}
}
''',encoding='utf8')
for cpp in ['VertexShaderManager.cpp','Present.cpp']:
    edit(video/cpp,'#include "VideoCommon/VideoConfig.h"',
        '#include "VideoCommon/DuoPanorama.h"\n#include "VideoCommon/VideoConfig.h"')
edit(video/'Present.cpp','  if (g_ActiveConfig.stereo_per_eye_resolution_full)\n  {',
'''  // Keep the source ratio computed by VI and the anamorphic heuristic. Dolphin
  // passes source/target to the perspective projection, not to a pixel stretcher.
  if (allow_stretch && (g_ActiveConfig.duo_panorama == 1 || g_ActiveConfig.duo_panorama == 2))
    resulting_aspect_ratio = DuoPanorama::Target(resulting_aspect_ratio, m_backbuffer_width,
                                                 m_backbuffer_height);

  if (g_ActiveConfig.stereo_per_eye_resolution_full)
  {''')
edit(video/'VertexShaderManager.cpp','    m_projection_matrix[0] = rawProjection[0];',
'''    // Scale translation as well as X to keep centered sprites centered.
    const float hud = DuoPanorama::HudScale(g_ActiveConfig.duo_panorama,
                                             g_ActiveConfig.fAspectRatioHackW);
    m_projection_matrix[0] = rawProjection[0] * hud;''')
edit(video/'VertexShaderManager.cpp','    m_projection_matrix[3] = rawProjection[1];',
     '    m_projection_matrix[3] = rawProjection[1] * hud;')
blit='    m_post_processor->BlitFromTexture(target_rc, source_rc, source_texture);'
edit(video/'Present.cpp',blit,'''    // Fallback for 2D and games that cull off-camera objects. Paint only the
    // side margins from narrow strips. The image and pointer mapping stay intact.
    if (g_ActiveConfig.duo_panorama == 3 && source_rc.GetWidth() >= 4 &&
        source_rc.GetHeight() > 0 && target_rc.GetWidth() > 0 && target_rc.GetHeight() > 0)
    {
      const int inset = DuoPanorama::EdgeInset(source_rc.GetWidth());
      if (target_rc.left > 0)
      {
        auto dst = target_rc;
        dst.left = 0;
        dst.right = target_rc.left;
        auto src = source_rc;
        src.left += inset;
        src.right = src.left + 2;
        m_post_processor->BlitFromTexture(dst, src, source_texture);
      }
      if (target_rc.right < m_backbuffer_width)
      {
        auto dst = target_rc;
        dst.left = target_rc.right;
        dst.right = m_backbuffer_width;
        auto src = source_rc;
        src.right -= inset;
        src.left = src.right - 2;
        m_post_processor->BlitFromTexture(dst, src, source_texture);
      }
    }
'''+blit)
setting='    GFX_ASPECT_RATIO(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, "AspectRatio", 0),'
edit(features/'settings/model/IntSetting.kt',setting,
     '    GFX_DUO_PANORAMA(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, "DuoPanorama", 0),\n'+setting)
anchor='''        sl.add(
            SingleChoiceSetting(
                context,
                IntSetting.GFX_ASPECT_RATIO,'''
edit(features/'settings/ui/SettingsFragmentPresenter.kt',anchor,'''        sl.add(
            SingleChoiceSetting(
                context,
                IntSetting.GFX_DUO_PANORAMA,
                R.string.duo_panorama,
                R.string.duo_panorama_help,
                R.array.duo_panorama_choices,
                R.array.duo_panorama_values
            )
        )
'''+anchor)
edit(features/'dualscreen/GbaScreenView.kt','if (scaleMode == GbaLinkSettings.SCALE_MODE_STRETCH) {',
     'if (scaleMode == GbaLinkSettings.SCALE_MODE_STRETCH && IntSetting.GFX_DUO_PANORAMA.int !in 1..3) {')
for lang, label, help_text, choices in [
    ('values','Duo Panorama','Expands the 3D camera when possible. Use 3D only if effects break. Edge fill preserves the frame without adding new scenery. Overrides aspect, crop and internal scale. GBA keeps its proportions.',
     ['Off','3D + proportional HUD','3D only','Original frame + edge fill']),
    ('values-ru','Панорама Duo','Расширяет обзор в 3D. При сбоях эффектов выбери «Только 3D». Заполнение краёв сохраняет кадр без расширения обзора. Заменяет настройки формата, обрезки и разрешения. GBA сохраняет пропорции.',
     ['Выкл.','3D и пропорции интерфейса','Только 3D','Исходный кадр и заполнение краёв'])]:
    values=ET.Element('resources')
    ET.SubElement(values,'string',name='duo_panorama').text=label
    ET.SubElement(values,'string',name='duo_panorama_help').text=help_text
    items=ET.SubElement(values,'string-array',name='duo_panorama_choices')
    for s in choices: ET.SubElement(items,'item').text=s
    if lang=='values':
        items=ET.SubElement(values,'integer-array',name='duo_panorama_values')
        for i in range(len(choices)): ET.SubElement(items,'item').text=str(i)
    dest=main/'res'/lang/'duo_panorama.xml'
    dest.parent.mkdir(exist_ok=True)
    ET.ElementTree(values).write(dest,encoding='utf-8',xml_declaration=True)
print('Duo Panorama: projection, orthographic HUD, side fill and GBA fit enabled')
