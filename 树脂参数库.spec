# -*- mode: python ; coding: utf-8 -*-
# 打包：python -m PyInstaller 树脂参数库.spec --noconfirm
a = Analysis(
    ['desktop.py'],
    pathex=['.'],
    datas=[('index.html', '.'), ('assets', 'assets'),
           ('data/profiles.json', 'seed_data'), ('data/supports.json', 'seed_data'),
           ('data/elegoo_reference.json', 'seed_data'), ('data/prints.json', 'seed_data')],
    hiddenimports=['pp1m', 'webview.platforms.edgechromium', 'webview.platforms.win32'],
    excludes=['torch', 'numba', 'llvmlite', 'vtk', 'onnxruntime', 'numpy', 'scipy', 'pandas', 'matplotlib',
              'PySide6', 'PyQt5', 'PyQt6', 'tkinter', 'trimesh', 'openpyxl', 'PIL', 'cv2', 'sklearn', 'IPython',
              'jupyter', 'notebook', 'sympy', 'transformers', 'tensorflow', 'docx', 'lxml'],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='树脂参数库', console=False,
          icon='assets/icon.ico', upx=False)
coll = COLLECT(exe, a.binaries, a.datas, name='树脂参数库', upx=False)
