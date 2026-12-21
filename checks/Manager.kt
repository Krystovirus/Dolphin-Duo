package android.hardware.display
import android.view.Display
class DisplayManager {
    companion object { const val DISPLAY_CATEGORY_PRESENTATION = "presentation" }
    interface DisplayListener {
        fun onDisplayAdded(displayId: Int)
        fun onDisplayRemoved(displayId: Int)
        fun onDisplayChanged(displayId: Int)
    }
    var displays = arrayOf<Display>()
    var listener: DisplayListener? = null
    fun registerDisplayListener(l: DisplayListener, h: android.os.Handler) { check(listener == null); listener = l }
    fun unregisterDisplayListener(l: DisplayListener) { check(listener == l); listener = null }
    fun getDisplays(category: String) = displays
}
