# Dolphin Duo GBA Net · lab build

A GameCube port can be a GBA on another device: **GBA (network: GBA Duo)**.
Dolphin's own GBA (TCP) device (TCP 54970 data, 49420 clock) is the cable; this
build adds it to Android's port list and lets GBA Duo find this Dolphin on the
local network by itself: while a port is set to it, Dolphin answers GBA Duo's
query (UDP 54971) and broadcasts a beacon every 2 s (UDP 54972) with the
device's name, the ports set to it and how many have no GBA yet. The protocol
is in GBA Duo's docs/DOLPHIN-LINK.md.

## Русский

1. Settings → GameCube Input → GameCube Controller N → **GBA (network: GBA Duo)**.
2. Запусти игру GameCube.
3. На втором устройстве в GBA Duo: меню паузы → Управление → **Связь с Dolphin**, выбери это устройство. Оба устройства в одной Wi-Fi (или одно на точке доступа другого).

Отдельное приложение (`io.github.krystovirus.dolphinduo.gbanet`, «Dolphin Duo GBA Net») с временной подписью: ставится рядом с Duo и Duo Culling. Папку игр и BIOS надо выбрать заново.

Built with `.github/workflows/gba-network.yml` (the Culling lab build with a package of its own). The change is at the end of duo.patch: `SI_DeviceGBA.cpp` (the beacon, Linux and Android only), the port list (`arrays.xml`, `strings.xml`) and the port's page in `SettingsFragmentPresenter.kt` (this device's addresses).
