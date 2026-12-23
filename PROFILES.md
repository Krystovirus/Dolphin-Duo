# Dolphin Duo Profiles · GameCube 16:9

[Русский](#ru) · [English](#en)

## RU

Тестовая версия для Android ARM64. Пакет `io.github.krystovirus.dolphinduo.profiles` устанавливается рядом с Dolphin Duo. Настройки, сохранения и выбранный драйвер отдельные. Каждый запуск сборки в Actions использует временный ключ. Следующий тестовый APK может потребовать удаления предыдущего тестового приложения. Перед удалением экспортируйте его сохранения.

1. До запуска игры откройте «Графика → Улучшения» и включите «Автопрофили 16:9 для GameCube». Оставьте ручные Duo Wide и Widescreen Hack выключенными, а формат изображения на «Авто». Так настройки Wii останутся штатными.
2. Если хотите использовать встроенные коды Gecko и Action Replay, отдельно включите «Читы» в общих настройках. Проверьте уже выбранные коды для других игр. При отключённых читах используется только графический режим Duo Wide.
3. Полностью перезапустите игру. При включённых экранных сообщениях в начале появится строка вида `Duo GC | GALE01 r2 | Gecko 16:9`. После смены настроек снова запустите игру с диска.
4. Чтобы отключить автоподбор для одной игры, используйте её настройки графики. Текущий режим сбрасывается при выходе. Сам образ и файлы кодов не меняются.

Приоритет у пользовательских настроек. При активном коде с «16:9» или «widescreen» в названии эмулятор выбирает вывод 16:9 без повторной коррекции. При других активных кодах, конфликте имён или явном запрете выбранного кода остаются ручные настройки. В сетевой игре, при записи или воспроизведении повтора, в стереорежиме, Hardcore, на Triforce и Wii автопрофили не применяются.

Для тестирования сравнивайте одну сцену после полного запуска игры в каждом режиме. Укажите строку Duo GC, версию драйвера, видимость объектов по краям, форму интерфейса и частоту кадров. В NFS проверьте старт гонки. В Melee проверьте небо и объекты у края арены. В Wii проверьте отсутствие строки Duo GC. Режим не гарантирует исправления отсечения объектов, растянутых меню, роликов и фоновых слоёв. Отдельной коррекции HUD нет.

## EN

Experimental Android ARM64 build. Package `io.github.krystovirus.dolphinduo.profiles` installs alongside Dolphin Duo with independent settings, driver selection and saves. Actions signs each build with a disposable key. Export saves before uninstalling a previous lab build.

1. Before starting a game, enable **Graphics → Enhancements → Automatic 16:9 profiles for GameCube**. Leave manual Duo Wide and Widescreen Hack off and the aspect ratio on Auto to keep normal Wii output.
2. To use bundled Gecko or Action Replay profiles, turn on **Enable Cheats** separately in General settings. Check your existing selections first. With cheats off, the automatic mode uses the graphics-only Duo Wide fallback.
3. Start the game from disc. With on-screen messages enabled, look for a line like `Duo GC | GALE01 r2 | Gecko 16:9`. Restart after changing settings. Use game-specific graphics settings to opt out per title.
4. Compare the same scene across cold starts. Report the status line, driver version, missing scenery, HUD proportions and frame rate. Check the starting grid in NFS, stage edges in Melee and normal output without the Duo GC message on Wii.

The host selects at most one stock code for the exact ID and revision. Unversioned files qualify for revision zero only, and only if there are no revision-specific files. There is no network lookup. Selections live on a temporary INI copy and a current-run config layer. User codes with “16:9” or “widescreen” in their names take priority with forced wide output and no second perspective adjustment. Other active codes, name conflicts and explicit opt-outs defer to manual settings. Automatic profiles skip Wii, Triforce, stereo, synchronized codes, NetPlay, movies and Hardcore. The generic fallback may expose missing scenery, distorted menus or incomplete effects. There is no extra HUD transform.

## Test matrix / Проверка

| Disc ID | Revision | Cheats on, no overrides / Читы включены, нет ручных кодов |
| --- | --- | --- |
| GALE01 | 0, 2 | Gecko 16:9 |
| GALE01 | 1 | Duo Wide |
| GUGE69, GMXP70, G4SP01 | 0 | Duo Wide |
| GZLE01 | 0 | Gecko 16:9 |
| SF8E01, R3RE8P | Wii | Standard / Штатный режим |

## Build / Сборка

On Linux with the [Duo prerequisites](README.md), Python 3.10+ and g++ with C++20, run `bash build-profiles.sh --check` or `bash build-profiles.sh` in a fresh checkout. The regular `build.sh` alone builds the base Duo variant. The lab workflow signs and verifies a separate APK. The check target tests host policy with simulated services and metadata, not visual compatibility.

Для Linux нужны [зависимости Duo](README.md), Python 3.10+ и g++ с C++20. В чистой копии выполните `bash build-profiles.sh --check` для проверки либо `bash build-profiles.sh` для сборки. Обычный `build.sh` собирает базовую версию. Тесты имитируют службы и метаданные. Визуальная совместимость проверяется на устройстве.

## Catalog / Каталог

Generated from the pinned Dolphin GameSettings. Entries are candidates, not play-test results.
Кандидаты из GameSettings закреплённой версии Dolphin. Наличие записи не означает, что игру проверили на устройстве.

| ID | Rev | System | Profile |
| --- | --- | --- | --- |
| G2VE08 | 0 | Gecko | 16:9 Widescreen |
| G2VP08 | 0 | Gecko | 16:9 Widescreen |
| G3RP52 | 0 | Gecko | 16:9 Widescreen |
| G3YP52 | 0 | Gecko | 16:9 Widescreen |
| G4AEE9 | 0 | ActionReplay | 16:9 Aspect Ratio Fix |
| G4ME69 | 0 | Gecko | 16:9 Widescreen |
| G5SE7D | 0 | Gecko | 16:9 Widescreen |
| G5SP7D | 0 | Gecko | 16:9 Widescreen |
| G8ME01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G8MJ01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G8MP01 | 0 | Gecko | 16:9 Aspect Ratio Fix - Normal HUD |
| G9SE8P | 0 | Gecko | 16:9 Widescreen |
| G9SJ8P | 0 | Gecko | 16:9 Widescreen |
| G9SP8P | 0 | Gecko | 16:9 Widescreen |
| GAFE01 | 0 | Gecko | 16:9 Widescreen |
| GALE01 | 0 | Gecko | Proper 16:9 Widescreen Support |
| GALE01 | 2 | Gecko | Proper 16:9 Widescreen Support |
| GALP01 | 0 | Gecko | Proper 16:9 Widescreen Support |
| GBLE52 | 0 | ActionReplay | 16:9 Widescreen |
| GBLP52 | 0 | ActionReplay | 16:9 Widescreen |
| GBRJ18 | 0 | ActionReplay | 16:9 Widescreen |
| GBSE8P | 0 | Gecko | 16:9 Widescreen |
| GBSP8P | 0 | Gecko | 16:9 Widescreen |
| GC6E01 | 0 | ActionReplay | 16:9 Widescreen |
| GCBE7D | 0 | Gecko | 16:9 Widescreen |
| GCBP7D | 0 | Gecko | 16:9 Widescreen |
| GCCE01 | 0 | ActionReplay | 16:9 Widescreen |
| GCCP01 | 0 | ActionReplay | 16:9 Widescreen |
| GCVEEB | 0 | ActionReplay | 16:9 Widescreen |
| GDJEB2 | 0 | ActionReplay | 16:9 Aspect Ratio |
| GF7E01 | 0 | Gecko | 16:9 Aspect Ratio |
| GFQEA4 | 0 | ActionReplay | 16:9 Widescreen |
| GGTP01 | 0 | Gecko | 16:9 Widescreen |
| GGVD78 | 0 | Gecko | 16:9 Widescreen |
| GGVE78 | 0 | Gecko | 16:9 Widescreen |
| GGVP78 | 0 | Gecko | 16:9 Widescreen |
| GHLE69 | 0 | Gecko | 16:9 Widescreen |
| GHQE7D | 0 | Gecko | 16:9 Widescreen |
| GHQP7D | 0 | Gecko | 16:9 Widescreen |
| GHSE69 | 0 | Gecko | 16:9 Widescreen |
| GHSP69 | 0 | Gecko | 16:9 Widescreen |
| GKDP01 | 0 | Gecko | 16:9 Widescreen |
| GKRPB2 | 0 | Gecko | 16:9 Widescreen |
| GKWJ18 | 0 | Gecko | 16:9 Widescreen |
| GKYE01 | 0 | Gecko | 16:9 Widescreen |
| GKYJ01 | 0 | Gecko | 16:9 Widescreen |
| GKYP01 | 0 | Gecko | 16:9 Widescreen |
| GLSP64 | 0 | Gecko | 16:9 Widescreen |
| GM4E01 | 0 | Gecko | 16:9 Widescreen v2 |
| GM4P01 | 0 | Gecko | 16:9 Widescreen v2 |
| GMBE8P | 0 | Gecko | 16:9 Widescreen |
| GMBP8P | 0 | Gecko | 16:9 Widescreen |
| GMOP70 | 0 | Gecko | 16:9 Widescreen |
| GMPE01 | 0 | Gecko | 16:9 Widescreen |
| GMPJ01 | 0 | Gecko | 16:9 Widescreen |
| GMPP01 | 0 | Gecko | 16:9 Widescreen |
| GOCE5D | 0 | Gecko | 16:9 Widescreen |
| GOME01 | 0 | Gecko | 16:9 Widescreen |
| GOMP01 | 0 | Gecko | 16:9 Widescreen |
| GP4J18 | 0 | Gecko | 16:9 Widescreen |
| GP5E01 | 0 | Gecko | 16:9 Widescreen |
| GP5J01 | 0 | Gecko | 16:9 Widescreen |
| GP5P01 | 0 | Gecko | 16:9 Widescreen |
| GP6E01 | 0 | Gecko | 16:9 Widescreen |
| GP6J01 | 0 | Gecko | 16:9 Widescreen |
| GP6P01 | 0 | Gecko | 16:9 Widescreen |
| GP7E01 | 0 | Gecko | 16:9 Widescreen |
| GP7J01 | 0 | Gecko | 16:9 Widescreen |
| GP7P01 | 0 | Gecko | 16:9 Widescreen |
| GPIE01 | 0 | ActionReplay | 16:9 Widescreen |
| GPIE01 | 1 | ActionReplay | 16:9 Widescreen |
| GPIP01 | 0 | ActionReplay | 16:9 Widescreen |
| GPOE8P | 0 | ActionReplay | 16:9 Widescreen |
| GPOP8P | 0 | ActionReplay | 16:9 Widescreen |
| GPVE01 | 0 | Gecko | 16:9 Widescreen |
| GPVP01 | 0 | Gecko | 16:9 Widescreen |
| GQPP78 | 0 | Gecko | 16:9 Widescreen |
| GQSDAF | 0 | Gecko | 16:9 Widescreen |
| GQSEAF | 0 | Gecko | 16:9 Widescreen |
| GQSFAF | 0 | Gecko | 16:9 Widescreen |
| GR2E52 | 0 | Gecko | 16:9 Widescreen |
| GR2J52 | 0 | Gecko | 16:9 Widescreen |
| GR2P52 | 0 | Gecko | 16:9 Widescreen |
| GRNE52 | 0 | ActionReplay | 16:9 Widescreen |
| GRNJ52 | 0 | ActionReplay | 16:9 Widescreen |
| GRNP52 | 0 | ActionReplay | 16:9 Widescreen |
| GROE5Z | 0 | Gecko | 16:9 Widescreen |
| GSNE8P | 0 | ActionReplay | 16:9 Widescreen |
| GSPE69 | 0 | Gecko | 16:9 Widescreen |
| GSPP69 | 0 | Gecko | 16:9 Widescreen |
| GTEE01 | 0 | Gecko | 16:9 Widescreen |
| GTEP01 | 0 | Gecko | 16:9 Widescreen |
| GTZE41 | 0 | Gecko | 16:9 Widescreen |
| GTZP41 | 0 | Gecko | 16:9 Widescreen |
| GUNE5D | 0 | ActionReplay | 16:9 Widescreen |
| GUNE5D | 1 | ActionReplay | 16:9 Widescreen |
| GUNP5D | 0 | ActionReplay | 16:9 Widescreen |
| GVJE08 | 0 | Gecko | 16:9 Widescreen |
| GVJP08 | 0 | Gecko | 16:9 Widescreen |
| GVSE8P | 0 | Gecko | 16:9 Widescreen |
| GWRE01 | 0 | Gecko | 16:9 Widescreen |
| GWRP01 | 0 | Gecko | 16:9 Widescreen |
| GWWE01 | 0 | Gecko | 16:9 Widescreen |
| GWWJ01 | 0 | Gecko | 16:9 Widescreen |
| GWWP01 | 0 | Gecko | 16:9 Widescreen |
| GWZE01 | 0 | Gecko | 16:9 Widescreen |
| GXCE01 | 0 | Gecko | 16:9 Widescreen |
| GXRP08 | 0 | Gecko | 16:9 Widescreen |
| GXSE8P | 0 | ActionReplay | 16:9 Widescreen |
| GXXE01 | 0 | ActionReplay | 16:9 Widescreen |
| GXXJ01 | 0 | ActionReplay | 16:9 Widescreen |
| GXXP01 | 0 | ActionReplay | 16:9 Widescreen |
| GYAE78 | 0 | ActionReplay | 16:9 Widescreen |
| GZ2E01 | 0 | Gecko | 16:9 Widescreen v2 |
| GZ2J01 | 0 | Gecko | 16:9 Widescreen |
| GZ2P01 | 0 | Gecko | 16:9 Widescreen v2 |
| GZ3E70 | 0 | Gecko | 16:9 Widescreen |
| GZDP70 | 0 | Gecko | 16:9 Widescreen |
| GZLE01 | 0 | Gecko | 16:9 Widescreen |
| GZLJ01 | 0 | Gecko | 16:9 Widescreen |
| GZLP01 | 0 | Gecko | 16:9 Widescreen |
| GZPE70 | 0 | Gecko | 16:9 Widescreen |
| GZPP70 | 0 | Gecko | 16:9 Widescreen |
| GZSE70 | 0 | Gecko | 16:9 Widescreen |
