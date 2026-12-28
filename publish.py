#!/usr/bin/env python3
"""하루 기록 카드 3장을 인스타그램 공식 API(Content Publishing)로 올린다.

기본은 시험 실행이다. --post 없이는 아무것도 올리지 않는다.
  python publish.py 2026-12-28                    시험 실행 (인터넷 연결 안 함)
  python publish.py 2026-12-28 --online           시험 실행 + 계정·한도·이미지 주소 확인 (읽기만)
  python publish.py 2026-12-28 --rehearse         게시 직전까지 연습. 인스타가 사진을 받는지 보고, 게시는 하지 않음
  python publish.py 2026-12-28 --post 확인코드    실제 게시. 확인코드는 시험 실행이 알려준다.
  --sample을 붙이면 예시 데이터와 빈 일기를 허용한다. 예시를 시험으로 올릴 때만 쓴다.
확인코드는 이미지 3장과 글로 만든다. 확인한 뒤 하나라도 바뀌면 코드가 달라져 올라가지 않는다.

쓰는 파일 (이름 = 2026-12-28)
  data/이름.json        카드 내용
  data/이름_글.txt      게시글 본문 (없으면 본문 없이 올림)
  out/이름/             make_cards.py --api 결과 + 직접 쓴 일기 3_일기.jpg
  out/이름/게시기록.json 게시 기록. 있으면 다시 올리지 않는다.
  .env                  IG_ACCESS_TOKEN, IMAGE_BASE_URL(선택)
IMAGE_BASE_URL이 비어 있으면 필요한 동안만 임시 공개 주소를 연다 (share.py).
채우면 IMAGE_BASE_URL/이름/파일이름 주소에 이미지가 미리 올라가 있어야 한다.

클라우드(Claude Code 웹)에서는 .env가 필요 없다.
  토큰: 환경의 Network secrets에 저장된 것을 프록시가 graph.facebook.com 요청에만 붙인다. 코드는 값을 모른다.
  이미지: 이 저장소를 push한 커밋의 raw.githubusercontent.com 주소를 쓴다 (공개 저장소여야 함).
"""
import argparse, contextlib, datetime, hashlib, json, os, pathlib, re, subprocess, sys, time, zoneinfo
import urllib.error, urllib.parse, urllib.request
import share

HERE = pathlib.Path(__file__).resolve().parent
ENV_FILE, DATA, OUT = HERE / ".env", HERE / "data", HERE / "out"
API = "https://graph.facebook.com/v27.0"  # 통합 로그인(Unified Login) 방식의 주소
CLOUD = os.environ.get("CLAUDE_CODE_REMOTE") == "true"
CLOUD_TOKEN = "replaced-by-cloud-proxy"  # 자리 표시. 진짜 토큰은 프록시가 바꿔 넣는다
KST = zoneinfo.ZoneInfo("Asia/Seoul") if CLOUD else None  # 클라우드 시계는 UTC다
USERNAME = "haru.story.log"  # 이 계정이 아니면 올리지 않는다
DIARY = "3_일기.jpg"
CARDS = ("1_공부시간과_지출.jpg", "2_하루_일과.jpg", DIARY)  # 올리는 순서
BLANK_DIARY = "3_일기_바탕.jpg"
SIZE = (1080, 1350)
MAX_BYTES = 8 * 1000 * 1000
# 게시글에 넣지 않기로 한 내용. 이름은 자동으로 못 찾으므로 눈으로 확인해야 한다.
PRIVATE = re.compile(r"병원|의원|시술|수술|진료|계좌|장학금|강의실|\d+\s*호(?!선)"
                     r"|(?<!\d)(?!\d{4}-\d\d-\d\d(?!\d))\d{2,6}-\d{2,6}-\d{2,}")  # 날짜는 계좌번호로 보지 않는다


