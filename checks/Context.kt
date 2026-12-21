package android.content
class Context(val dm: android.hardware.display.DisplayManager) {
    companion object { const val DISPLAY_SERVICE = "display" }
    fun getSystemService(service: String): Any = dm
}
