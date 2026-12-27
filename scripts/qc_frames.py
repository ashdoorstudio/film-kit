"""Make a frame sheet for review.  python qc_frames.py <video> [interval_seconds=1]
Writes <name>_sheet.jpg (a grid of frames with timestamps) next to the video."""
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
        sys.exit("Usage: python qc_frames.py <video> [interval_seconds=1]")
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
        # No font found: retry without timestamps
        vf = f"fps=1/{step},scale=384:-2,tile={cols}x{rows}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", "1", out], check=True)
        print("(Made without timestamps. Cells run from 0 s at the given interval.)")
    print(f"{n} frames → {out}")

if __name__ == "__main__":
    main()
