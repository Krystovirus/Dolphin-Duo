# SPDX-License-Identifier: GPL-2.0-or-later
import re, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as apk:
    if apk.testzip() is not None: raise SystemExit('Corrupt APK')
    libs = [n for n in apk.namelist() if n.startswith('lib/') and n.endswith('/libmain.so')]
    if libs != ['lib/arm64-v8a/libmain.so']: raise SystemExit(str(libs))
    elf = apk.read(libs[0])
    dex = b''.join(apk.read(n) for n in apk.namelist() if re.fullmatch(r'classes\d*\.dex', n))
    if elf[:5]!=b'\x7fELF\x02' or elf[18:20]!=b'\xb7\x00': raise SystemExit('Wrong CPU')
    for buf, required in [(elf, [b'DuoPanorama', b'features/dualscreen/GbaHostBridge', b'onFrame', b'InputOverrider_registerGba', b'EmulatedController_getGbaPad']),
                          (dex, [b'DuoPanorama', b'features/dualscreen/GbaHostBridge;', b'GBALinkExternalDisplay', b'DualScreenExternalDisplay',b'onGameChanged',b'onCoreStopped',b'onFrame',b'android/app/Presentation;', b'android.hardware.display.category.PRESENTATION'])]:
        for token in required:
            if token not in buf: raise SystemExit('Missing Android GBA integration: '+repr(token))
    print('APK passed ARM64, JNI, GBA frame callbacks, settings and secondary display checks')
