package android.view
class Display(val displayId: Int, val state: Int = STATE_ON) {
    companion object { const val DEFAULT_DISPLAY = 0; const val STATE_ON = 2 }
}
object WindowManager { class InvalidDisplayException : Exception() }
