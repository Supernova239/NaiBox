# PyInstaller configuration for the Windows desktop application.
from pathlib import Path

root = Path(SPECPATH).parent
icon = str(root / 'assets' / 'NaiBox.ico')
a = Analysis([str(root / 'src' / 'control.pyw')], datas=[(icon, '.')])
# The panel uses Qt Widgets with raster painting and no OpenGL views.
a.binaries = [item for item in a.binaries if not item[0].endswith('opengl32sw.dll')]
exe = EXE(PYZ(a.pure), a.scripts, [], exclude_binaries=True, name='NaiBox',
          console=False, icon=icon, upx=False)
app = COLLECT(exe, a.binaries, a.datas, name='NaiBox', upx=False)
