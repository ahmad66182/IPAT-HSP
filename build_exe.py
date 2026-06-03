"""
Build script for creating standalone .exe files with UPX compression
Run: python build_exe.py
"""

import PyInstaller.__main__
import os
import sys
import shutil

# UPX path - adjust according to your folder structure
UPX_PATH = r"C:\Users\)))_Mr 5c0R_(((\Desktop\EXE\upx-5.0.2-win64\upx.exe"

# Check if UPX exists
if os.path.exists(UPX_PATH):
    print(f"✅ UPX found at: {UPX_PATH}")
    UPX_DIR = os.path.dirname(UPX_PATH)
    print(f"✅ UPX Directory: {UPX_DIR}")
else:
    print("⚠️ UPX not found, building without compression")
    UPX_DIR = None

# Clean previous builds
print("\n🧹 Cleaning previous builds...")
shutil.rmtree("build", ignore_errors=True)
shutil.rmtree("dist", ignore_errors=True)
for spec in ["SystemHelper.spec"]:
    if os.path.exists(spec):
        os.remove(spec)

# ============ Build Tracker (SystemHelper.exe) ============
print("\n" + "="*60)
print("🔨 Building Anti-Theft Tracker (SystemHelper.exe)...")
print("="*60)

tracker_args = [
    'Test_Tracker.py',
    '--onefile',
    '--noconsole',
    '--name=Test_Tracker',
    '--icon=Tracker_icon.ico',
    '--add-data=Tracker_icon.ico;.',
    '--hidden-import=cv2',
    '--hidden-import=requests',
    '--hidden-import=winreg',
    '--hidden-import=ctypes',
    '--hidden-import=socket',
    '--hidden-import=subprocess',
    '--hidden-import=datetime',
    '--hidden-import=platform',
    '--hidden-import=re',
    '--hidden-import=json',
    '--hidden-import=time',
    '--hidden-import=sys',
    '--clean',
    '--noconfirm'
]

if UPX_DIR:
    tracker_args.append(f'--upx-dir={UPX_DIR}')

try:
    PyInstaller.__main__.run(tracker_args)
    print("✅ SystemHelper.exe built successfully!")
except Exception as e:
    print(f"❌ Error building tracker: {e}")

# ============ Summary ============
print("\n" + "="*60)
print("📊 BUILD SUMMARY")
print("="*60)

if os.path.exists("dist"):
    for file in os.listdir("dist"):
        file_path = os.path.join("dist", file)
        size_mb = os.path.getsize(file_path) / (1024 * 1024)
        print(f"   ✅ {file}: {size_mb:.2f} MB")

print("\n" + "="*60)
print("🎉 BUILD COMPLETE!")
print("📁 Check 'dist' folder for SystemHelper.exe")
print("="*60)