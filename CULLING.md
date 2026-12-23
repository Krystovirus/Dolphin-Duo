# Dolphin Duo Culling · Android ARM64

## English

Install this experimental APK alongside Duo. Its app ID is io.github.krystovirus.dolphinduo.culling and each lab build has a temporary signing key. Select your games directory and configure your driver in this app. Test from a fresh game boot, without a save state.

Graphics → Enhancements → Automatic 16:9 profiles for GameCube is on by default. Leave Duo Wide and Widescreen Hack off. A launch message shows the selected mode. A matching code can enable the cheat engine for this session, without changing your saved global setting. Active manual codes take priority. To return to manual control, disable automatic profiles and restart the game. Wii, NetPlay, movies, stereo and hardcore sessions are excluded.

546 disc ID/revision pairs across 539 regional IDs. 506 Gecko, 40 Action Replay. Only 19 are explicitly marked for visibility or culling work. A profile is a candidate, not proof of game compatibility. Unversioned definitions are limited to revision 0. Unknown discs use Duo Wide, which can expose gaps. NFS Underground 2 needs 16:9 in its own options. Some games can still stretch menus, hide objects or crash. No ROM files are changed.

## Русский

Это отдельная экспериментальная сборка для Android ARM64 с временной подписью. Её можно установить рядом с Duo. Заново укажи папку с играми и выбери драйвер. Проверяй с полного запуска игры без загрузки быстрого сохранения.

Графика → Улучшения → Автопрофили 16:9 для GameCube включены по умолчанию. Оставь Duo Wide и Widescreen Hack выключенными. При запуске появится выбранный режим. Для подходящего кода эмулятор может включить читы на время сеанса. Общая настройка на диске не меняется. Ручные активные коды имеют приоритет. Для возврата к ручному управлению отключи автопрофили и перезапусти игру. Автовыбор пропускает Wii, NetPlay, запись и воспроизведение ввода, стереорежим и режим Hardcore.

В каталоге 546 сочетаний ID и ревизии для 539 региональных ID. Из них 506 Gecko и 40 Action Replay. Для 19 профилей отмечены исправления видимости. Остальные могут менять только обзор. Коды без указанной ревизии ограничены ревизией 0. При отсутствии профиля применяется Duo Wide. В NFS Underground 2 включи 16:9 в самой игре. Возможны пропадание объектов, растянутые меню и вылеты. Образы игр остаются без изменений.

## Sources / Источники

