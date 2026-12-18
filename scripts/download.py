"""생성 결과를 내려받는다.  python download.py <https 주소> <저장 경로>"""
import os, sys, urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def main():
    if len(sys.argv) != 3:
        sys.exit("사용법: python download.py <https 주소> <저장 경로>")
    url, out = sys.argv[1], sys.argv[2]
    if not url.startswith("https://"):
        sys.exit("https 주소만 받을 수 있어요.")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "film-kit/0.2"})
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    print(f"저장: {out} ({os.path.getsize(out)/1e6:.1f} MB)")

if __name__ == "__main__":
    main()
