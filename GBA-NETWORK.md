# Dolphin Duo GBA Net · lab build

A GameCube port can be a GBA on another device: **GBA (network: GBA Duo)**.
Dolphin's own GBA (TCP) device (TCP 54970 data, 49420 clock) is the cable; this
build adds it to Android's port list and lets GBA Duo find this Dolphin on the
local network by itself. `GbaNetDiscovery.kt` starts when asked: **Find GBA Duo** on the port's page,
or a GameCube game starting with a port set to GBA (network); then, while the
app is open, while a port is set to GBA (network), it answers GBA Duo's
query (UDP 54971) and sends a beacon every 2 s to UDP 54972 (name, ports), by
broadcast and straight to every GBA Duo it heard. The port's page has
**Find GBA Duo**: for 30 s the beacon also goes to every address of the
device's networks, for routers and phones that drop broadcasts; the page lists
this device's addresses and the GBA Duo heard. The protocol is in GBA Duo's
docs/DOLPHIN-LINK.md. (Desktop Linux keeps the older beacon in SI_DeviceGBA.cpp,
during a game only.)

## Русский

1. Settings → GameCube Input → GameCube Controller N → **GBA (network: GBA Duo)**.
2. На странице порта нажми **Find GBA Duo**: Dolphin становится видимым и 30 с ищет по всей сети; там же адрес этого устройства и найденные GBA Duo. Сам по себе Dolphin ничего не ищет, только после кнопки или когда запускается игра с таким портом.
3. На втором устройстве в GBA Duo: Настройки → Управление → **Связь с Dolphin** (A — тоже поиск по всей сети), выбери это устройство. Можно до запуска игры: кабель подключится, когда игра GameCube запустится.
4. Оба устройства в одной Wi-Fi (или одно на точке доступа другого); гостевая сеть и «изоляция клиентов» в роутере мешают.

Отдельное приложение (`io.github.krystovirus.dolphinduo.gbanet`, «Dolphin Duo GBA Net») с временной подписью: ставится рядом с Duo и Duo Culling. Папку игр и BIOS надо выбрать заново.

Built with `.github/workflows/gba-network.yml` (the Culling lab build with a package of its own). The change is at the end of duo.patch: `SI_DeviceGBA.cpp` (the beacon, Linux and Android only), the port list (`arrays.xml`, `strings.xml`) and the port's page in `SettingsFragmentPresenter.kt` (this device's addresses).


## GBA inside Dolphin, shown on GBA Duo

A GameCube port set to **GBA (Integrated)** (the emulated GBA, `SIDEVICE_GC_GBA_EMULATED`)
runs its GBA here, beside the GameCube, as on a PC: the cable needs no network, so Wind
Waker's Tingle Tuner and Four Swords run at full speed. GBA Duo on another device can show
that GBA's picture and play it with its own buttons (GBA Duo: Settings, Controls, **GBA
inside Dolphin**). `jni/GBA/GbaRemoteServer.cpp`, TCP 54973:

- GBA Duo sends `GBA-DUO-SCREEN 1` / `name=` / `port=` (1-4, 0 the first free) / an empty
  line; Dolphin answers `H` and the port, or `N` when none is free.
- Dolphin sends `F`, u16 width, u16 height, u32 size, then a zlib block of width x height
  BGR555 pixels (u16), when the picture changes and once a second.
- GBA Duo sends `K` and u16 GBA keys when they change and every 100 ms; they stand in for
  that GBA's own controls (`Core/HW/GBARemote.h`, read by `SI_DeviceGBAEmu`). No keys for
  3 s, or the connection closed: its own controls again.

- Dolphin sends `A`, u32 sample rate, u16 frames, then the samples (s16 stereo): the GBA's
  sound as it's made. While GBA Duo holds a GBA, Dolphin's mixer doesn't play it
  (`GBARemote::s_held`, `s_audio_sink`, read in GBACore's ReadAudioBufferIntoMixer); more than
  a quarter of a second behind, the oldest goes.

The beacon also gives `eports=` (the ports set to GBA (Integrated)) and `screen=54973`; the
port page has Find GBA Duo too.
