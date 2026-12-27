"""Join batch clips.  python assemble.py <final.mp4> <batch1.mp4> <batch2.mp4> ...
Fits every clip to the size of the first one, 24 fps, 48 kHz stereo, then joins them.
Clips without sound get silence of the same length."""
import json, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height:format=duration", "-of", "json", path],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    has_a = any(s["codec_type"] == "audio" for s in d["streams"])
    return v["width"], v["height"], has_a, float(d["format"]["duration"])


def main():
    if len(sys.argv) < 3:
        sys.exit("Usage: python assemble.py <final.mp4> <batch1.mp4> [batch2.mp4 ...]")
    out, clips = sys.argv[1], sys.argv[2:]
    infos = [probe(c) for c in clips]
    w, h = infos[0][0], infos[0][1]

    args, filt, parts = [], [], []
    for c in clips:
        args += ["-i", c]
    for i, (_, _, has_a, dur) in enumerate(infos):
        filt.append(f"[{i}:v]scale={w}:{h}:force_original_aspect_ratio=decrease,"
                    f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=24[v{i}]")
        if has_a:
            filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        else:
            filt.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={dur:.3f}[a{i}]")
        parts.append(f"[v{i}][a{i}]")
    filt.append("".join(parts) + f"concat=n={len(clips)}:v=1:a=1[v][a]")

    cmd = ["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(filt),
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"Done: {out} ({sum(i[3] for i in infos):.1f} s)")


if __name__ == "__main__":
    main()
