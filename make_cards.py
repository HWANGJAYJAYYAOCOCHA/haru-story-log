#!/usr/bin/env python3
"""인스타 일일 기록 카드 (1080x1440 PNG) 생성.
사용: python3 make_cards.py data/2026-12-28.json 출력폴더 [--api]
--api: 자동 게시용 4:5(1080x1350) JPEG로 만든다. 인스타 API는 3:4와 PNG를 받지 않는다.
JSON: date, day_no, sample(예시 표시), study_time "H:MM:SS" 또는 null,
      yeolpumta_capture(이미지 경로) 또는 null, expenses [[항목, 금액], ...],
      schedule [[시작, 끝 또는 null, 종류, 이름, 설명], ...]
종류: study class work lab rest
"""
import base64, html, json, mimetypes, os, pathlib, shutil, subprocess, sys, tempfile, datetime
HERE = pathlib.Path(__file__).resolve().parent
API = "--api" in sys.argv; H = 1350 if API else 1440
d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
e = html.escape
def browser():
    """리눅스의 크롬, 없으면 윈도우의 크롬이나 엣지를 찾는다."""
    for n in ("google-chrome", "chromium", "chrome", "msedge"):
        if shutil.which(n): return shutil.which(n)
    for root in filter(None, map(os.environ.get, ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"))):
        for rel in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
            if (pathlib.Path(root) / rel).exists(): return str(pathlib.Path(root) / rel)
    sys.exit("크롬이나 엣지를 찾지 못했습니다.")
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
day = datetime.date.fromisoformat(d["date"]); wd = "월화수목금토일"[day.weekday()]

CSS = """@font-face{font-family:P;src:url(data:font/woff2;base64,%s);font-weight:45 920}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:%dpx;background:#EDF1F7;color:#101B33;font-family:P;letter-spacing:-.02em;
 font-variant-numeric:tabular-nums;padding:72px;display:flex;flex-direction:column;overflow:hidden;word-break:keep-all}
header{display:flex;justify-content:space-between;align-items:center;margin-bottom:44px}
header b{font-size:84px;font-weight:800;line-height:.8;letter-spacing:-.01em;font-variant-numeric:normal;white-space:nowrap}
header p{font-size:36px;font-weight:600;text-align:right;line-height:1.35;color:#46536E}
.s{color:#C2341D}
h2{font-size:36px;font-weight:700;color:#46536E}
.big{font-size:92px;font-weight:800;letter-spacing:-.045em;line-height:1.15;white-space:nowrap;font-variant-numeric:normal}
.big small{font-size:46px;font-weight:700;letter-spacing:-.02em;margin-left:4px}
""" % (b64(HERE / "fonts/PretendardVariable.woff2"), H)

def head(title):
    tag = '<span class="s">예시</span> · ' if d.get("sample") else ""
    return f'<header><b>{day:%y.%m.%d}</b><p>{tag}{wd}요일, {d["day_no"]}일째<br>{title}</p></header>'

# 날짜 글자의 실제 잉크 너비를 1장 왼쪽 가로선 너비(444px)에 맞춘다. 세 장 모두 같은 크기.
FIT = """<script>document.fonts.load("800 84px P","0123456789.").then(()=>{
const b=document.querySelector("header b"),W=444,t=b.textContent,c=document.createElement("canvas").getContext("2d");
let fs=84,l=0;for(let i=0;i<6;i++){b.style.fontSize=fs+"px";c.font=`800 ${fs}px P`;
const a=c.measureText(t[0]),z=c.measureText(t.at(-1));l=-a.actualBoundingBoxLeft;
const r=z.width-z.actualBoundingBoxRight+parseFloat(getComputedStyle(b).letterSpacing);
fs*=W/(b.getBoundingClientRect().width-l-r)}b.style.marginLeft=-l+"px"})</script>"""

def page1():
    items = d["expenses"]; total = sum(a for _, a in items)
    fs = 42 if len(items) <= 5 else 36 if len(items) <= 7 else 31 if len(items) <= 10 else 26
    rows = "".join(f'<li><span>{e(n)}</span><i>{a:,}</i></li>' for n, a in items) or "<li><span>쓴 돈 없음</span><i>0</i></li>"
    if d.get("study_time"):
        h, m, s = d["study_time"].split(":")
        t = f'{int(h)}<small>시간</small> {int(m)}<small>분</small>'
    else: t = "–"
    cap = d.get("yeolpumta_capture")
    if cap:
        mt = mimetypes.guess_type(cap)[0] or "image/png"
        shot = f'<img src="data:{mt};base64,{b64(cap)}">'
    else: shot = '<div class="ph">열품타 캡처가<br>들어갈 자리</div>'
    css = f"""main{{flex:1;display:grid;grid-template-columns:1fr 440px;gap:52px;min-height:0}}
.l{{display:flex;flex-direction:column;min-height:0}}.st .big{{color:#1746D1}}
.st{{padding-bottom:44px;border-bottom:4px solid #101B33;margin-bottom:44px}}
.sp .big{{color:#C2341D}}ul{{list-style:none;margin-top:26px}}
li{{display:flex;justify-content:space-between;gap:20px;font-size:{fs}px;font-weight:500;padding:.5em 0;border-top:2px solid #CBD4E3}}
li i{{font-style:normal;font-weight:700}}
.r{{border-radius:36px;overflow:hidden;min-height:0;display:flex;align-self:{'start' if cap else 'stretch'};max-height:100%;{'' if cap else 'background:#fff'}}}
.r img{{width:100%;display:block;object-fit:cover;object-position:top}}
.ph{{margin:auto;text-align:center;font-size:34px;font-weight:600;line-height:1.5;color:#5A6780}}"""
    return css, head("공부시간과 지출") + f"""<main><div class="l"><section class="st"><h2>총 공부시간</h2><div class="big">{t}</div></section>
<section class="sp"><h2>오늘 쓴 돈</h2><div class="big">{total:,}<small>원</small></div><ul>{rows}</ul></section></div><div class="r">{shot}</div></main>"""

def mins(t): h, m = map(int, t.split(":")); return h * 60 + m

def page2():
    r = ""
    for a, b, k, n, sub in d["schedule"]:
        grow = max(mins(b) - mins(a), 0) if b else 0
        note = f"<em>{e(sub)}</em>" if sub else ""
        g = mins(b) - mins(a) if b else 0
        dur = " ".join(x for x in (f"{g//60}시간" if g >= 60 else "", f"{g%60}분" if g % 60 else "") if x)
        r += f'<div class="row {"pt" if not b else k}" style="flex:{grow} 0 {62 if b else 54}px"><time>{a}</time><div class="bk"><div><strong>{e(n)}</strong>{note}</div><u>{dur}</u></div></div>'
    css = """main{flex:1;display:flex;flex-direction:column;gap:8px;min-height:0}
.row{display:grid;grid-template-columns:150px 1fr;min-height:0}
time{font-size:36px;font-weight:700;color:#46536E;padding-top:9px;line-height:44px}
.bk{display:flex;justify-content:space-between;gap:20px;border-radius:16px;padding:9px 28px;line-height:44px;overflow:hidden}
strong{font-size:38px;font-weight:700;display:block}em{font-style:normal;font-size:34px;font-weight:500;display:block}
u{text-decoration:none;font-size:34px;font-weight:600;white-space:nowrap}
.pt .bk{padding-left:0}.pt strong{font-weight:600}
.study .bk{background:#1746D1;color:#fff}.study strong{font-size:52px;line-height:64px;font-weight:800}.study u{font-size:40px;line-height:64px}
.class .bk{background:#B9CBFA}.work .bk{background:#FFD25E}.lab .bk{background:#A5E0CB}.rest .bk{background:#fff}"""
    return css, head("오늘 하루 일과") + f"<main>{r}</main>"

def page3():
    css = "main{flex:1;background:#fff;border-radius:36px}"
    return css, head("오늘의 일기") + "<main></main>"

for name, fn in (("1_공부시간과_지출", page1), ("2_하루_일과", page2), ("3_일기_바탕", page3)):
    css, body = fn()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        p = pathlib.Path(t) / "p.html"; o = pathlib.Path(t) / "o.png"
        p.write_text(f'<!doctype html><html lang="ko"><meta charset="utf-8"><style>{CSS}{css}</style><body>{body}{FIT}</body></html>', encoding="utf-8")
        subprocess.run([browser(), "--headless=new", *([] if os.name == "nt" else ["--no-sandbox"]), f"--user-data-dir={t}/profile", "--hide-scrollbars", "--force-device-scale-factor=1",
            f"--window-size=1080,{H}", f"--screenshot={o}", "--virtual-time-budget=2000", p.as_uri()], check=True, capture_output=True, timeout=90)
        if API:
            from PIL import Image
            Image.open(o).convert("RGB").save(out / f"{name}.jpg", quality=95, subsampling=0)
        else: (out / f"{name}.png").write_bytes(o.read_bytes())
