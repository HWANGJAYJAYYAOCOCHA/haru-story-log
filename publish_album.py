#!/usr/bin/env python3
"""완성된 사진 묶음(2~20장)을 게시물 하나로 올린다. 하루 기록이 아닌 게시글용.

  python publish_album.py 이름                  시험 실행 (인터넷 연결 안 함)
  python publish_album.py 이름 --rehearse       게시 직전까지 연습 (게시하지 않음)
  python publish_album.py 이름 --post 확인코드  실제 게시
사진은 out/이름/01.jpg, 02.jpg ... 순서대로, 글은 data/이름_글.txt.
"""
import argparse, sys, urllib.parse
import publish as P


def load(name):
    images = [(p.name, p.read_bytes()) for p in sorted((P.OUT / name).glob("[0-9][0-9].jpg"))]
    problems, sizes = [], {P.jpeg_size(b) for _, b in images}
    if not 2 <= len(images) <= 20: problems.append(f"사진이 {len(images)}장입니다. 2~20장이어야 합니다.")
    if [n for n, _ in images] != [f"{i:02d}.jpg" for i in range(1, len(images) + 1)]: problems.append("사진 번호가 이어지지 않습니다.")
    if None in sizes: problems.append("JPEG가 아닌 사진이 있습니다.")
    elif len(sizes) != 1: problems.append(f"사진 크기가 서로 다릅니다: {sizes}")
    elif not .8 <= (r := (s := next(iter(sizes)))[0] / s[1]) <= 1.91: problems.append(f"비율 {r:.2f}은 올릴 수 없습니다 (4:5~1.91:1).")
    if any(len(b) > P.MAX_BYTES for _, b in images): problems.append("8MB를 넘는 사진이 있습니다.")
    f = P.DATA / f"{name}_글.txt"; caption = f.read_text(encoding="utf-8-sig").strip() if f.exists() else ""
    if len(caption) > 2200 or caption.count("#") > 30 or caption.count("@") > 20: problems.append("글이 인스타 제한(2200자, # 30개, @ 20개)을 넘습니다.")
    if (P.OUT / name / "게시기록.json").exists(): problems.append("이미 게시했거나 게시를 요청한 기록이 있습니다.")
    return images, caption, problems


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("name"); g = ap.add_mutually_exclusive_group()
    g.add_argument("--rehearse", action="store_true"); g.add_argument("--post", metavar="확인코드"); a = ap.parse_args()
    images, caption, problems = load(a.name); code = P.code_for(images, caption)
    print(f"[{'실제 게시' if a.post else '시험 실행: 올리지 않습니다'}] {a.name}: 사진 {len(images)}장, 글 {len(caption)}자")
    if problems: raise P.Stop("\n".join(problems))
    if a.post and a.post != code: raise P.Stop("확인코드가 다릅니다. 게시하지 않았습니다.")
    if a.post or a.rehearse:
        env = P.cloud_env(P.load_env()); token, base = env["IG_ACCESS_TOKEN"], env["IMAGE_BASE_URL"]
        if not base: raise P.Stop("이미지 공개 주소가 없습니다.")
        user = P.check_account(token); urls = [f"{base}/{urllib.parse.quote(a.name)}/{n}" for n, _ in images]
        P.check_urls(urls, images); print("이미지 공개 주소: 모두 확인한 파일과 같음")
        post = P.prepare(urls, caption, token, user); print(f"인스타가 사진 {len(images)}장을 받았습니다.")
        if a.post: P.publish(a.name, post, token, user); print("게시했습니다."); return
    print(f"확인코드: {code}")


if __name__ == "__main__":
    try: main()
    except P.Stop as err: sys.exit(str(err))
