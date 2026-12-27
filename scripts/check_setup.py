"""Film Kit setup check: Python version, ffmpeg and ffprobe."""
import shutil, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def main():
    ok = True
    print(f"Python {sys.version.split()[0]}")
    if sys.version_info < (3, 8):
        print("  Missing: Python 3.8 or later is required. https://www.python.org/downloads/")
        ok = False
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        if path:
            ver = subprocess.run([tool, "-version"], capture_output=True, text=True).stdout.split("\n")[0]
            print(f"  OK {tool}: {ver}")
        else:
            ok = False
            print(f"  Missing: {tool}")
    if not ok:
        print("\nInstall ffmpeg: on Windows run  winget install Gyan.FFmpeg  ,"
              " on Mac run  brew install ffmpeg  . Then open a new terminal.")
        sys.exit(1)
    print("\nReady.")

if __name__ == "__main__":
    main()
