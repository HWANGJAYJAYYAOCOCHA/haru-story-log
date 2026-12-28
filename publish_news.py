#!/usr/bin/env python3
"""전력 뉴스 카드(2~10장)를 publish.py와 같은 방법으로 올린다. 기본은 시험 실행이다.

  python3 publish_news.py make 이름 글.txt 카드1.png 카드2.png ...   올릴 파일 만들기 (올리지 않음)
  python3 publish_news.py check 이름                                 시험 실행 (인터넷 연결 안 함)
  python3 publish_news.py rehearse 이름                              게시 직전까지 연습 (push한 뒤)
  python3 publish_news.py post 이름 확인코드                         실제 게시 (push한 뒤)
이름은 2026-12-28_뉴스1처럼 하루에 여러 개를 쓸 수 있다. 이름마다 한 번만 올라간다.
쓰는 파일: out/이름/01.jpg~10.jpg, data/이름_글.txt, out/이름/게시기록.json
"""
import argparse, pathlib, re, sys, urllib.parse
import publish as P

MAX = 10  # 공식 API의 한 게시글 장수 한도


def check_name(name):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d_뉴스[\w-]*", name): raise P.Stop("이름은 2026-12-28_뉴스1 모양이어야 합니다.")


def make(name, caption_file, sources):
    from PIL import Image
    if not 2 <= len(sources) <= MAX: raise P.Stop(f"카드는 2~{MAX}장이어야 합니다 (지금 {len(sources)}장).")
    folder = P.OUT / name
    if (folder / "게시기록.json").exists(): raise P.Stop("이미 게시했거나 게시를 요청한 이름입니다.")
    cards = []
    for src in sources:
        im = Image.open(src)
        if im.size != P.SIZE: raise P.Stop(f"{src}: 크기가 {im.size[0]}x{im.size[1]}입니다. {P.SIZE[0]}x{P.SIZE[1]}이어야 합니다.")
        cards.append(im.convert("RGB"))
    caption = pathlib.Path(caption_file).read_text(encoding="utf-8-sig").strip()
    folder.mkdir(parents=True, exist_ok=True); P.DATA.mkdir(exist_ok=True)
    for old in folder.glob("*.jpg"): old.unlink()
    for i, im in enumerate(cards, 1): im.save(folder / f"{i:02}.jpg", quality=95, subsampling=0)
    (P.DATA / f"{name}_글.txt").write_text(caption + "\n", encoding="utf-8")


def load(name):
    """(이미지 [(파일이름, 내용)], 본문, 문제 목록)"""
    images = [(p.name, p.read_bytes()) for p in sorted((P.OUT / name).glob("*.jpg"))]; problems = []
    if not 2 <= len(images) <= MAX: problems.append(f"카드가 {len(images)}장입니다. 2~{MAX}장이어야 합니다.")
    for card, b in images:
        if P.jpeg_size(b) != P.SIZE: problems.append(f"{card}: {P.SIZE[0]}x{P.SIZE[1]} JPEG가 아닙니다.")
        if len(b) > P.MAX_BYTES: problems.append(f"{card}: 8MB를 넘습니다.")
    cap = P.DATA / f"{name}_글.txt"
    caption = cap.read_text(encoding="utf-8-sig").strip() if cap.exists() else ""
    if not caption: problems.append("본문이 없습니다.")
    if len(caption) > 2200: problems.append(f"본문이 {len(caption)}자입니다. 2200자까지 됩니다.")
    if caption.count("#") > 30: problems.append("해시태그는 30개까지 됩니다.")
    if (P.OUT / name / "게시기록.json").exists(): problems.append("이미 게시했거나 게시를 요청한 기록이 있습니다.")
    return images, caption, problems


def main():
    ap = argparse.ArgumentParser(description="전력 뉴스 카드 게시"); sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("make", "check", "rehearse", "post"):
        s = sub.add_parser(cmd); s.add_argument("name")
        if cmd == "make": s.add_argument("caption"); s.add_argument("cards", nargs="+")
        if cmd == "post": s.add_argument("code")
    a = ap.parse_args(); check_name(a.name)
    if a.cmd == "make": make(a.name, a.caption, a.cards)

    images, caption, problems = load(a.name); code = P.code_for(images, caption)
    print(f"[{'실제 게시' if a.cmd == 'post' else '시험 실행: 올리지 않습니다'}] {a.name}: {len(images)}장, 본문 {len(caption)}자")
    for p in problems: print(f"문제: {p}")
    if problems: raise P.Stop("위 내용을 해결해야 합니다. 게시하지 않았습니다.")
    if a.cmd in ("make", "check"): print(f"확인코드: {code}"); return
    if a.cmd == "post" and a.code != code:
        raise P.Stop("확인코드가 다릅니다. 카드나 본문이 바뀌었으니 다시 확인하세요. 게시하지 않았습니다.")

    env = P.cloud_env(P.load_env()) if P.CLOUD else P.load_env()
    token, base = env.get("IG_ACCESS_TOKEN", ""), env.get("IMAGE_BASE_URL", "").rstrip("/")
    if not token or not base: raise P.Stop("토큰이나 이미지 공개 주소가 없습니다. 클라우드에서 실행하세요.")
    urls = [f"{base}/{urllib.parse.quote(a.name)}/{c}" for c, _ in images]
    user = P.check_account(token)
    P.check_urls(urls, images)
    post = P.prepare(urls, caption, token, user); print(f"인스타가 사진 {len(images)}장을 받았습니다.")
    if a.cmd == "rehearse": print("연습을 마쳤습니다. 게시하지 않았습니다."); return
    P.publish(a.name, post, token, user); print("게시했습니다.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr): stream.reconfigure(errors="replace")
    try: main()
    except P.Stop as err: sys.exit(str(err))
