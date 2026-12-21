package org.dolphinemu.dolphinemu.features.input.model
object InputOverrider {
    val gc = BooleanArray(4) { true }
    val gba = BooleanArray(4)
    fun registerGameCube(i: Int) { check(i in 0..3) }
    fun setGameCubeInputEnabled(i: Int, enabled: Boolean) { gc[i] = enabled }
    fun setGbaInputEnabled(i: Int, enabled: Boolean) { gba[i] = enabled }
}
