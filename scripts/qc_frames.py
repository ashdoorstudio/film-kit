"""검수용 프레임 모음 만들기.  python qc_frames.py <영상> [간격초=1]
영상 옆에 <이름>_sheet.jpg (초 표시가 붙은 프레임 격자)를 만든다."""
import json, math, os, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", path], capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])

def main():
    if len(sys.argv) < 2:
        sys.exit("사용법: python qc_frames.py <영상> [간격초=1]")
    src = sys.argv[1]
    step = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    n = max(1, int(duration(src) / step + 1e-6))
    cols = 5
    rows = math.ceil(n / cols)
    base = os.path.splitext(src)[0]
    out = base + "_sheet.jpg"
    vf = (f"fps=1/{step},scale=384:-2,"
          "drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,"
          f"tile={cols}x{rows}")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", "1", out])
    if r.returncode != 0:
        # 글꼴을 못 찾는 환경: 시각 표시 없이 다시
        vf = f"fps=1/{step},scale=384:-2,tile={cols}x{rows}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", "1", out], check=True)
        print("(시각 표시 없이 만들었어요. 칸 순서 = 0초부터 간격마다)")
    print(f"프레임 {n}장 → {out}")

if __name__ == "__main__":
    main()