- [Dolphin](https://github.com/dolphin-emu/dolphin) pinned in upstream.txt. Original names and authors are in GameSettings.
- [DolphinX widescreen](https://github.com/GamesExObscura/DolphinX/tree/c47bdabe704fa09329eb975c4cfa25b73354de7a/Data/Sys/DolphinX/Profiles/widescreen). The build imports only display code data and the GSWE64 supplement. See assets/Sys/DuoCredits for the complete attribution files and index.json. Some original creators are unknown.
- [Enter the Matrix PAL by Ralf](https://www.gc-forever.com/forums/viewtopic.php?t=3510)
- [Metroid Prime by gamemasterplc, SuperSamus, Parax and Ralf](https://wiki.dolphin-emu.org/forum/Metroid_Prime_(GC)/embed)
- [Metroid Prime 2 by gamemasterplc](https://www.gc-forever.com/forums/viewtopic.php?t=5241)

Build on a fresh checkout with bash build-culling.sh. See .github/workflows/culling.yml for tools and verification.

## Automatic profiles / Автопрофили

| Disc ID | Rev | System | Profile |
|---|---:|---|---|
| D43E01 | 0 | Gecko | Duo 16:9 - DolphinX |
| G2BE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| G2CE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| G2FE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| G2KE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| G2ME01 | 0 | Gecko | Duo 16:9 + visibility - gamemasterplc |
| G2OE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| G2PE6U | 0 | Gecko | Duo 16:9 - DolphinX |
| G2RE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| G2VE08 | 0 | Gecko | 16:9 Widescreen |
| G2VP08 | 0 | Gecko | 16:9 Widescreen |
| G2XE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| G3AE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3BE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| G3DE6L | 0 | Gecko | Duo 16:9 - DolphinX |
| G3EE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3JEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| G3ME41 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3QEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3RE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3RP52 | 0 | Gecko | 16:9 Widescreen |
| G3SE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3VE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3XE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| G3YP52 | 0 | Gecko | 16:9 Widescreen |
| G4AEE9 | 0 | ActionReplay | 16:9 Aspect Ratio Fix |
| G4BE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4CE54 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4GEE9 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4IE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4ME69 | 0 | Gecko | 16:9 Widescreen |
| G4OE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4SE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| G4ZE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G5BE4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| G5DE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| G5SE7D | 0 | Gecko | 16:9 Widescreen |
| G5SP7D | 0 | Gecko | 16:9 Widescreen |
| G5TE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G62E54 | 0 | Gecko | Duo 16:9 - DolphinX |
| G63E41 | 0 | Gecko | Duo 16:9 - DolphinX |
| G6ME69 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| G6NE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G6QE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| G6TE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| G6WE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| G8FE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| G8ME01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G8MJ01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G8MP01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G9BEE9 | 0 | Gecko | Duo 16:9 - DolphinX |
| G9RE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| G9SE8P | 0 | Gecko | 16:9 Widescreen |
| G9SJ8P | 0 | Gecko | 16:9 Widescreen |
| G9SP8P | 0 | Gecko | 16:9 Widescreen |
| G9TE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GA2E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GA3E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GA4E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GA7E70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GABEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GACE5H | 0 | Gecko | Duo 16:9 - DolphinX |
| GAFE01 | 0 | Gecko | 16:9 Widescreen |
| GAHEGG | 0 | Gecko | Duo 16:9 - DolphinX |
| GAKE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GALE01 | 0 | Gecko | Proper 16:9 Widescreen Support |
| GALE01 | 1 | Gecko | Duo 16:9 - DolphinX |
| GALE01 | 2 | Gecko | Proper 16:9 Widescreen Support |
| GALP01 | 0 | Gecko | Proper 16:9 Widescreen Support |
| GAME5H | 0 | Gecko | Duo 16:9 - DolphinX |
| GANE7U | 0 | Gecko | Duo 16:9 - DolphinX |
| GAPE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GAQE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GARE5H | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GATE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GAUE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GAVE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GAXE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GAYE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GB3E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBAE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GBDE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| GBFE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBGE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| GBHEC8 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBKE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBLE52 | 0 | ActionReplay | 16:9 Widescreen |
| GBLP52 | 0 | ActionReplay | 16:9 Widescreen |
| GBME7F | 0 | Gecko | Duo 16:9 - DolphinX |
| GBQE78 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GBRJ18 | 0 | ActionReplay | 16:9 Widescreen |
| GBSE8P | 0 | Gecko | 16:9 Widescreen |
| GBSP8P | 0 | Gecko | 16:9 Widescreen |
| GBTE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBVE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBWE64 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBXE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GBYE0A | 0 | Gecko | Duo 16:9 - DolphinX |
| GC2E9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GC3E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GC6E01 | 0 | ActionReplay | 16:9 Widescreen |
| GC6P01 | 0 | ActionReplay | 16:9 Widescreen [Ralf] |
| GCAE5H | 0 | Gecko | Duo 16:9 - DolphinX |
| GCBE7D | 0 | Gecko | 16:9 Widescreen |
| GCBP7D | 0 | Gecko | 16:9 Widescreen |
| GCCE01 | 0 | ActionReplay | 16:9 Widescreen |
| GCCP01 | 0 | ActionReplay | 16:9 Widescreen |
| GCDE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCEE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCFE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GCGE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCHE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCIE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCJE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCLE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCNE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GCOE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCPE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GCSEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GCTE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GCVEEB | 0 | ActionReplay | 16:9 Widescreen |
| GCZE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GD4E6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GD6EB2 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GD7E70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDCE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDDE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDEE71 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDFE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GDJEB2 | 0 | ActionReplay | 16:9 Aspect Ratio |
| GDKEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDLEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDME01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDQE7L | 0 | Gecko | Duo 16:9 - DolphinX |
| GDSE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDTE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDVE6L | 0 | Gecko | Duo 16:9 - DolphinX |
| GDWEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GDXEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GE3E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GE4E7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GE9E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GEAE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GEBEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GEME7F | 0 | Gecko | Duo 16:9 - DolphinX |
| GESEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GEWE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GEZE8P | 0 | ActionReplay | 16:9 Widescreen [gamemasterplc] |
| GEZP8P | 0 | ActionReplay | 16:9 Widescreen [Ralf] |
| GF2E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GF4E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GF5E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GF7E01 | 0 | Gecko | 16:9 Aspect Ratio |
| GF7P01 | 0 | ActionReplay | 16:9 Widescreen [gamemasterplc] |
| GF8E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFBE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GFEE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFFE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GFGEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFIE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFKE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFOE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFPEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFQEA4 | 0 | ActionReplay | 16:9 Widescreen |
| GFSE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFTE01 | 0 | ActionReplay | 16:9 Widescreen [gamemasterplc] |
| GFVE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GFWE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GFXE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GG2E4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GG4E08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GG5E52 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GGCE0A | 0 | Gecko | Duo 16:9 - DolphinX |
| GGEE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GGNE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GGRE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GGSEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GGTE01 | 0 | ActionReplay | 16:9 Widescreen [darkludx] |
| GGTP01 | 0 | Gecko | 16:9 Widescreen |
| GGVD78 | 0 | Gecko | 16:9 Widescreen |
| GGVE78 | 0 | Gecko | 16:9 Widescreen |
| GGVP78 | 0 | Gecko | 16:9 Widescreen |
| GGYE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GGZE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GH2E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GH3E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GH4E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GH5E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GH6EAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GH7E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GHBE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GHCE4Q | 0 | Gecko | Duo 16:9 - DolphinX |
| GHFE4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GHGEEB | 0 | Gecko | Duo 16:9 - DolphinX |
| GHKE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GHLE69 | 0 | Gecko | 16:9 Widescreen |
| GHME4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GHNE71 | 0 | Gecko | Duo 16:9 - DolphinX |
| GHPE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GHQE7D | 0 | Gecko | 16:9 Widescreen |
| GHQP7D | 0 | Gecko | 16:9 Widescreen |
| GHRE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GHSE69 | 0 | Gecko | 16:9 Widescreen |
| GHSP69 | 0 | Gecko | 16:9 Widescreen |
| GHVE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GHWE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GHYE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GHZE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GIBE4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GICE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GIHE78 | 1 | Gecko | Duo 16:9 - DolphinX |
| GIJEFP | 0 | Gecko | Duo 16:9 - DolphinX |
| GILE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GIPEAF | 0 | ActionReplay | Duo 16:9 - DolphinX |
| GIQE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GISE36 | 0 | Gecko | Duo 16:9 - DolphinX |
| GIVE4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GIZE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJBE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| GJCE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GJKE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJNE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJUE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJWE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJXE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJYE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GJZE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GK2E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GK5E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GK7E08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GK9EA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKAE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GKDP01 | 0 | Gecko | 16:9 Widescreen |
| GKFEGG | 0 | Gecko | Duo 16:9 - DolphinX |
| GKGE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKJE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKKE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKLE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKME41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKNEB2 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKOE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKREB2 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKRPB2 | 0 | Gecko | 16:9 Widescreen |
| GKSE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GKUE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GKWJ18 | 0 | Gecko | 16:9 Widescreen |
| GKYE01 | 0 | Gecko | 16:9 Widescreen |
| GKYJ01 | 0 | Gecko | 16:9 Widescreen |
| GKYP01 | 0 | Gecko | 16:9 Widescreen |
| GKZE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GL2E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GL5E4F | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GL8E4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GLBE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GLCE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLHEG9 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLLE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLME01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLNE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLOE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLQE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLRE64 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLSE64 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLSP64 | 0 | Gecko | 16:9 Widescreen |
| GLUE7U | 0 | Gecko | Duo 16:9 - DolphinX |
| GLVE4Q | 0 | Gecko | Duo 16:9 - DolphinX |
| GLWE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLYE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GLZE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GM3E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GM4E01 | 0 | Gecko | 16:9 Widescreen v2 |
| GM4P01 | 0 | Gecko | 16:9 Widescreen v2 |
| GM5E7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GM6EE9 | 0 | Gecko | Duo 16:9 - DolphinX |
| GM8E01 | 0 | Gecko | Duo 16:9 + visibility - gamemasterplc, SuperSamus, Parax |
| GM8E01 | 2 | Gecko | Duo 16:9 - DolphinX |
| GM8P01 | 0 | Gecko | Duo 16:9 - Ralf |
| GM9E6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GMAE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMBE8P | 0 | Gecko | 16:9 Widescreen |
| GMBP8P | 0 | Gecko | 16:9 Widescreen |
| GMEE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMFE69 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GMHE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMIE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMJE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMKE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GMLEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMNE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMOP70 | 0 | Gecko | 16:9 Widescreen |
| GMPE01 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GMPJ01 | 0 | Gecko | 16:9 Widescreen |
| GMPP01 | 0 | Gecko | 16:9 Widescreen |
| GMQE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMRE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMSE01 | 0 | Gecko | Widescreen |
| GMSJ01 | 0 | Gecko | 16:9 Widescreen |
| GMSJ01 | 1 | Gecko | 16:9 Widescreen |
| GMSP01 | 0 | Gecko | Widescreen |
| GMTE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMUE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GMWE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMXE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GMXP70 | 0 | Gecko | Duo 16:9 - Ralf |
| GMZE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN3E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GN4E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN5E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN6E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN7E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN8E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GN9E70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNAE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GNBE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNDE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNEE78 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GNFE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GNIEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNKE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GNLE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNLE82 | 0 | Gecko | (2007/02/07 02:47:24) Widescreen |
| GNLJ82 | 0 | Gecko | (2007/02/06 20:29:25) Widescreen |
| GNOE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNREDA | 0 | Gecko | Duo 16:9 - DolphinX |
| GNSE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNUEDA | 0 | Gecko | Duo 16:9 - DolphinX |
| GNVE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNWE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNXE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GNZE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GO2E4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GO3E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GOAE52 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GOBE4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GOCE5D | 0 | Gecko | 16:9 Widescreen |
| GOFE7L | 0 | Gecko | Duo 16:9 - DolphinX |
| GOME01 | 0 | Gecko | 16:9 Widescreen |
| GOMP01 | 0 | Gecko | 16:9 Widescreen |
| GONE69 | 0 | ActionReplay | Widescreen Hack Culling |
| GOOE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GOPEB2 | 0 | Gecko | Duo 16:9 - DolphinX |
| GOQEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GOSE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GP2EAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GP3E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GP4J18 | 0 | Gecko | 16:9 Widescreen |
| GP5E01 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GP5J01 | 0 | Gecko | 16:9 Widescreen |
| GP5P01 | 0 | Gecko | 16:9 Widescreen |
| GP6E01 | 0 | Gecko | 16:9 Widescreen |
| GP6J01 | 0 | Gecko | 16:9 Widescreen |
| GP6P01 | 0 | Gecko | 16:9 Widescreen |
| GP7E01 | 0 | Gecko | 16:9 Widescreen |
| GP7J01 | 0 | Gecko | 16:9 Widescreen |
| GP7P01 | 0 | Gecko | 16:9 Widescreen |
| GP8EAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GP9E7F | 0 | Gecko | Duo 16:9 - DolphinX |
| GPAE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GPDE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GPHE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GPIE01 | 0 | ActionReplay | 16:9 Widescreen |
| GPIE01 | 1 | ActionReplay | 16:9 Widescreen |
| GPIP01 | 0 | ActionReplay | 16:9 Widescreen |
| GPKE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GPLE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GPMEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GPNE08 | 0 | ActionReplay | 16:9 Widescreen [Ralf, darkludx] |
| GPNP08 | 0 | ActionReplay | 16:9 Widescreen [Ralf] |
| GPOE8P | 0 | ActionReplay | 16:9 Widescreen |
| GPOE8P | 1 | ActionReplay | Duo 16:9 - DolphinX |
| GPOP8P | 0 | ActionReplay | 16:9 Widescreen |
| GPRE7U | 0 | Gecko | Duo 16:9 - DolphinX |
| GPSE8P | 0 | ActionReplay | Duo 16:9 - DolphinX |
| GPTE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GPUE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GPVE01 | 0 | Gecko | 16:9 Widescreen |
| GPVP01 | 0 | Gecko | 16:9 Widescreen |
| GPWEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GQ4E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GQBE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GQLE9G | 0 | Gecko | Duo 16:9 - DolphinX |
| GQNE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GQPE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GQPP78 | 0 | Gecko | 16:9 Widescreen |
| GQQE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GQSDAF | 0 | Gecko | 16:9 Widescreen |
| GQSEAF | 0 | Gecko | 16:9 Widescreen |
| GQSFAF | 0 | Gecko | 16:9 Widescreen |
| GQTE4Q | 0 | Gecko | Duo 16:9 - DolphinX |
| GR2E52 | 0 | Gecko | 16:9 Widescreen |
| GR2J52 | 0 | Gecko | 16:9 Widescreen |
| GR2P52 | 0 | Gecko | 16:9 Widescreen |
| GR3E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GR4EMZ | 0 | Gecko | Duo 16:9 - DolphinX |
| GR6E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GR8E69 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GR9E6L | 0 | Gecko | Duo 16:9 - DolphinX |
| GRAE5Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GRBE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GREE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRFE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRKE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRLE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRNE52 | 0 | ActionReplay | 16:9 Widescreen |
| GRNJ52 | 0 | ActionReplay | 16:9 Widescreen |
| GRNP52 | 0 | ActionReplay | 16:9 Widescreen |
| GROE5Z | 0 | Gecko | 16:9 Widescreen |
| GRQE41 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GRRE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRUE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRVEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GRYE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GS2E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GS3E51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GS7E5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GS9E6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GSCE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GSDEAF | 0 | Gecko | Duo 16:9 - DolphinX |
| GSGE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GSHE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GSKE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GSME52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GSNE8P | 0 | ActionReplay | 16:9 Widescreen |
| GSPE69 | 0 | Gecko | 16:9 Widescreen |
| GSPP69 | 0 | Gecko | 16:9 Widescreen |
| GSQE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GSRE7S | 0 | Gecko | Duo 16:9 - DolphinX |
| GSSE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GSVE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GSWE64 | 0 | Gecko | Duo 16:9 - DolphinX |
| GSYE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GT3E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GT5E7N | 0 | Gecko | Duo 16:9 - DolphinX |
| GT6E70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GT7E41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GT8E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTAE5S | 0 | Gecko | Duo 16:9 - DolphinX |
| GTEE01 | 0 | Gecko | 16:9 Widescreen |
| GTEP01 | 0 | Gecko | 16:9 Widescreen |
| GTFEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTGE60 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTIE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTJE5L | 0 | Gecko | Duo 16:9 - DolphinX |
| GTKE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTLE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTQE6S | 0 | Gecko | Duo 16:9 - DolphinX |
| GTRE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTSE4F | 0 | ActionReplay | 16:9 |
| GTUE8G | 0 | Gecko | Duo 16:9 - DolphinX |
| GTVE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTWE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTYE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GTZE41 | 0 | Gecko | 16:9 Widescreen |
| GTZP41 | 0 | Gecko | 16:9 Widescreen |
| GU6E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GUBE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GUFE4Z | 0 | Gecko | Duo 16:9 - DolphinX |
| GUNE5D | 0 | ActionReplay | 16:9 Widescreen |
| GUNE5D | 1 | ActionReplay | 16:9 Widescreen |
| GUNP5D | 0 | ActionReplay | 16:9 Widescreen |
| GUPE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GUSE7F | 0 | Gecko | Duo 16:9 - DolphinX |
| GUTE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GUVE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GUZE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GV4E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVCE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVDE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVHE4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GVJE08 | 0 | Gecko | 16:9 Widescreen |
| GVJP08 | 0 | Gecko | 16:9 Widescreen |
| GVKE52 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GVLE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVOE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVPE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GVRE7H | 0 | Gecko | Duo 16:9 - DolphinX |
| GVSE8P | 0 | Gecko | 16:9 Widescreen |
| GW2E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GW3E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GW4E69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GW7E69 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GW8E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GW9E78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWAE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GWBE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWEE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWGE4F | 0 | Gecko | Duo 16:9 - DolphinX |
| GWHE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWJE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWME51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWOE5G | 0 | Gecko | Duo 16:9 - DolphinX |
| GWPE78 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWQE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWRE01 | 0 | Gecko | 16:9 Widescreen |
| GWRP01 | 0 | Gecko | 16:9 Widescreen |
| GWSEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWTEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWUE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GWVE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWWE01 | 0 | Gecko | 16:9 Widescreen |
| GWWJ01 | 0 | Gecko | 16:9 Widescreen |
| GWWP01 | 0 | Gecko | 16:9 Widescreen |
| GWYE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GWZE01 | 0 | Gecko | 16:9 Widescreen |
| GX2E52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GX3E41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXAE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXCE01 | 0 | Gecko | 16:9 Widescreen |
| GXEE8P | 0 | Gecko | Duo 16:9 - DolphinX |
| GXFE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXGE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXLE52 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXME52 | 0 | Gecko | Duo 16:9 + visibility - DolphinX |
| GXNE5D | 0 | Gecko | Duo 16:9 - DolphinX |
| GXRE08 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXRP08 | 0 | Gecko | 16:9 Widescreen |
| GXSE8P | 0 | ActionReplay | 16:9 Widescreen |
| GXUE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GXXE01 | 0 | ActionReplay | 16:9 Widescreen |
| GXXJ01 | 0 | ActionReplay | 16:9 Widescreen |
| GXXP01 | 0 | ActionReplay | 16:9 Widescreen |
| GYAE78 | 0 | ActionReplay | 16:9 Widescreen |
| GYBE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYFEA4 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYKEB2 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYQE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYRE41 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYTE69 | 0 | Gecko | Duo 16:9 - DolphinX |
| GYWEE9 | 0 | Gecko | Duo 16:9 - DolphinX |
| GZ2E01 | 0 | Gecko | 16:9 Widescreen v2 |
| GZ2J01 | 0 | Gecko | 16:9 Widescreen |
| GZ2P01 | 0 | Gecko | 16:9 Widescreen v2 |
| GZ3E70 | 0 | Gecko | 16:9 Widescreen |
| GZCE51 | 0 | Gecko | Duo 16:9 - DolphinX |
| GZDE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GZDP70 | 0 | Gecko | 16:9 Widescreen |
| GZEE70 | 0 | Gecko | Duo 16:9 - DolphinX |
| GZLE01 | 0 | Gecko | 16:9 Widescreen |
| GZLJ01 | 0 | Gecko | 16:9 Widescreen |
| GZLP01 | 0 | Gecko | 16:9 Widescreen |
| GZPE70 | 0 | Gecko | 16:9 Widescreen |
| GZPP70 | 0 | Gecko | 16:9 Widescreen |
| GZQE7D | 0 | Gecko | Duo 16:9 - DolphinX |
| GZSE70 | 0 | Gecko | 16:9 Widescreen |
| PRJE01 | 0 | Gecko | Duo 16:9 - DolphinX |
| PZLE01 | 0 | Gecko | Duo 16:9 - DolphinX |
