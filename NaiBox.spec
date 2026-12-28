# PyInstaller configuration for the Windows desktop application.
a = Analysis(['control.pyw'], datas=[('NaiBox.ico', '.')])
# The panel uses Qt Widgets with raster painting and no OpenGL views.
a.binaries = [item for item in a.binaries if not item[0].endswith('opengl32sw.dll')]
exe = EXE(PYZ(a.pure), a.scripts, [], exclude_binaries=True, name='NaiBox',
          console=False, icon='NaiBox.ico', upx=False)
app = COLLECT(exe, a.binaries, a.datas, name='NaiBox', upx=False)
