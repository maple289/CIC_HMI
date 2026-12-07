"""Keep Qt's normal dependency discovery, omitting unused optional plugins."""
from pathlib import Path
from PyInstaller.utils.hooks.qt import add_qt6_dependencies

hiddenimports, binaries, datas = add_qt6_dependencies(__file__)
# The Widgets HMI does not load PDFs as images or use Qt's QML virtual keyboard.
# Filter plugin roots BEFORE PyInstaller resolves their native dependencies.
# This avoids bundling QtPdf/QtQuick/QtQml without hand-removing dependent DLLs.
# Keep native Windows input, image/SVG export, offscreen tests and software OpenGL.
binaries = [entry for entry in binaries
            if Path(entry[0]).name.lower() not in ('qpdf.dll', 'qtvirtualkeyboardplugin.dll')]
