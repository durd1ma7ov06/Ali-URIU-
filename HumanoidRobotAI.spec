# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\launcher.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\main.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\main_rpi.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\robot_hardware.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\pipeline_core.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\movement_commands.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\ai_client.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\face_recognition_db.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\build_face_db.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\knowledge_crawler.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\knowledge_index.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\knowledge_qa.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\knowledge_maintenance.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\arm_servo_test.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\face_servo_test.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\uzbek_transliterator.py', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\.env.example', '.'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\university_knowledge', 'university_knowledge'), ('C:\\Users\\Windows_11\\Desktop\\Humanoid-ALI--main\\face_data', 'face_data')],
    hiddenimports=['zoneinfo', 'winreg', 'ctypes', 'urllib.request', 'urllib.parse', 'urllib.error', 'email.mime.text', 'email.mime.multipart'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'matplotlib', 'scipy', 'pandas', 'notebook', 'IPython'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='HumanoidRobotAI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