class Stop(Exception):
    """사용자에게 보여주고 멈출 문제."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """다른 주소로 넘겨질 때 토큰이 따라가지 않게 막는다."""
    def redirect_request(self, *args): return None


WEB = urllib.request.build_opener(NoRedirect)


def load_env():
    env = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip("\"'")
    return env


def github_base():
    """지금 커밋의 out 폴더를 가리키는 공개 주소. 커밋 번호로 고정해서 나중에 바뀌지 않는다."""
    def git(*args):
        r = subprocess.run(["git", "-C", str(HERE), *args], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else ""
    repo = re.search(r"([\w.-]+/[\w.-]+?)(?:\.git)?/?$", git("remote", "get-url", "origin")); sha = git("rev-parse", "HEAD")
    return f"https://raw.githubusercontent.com/{repo[1]}/{sha}/out" if repo and sha else ""


def cloud_env(env):
    """클라우드에서는 비어 있는 설정을 채운다."""
    return {"IG_ACCESS_TOKEN": env.get("IG_ACCESS_TOKEN") or CLOUD_TOKEN, "IMAGE_BASE_URL": env.get("IMAGE_BASE_URL") or github_base()}


def jpeg_size(b):
    """JPEG 머리말에서 (너비, 높이)를 읽는다. JPEG가 아니면 None."""
    if b[:3] != b"\xff\xd8\xff": return None
    i = 2
    while i + 9 <= len(b):
        if b[i] != 0xFF: return None
        m = b[i + 1]
        if m == 0xFF: i += 1; continue
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return None


def load_post(name, sample=False):
    """(이미지 [(파일이름, 내용)], 본문, 문제 목록, 주의 목록)"""
    problems, notes, images = [], [], []
    folder, data = OUT / name, DATA / f"{name}.json"
    text = ""
    if data.exists():
        text = data.read_text(encoding="utf-8-sig")
        if json.loads(text).get("sample"):
            (notes if sample else problems).append("예시 데이터입니다 (sample: true). 실제 기록이 아닙니다.")
    else: problems.append(f"data/{name}.json이 없습니다.")

    for card in CARDS:
        p = folder / card
        if not p.exists():
            problems.append(f"{card}가 없습니다." + (" 일기를 써서 이 이름으로 넣어주세요." if card == DIARY else " make_cards.py --api를 먼저 실행하세요."))
            continue
        b = p.read_bytes(); images.append((card, b)); size = jpeg_size(b)
        if size is None: problems.append(f"{card}: JPEG가 아닙니다.")
        elif size != SIZE: problems.append(f"{card}: 크기가 {size[0]}x{size[1]}입니다. {SIZE[0]}x{SIZE[1]}이어야 합니다.")
        if len(b) > MAX_BYTES: problems.append(f"{card}: 8MB를 넘습니다.")
        if card == DIARY and (folder / BLANK_DIARY).exists() and b == (folder / BLANK_DIARY).read_bytes():
            (notes if sample else problems).append("일기가 빈 바탕 그대로입니다.")
        if card != DIARY and data.exists() and data.stat().st_mtime > p.stat().st_mtime:
            problems.append(f"{card}: json을 고친 뒤 카드를 다시 만들지 않았습니다.")

    cap = DATA / f"{name}_글.txt"
    caption = cap.read_text(encoding="utf-8-sig").strip() if cap.exists() else ""
    if len(caption) > 2200: problems.append(f"본문이 {len(caption)}자입니다. 2200자까지 됩니다.")
    if caption.count("#") > 30: problems.append("해시태그는 30개까지 됩니다.")
    if caption.count("@") > 20: problems.append("@ 태그는 20개까지 됩니다.")
    found = sorted({m.group() for m in PRIVATE.finditer(text + "\n" + caption)})
    if found: notes.append("넣지 않기로 한 내용일 수 있습니다: " + ", ".join(found))
    return images, caption, problems, notes


def code_for(images, caption):
    h = hashlib.sha256()
    for part in [b for _, b in images] + [caption.encode()]:
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()[:8]


def call(method, path, token, **params):
    body = urllib.parse.urlencode(params)
    url = f"{API}/{path}" + (f"?{body}" if method == "GET" and body else "")
    req = urllib.request.Request(url, method=method, data=body.encode() if method == "POST" else None,
                                 headers={"Authorization": f"Bearer {token}"})
    try:
        with WEB.open(req, timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", "replace")
        try: x = json.loads(raw)["error"]; msg = f'{x.get("message")} (코드 {x.get("code")}/{x.get("error_subcode")})'
        except (ValueError, KeyError, TypeError, AttributeError): msg = raw[:200]
        raise Stop(f"인스타그램 응답 {err.code}: {msg}".replace(token, "(토큰)")) from None
    except (OSError, ValueError) as err:
        raise Stop(f"인스타그램 연결 실패: {err}".replace(token, "(토큰)")) from None


def image_urls(env, name):
    base = env.get("IMAGE_BASE_URL", "").rstrip("/")
    return [f"{base}/{urllib.parse.quote(name)}/{urllib.parse.quote(c)}" for c in CARDS] if base else []


def check_urls(urls, images):
    """공개 주소의 파일이 확인한 파일과 똑같은지 본다."""
    for url, (card, b) in zip(urls, images):
        if not url.startswith("https://"): raise Stop("IMAGE_BASE_URL은 https://로 시작해야 합니다.")
        try:
            with WEB.open(url, timeout=60) as r: remote = r.read(MAX_BYTES + 1)
        except (OSError, ValueError) as err: raise Stop(f"{card}: 공개 주소에서 열리지 않습니다. {err}") from None
        if remote != b: raise Stop(f"{card}: 공개 주소의 이미지가 확인한 파일과 다릅니다.")


def check_account(token):
    found = call("GET", "me/assigned_instagram_accounts", token, fields="id,username").get("data", [])
    user = next((x["id"] for x in found if x.get("username") == USERNAME), None)
    if not user:
        raise Stop(f"이 토큰에 @{USERNAME} 계정이 연결돼 있지 않습니다. 연결된 계정: "
                   + (", ".join("@" + x.get("username", "?") for x in found) or "없음"))
    print(f"계정: @{USERNAME}")
    try:
        q = call("GET", f"{user}/content_publishing_limit", token, fields="config,quota_usage")["data"][0]
        used, total = q["quota_usage"], q["config"]["quota_total"]
    except (Stop, KeyError, IndexError) as err:
        print(f"주의: 게시 한도를 읽지 못했습니다. {err}")
    else:
        print(f"24시간 게시 한도: {total}개 중 {used}개 사용")
        if used >= total: raise Stop("오늘 게시 한도를 다 썼습니다.")
    return user


def wait_ready(container, token):
    """공식 문서 권장대로 1분 간격, 최대 5분 기다린다."""
    for i in range(6):
        if i: time.sleep(60)
        s = call("GET", container, token, fields="status_code").get("status_code")
        if s == "FINISHED": return
        if s in ("ERROR", "EXPIRED"): raise Stop(f"이미지 처리 실패 ({s}). 게시되지 않았습니다.")
        print(f"이미지 처리 중 ({s})")
    raise Stop("5분 안에 처리가 끝나지 않았습니다. 게시되지 않았습니다.")


def prepare(urls, caption, token, user):
    """인스타에 사진을 넘기고 게시 직전 상태까지 만든다. 아직 아무에게도 보이지 않는다."""
    items = [call("POST", f"{user}/media", token, image_url=u, is_carousel_item="true")["id"] for u in urls]
    extra = {"caption": caption} if caption else {}
    post = call("POST", f"{user}/media", token, media_type="CAROUSEL", children=",".join(items), **extra)["id"]
    wait_ready(post, token)
    return post


def publish(name, post, token, user):
    # 게시 요청 전에 기록을 남긴다. 응답을 못 받아도 다음 실행이 두 번 올리지 않는다.
    log = OUT / name / "게시기록.json"
    rec = {"상태": "요청함", "container": post, "시각": datetime.datetime.now(KST).isoformat(timespec="seconds")}
    save = lambda: log.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    try: log.touch(exist_ok=False)
    except FileExistsError: raise Stop("다른 실행이 이미 게시를 요청했습니다.") from None
    save()
    try: rec["media"] = call("POST", f"{user}/media_publish", token, creation_id=post)["id"]
    except (Stop, KeyError) as err:
        try: done = call("GET", post, token, fields="status_code").get("status_code") == "PUBLISHED"
        except Stop: done = False
        if not done:
            raise Stop(f"{err}\n게시됐는지 확실하지 않습니다. 인스타그램에서 확인하고, 안 올라갔을 때만 "
                       f"out/{name}/게시기록.json을 지운 뒤 다시 실행하세요.") from None
    rec["상태"] = "게시됨"; save()


def main():
    ap = argparse.ArgumentParser(description="인스타 하루 기록 게시 (기본은 시험 실행)")
    ap.add_argument("name", help="예: 2026-12-28")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--online", action="store_true", help="계정과 이미지 주소까지 확인 (올리지 않음)")
    mode.add_argument("--rehearse", action="store_true", help="게시 직전까지만 해본다 (올리지 않음)")
    mode.add_argument("--post", metavar="확인코드", help="실제로 올린다")
    ap.add_argument("--sample", action="store_true", help="예시 데이터와 빈 일기를 허용한다")
    a = ap.parse_args()
    if not re.fullmatch(r"[\w-]+", a.name): raise Stop("이름에는 글자, 숫자, -, _만 쓸 수 있습니다.")

    images, caption, problems, notes = load_post(a.name, a.sample)
    env = cloud_env(load_env()) if CLOUD else load_env(); token = env.get("IG_ACCESS_TOKEN", ""); urls = image_urls(env, a.name)
    setup = [] if token else [".env에 IG_ACCESS_TOKEN이 비어 있습니다."]
    if not urls and CLOUD: setup.append("GitHub 저장소가 연결돼 있지 않아 이미지 공개 주소가 없습니다.")
    elif not urls and not share.find_cloudflared(): setup.append("cloudflared가 없고 IMAGE_BASE_URL도 비어 있습니다.")
    if (OUT / a.name / "게시기록.json").exists(): problems.append("이미 게시했거나 게시를 요청한 기록이 있습니다.")

    print(f"[{'실제 게시' if a.post else '시험 실행: 올리지 않습니다'}] {a.name}")
    for card, b in images: print(f"  {card}  {len(b) / 1000:,.0f}KB")
    print(f"본문: {caption or '(없음)'}")
    for n in notes: print(f"주의: {n}")
    for p in problems: print(f"문제: {p}")
    for s in setup: print(f"준비 필요: {s}")

    if a.post or a.rehearse:
        if problems or setup: raise Stop("위 내용을 해결해야 합니다. 게시하지 않았습니다.")
    if a.post and a.post != code_for(images, caption):
        raise Stop("확인코드가 다릅니다. 이미지나 본문이 바뀌었으니 시험 실행으로 다시 확인하세요. 게시하지 않았습니다.")
    if a.post or a.rehearse or a.online:
        if setup: raise Stop("온라인 확인은 위 준비를 마친 뒤에 할 수 있습니다.")
        user = check_account(token)
        if len(images) == len(CARDS):
            try:
                with contextlib.nullcontext(urls) if urls else share.share(images) as urls:
                    check_urls(urls, images); print("이미지 공개 주소: 3장 모두 확인한 파일과 같음")
                    if a.post or a.rehearse:
                        post = prepare(urls, caption, token, user); print("인스타가 사진 3장을 받았습니다.")
                    if a.post: publish(a.name, post, token, user)
            except share.ShareError as err: raise Stop(f"{err} 게시하지 않았습니다.") from None
    if a.post: print("게시했습니다.")
    elif problems: raise Stop("시험 실행 결과: 아직 올릴 수 없습니다.")
    else: print(("연습을 마쳤습니다. 게시하지 않았습니다.\n" if a.rehearse else "") + f"확인코드: {code_for(images, caption)}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr): stream.reconfigure(errors="replace")
    try: main()
    except Stop as err: sys.exit(str(err))
