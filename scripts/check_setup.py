"""필름 키트 준비 점검: 파이썬 버전과 ffmpeg·ffprobe가 있는지 확인한다."""
import shutil, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def main():
    ok = True
    print(f"파이썬 {sys.version.split()[0]}")
    if sys.version_info < (3, 8):
        print("  없음: 파이썬 3.8 이상이 필요해요. https://www.python.org/downloads/")
        ok = False
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        if path:
            ver = subprocess.run([tool, "-version"], capture_output=True, text=True).stdout.split("\n")[0]
            print(f"  OK {tool}: {ver}")
        else:
            ok = False
            print(f"  없음: {tool}가 없어요.")
    if not ok:
        print("\nffmpeg 설치: 윈도우는 터미널에서  winget install Gyan.FFmpeg  ,"
              " 맥은  brew install ffmpeg  . 설치 후 터미널을 새로 열어 주세요.")
        sys.exit(1)
    print("\n준비 끝.")

if __name__ == "__main__":
    main()
