#!/usr/bin/env python3
"""사진 한 장짜리 게시글을 올린다.

  python publish_single.py 이름                  시험 실행 (인터넷 연결 안 함)
  python publish_single.py 이름 --rehearse       게시 직전까지 연습 (게시하지 않음)
  python publish_single.py 이름 --post 확인코드  실제 게시
사진은 out/이름/01.jpg 한 장, 글은 data/이름_글.txt (없으면 본문 없이 올림).
"""
import argparse, sys, urllib.parse
import publish as P


def load(name):
    images = [(p.name, p.read_bytes()) for p in sorted((P.OUT / name).glob("*.jpg"))]
    problems = []
    if [n for n, _ in images] != ["01.jpg"]: problems.append(f"out/{name}에는 01.jpg 한 장만 있어야 합니다.")
    for n, b in images:
        if P.jpeg_size(b) != P.SIZE: problems.append(f"{n}: {P.SIZE[0]}x{P.SIZE[1]} JPEG가 아닙니다.")
        if len(b) > P.MAX_BYTES: problems.append(f"{n}: 8MB를 넘습니다.")
    f = P.DATA / f"{name}_글.txt"; caption = f.read_text(encoding="utf-8-sig").strip() if f.exists() else ""
    if len(caption) > 2200 or caption.count("#") > 30 or caption.count("@") > 20: problems.append("글이 인스타 제한(2200자, # 30개, @ 20개)을 넘습니다.")
    if (P.OUT / name / "게시기록.json").exists(): problems.append("이미 게시했거나 게시를 요청한 기록이 있습니다.")
    return images, caption, problems


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("name"); g = ap.add_mutually_exclusive_group()
    g.add_argument("--rehearse", action="store_true"); g.add_argument("--post", metavar="확인코드"); a = ap.parse_args()
    images, caption, problems = load(a.name); code = P.code_for(images, caption)
    print(f"[{'실제 게시' if a.post else '시험 실행: 올리지 않습니다'}] {a.name}: 글 {len(caption)}자")
    if problems: raise P.Stop("\n".join(problems))
    if a.post and a.post != code: raise P.Stop("확인코드가 다릅니다. 게시하지 않았습니다.")
    if a.post or a.rehearse:
        env = P.cloud_env(P.load_env()); token, base = env["IG_ACCESS_TOKEN"], env["IMAGE_BASE_URL"]
        if not base: raise P.Stop("이미지 공개 주소가 없습니다.")
        user = P.check_account(token); url = f"{base}/{urllib.parse.quote(a.name)}/01.jpg"
        P.check_urls([url], images); print("이미지 공개 주소: 확인한 파일과 같음")
        extra = {"caption": caption} if caption else {}
        post = P.call("POST", f"{user}/media", token, image_url=url, **extra)["id"]
        P.wait_ready(post, token); print("인스타가 사진을 받았습니다.")
        if a.post: P.publish(a.name, post, token, user); print("게시했습니다."); return
    print(f"확인코드: {code}")


if __name__ == "__main__":
    try: main()
    except P.Stop as err: sys.exit(str(err))
