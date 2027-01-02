#!/usr/bin/env python3
"""뉴스 요약 카드 (1080x1350 PNG, 인스타 4:5 / 네이버 블로그 공용).
사용: python3 make_news_cards.py data/2026-12-27.json 출력폴더
cover 1장 + cards 개수만큼 만든다. 카드에는 visual과 table 중 하나 또는 둘 다 넣는다.
visual.type은 news_art.py의 VIS에 있다.
cover가 없으면 cards만 01번부터 만든다. 카드의 "tag"는 제목 위 노란 딱지다.
"style": "topic"이면 한 주제를 깊게 다루는 형식(제목 88px, 본문 39px, 마지막에 closing 카드)으로 만든다.
글자 강조: **굵게**, !!빨갛게!!  /  body는 문단 목록이고, 문단은 줄 목록이다.
인스타 앱은 한 게시글 20장, 공식 API는 10장까지다. 글꼴은 ../../instagram/fonts 를 쓴다.
"""
import base64, concurrent.futures, html, json, os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from news_art import *
import scenes_1230, scenes_1231, scenes_0101, scenes_0102
d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
FONT = base64.b64encode((HERE / "../../instagram/fonts/PretendardVariable.woff2").read_bytes()).decode()
e = html.escape
rich = lambda s: re.sub(r"!!(.+?)!!", r'<b class="r">\1</b>', re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(s)))

