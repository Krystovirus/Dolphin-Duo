package org.dolphinemu.dolphinemu.features.dualscreen
import android.os.Handler
import android.view.Display
import android.hardware.display.DisplayManager
import org.dolphinemu.dolphinemu.features.input.model.InputOverrider
import org.dolphinemu.dolphinemu.features.settings.model.BooleanSetting
object GbaLinkSettings {
    fun hasAnyEmulatedGbaPortConfigured() = true
    fun getGameCubePortsSharingPhysicalController(i: Int) = if (i == 0) intArrayOf(1) else intArrayOf()
    fun hasIndependentPhysicalController(i: Int) = i == 2
}
class DualScreenPresentation(context: android.content.Context, val display: Display) {
    enum class Mode { EMPTY, GBA_SCREEN, WII_POINTER }
    var isShowing = false
    companion object { var live = 0; var activeId = -1 }
    fun show() {
        if (display.displayId == 42) throw android.view.WindowManager.InvalidDisplayException()
        check(++live == 1); activeId = display.displayId; isShowing = true
    }
    var showingGba = false
    fun showMode(mode: Mode) {
        check(mode == Mode.GBA_SCREEN)
        if (!showingGba) { showingGba = true; GbaHostBridge.registerFrameConsumer() }
    }
    fun clearPointerState() {}
    fun refreshPointerSettings() {}
    fun refreshGbaSettings() {}
    fun dismiss() {
        if (!isShowing) return
        live--; isShowing = false
        if (showingGba) { showingGba = false; GbaHostBridge.unregisterFrameConsumer() }
    }
}
val nativeDevices = mutableListOf<Int>()
fun main() {
    val dm = DisplayManager()
    val host = ExternalDisplayManager(android.content.Context(dm))
    dm.displays = arrayOf(Display(0), Display(1,1), Display(7))
    host.start()
    check(!host.hasPresentationDisplay())
    val gb = GbaHostBridge
    val received = mutableListOf<Int>()
    gb.addListener(object : GbaHostBridge.Listener {
        override fun onGbaFrame(deviceNumber: Int, width: Int, height: Int, pixels: IntArray) { received.add(pixels[0]) }
    })
    gb.onGameChanged(0,240,160,true,false,"BIOS only")
    Handler.idle()
    check(host.hasPresentationDisplay() && DualScreenPresentation.activeId == 7 && nativeDevices.last() == 0)
    gb.onFrame(1,240,160,intArrayOf(222))
    gb.onFrame(0,240,160,intArrayOf(1))
    gb.onFrame(0,240,160,intArrayOf(2))
    Handler.idle()
    check(received == listOf(2))
    gb.onGameChanged(2,240,160,true,true,"ROM")
    Handler.idle()
    check(gb.visibleDeviceNumber == 2)
    gb.onCoreStopped(2); Handler.idle()
    check(gb.visibleDeviceNumber == 0)
    dm.displays = emptyArray(); dm.listener!!.onDisplayRemoved(7)
    check(!host.hasPresentationDisplay() && gb.visibleDeviceNumber == -1)
    dm.displays = arrayOf(Display(42)); dm.listener!!.onDisplayAdded(42)
    check(!host.hasPresentationDisplay())
    dm.displays = arrayOf(Display(8)); dm.listener!!.onDisplayAdded(8)
    check(host.hasPresentationDisplay() && DualScreenPresentation.activeId == 8)
    BooleanSetting.MAIN_GBA_LINK_EXTERNAL_DISPLAY.boolean = false
    host.refresh(); check(!host.hasPresentationDisplay())
    BooleanSetting.MAIN_GBA_LINK_EXTERNAL_DISPLAY.boolean = true
    host.refresh(); host.stop(); host.stop()
    check(dm.listener == null && DualScreenPresentation.live == 0)
    host.start(); host.start(); check(DualScreenPresentation.live == 1)
    gb.onCoreStopped(0); Handler.idle(); check(!host.hasPresentationDisplay())
    gb.onGameChanged(1,240,160,true,false,"Boot"); Handler.idle()
    dm.displays = arrayOf(Display(9)); dm.listener!!.onDisplayChanged(9)
    check(DualScreenPresentation.live == 1 && DualScreenPresentation.activeId == 9)
    host.stop()
    check(DualScreenPresentation.live == 0)
    GbaInputFocusManager.requestFocus(0); check(!InputOverrider.gc[1] && InputOverrider.gba[0])
    GbaInputFocusManager.clearFocus(0); check(InputOverrider.gc[1] && !InputOverrider.gba[0])
    GbaInputFocusManager.onGbaInputRegistered(2); check(InputOverrider.gba[2])
    println("PASS: BIOS-only, frame delivery, port selection, detach, vanished display, reconnect, pause, GC/GBA input focus")
}
