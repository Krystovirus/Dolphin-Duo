package android.os
object Looper { fun getMainLooper() = this }
class Handler(looper: Looper) {
    companion object {
        val tasks = ArrayDeque<() -> Unit>()
        fun idle() { while (tasks.isNotEmpty()) tasks.removeFirst().invoke() }
    }
    fun post(task: () -> Unit): Boolean = tasks.add(task)
}
