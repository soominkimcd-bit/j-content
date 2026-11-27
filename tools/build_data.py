#!/usr/bin/env python3
"""공유용 스냅숏 HTML에서 데이터를 꺼내 data.js 와 img/ 로 나눈다.

사용법: python3 tools/build_data.py <내보낸 스냅숏.html> [--with-memo]

스냅숏 안의 window.__SNAP JSON을 읽고, 그 안에 박혀 있는 이미지(data: URI)는
img/ 폴더의 파일로 빼낸 뒤 경로로 바꿔 data.js 에 쓴다.

공개 사이트용이므로 바이어의 담당자(manager)·이메일(email)은 항상 빼고,
내부 영업 메모(memo)는 --with-memo 를 줄 때만 넣는다.
"""
import base64, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXT = {"jpeg": "jpg", "jpg": "jpg", "png": "png", "webp": "webp", "gif": "gif", "svg+xml": "svg"}


def main(src, with_memo=False):
    html = pathlib.Path(src).read_text(encoding="utf-8")
    m = re.search(r"<script>window\.__SNAP=(\{.*?\});?</script>\s*$", html, re.M)
    if not m:
        sys.exit("window.__SNAP 데이터를 찾지 못했습니다.")
    snap = json.loads(m.group(1))
    date = re.search(r"(\d{4}\.\d{2}\.\d{2}) 기준", html)

    img = ROOT / "img"
    img.mkdir(exist_ok=True)
    keep = set()

    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        if isinstance(o, str) and o.startswith("data:image/"):
            head, _, b64 = o.partition(",")
            kind = head[len("data:image/"):].split(";")[0]
            raw = base64.b64decode(b64)
            name = hashlib.sha1(raw).hexdigest()[:16] + "." + EXT.get(kind, "bin")
            (img / name).write_bytes(raw)
            keep.add(name)
            return "img/" + name
        return o

    snap = walk(snap)
    for b in snap.get("buyers", []):
        for k in ("manager", "email") + (() if with_memo else ("memo",)):
            b.pop(k, None)
    for f in img.iterdir():  # 더 이상 쓰지 않는 이미지 정리
        if f.name not in keep:
            f.unlink()
    snap["asOf"] = date.group(1) if date else ""
    (ROOT / "data.js").write_text(
        "window.__SNAP=" + json.dumps(snap, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")
    print(f"작품 {len(snap['works'])} · 바이어 {len(snap['buyers'])} · 이미지 {len(keep)} · 기준일 {snap['asOf']}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--with-memo"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], "--with-memo" in sys.argv)