def browser():
    for n in ("google-chrome", "chromium", "chrome", "msedge"):
        if shutil.which(n): return shutil.which(n)
    for root in filter(None, map(os.environ.get, ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"))):
        for rel in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
            if (pathlib.Path(root) / rel).exists(): return str(pathlib.Path(root) / rel)
    sys.exit("크롬이나 엣지를 찾지 못했습니다.")

def table(t):
    red, rc = t.get("red", []), t.get("redcol", -1); al = t.get("align", "center"); g = f'style="grid-template-columns:{t["widths"]}"'
    cell = lambda r, i: "".join(f'<span class="{"r" if i in red or (j == rc) else ""}{" k" if j == 0 and not t.get("plain") else ""}">{e(c)}</span>' for j, c in enumerate(r))
    return f'<div class="tb {al}"><h2>{e(t["title"])}</h2>' + (f'<div class="tr th" {g}>{cell(t["head"], -1)}</div>' if t.get("head") else "") + "".join(f'<div class="tr{" hot" if i in red else ""}" {g}>{cell(r, i)}</div>' for i, r in enumerate(t["rows"])) + "</div>"

CSS = """@font-face{font-family:P;src:url(data:font/woff2;base64,%s);font-weight:45 920}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#fff;color:#111;font-family:P,sans-serif;letter-spacing:-.025em;word-break:keep-all;overflow:hidden}
.in{width:1080px;height:1350px;padding:62px 64px 52px;display:flex;flex-direction:column}
.r{color:#F03A34}
h1{font-size:96px;font-weight:800;line-height:1.2;letter-spacing:-.045em;white-space:nowrap}h1 b{font-weight:800}
.vis{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px;padding:26px 0;min-height:0}.vis>*,.vis svg{flex:none;display:block}
h2{font-size:38px;font-weight:800;line-height:1.3;margin-bottom:16px}h2 small{font-size:31px;font-weight:500;color:#6B7078;margin-left:12px}
.tb h2{margin:0;padding-bottom:14px;border-bottom:4px solid #111}
.tr{display:grid;border-bottom:2px solid #D9DCE1;font-size:39px;font-weight:500;line-height:50px}.tr span{padding:14px 12px;text-align:center;white-space:nowrap}
.left .tr span,.tr .k{text-align:left}.tr .k{font-weight:800}.th{font-weight:700;color:#111;font-size:35px}
.hot{background:#FFF0EF;font-weight:800}.tr .r{font-weight:800}
.bd{font-size:43px;line-height:1.36;font-weight:500}.bd p+p{margin-top:26px}.bd b{font-weight:800}
.src{margin-top:28px;font-size:29px;font-weight:500;color:#6B7078}
.cover h1{font-size:128px;line-height:1.14}.cover .vis{justify-content:space-evenly;padding-bottom:0}.cover .tr .k{color:#F03A34}
""" % FONT
TOPIC = """
.in{padding:58px 64px 64px}h1{font-size:88px;line-height:1.26;letter-spacing:-.03em}
.cover h1{font-size:88px;line-height:1.26}.cover .vis{justify-content:center;padding:22px 0}.cover .tr .k{color:inherit}
.vis{padding:22px 0;gap:30px}h2{font-size:37px;margin-bottom:12px}
.tr{font-size:37px;font-weight:400}.tr span{padding:15px 12px}.th{font-size:34px;font-weight:700}
.bd{font-size:41px;font-weight:400;line-height:1.35;letter-spacing:-.02em}.bd p+p{margin-top:32px}.bd b{font-weight:700}
.tag{align-self:flex-start;background:#FFE14D;font-size:35px;font-weight:700;line-height:1.3;padding:7px 18px;border-radius:12px;margin:0 0 14px -4px}
.note{font-size:29px;font-weight:500;color:#6B7078;margin-top:-10px}
.end{width:1080px;height:1350px;background:#FFD25E;padding:58px 64px 0;position:relative}.end p{font-size:44px;font-weight:600;line-height:1.4;margin-top:22px}
.end .bt{display:inline-block;margin-top:38px;background:#111;color:#fff;font-size:42px;font-weight:700;padding:24px 40px;border-radius:18px}.end svg{position:absolute;left:0;bottom:0}
"""
if d.get("style") == "topic": CSS += TOPIC
def closing(c):
    t1, a1 = tower(880, 640, 560, INK, 7); s = f'<rect x="0" y="640" width="1080" height="70" fill="#F0B92E"/>'
    for y, q in a1: s += f'<path d="M{880-q} {y}Q460 {y+130} -20 {y+70}M{880+q} {y}Q1030 {y+24} 1100 {y+24}" fill="none" stroke="{INK}" stroke-width="4"/>'
    s += t1 + transformer(70, 646, 1.1) + person(600, 640, "#fff", "#fff", "#D5DAE2", True)
    return f'<div class="end"><h1>{"<br>".join(map(rich, c["title"]))}</h1><p>{"<br>".join(map(e, c["sub"]))}</p><div class="bt">{e(c["button"])}</div><svg width="1080" height="710" viewBox="0 0 1080 710">{s}</svg></div>'
CHECK = """<script>document.fonts.ready.then(()=>{const b=[];document.querySelectorAll("h1,h2,.tr span,.bd p,.src,.tb,.vis").forEach(x=>{const r=document.createRange();r.selectNodeContents(x);const q=r.getBoundingClientRect();
if(q.right>1022&&!x.matches(".vis")||q.bottom>1306||x.matches(".vis")&&x.firstElementChild&&(x.firstElementChild.getBoundingClientRect().top<x.getBoundingClientRect().top+8||x.lastElementChild.getBoundingClientRect().bottom>x.getBoundingClientRect().bottom-8))b.push(x.tagName+"."+x.className+":"+x.textContent.slice(0,20))});
document.documentElement.dataset.over=b.join("|")||"none"})</script>"""

def render(job):
    i, c = job
    name = f'{i:02d}_{c["topic"]}'
    vis = "" if c.get("closing") else (f'<div>{VIS[c["visual"]["type"]](c["visual"])}</div>' if c.get("visual") else "") + (table(c["table"]) if c.get("table") else "") + (table(c["table2"]) if c.get("table2") else "")
    topic = d.get("style") == "topic"
    if topic and c.get("source"): vis += f'<div class="note">※ {e(c["source"])}</div>'
    body = f'<div class="in{" cover" if i == 0 else ""}">' + (f'<div class="tag">{e(c["tag"])}</div>' if c.get("tag") else "") + f'<h1>{"<br>".join(map(rich, c["title"]))}</h1><div class="vis">{vis}</div>' + ('<div class="bd">' + "".join("<p>" + "<br>".join(map(rich, p)) + "</p>" for p in c["body"]) + "</div>" if c.get("body") else "") + (f'<div class="src">출처: {e(c["source"])}</div>' if c.get("source") and not topic else "") + "</div>"
    if c.get("closing"): body = closing(c)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        p = pathlib.Path(t) / "p.html"; o = pathlib.Path(t) / "o.png"
        p.write_text(f'<!doctype html><html lang="ko"><meta charset="utf-8"><style>{CSS}</style><body>{body}{CHECK}</body></html>', encoding="utf-8")
        base = [browser(), "--headless=new", *([] if os.name == "nt" else ["--no-sandbox"]), f"--user-data-dir={t}/profile", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1080,1350", "--virtual-time-budget=2000"]
        dom = subprocess.run([*base, "--dump-dom", p.as_uri()], check=True, capture_output=True, timeout=90).stdout.decode("utf-8", "replace")
        m = re.search(r'data-over="([^"]*)"', dom)
        subprocess.run([*base, f"--screenshot={o}", p.as_uri()], check=True, capture_output=True, timeout=90)
        (out / f"{name}.png").write_bytes(o.read_bytes())
    return f'{name} 넘침: {m.group(1) if m else "확인 못 함"}'
pages = [d["cover"], *d["cards"]] if "cover" in d else d["cards"]
with concurrent.futures.ThreadPoolExecutor(4) as ex:
    for line in ex.map(render, enumerate(pages, 0 if "cover" in d else 1)): print(line)
