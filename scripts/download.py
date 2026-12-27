"""Download a generated result.  python download.py <https URL> <save path>"""
import os, sys, urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python download.py <https URL> <save path>")
    url, out = sys.argv[1], sys.argv[2]
    if not url.startswith("https://"):
        sys.exit("Only https URLs are accepted.")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "film-kit/0.2"})
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    print(f"Saved: {out} ({os.path.getsize(out)/1e6:.1f} MB)")

if __name__ == "__main__":
    main()
