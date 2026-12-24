# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the Android folder traversal code with an in-memory document provider."""
from pathlib import Path
import re
import subprocess
import shutil
import sys
import tempfile

root = Path(sys.argv[1])
java = root / "Source/Android/app/src/main/java/org/dolphinemu/dolphinemu"
model = (java / "features/settings/model/BooleanSetting.kt").read_text("utf8")
config = (root / "Source/Core/Core/Config/UISettings.cpp").read_text("utf8")
default = re.search(r'"RecursiveISOPaths",\s+(true|false)', model).group(1)
assert default == "true" and '"RecursiveISOPaths"}, true};' in config
cache = next(java.rglob("GameFileCache.kt")).read_text("utf8")
assert "BooleanSetting.MAIN_RECURSIVE_ISO_PATHS.boolean" in cache
assert "getAllGamePaths(folderPaths, recursiveScan)" in cache
handler = (java / "utils/ContentHandler.kt").read_text("utf8")
methods = handler[handler.index("    fun getChildNames(uri: Uri,"):handler.index("    private fun forEachChild(")]
helper = next(java.rglob("FileBrowserHelper.kt")).read_text("utf8")
extension = helper[helper.index("    fun getExtension("):].split("\n    }", 1)[0] + "\n    }"
stub = r'''
annotation class Keep
class Uri(val id: String)
object DocumentsContract { fun getDocumentId(uri: Uri) = uri.id }
object FileBrowserHelper {
@EXTENSION@
}
object Scan {
    fun unmangle(input: String) = Uri(input)
    fun treeToDocument(uri: Uri) = uri
    private fun forEachChild(uri: Uri, id: String, visit: (String,String,Boolean)->Unit) {
        when (id) {
            "gc" -> {
                visit("Game.rvz","g",false)
                visit("Enter the Matrix","folder-1",true)
                visit("Other","folder-2",true)
            }
            "folder-1" -> {
                visit("Enter the Matrix (Disc 1).iso","one",false)
                visit("Enter the Matrix (Disc 2).ISO","two",false)
                visit("notes.txt","txt",false)
            }
            "folder-2" -> visit("Set","folder-3",true)
            "folder-3" -> visit("Nested.gcm","deep",false)
        }
    }
@METHODS@
}
fun main() {
    val recursive = @DEFAULT@
    val ext = arrayOf(".iso", ".rvz", ".gcm")
    val expected = listOf("gc/Game.rvz", "gc/Enter the Matrix/Enter the Matrix (Disc 1).iso",
        "gc/Enter the Matrix/Enter the Matrix (Disc 2).ISO", "gc/Other/Set/Nested.gcm")
    check(Scan.doFileSearch("gc", ext, recursive).toList() == expected)
    check(Scan.getChildNames(Uri("gc"), recursive).toList().containsAll(expected.map { it.substringAfterLast("/") }))
    check(Scan.doFileSearch("gc", ext, false).toList() == listOf("gc/Game.rvz"))
    println("PASS Android folder picker and game scan: two ISO discs, mixed case, nested GCM, RVZ, opt-out")
}
'''
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "Scan.kt"
    jar = Path(tmp) / "scan.jar"
    src.write_text(stub.replace("@METHODS@", methods).replace("@EXTENSION@", extension)
                   .replace("@DEFAULT@", default), encoding="utf8")
    subprocess.run([shutil.which("kotlinc") or "kotlinc", str(src), "-nowarn", "-include-runtime", "-d", str(jar)], check=True)
    subprocess.run(["java", "-jar", str(jar)], check=True)
