# Dolphin Duo · GameCube + GBA Link

[**Download APK · Скачать APK**](https://github.com/Krystovirus/Dolphin-Duo/releases/download/v2609-398-duo.4/Dolphin-Duo-2609-398-duo.4-arm64.apk) · [Releases / Релизы](https://github.com/Krystovirus/Dolphin-Duo/releases) · [Source / Исходники](https://github.com/Krystovirus/Dolphin-Duo/releases/download/v2609-398-duo.4/Dolphin-Duo-2609-398-duo.4-source.tar.gz) · [SHA-256](https://github.com/Krystovirus/Dolphin-Duo/releases/download/v2609-398-duo.4/SHA256SUMS.txt)

**2609-398-duo.4** · Android ARM64 · `io.github.krystovirus.dolphinduo`

An unofficial build of [Dolphin](https://github.com/dolphin-emu/dolphin) for dual-screen handhelds. GameCube runs on the main screen. The second display can show a linked Game Boy Advance. Android needs to expose it as an independent presentation display. The experimental automatic widescreen profiles were tested on a Retroid Pocket Duo. Results vary by game, region and disc revision.

## Русский

### Поиск игр и автопрофили 16:9

Добавь общую папку игр. Dolphin Duo по умолчанию проверяет подпапки, в том числе каталоги с несколькими дисками. Если раньше поиск был отключён вручную, включи **Настройки → Конфигурация → Пути → Поиск в подпапках** и обнови список.

**Графика → Улучшения → Автопрофили 16:9 для GameCube** включены по умолчанию. [Каталог](CULLING.md) содержит 546 сочетаний ID и ревизии. Для 19 из них есть отдельные правки видимости. Функция экспериментальная. Для подходящего профиля эмулятор может включить читы на один сеанс. Ручные коды имеют приоритет. При отсутствии профиля работает Duo Wide. В NFS Underground 2 включи 16:9 в самой игре.

Оставь ручные **Duo Wide** и **Widescreen Hack** выключенными. Если исчезают объекты, отключи автопрофили для этой игры и перезапусти её. Автопрофили не применяются к Wii.

### Установка и сохранения

1. Установи APK поверх основной **Dolphin Duo**. Официальный Dolphin и тестовые сборки останутся отдельно. У приложений разные данные. ES-DE продолжит запускать тот эмулятор, который был выбран раньше.
2. Если нужно перенести данные, сохрани игру обычным способом. В старом Dolphin открой **Settings → Config → User Data → Export User Data** и сохрани ZIP вне папки приложения. Оставь резервную копию.
3. Только в свежей установке **Duo** выбери **Settings → Config → User Data → Import User Data**. Импорт заменяет все данные в приложении, где его запускают. При необходимости заново разреши доступ к папке игр на карте памяти и выбери BIOS. Проверь обычные сохранения перед переходом. Быстрые сохранения могут зависеть от версии.

### Four Swords Adventures на двух экранах

1. Включи независимый второй экран в Android. Открой Duo на основном экране.
2. В **Settings → GameCube Input → GameCube Controller 1** выбери **Emulated GBA**. Назначь кнопки GBA на контроллер консоли. Для проверки с одним игроком оставь остальные порты отключёнными.
3. В **Settings → Config → GameCube → GBA Settings → BIOS** укажи свой BIOS Game Boy Advance размером 16 384 байта. Оставь **GBA ROM 1 (Port 1)** пустым. В этой игре GameCube передаёт программу на GBA при запуске.
4. Включи **Settings → Config → Interface → Use External Display** и **Settings → GBA Link → Use External Display for GBA Link**.
5. Запусти именно игру GameCube. Для проверки зайди в дом или пещеру. Если на нижнем экране нет изображения, проверь **Show GBA Screen** в игровом меню. Если там виден GBA, проверь режим второго дисплея и оба переключателя. Если нет активного GBA, проверь порт и BIOS, затем полностью перезапусти игру.

### Как обновлять

Ставь подписанные APK из **Releases** поверх Dolphin Duo. Обновления официального Dolphin относятся к другому приложению. Перед обновлением сделай резервную копию данных.

Для проверки новой версии открой [Build Dolphin Duo](https://github.com/Krystovirus/Dolphin-Duo/actions/workflows/build.yml) → **Run workflow**. Оставь ветку **main** и выбери **master** в поле **Dolphin revision**. С включённой галочкой выполняются только проверки. Без галочки собираются неподписанный APK и исходники. При конфликте патча процесс остановится. Релиз публикуется отдельно после проверки и локальной подписи.

## English

Install the ARM64 APK alongside your existing Dolphin. For migration, export a ZIP in the old app under **Settings → Config → User Data**, then import it in a fresh Duo installation. Import replaces all data in the receiving app. Keep the original ZIP and check in-game saves, storage permissions and controls before switching your frontend.

For [Four Swords Adventures](https://wiki.dolphin-emu.org/index.php?title=The_Legend_of_Zelda:_Four_Swords_Adventures), select **GameCube Input → GameCube Controller 1 → Emulated GBA**, map the GBA controls, and choose your own 16 KiB BIOS under **Config → GameCube → GBA Settings**. Leave **GBA ROM 1** empty for multiboot. Enable **Config → Interface → Use External Display** and **GBA Link → Use External Display for GBA Link**. Launch the GameCube game and enter a house or cave. Check **Show GBA Screen** in the emulation menu to diagnose display routing. No games or BIOS are included.

### Game folders and automatic GameCube 16:9 profiles

Add the parent folder. Subfolders, including multi-disc sets, are scanned by default. If explicitly disabled, turn on **Settings → Config → Paths → Search Subfolders** and refresh the game list.

**Graphics Settings → Enhancements → Automatic 16:9 profiles for GameCube** defaults to on. The experimental [catalog](CULLING.md) covers 546 ID and revision pairs, including 19 profiles addressing visibility. A profile may enable cheats for this session. Active manual codes take priority. Unmatched games use Duo Wide. In NFS Underground 2 enable 16:9 in the game menu.

Leave manual **Duo Wide** and **Widescreen Hack** off. If rendering breaks, disable automatic profiles for that game and restart it. Wii is excluded. This APK updates the regular Dolphin Duo app. Lab builds keep separate data.

## Maintenance

- [Build log for 2609-398](https://github.com/Krystovirus/Dolphin-Duo/actions/runs/50808393150) · [Master compatibility test](https://github.com/Krystovirus/Dolphin-Duo/actions/runs/50859795386) · [Build workflow](https://github.com/Krystovirus/Dolphin-Duo/actions/workflows/build.yml)
- **Pinned** uses the reviewed revision in `upstream.txt`. **Master** resolves the official branch once, checks that the pinned commit is an ancestor within the fetched history and writes the candidate SHA and version only into the runner's checkout. A history gap, patch conflict or failed check stops the run. Comparing the exact SHA matters because master can move between runs.
- **Check only** runs the patch, configuration checks and JVM tests with simulated Android displays and a stubbed native callback. Tests cover BIOS-only mode, frame selection, hot-plug, pause, port selection and input focus. Uncheck it to run the same checks plus Gradle, native compilation, APK inspection and full source packaging. The workflow has read-only repository permissions. It never signs, merges or publishes.
- To prepare a release, review the candidate changes and copy its three pin files from the build artifact to a dedicated `build/**` branch. Build that exact revision. Retain the matching source artifact. Verify the signed package and test the second screen, controller, saves, pause and reconnect on hardware before promoting it to stable. Keep the last known working release available.
- On Linux, start in a clean checkout with Git, Python 3, JDK 21 and kotlinc. Run `bash build.sh --check` for preflight or `bash build.sh` for a full build in another clean checkout. Use Android SDK 37, Build Tools 36.0.0, NDK 30.0.16248370 and CMake 3.31.6 as configured in the workflow.
- On the signing PC, use a reviewed copy of [Sign-Duo.ps1](tools/Sign-Duo.ps1) with the unsigned APK, its expected SHA-256, the most recent signed APK, a new output path and the local signing directory. The tool checks the package, increasing version code, payload, alignment and signing certificate. The signing material stays outside Git and Actions. Each release needs the same signing identity. The Windows credential is bound to the signing profile.
- The full patched source with dependencies is the attached `-source.tar.gz` file. GitHub's automatic archives contain this build repository. The published certificate fingerprint (SHA-256) is `82ef79f6aa3eafe00f170f7513eda82c204ce62fe181fc8672e7580e937e4174`.

### Credits and licenses

Based on [Dolphin 2609-398](https://github.com/dolphin-emu/dolphin/commit/ff4754bc25541bc47513dd09823c6aee5bc133ac) and [SapphireRhodonite's Android GBA Link work](https://github.com/dolphin-emu/dolphin/pull/14745) at `6ea62d8b29ba22e0e2cdc88b4359334a875b6224`. Adapted in December 2026 for Android hotkeys, settings search, controller mapping, game cache and display lifecycle. This port also fixes a second GBA presentation being created during pause. GPL-2.0-or-later for this integration. The Dolphin tree retains its own [COPYING and per-file licenses](https://github.com/dolphin-emu/dolphin/blob/ff4754bc25541bc47513dd09823c6aee5bc133ac/COPYING).
