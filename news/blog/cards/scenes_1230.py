"""2026-12-30 기사에 맞춰 새로 그린 장면. 다른 날에는 잘 맞을 때만 적당히 쓴다."""
from news_art import *
from news_art import VIS, bubble, transformer, tower, turb, svg, txt, vt, e
import math
LB, LG, GRN, WOOD, SKIN = "#DCEBFA", "#E3E7EE", "#4C9A6A", "#8A6F52", "#F7CDAC"
R_ = lambda x, y, w, h, f, r=0, x_="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {x_}/>'
C_ = lambda x, y, r, f, x_="": f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {x_}/>'
P_ = lambda d, s=INK, w=5, f="none", x_="": f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x_}/>'
G_ = lambda x, y, k, s: f'<g transform="translate({x} {y}) scale({k})">{s}</g>'
OUT = f'stroke="{INK}" stroke-width="4"'
ground = lambda y, c="#C9B79A": R_(0, y, W, 12, c, 6)
def head(v): return f'<div style="text-align:center">{vt(v)}</div>' if v.get("title") else ""
def sun(x, y, r, c=YEL, dash=False):
    if dash: return C_(x, y, r, "#fff", f'stroke="{RED}" stroke-width="4" stroke-dasharray="6 5"')
    return "".join(f'<path d="M{x} {y-r*1.5}V{y-r*1.15}" stroke="{c}" stroke-width="5" stroke-linecap="round" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 45)) + C_(x, y, r, c)
def face(x, y, k=1, hair=NAVY, coat=BLUE, mood="smile", hat=None):
    m = dict(smile="M-15 14Q0 30 15 14", flat="M-11 20H11", sad="M-13 25Q0 12 13 25", oh="M-5 20a6 7 0 1 0 10 0a6 7 0 1 0 -10 0")[mood]
    s = f'<path d="M-62 128V104Q-62 66 -22 66H22Q62 66 62 104V128Z" fill="{coat}"/>' + R_(-13, 44, 26, 32, "#F0BE9A", 11) + C_(0, 0, 50, SKIN) + f'<path d="M-52 2Q-58 -58 0 -58Q58 -58 52 2Q40 -26 0 -26Q-40 -26 -52 2Z" fill="{hair}"/>' + C_(-17, 4, 5, INK) + C_(17, 4, 5, INK) + P_(m, INK, 4.5)
    if hat: s += f'<path d="M-52 -18Q-48 -66 0 -66Q48 -66 52 -18Z" fill="{hat}"/>' + R_(-66, -24, 132, 12, hat, 6)
    return G_(x, y, k, s)
def doc(x, y, k=1, c="#fff", line="#B4BBC7", mark=None):
    s = f'<path d="M0 0H44L62 18V80H0Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M44 0V18H62" fill="none" stroke="{INK}" stroke-width="4"/>' + P_("M12 30H48M12 44H48M12 58H36", line, 5)
    if mark == "x": s += P_("M12 22L50 66M50 22L12 66", RED, 10)
    return G_(x, y, k, s)
def panel(x, y, k=1): return G_(x, y, k, f'<path d="M20 0H150L130 84H0Z" fill="{BLUE}" {OUT} stroke-linejoin="round"/><path d="M52 0L32 84M85 0L65 84M118 0L98 84M13 28H143M7 56H137" stroke="#9CC3EC" stroke-width="3"/><path d="M66 84V112M40 112H92" stroke="{INK}" stroke-width="6"/>')
def crate(x, y, w, h, c): return R_(x, y, w, h, c, 5, f'stroke="{INK}" stroke-width="3.5"') + f'<path d="M{x} {y+h*.34}H{x+w}M{x+w*.5} {y}V{y+h*.34}" stroke="{INK}" stroke-width="3" opacity=".55"/>'
wave = lambda y, c, H=400: f'<path d="M0 {y}' + "q30 -16 59.5 0t59.5 0" * 8 + f'V{H}H0Z" fill="{c}"/>'
def clip(h, s, i, bg=LB): return f'<defs><clipPath id="{i}"><rect width="{W}" height="{h}" rx="18"/></clipPath></defs><g clip-path="url(#{i})">{R_(0,0,W,h,bg)}{s}</g>'
LL = [(126.65,37.75),(127.1,38.28),(127.8,38.32),(128.36,38.61),(128.6,38.2),(128.95,37.78),(129.15,37.5),(129.35,37.05),(129.43,36.6),(129.4,36.1),(129.57,36.05),(129.45,35.65),(129.3,35.35),(129.1,35.1),(128.6,35.05),(128.4,34.85),(128,34.85),(127.7,34.7),(127.3,34.5),(126.9,34.4),(126.55,34.3),(126.3,34.6),(126.35,35),(126.35,35.4),(126.5,35.65),(126.7,35.9),(126.55,36.2),(126.5,36.5),(126.15,36.8),(126.5,37),(126.8,37.05),(126.7,37.3),(126.6,37.5)]
def korea(ox, oy, S, fill="#E9EDF3"):
    q = lambda lo, la: (ox + (lo - 126) * .806 * S, oy + (38.65 - la) * S)
    s = "M" + "L".join("%.1f %.1f" % q(*p) for p in LL) + "Z"; j = q(126.55, 33.75)
    return P_(s, "#AEB7C5", 4, fill) + f'<ellipse cx="{j[0]:.0f}" cy="{j[1]:.0f}" rx="{S*.3:.0f}" ry="{S*.15:.0f}" fill="{fill}" stroke="#AEB7C5" stroke-width="4"/>', q

# ===== 1 변전소
def s_crane(v):
    s = ground(398) + R_(250, 372, 250, 26, "#AEB7C5", 4)
    s += R_(700, 60, 26, 338, YEL, 0, OUT) + "".join(P_(f"M702 {y}L724 {y+34}M724 {y}L702 {y+34}", INK, 3) for y in range(70, 390, 34))
    s += R_(290, 44, 560, 22, YEL, 0, OUT) + P_("M713 10L300 44M713 10L846 44", INK, 4) + R_(808, 66, 52, 46, "#8A929F", 4, OUT) + R_(676, 96, 74, 56, BLUE, 6, OUT) + R_(686, 106, 40, 26, LB, 3)
    s += P_("M374 66V128M374 128L300 176M374 128L452 176", INK, 4) + transformer(272, 336, .6)
    s += "".join(R_(20 + i * 52, 398 - h, 44, h, "#D5DAE2", 3) for i, h in enumerate((54, 86, 38)))
    s += face(880, 270, .98, hat=YEL)
    return svg(412, s + bubble(120, 116, 118, 66, v["bubble"], (190, 158, 292, 226, 222, 136), 34))
def s_koreamap(v):
    m, q = korea(330, 0, 79); s = m
    for n, k, lo, la, c, dx in v["items"]:
        x, y = q(lo, la); r = 8.2 * math.sqrt(k); s += C_(x, y, r, c) + (txt(x, y + r * .36, str(k), max(30, r * .98), 800, "#fff") if k > 5 else "")
        s += P_(f"M{x+(r+6)*(1 if dx>0 else -1)} {y}H{x+dx}", GRAY, 3) + txt(x + dx + (12 if dx > 0 else -12), y + 14, n, 40, 800, c, "start" if dx > 0 else "end")
    return head(v) + svg(424, s)
def s_suns(v):
    """햇빛 하나가 0.1GW."""
    s = ""; r = 15; n = 0; cols = 17; st = 55
    for k, kind in v["parts"]:
        for _ in range(k):
            x, y = 36 + n % cols * st, 34 + n // cols * 56; n += 1
            s += sun(x, y, r) if kind == "ok" else sun(x, y, r, "#9CC3EC") if kind == "late" else sun(x, y, r + 5, dash=True)
    for i, (a, b, kind) in enumerate(v["key"]):
        x = 6 + i * 322; s += {"ok": sun(x + 24, 296, 15), "late": sun(x + 24, 296, 15, "#9CC3EC"), "no": sun(x + 24, 296, 19, dash=True)}[kind] + txt(x + 58, 292, a, 42, 800, RED if kind == "no" else INK, "start") + txt(x + 58, 336, b, 32, 500, GRAY, "start")
    return head(v) + svg(350, s)
def s_track(v):
    X = lambda m: 24 + m * 11.6; s = R_(0, 30, X(48), 300, "#EAF2FB", 14) + R_(X(48), 30, W - X(48), 300, "#FFF0EF", 14)
    for i, (n, m, c) in enumerate(v["items"]):
        y = 128 + i * 128; s += P_(f"M24 {y}H{X(m)}", c, 16) + C_(24, y, 13, "#fff", f'stroke="{c}" stroke-width="8"')
        s += G_(X(m) - 34, y - 36, .62, f'<path d="M0 68V22L52 -12L104 22V68Z" fill="#fff" {OUT}/><path d="M56 6L36 38H52L44 62L72 28H56L62 6Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>') + txt(24, y - 34, n, 36, 700, INK, "start") + txt(X(m) + 44, y + 12, f"{m}개월", 42, 800, c, "start" if m < 70 else "start") * (m < 70) + (txt(X(m) - 48, y - 30, f"{m}개월", 42, 800, c, "end") if m >= 70 else "")
    s += P_(f"M{X(48)} 6V352", RED, 6, x_='stroke-dasharray="4 14"') + f'<path d="M{X(48)} 0H{X(48)+92}L{X(48)+76} 24L{X(48)+92} 48H{X(48)}Z" fill="{RED}"/>' + txt(X(48) + 40, 34, "마감", 30, 800, "#fff") + txt(X(48), 392, "2030년 말 (48개월 뒤)", 36, 800, RED)
    return svg(404, s)

# ===== 2 AI 데이터센터
def s_funnel(v):
    s = "".join(doc(x, y, .72) for x, y in ((150, 14), (208, 40), (262, 4), (322, 34), (376, 10), (426, 48))) + G_(0, 0, 1, "")
    s += f'<path d="M110 108H520L356 262V322H274V262Z" fill="#9CC3EC" {OUT} stroke-linejoin="round"/>' + P_("M150 146H480M196 188H434", "#fff", 8, x_='stroke-dasharray="3 20"') + txt(315, 236, "거름망", 36, 800, NAVY)
    s += P_("M315 334V352Q315 372 350 372H560M536 350L562 372L536 394", RED, 9)
    s += R_(600, 236, 320, 164, NAVY, 10, OUT) + "".join(R_(618 + i * 74, 254, 62, 128, "#34507F", 6) + "".join(C_(634 + i * 74, 274 + j * 28, 5, "#7BE0B0") + C_(650 + i * 74, 274 + j * 28, 5, YEL) for j in range(4)) for i in range(4)) + R_(570, 400, 382, 10, "#C9B79A", 5)
    s += "".join(doc(x, y, .72, "#FFF0EF", mark="x") for x, y in ((40, 262), (110, 338), (186, 290)))
    return svg(412, s + bubble(748, 104, 190, 74, v["bubble"], (712, 172, 742, 234, 776, 174), 38))
def s_papers(v):
    s = ground(352)
    for i, (n, k, l, c) in enumerate(v["items"]):
        x = 130 + i * 430
        for j in range(k): s += G_(x + (j * 37 % 13) - 6, 350 - (j + 1) * 26, 1, f'<path d="M0 0H250V20H0Z" fill="{"#fff" if j % 2 else "#F1F4F9"}" stroke="{c}" stroke-width="4"/>' + P_("M18 10H150", "#B4BBC7", 4))
        s += txt(x + 125, 350 - k * 26 - 28, l, 46, 800, c) + txt(x + 125, 404, n, 36, 700)
    return head(v) + svg(416, s + txt(W, 40, "한 묶음 = 1GW", 30, 500, GRAY, "end"))
def s_steps(v):
    ic = [doc(-31, -44, 1), P_("M-34 30L22 -26", WOOD, 13) + f'<path d="M14 -52L50 -16Q54 -50 14 -52Z" fill="#8A929F" {OUT}/>' + f'<path d="M-66 52Q-34 4 0 52Z" fill="#C9B79A" {OUT}/>', C_(0, 0, 46, "#fff", OUT) + P_("M-18 -14A28 28 0 1 0 18 -14M0 -30V2", RED, 9)]
    s = P_("M150 92H800", "#C9CED8", 10, x_='stroke-dasharray="2 20"')
    for i, (a, b) in enumerate(v["items"]):
        x = 150 + i * 326; s += C_(x, 92, 88, "#FFF0EF" if i == 1 else LB) + G_(x, 92, 1.05, ic[i]) + txt(x, 232, a, 40, 800, RED if i == 1 else INK) + txt(x, 280, b, 33, 500, GRAY)
    return svg(292, s)
def s_form(v):
    s = G_(0, 0, 1, f'<path d="M150 8H742L802 68V400H150Z" fill="#fff" {OUT} stroke-linejoin="round"/><path d="M742 8V68H802" fill="{LG}" {OUT}/>') + txt(190, 74, "AI 데이터센터 구축신고서", 40, 800, INK, "start") + P_("M190 98H680", INK, 4)
    for i, (a, b, hot) in enumerate(v["items"]):
        y = 158 + i * 90; s += (R_(176, y - 52, 600, 80, "#FFF0EF", 8) if hot else "") + R_(196, y - 34, 40, 40, "#fff", 6, f'stroke="{RED if hot else INK}" stroke-width="4"') + P_(f"M204 {y-16}L214 {y-4}L240 {y-38}", RED if hot else BLUE, 8) + txt(262, y, a, 38, 800, RED if hot else INK, "start") + txt(430, y, b, 34, 500, INK, "start")
    s += G_(826, 316, .9, f'<g transform="rotate(34)">{R_(-16,-130,32,150,YEL,0,OUT)}<path d="M-16 20H16L0 58Z" fill="{SKIN}" {OUT}/>{R_(-16,-154,32,26,RED,6,OUT)}</g>')
    return svg(408, s)
def s_ruler(v):
    X = lambda m: 50 + m * 8.4; s = R_(30, 180, 900, 84, YEL, 10, OUT)
    for m in range(0, 101, 5): s += P_(f"M{X(m)} 180V{214 if m%10 else 226}", INK, 4) + (txt(X(m), 254, str(m), 26, 700) if m % 20 == 0 else "")
    s += R_(X(64), 136, X(78) - X(64), 44, "#9CC3EC", 4) + txt(X(71) , 116, "큰 고객이 바라는 64~78", 32, 700, BLUE)
    s += P_(f"M{X(50)} 60V176", RED, 9) + f'<path d="M{X(50)-150} 6H{X(50)}V62H{X(50)-150}Z" fill="{RED}"/>' + txt(X(50) - 75, 46, "정부안 50", 32, 800, "#fff")
    s += P_(f"M{X(80)} 270V318H{X(100)}V270", BLUE, 8) + txt(X(90) - 30, 366, "업계 제안 80~100", 36, 800, BLUE) + txt(60, 326, "시민단체: 50은 어떻게", 34, 700, INK, "start") + txt(60, 368, "나온 숫자인지 공개해요", 34, 700, INK, "start")
    return head(v) + svg(380, s)

# ===== 3 신고창변전소
def s_vote34(v):
    s = f'<path d="M0 250Q240 170 476 214T952 190V400H0Z" fill="#CFE6D4"/><path d="M0 320Q300 250 560 300T952 280V400H0Z" fill="#B5D8BF"/>'
    cs = (RED, BLUE, "#F0B92E", GRN); n = 0
    for row, (c, y, k) in enumerate(((11, 236, .4), (12, 304, .46), (11, 378, .52))):
        for i in range(c):
            x = 40 + i * (880 / (c - .4)) + (row % 2) * 10; yy = y + 10 * math.sin(i * 1.4)
            s += G_(x, yy, k, R_(-34, -50, 68, 50, "#fff", 0, OUT) + f'<path d="M-46 -48L0 -90L46 -48Z" fill="{cs[(i+row)%4]}" {OUT} stroke-linejoin="round"/>' + P_("M52 0V-104", INK, 6) + f'<path d="M52 -106H112L98 -84L112 -62H52Z" fill="{RED}"/>' + P_("M66 -86L76 -74L94 -98", "#fff", 7)); n += 1
    assert n == 34
    s = clip(400, C_(850, 70, 40, YEL) + s, "v34")
    return svg(400, s + bubble(400, 82, 236, 68, v["bubble"], (330, 144, 316, 206, 398, 150), 38))
def s_months(v):
    s = ""
    for i in range(18):
        x, y = 4 + i % 9 * 106, 6 + i // 9 * 122; f = min(1, max(0, v["done"] - i)); s += R_(x, y, 92, 104, "#fff", 10, f'stroke="{INK}" stroke-width="4"')
        if f: s += R_(x + 2, y + 24, 88 * f, 78, RED, 6 if f == 1 else 0)
        s += f'<path d="M{x} {y+26}V{y+10}Q{x} {y} {x+10} {y}H{x+82}Q{x+92} {y} {x+92} {y+10}V{y+26}Z" fill="{RED if f else "#AEB7C5"}" {OUT}/>' + txt(x + 46, y + 80, f"{i+1}월째", 26, 700, "#fff" if f == 1 else INK)
    s += R_(4, 268, 34, 34, RED, 6) + txt(52, 299, "신고창 81일", 42, 800, RED, "start") + R_(420, 268, 34, 34, "#fff", 6, OUT) + txt(468, 299, "보통 18개월쯤", 42, 800, INK, "start")
    return head(v) + svg(316, s)
SH = dict(person=(62, 104, lambda c: C_(31, 24, 22, c) + f'<path d="M0 104V76Q0 50 26 50H36Q62 50 62 76V104Z" fill="{c}"/>'),
  coin=(74, 78, lambda c: C_(37, 39, 36, c) + txt(37, 53, "₩", 38, 800, "#fff")),
  box=(76, 56, lambda c: R_(2, 2, 72, 52, c, 5) + P_("M14 14V44M26 14V44M38 14V44M50 14V44M62 14V44", "#fff", 4, x_='opacity=".55"')),
  mill=(84, 150, lambda c: f'<path d="M38 54L34 150H50L46 54Z" fill="{c}"/>' + "".join(f'<path d="M42 50L33 32L42 0L51 32Z" fill="{c}" transform="rotate({a} 42 50)"/>' for a in (0, 120, 240)) + C_(42, 50, 6, "#fff")))
def s_picto(v):
    w, h, f = SH[v["shape"]]; n = v["n"]; y = 0; s = ""; st = min(v.get("step", 999), W / n); k = v.get("k", 1)
    for a, val, l, c in v["items"]:
        s += txt(0, y + 40, a, 38, 700, INK, "start") + txt(W, y + 42, l, 48, 800, c, "end"); y += 62
        for i in range(n if v.get("ghost", True) else math.ceil(val)):
            q = min(1, max(0, val - i)); x = i * st; cid = f"p{y}{i}"
            s += G_(x, y, k, (f(LG) if v.get("ghost", True) or q < 1 else "") + (f'<clipPath id="{cid}"><rect x="0" y="-10" width="{w*q}" height="{h+20}"/></clipPath><g clip-path="url(#{cid})">{f(c)}</g>' if q else ""))
        y += h * k + 26
    return head(v) + svg(int(y - 16), s + (txt(W, y - 24, v["note"], 30, 500, GRAY, "end") if v.get("note") else ""))
def s_tank(v):
    K = 5.1; s = R_(6, 60, 171 * K + 8, 170, "#fff", 26, f'stroke="{INK}" stroke-width="7"') + R_(171 * K + 18, 110, 24, 70, INK, 8)
    s += f'<clipPath id="tk"><rect x="14" y="68" width="{171*K-8}" height="154" rx="18"/></clipPath><g clip-path="url(#tk)">{R_(10,60,119*K,170,BLUE)}{R_(10+119*K,60,52*K,170,"#FFF0EF")}' + "".join(P_(f"M{10+119*K+i*34} 236L{10+119*K+i*34+60} 54", "#F9B6B2", 9) for i in range(-1, 9)) + '</g>'
    s += "".join(sun(74 + i * 96, 146, 21) for i in range(6)) + txt(10 + 119 * K / 2, 282, "원래 119GW", 44, 800, BLUE) + txt(10 + 145 * K, 158, "+52GW", 52, 800, RED) + txt(10 + 145 * K, 282, "새로 171GW", 44, 800, RED)
    s += txt(10 + 119 * K / 2, 36, "대책 전", 34, 600, GRAY) + txt(10 + 145 * K, 36, "더 넓힐 자리", 34, 600, RED)
    return svg(296, s)
def s_tiles(v):
    robot = R_(-44, -40, 88, 66, RED, 18) + R_(-32, -28, 64, 40, "#fff", 12) + C_(-13, -8, 6, INK) + C_(13, -8, 6, INK) + P_("M0 -40V-56", GRAY, 6) + C_(0, -60, 7, RED) + C_(44, 34, 20, "#fff", f'stroke="{INK}" stroke-width="7"') + P_("M58 49L74 66", INK, 9)
    chip = R_(-42, -42, 84, 84, NAVY, 10) + R_(-22, -22, 44, 44, YEL, 4) + P_("M-24 -56V-44M0 -56V-44M24 -56V-44M-24 44V56M0 44V56M24 44V56M-56 -24H-44M-56 0H-44M-56 24H-44M44 -24H56M44 0H56M44 24H56", NAVY, 7)
    dune = C_(44, -44, 15, YEL) + turb(-14, 40, 88, 10) .replace('fill="#fff"', 'fill="#8A929F"') + f'<path d="M-76 60Q-40 16 0 44T76 34V60Z" fill="#E7B96A"/>'
    batt = R_(-58, -34, 108, 74, "#fff", 12, f'stroke="{INK}" stroke-width="6"') + R_(50, -12, 12, 30, INK, 4) + R_(-48, -24, 62, 54, GRN, 6) + f'<path d="M-8 -22L-28 8H-12L-18 28L6 -4H-10Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
    s = ""
    for i, ((a, b, c), ic) in enumerate(zip(v["items"], (robot, chip, dune, batt))):
        x = 2 + i % 2 * 482; y = 2 + i // 2 * 196; s += R_(x, y, 466, 182, "#FFF0EF" if i == 0 else "#F3F6FA", 20) + G_(x + 96, y + 92, 1, ic) + txt(x + 190, y + 62, a, 34, 600, GRAY, "start") + txt(x + 190, y + 108, b, 40, 800, RED if i == 0 else INK, "start") + txt(x + 190, y + 152, c, 32, 500, INK, "start")
    return svg(384, s)

# ===== 4 직류 사옥
def s_dcbuilding(v):
    s = ground(400) + C_(96, 70, 42, YEL) + "".join(P_(f"M{96+62*math.cos(a)} {70+62*math.sin(a)}L{96+78*math.cos(a)} {70+78*math.sin(a)}", YEL, 7) for a in [i * math.pi / 4 for i in range(8)])
    s += R_(420, 150, 330, 250, "#F6F7F9", 4, OUT) + "".join(R_(444 + i * 74, 176 + j * 70, 54, 42, YEL if (i + j) % 3 else LB, 4, f'stroke="{INK}" stroke-width="3"') for i in range(4) for j in range(2)) + R_(552, 322, 68, 78, NAVY, 4) + "".join(panel(424 + i * 158, 44, .98) for i in range(2))
    s += P_("M160 116L410 220", RED, 11) + f'<path d="M424 226L388 226L402 194Z" fill="{RED}"/>' + txt(196, 238, "직류 그대로", 40, 800, RED)
    s += face(850, 270, 1, hat=YEL, mood="smile")
    return svg(412, s + bubble(842, 92, 108, 82, v["bubble"], (816, 170, 846, 198, 872, 170), 32))
ACW = lambda x, y, n, c=RED, w=9, a=26: P_(f"M{x} {y}" + f"q16 -{a*2} 32 0t32 0" * n, c, w)
def s_convert(v):
    s = panel(8, 74, 1.25) + P_("M210 140H354", BLUE, 11) + txt(282, 112, "직류", 38, 800, BLUE)
    s += R_(366, 66, 200, 150, NAVY, 18) + P_("M396 116H452M396 134H452", "#fff", 7) + ACW(478, 166, 1, "#fff", 7, 15) + P_("M394 196L538 86", "#fff", 5) + txt(466, 262, "인버터", 40, 800)
    s += "".join(P_(f"M{a} {b}q-14 -18 0 -34t0 -34", RED, 7) for a, b in ((420, 54), (466, 46), (512, 54))) + txt(560, 26, "열로 새는 전기", 32, 700, RED, "start")
    s += ACW(584, 140, 2) + txt(648, 102, "교류", 38, 800, RED) + R_(744, 40, 200, 190, "#F6F7F9", 6, OUT) + "".join(R_(764 + i * 58, 62 + j * 56, 42, 36, YEL, 3, f'stroke="{INK}" stroke-width="3"') for i in range(3) for j in range(3)) + txt(844, 276, "건물", 40, 800) + txt(100, 276, "태양광", 40, 800)
    return svg(290, s)
def s_direct(v):
    s = panel(4, 116, 1.05) + P_("M176 164H330", BLUE, 12) + R_(338, 92, 148, 144, "#fff", 12, f'stroke="{RED}" stroke-width="7"') + "".join(R_(358 + i * 38, 118, 28, 92, LG, 5) + R_(362 + i * 38, 128 + i % 2 * 30, 20, 34, RED, 4) for i in range(3))
    s += P_("M490 164H580V50H654M580 164H654M580 164V286H654", BLUE, 12)
    s += R_(670, 16, 160, 62, "#fff", 12, OUT) + P_("M688 60H812M700 92q10 14 0 26M750 92q10 14 0 26M800 92q10 14 0 26", "#9CC3EC", 6)
    s += P_("M750 130V146", INK, 5) + f'<path d="M700 188Q704 146 750 146Q796 146 800 188Z" fill="{YEL}" {OUT}/>' + R_(700, 244, 100, 66, NAVY, 8, OUT) + R_(710, 254, 80, 46, LB, 3) + P_("M750 312V328M718 330H782", INK, 6)
    for y, t in ((60, "냉난방"), (182, "조명"), (290, "PC")): s += txt(852, y, t, 38, 800, INK, "start")
    s += txt(92, 290, "태양광", 40, 800) + txt(412, 290, "배전반", 40, 800, RED) + txt(250, 136, "직류", 36, 800, BLUE)
    return svg(340, s)
def s_sandbox(v):
    s = f'<path d="M210 236H742L830 370H122Z" fill="#F3DFB4" {OUT} stroke-linejoin="round"/><path d="M122 370H830V396H122Z" fill="{WOOD}" {OUT}/>'
    s += R_(382, 130, 160, 178, "#F6F7F9", 4, OUT) + "".join(R_(400 + i * 46, 150 + j * 44, 32, 28, YEL, 3, f'stroke="{INK}" stroke-width="3"') for i in range(3) for j in range(3)) + panel(402, 52, .74) + f'<path d="M250 330L272 258H338L360 330Z" fill="#E7C887"/><path d="M600 318L618 262H680L698 318Z" fill="#E7C887"/>'
    s += P_("M618 262V230M618 230H652L640 242L652 254H618", RED, 6, RED) + P_("M716 330L772 262", WOOD, 11) + f'<path d="M694 356L712 318L738 340Z" fill="{RED}" {OUT}/>'
    s += face(70, 236, .98, "#4A342A", GRN) + face(884, 236, .98, NAVY, BLUE)
    s += txt(476, 36, "규제샌드박스", 44, 800, RED) + txt(476, 358, "이 안에서는 먼저 해 봐도 돼요", 34, 700)
    return svg(400, s)
def s_acdc(v):
    s = ""
    for i, (a, b, c) in enumerate(v["items"]):
        x = 2 + i * 482; col = BLUE if i == 0 else RED; s += R_(x, 2, 466, 330, "#EAF2FB" if i == 0 else "#FFF0EF", 22) + txt(x + 233, 60, a, 50, 800, col)
        s += (P_(f"M{x+70} 120H{x+380}M{x+356} 98L{x+384} 120L{x+356} 142", col, 11) if i == 0 else ACW(x + 74, 122, 5, col, 11, 26)) + txt(x + 233, 194, b, 34, 600, GRAY)
        ics = (panel(x + 30, 218, .62), G_(x + 233, 256, .8, R_(-58, -34, 108, 74, "#fff", 12, f'stroke="{INK}" stroke-width="6"') + R_(50, -12, 12, 30, INK, 4) + R_(-48, -24, 62, 54, GRN, 6)), P_(f"M{x+346} 244q24 40 48 0t48 0", INK, 15) + P_(f"M{x+346} 244q24 40 48 0t48 0", YEL, 7)) if i == 0 else (tower(x + 128, 294, 80, NAVY, 3)[0], G_(x + 338, 252, .8, R_(-46, -46, 92, 92, "#fff", 22, f'stroke="{INK}" stroke-width="6"') + C_(-15, 0, 8, INK) + C_(15, 0, 8, INK)))
        s += "".join(ics)
        for t, tx in zip(c, (79, 233, 394) if i == 0 else (128, 338)): s += txt(x + tx, 322, t, 28, 700)
    return svg(336, s)
VIS |= dict(crane=s_crane, koreamap=s_koreamap, suns=s_suns, track=s_track, funnel=s_funnel, papers=s_papers, steps=s_steps, form=s_form, ruler=s_ruler, vote34=s_vote34, months=s_months, picto=s_picto, tank=s_tank, tiles=s_tiles, dcbuilding=s_dcbuilding, convert=s_convert, direct=s_direct, sandbox=s_sandbox, acdc=s_acdc)

def s_subs(v):
    s = ""; n = 0
    for k, c, l in v["parts"]:
        for _ in range(k):
            x, y = n % 19 * 50.2, n // 19 * 43; n += 1
            s += f'<path d="M{x+3} {y+38}V{y+15}L{x+22} {y+3}L{x+41} {y+15}V{y+38}Z" fill="{c}"/><path d="M{x+24} {y+12}L{x+15} {y+25}H{x+22}L{x+19} {y+34}L{x+30} {y+21}H{x+23}L{x+27} {y+12}Z" fill="#fff"/>'
    for i, (k, c, l) in enumerate(v["parts"]): s += R_(4 + i * 318, 288, 32, 32, c, 6) + txt(48 + i * 318, 316, f"{l} {k}곳", 40, 800, c, "start")
    return head(v) + svg(334, s)

# ===== 5 효성중공업
def s_blueprint(v):
    s = R_(40, 20, 640, 372, "#2A5C9E", 6, OUT) + "".join(f'<path d="M{x} 20V392" stroke="#4A7DC0" stroke-width="2"/>' for x in range(80, 680, 40)) + "".join(f'<path d="M40 {y}H680" stroke="#4A7DC0" stroke-width="2"/>' for y in range(60, 392, 40))
    w = "#fff"; s += P_("M80 340V222L170 166V222L260 166V222L350 166V222H440V340Z", w, 6) + P_("M388 222V150H420V222M110 340V270H170V340M210 250H250V290H210ZM290 250H330V290H290Z", w, 5) + P_("M500 340V250H630V340ZM520 250V200M565 250V200M610 250V200M508 214H532M508 230H532M553 214H577M553 230H577M598 214H622M598 230H622", w, 5)
    s += P_("M80 366H440M80 356V376M440 356V376", YEL, 4) + txt(100, 76, "공장 증설 도면", 38, 800, w, "start") + txt(100, 122, "2026~2028년, 약 1조원", 34, 700, YEL, "start") + f'<path d="M680 20q-34 6 -34 34q0 -22 34 -34" fill="#fff"/>'
    s += face(826, 264, 1.05, hat=YEL) + G_(700, 330, 1, f'<g transform="rotate(-52)">{R_(-9,-70,18,84,YEL,0,OUT)}<path d="M-9 14H9L0 36Z" fill="{SKIN}" {OUT}/></g>')
    return svg(412, s + bubble(818, 92, 132, 72, v["bubble"], (790, 158, 818, 196, 848, 158), 36))
def s_road(v):
    s = f'<path d="M-20 290C160 290 200 226 350 226S520 290 640 270S800 160 980 160" fill="none" stroke="#5B6472" stroke-width="70"/><path d="M-20 290C160 290 200 226 350 226S520 290 640 270S800 160 980 160" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="26 22"/>'
    for (x, y, a, b, hot), up_ in zip(v["items"], (0, 1, 0, 1)):
        c = RED if hot else BLUE; s += f'<path d="M{x} {y}L{x-26} {y-46}A32 32 0 1 1 {x+26} {y-46}Z" fill="{c}" {OUT}/>' + C_(x, y - 62, 13, "#fff")
        ty = y + 78 if not up_ else y - 160; s += txt(x, ty, a, 36, 800, c) + txt(x, ty + 40, b, 32, 600, INK)
    return svg(410, f'<defs><clipPath id="rd"><rect width="{W}" height="410"/></clipPath></defs><g clip-path="url(#rd)">{s}</g>')
def s_belt(v):
    s = ""
    for r, (n, val, l, c) in enumerate(v["items"]):
        y = 62 + r * 176; s += txt(0, y - 24, n, 36, 700, INK, "start") + txt(W, y - 22, l, 46, 800, c, "end")
        for i in range(math.ceil(val)):
            q = min(1, val - i); x = 6 + i * 86; s += f'<svg x="{x}" y="{y}" width="{78*q}" height="72" viewBox="0 0 {78*q} 72">{crate(3, 3, 72, 66, c if c == RED else "#9CC3EC")}{P_("M22 48L34 56L54 38", "#fff", 6)}</svg>'
        s += R_(0, y + 74, W, 20, INK, 10) + "".join(C_(22 + i * 50.5, y + 84, 6, "#C9CED8") for i in range(19))
    return head(v) + svg(342, s + txt(W, 350, "", 10))
def s_usbox(v):
    s = ""
    for r, (n, pct, l, c) in enumerate(v["items"]):
        y = r * 172; s += txt(0, y + 38, n, 36, 700, INK, "start") + txt(W, y + 40, l, 46, 800, c, "end") + f'<path d="M0 {y+132}H920L890 {y+164}H34Z" fill="{NAVY}"/>'
        for i in range(10):
            q = min(1, max(0, pct / 10 - i)); x = 34 + i * 86; s += R_(x, y + 62, 80, 68, "#D5DAE2", 4) + (R_(x, y + 62, 80 * q, 68, c, 4) if q else "") + "".join(P_(f"M{x+12+j*14} {y+74}V{y+118}", "#fff", 4, x_='opacity=".6"') for j in range(5)) + R_(x, y + 62, 80, 68, "none", 4, f'stroke="{INK}" stroke-width="3.5"')
    return head(v) + svg(344, s)
def s_bags(v):
    s = ground(330)
    for i, (n, val, l, c, mood) in enumerate(v["items"]):
        x = 236 + i * 480; k = math.sqrt(val / 6012)
        s += face(x + 100, 226, .82, mood=mood, coat="#5B6472" if i == 0 else BLUE) + G_(x - 50, 330, k, f'<path d="M-40 -190Q-128 -120 -128 -56Q-128 0 -60 0H60Q128 0 128 -56Q128 -120 40 -190Z" fill="{c}" {OUT}/><path d="M-52 -222L-36 -190H36L52 -222Q0 -202 -52 -222Z" fill="{c}" {OUT}/>' + R_(-46, -196, 92, 16, YEL, 8, OUT) + txt(0, -66, "빚", 76, 800, "#fff"))
        s += txt(x, 382, n, 36, 700) + txt(x - 50, 330 - 222 * k - 22, l, 46, 800, c)
    return head(v) + svg(396, s)

# ===== 6 LS전선
def s_lsmap(v):
    m, q = korea(330, 0, 78); a = q(126.55, 35.75); b = q(126.72, 37.2); d = q(129.15, 37.5); s = R_(0, 0, W, 424, LB, 18) + m
    s += P_(f"M{a[0]} {a[1]}C{a[0]-92} {a[1]-20} {b[0]-92} {b[1]+20} {b[0]} {b[1]}", RED, 9, x_='stroke-dasharray="4 16"') + C_(*a, 12, RED, OUT) + C_(*b, 12, RED, OUT) + C_(*d, 16, BLUE, OUT)
    s += txt(a[0] - 20, a[1] + 42, "새만금", 36, 800, RED, "end") + txt(b[0] - 26, b[1] - 10, "서화성", 36, 800, RED, "end") + txt(a[0] - 96, (a[1] + b[1]) / 2 + 12, "바다 밑 전선", 34, 700, INK, "end")
    x, y = d; s += G_(x + 60, y + 118, .92, R_(0, -58, 170, 58, BLUE, 0, OUT) + f'<path d="M0 -58V-86L42 -58V-86L84 -58V-86L126 -58" fill="{BLUE}" {OUT}/>' + R_(130, -150, 34, 92, "#8A929F", 3, OUT) + txt(80, -18, "동해 공장", 32, 800, "#fff")) + P_(f"M{x+16} {y+12}L{x+58} {y+58}", INK, 5)
    return svg(424, f'<defs><clipPath id="lm"><rect width="{W}" height="424" rx="18"/></clipPath></defs><g clip-path="url(#lm)">{s}</g>' + bubble(800, 262 + 84, 138, 62, v["bubble"], (780, 290, 760, 212, 818, 290), 34))
def s_gangway(v):
    s = f'<path d="M560 300' + "q24 -14 49 0t49 0" * 5 + 'V400H560Z" fill="#5593D2"/>' + R_(0, 300, 566, 100, "#C9B79A") + R_(0, 296, 566, 10, WOOD)
    s += R_(16, 118, 236, 180, BLUE, 0, OUT) + f'<path d="M16 118V76L94 118V76L172 118V76L250 118Z" fill="{BLUE}" {OUT}/>' + R_(40, 152, 60, 40, YEL, 3, OUT) + R_(120, 152, 60, 40, YEL, 3, OUT) + txt(134, 256, "동해 공장", 38, 800, "#fff")
    s += "".join(P_(f"M{x} 180V298", GRAY, 11) for x in (330, 430, 530)) + R_(250, 158, 440, 26, "#8A929F", 4, OUT) + P_("M250 146H690Q726 146 736 206", INK, 15) + P_("M250 146H690Q726 146 736 206", YEL, 8) + txt(440, 118, "갱웨이", 48, 800, RED) + txt(440, 66, "전선만 지나가는 다리", 34, 600, GRAY)
    s += f'<path d="M612 262H944L910 338H648Z" fill="{RED}" {OUT}/>' + f'<ellipse cx="744" cy="262" rx="76" ry="14" fill="{WOOD}"/>' + "".join(P_(f"M684 {y}H804", YEL, 9) for y in (216, 230, 244)) + R_(850, 188, 66, 72, "#fff", 4, OUT) + R_(860, 202, 46, 20, LB) + txt(780, 382, "포설선", 40, 800, "#fff")
    return svg(400, s)
def s_growth(v):
    s = ground(330)
    for i, (n, a, h, st) in enumerate(v["items"]):
        x = 24 + i * 236; d = f'stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"' if st == 2 else OUT; c = "#FFF0EF" if st == 2 else BLUE
        s += R_(x, 330 - h, 190, h, c, 4, d) + (R_(x + 120, 60, 52, 270, NAVY, 4, OUT) + txt(x + 104, 88, "172m", 34, 800, INK, "end") if st == 1 else "") + txt(x + (95 if st != 1 else 60), 330 - h / 2 + 14, a, 34 if st == 0 and i == 0 else 42, 800, RED if st == 2 else "#fff") + txt(x + 95, 380, n, 34, 700, RED if st == 2 else INK)
    x = 732; s += P_(f"M{x+150} 330V104M{x+40} 118H{x+196}M{x+60} 118V170", "#F0B92E", 11) + C_(x + 60, 178, 9, INK)
    return head(v) + svg(394, s)
def s_thermo(v):
    s = ""
    for i, (t, n, l, c) in enumerate(v["items"]):
        x = 60 + i * 494; h = 1.9 * t
        s += R_(x - 22, 20, 44, 250, "#fff", 22, OUT) + R_(x - 11, 262 - h, 22, h, c, 8) + C_(x, 290, 40, c, OUT) + txt(x + 48, 60, f"{t}도급", 46, 800, c, "start")
        s += "".join(f'<path d="M{x+76+k*66} 100l-34 62h26l-12 50l44 -70h-26l14 -42z" fill="{c}" {OUT} stroke-linejoin="round"/>' for k in range(n)) + R_(x + 46, 226, 334, 40, NAVY, 20) + R_(x + 46, 238, 334, 16, "#E08A3C", 8) + txt(x + 213, 322, l, 46, 800, c)
    return head(v) + svg(338, s)
def s_coins(v):
    s = ""
    for i in range(16):
        c = RED if i < 8 else "#D5DAE2"; x, y = 60 + i % 8 * 112, 52 + i // 8 * 104; s += C_(x + 3, y + 5, 46, INK, 'opacity=".18"') + C_(x, y, 46, c, OUT) + C_(x, y, 35, "none", 'stroke="#fff" stroke-width="4"') + txt(x, y + 15, "₩", 42, 800, "#fff")
    s += txt(4, 262, "위 줄: 국민성장펀드 대출 800억원", 40, 800, RED, "start") + txt(4, 314, "아래 줄: 나머지 800억원", 40, 800, GRAY, "start")
    return head(v) + svg(328, s)

# ===== 7 변압기
def s_shop(v):
    s = ground(400) + R_(300, 120, 420, 280, "#F6E7C8", 0, OUT) + "".join(f'<path d="M{284+i*65} 76H{349+i*65}V130A32.5 28 0 0 1 {284+i*65} 130Z" fill="{RED if i%2==0 else "#fff"}" {OUT}/>' for i in range(7)) + R_(350, 14, 320, 62, NAVY, 8, OUT) + txt(510, 59, "변압기 가게", 42, 800, "#fff")
    s += R_(326, 176, 200, 140, LB, 4, OUT) + transformer(356, 312, .4) + R_(556, 176, 136, 224, WOOD, 4, OUT) + C_(674, 294, 7, YEL) + G_(624, 246, 1, f'<g transform="rotate(-5)">{R_(-64,-44,128,88,"#fff",6,OUT)}{txt(0,-6,"예약",36,800,RED)}{txt(0,34,"마감",36,800,RED)}</g>')
    s += face(130, 272, 1, mood="sad", hat=YEL) + G_(222, 330, 1, f'<g transform="rotate(8)">{R_(-34,-40,68,72,YEL,4,OUT)}{txt(0,-12,"대기",22,700)}{txt(0,20,"한전",28,800)}</g>') + "".join(crate(764 + (i % 2) * 88, 400 - 66 * (i // 2 + 1), 82, 62, "#E7C887") for i in range(4)) + txt(850, 250, "미국행", 38, 800, BLUE)
    return svg(412, s + bubble(140, 100, 136, 70, v["bubble"], (112, 164, 128, 210, 164, 164), 34))
def s_bids(v):
    s = ""
    for i in range(113):
        x, y = i % 19 * 50.2, i // 19 * 52; s += doc(x + 4, y + 2, .56, "#FFF0EF" if i < 68 else "#fff", mark="x" if i < 68 else None)
    return head(v) + svg(376, s + txt(4, 362, "유찰 최소 68건", 44, 800, RED, "start") + txt(W, 362, "전체 113건", 40, 800, INK, "end"))
def s_queue(v):
    s = ""
    for r, (n, val, l, c) in enumerate(v["items"]):
        y = r * 176; m = val / 4; s += txt(0, y + 40, n, 36, 700, INK, "start") + txt(W, y + 42, l, 46, 800, c, "end")
        for i in range(math.ceil(m)):
            q = min(1, m - i); s += f'<svg x="{i*79}" y="{y+60}" width="{78*q}" height="96" viewBox="0 0 {78*q} 96">{transformer(3, 90, .225)}</svg>'
        s += R_(0, y + 156, W, 7, "#C9B79A", 3)
    return head(v) + svg(346, s)
def s_tags(v):
    s = R_(20, 8, 912, 14, WOOD, 7)
    for i, (n, l, k, c) in enumerate(v["items"]):
        x = 250 + i * 460; s += P_(f"M{x} 22V{74}", INK, 5) + G_(x, 66, k, f'<path d="M0 0L118 62V262Q118 280 100 280H-100Q-118 280 -118 262V62Z" fill="{c}" {OUT}/>' + C_(0, 40, 14, "#fff", OUT) + txt(0, 130, n, 36, 700, "#fff") + txt(0, 208, l, 60, 800, "#fff"))
    s += P_("M414 262L508 196M474 194H510V230", RED, 13) + txt(456, 318, "+30%", 48, 800, RED)
    return head(v) + svg(376, s)
def s_gantt(v):
    X = lambda t: 330 + (t - 2026) * 206; s = ""
    for t in (2026, 2027, 2028, 2029): s += P_(f"M{X(t)} 50V330", "#D5DAE2", 4) + (txt((X(t) + X(t + 1)) / 2, 34, f"{t}년", 34, 700, GRAY) if t < 2029 else "")
    for i, (n, p, end, l, c) in enumerate(v["items"]):
        y = 70 + i * 90; s += txt(0, y + 30, n, 36, 800, INK, "start") + txt(0, y + 66, p, 30, 500, GRAY, "start") + R_(X(2026), y + 10, X(end) - X(2026), 46, c, 8)
        s += "".join(P_(f"M{X(2026)+18+j*34} {y+52}l20 -38", "#fff", 5, x_='opacity=".35"') for j in range(max(0, int((X(end) - X(2026) - 230) // 34)))) + (txt(X(end) - 14, y + 45, l, 32, 800, "#fff", "end") if end > 2027 else C_(X(end) + 34, y + 33, 24, c) + P_(f"M{X(end)+23} {y+33}l8 10l15 -20", "#fff", 6) + txt(X(end) + 70, y + 45, l, 34, 800, c, "start"))
    return head(v) + svg(342, s)

# ===== 8 해상풍력 예비지구
def s_buoys(v):
    s = C_(820, 70, 36, YEL) + wave(190, "#94BFE9", 412) + turb(520, 300, 176, 20, True) + turb(650, 316, 176, 65, True) + turb(780, 300, 176, 100, True) + wave(250, "#74AADF", 412)
    s += P_("M400 300Q520 262 660 268T900 306Q860 372 650 376T400 300", "#fff", 6, "#8DB9EA", 'stroke-dasharray="3 15"') + "".join(C_(x, y, 14, RED, OUT) + R_(x - 14, y - 3, 28, 6, "#fff") for x, y in ((400, 300), (520, 274), (660, 268), (790, 280), (900, 306), (800, 362), (650, 376), (500, 354)))
    s += P_("M330 330V150", INK, 9) + f'<path d="M330 150H476L448 184L476 218H330Z" fill="{RED}" {OUT}/>' + txt(394, 196, "예비지구", 31, 800, "#fff") + face(236, 236, .86, hair=NAVY, hat="#fff") + f'<path d="M110 326H372L340 388H142Z" fill="{NAVY}" {OUT}/>' + txt(238, 368, "정부", 34, 800, "#fff")
    return svg(412, clip(412, s, "by") + bubble(170, 82, 150, 62, v["bubble"], (160, 140, 214, 188, 214, 136), 34))
def s_hurdles(v):
    s = ""
    for i, (t, c, bg) in enumerate((("예전", GRAY, "#F3F6FA"), ("계획입지", RED, "#FFF0EF"))):
        y = 2 + i * 196; s += R_(0, y, W, 182, bg, 18) + txt(22, y + 44, t, 38, 800, c, "start") + P_(f"M20 {y+162}H932", "#C9B79A", 9) + P_("M900 %d V%d" % (y + 158, y + 62), INK, 6) + f'<path d="M900 {y+62}h-62l14 18l-14 18h62z" fill="{YEL}" {OUT}/>'
        s += face(70, y + 98, .5, mood="sad" if i == 0 else "smile", coat="#5B6472") + txt(144, y + 148, "회사", 32, 700, INK, "start")
        if i == 0: s += "".join(P_(f"M{x-66} {y+158}V{y+94}M{x+66} {y+158}V{y+94}", INK, 7) + R_(x - 80, y + 78, 160, 48, "#fff", 4, OUT) + txt(x, y + 113, l, 32, 800, RED) for x, l in ((330, "군 작전"), (526, "어업"), (722, "주민 협의")))
        else: s += P_(f"M190 {y+112}H470M446 {y+92}L472 {y+112}L446 {y+132}", RED, 8, x_='stroke-dasharray="none"') + txt(330, y + 84, "정부가 먼저 살펴요", 34, 700) + face(560, y + 98, .5, hair=NAVY, coat=RED, hat="#fff") + "".join(f'<g transform="rotate({a} {x} {yy})">{R_(x-72,yy-20,144,40,"#fff",4,OUT)}{txt(x,yy+11,l,29,800,GRAY)}</g>' for l, x, yy, a in (("주민 협의", 706, y + 140, 0), ("어업", 712, y + 99, -4), ("군 작전", 702, y + 56, 5)))
    return svg(382, s)
def s_seatime(v):
    s = wave(214, "#94BFE9", 270)
    s += f'<path d="M60 176H250L226 220H88Z" fill="#fff" {OUT}/>' + R_(110, 128, 70, 48, BLUE, 4, OUT) + P_("M200 176V104H226", INK, 5)
    s += R_(380, 168, 192, 50, WOOD, 4, OUT) + face(436, 98, .55, coat=RED) + face(518, 98, .55, "#4A342A", BLUE) + doc(462, 150, .56) + turb(800, 224, 134, 16) + P_("M700 224q0 -60 60 -70M842 90q40 10 44 60", YEL, 0) + wave(238, "#5593D2", 270)
    s = clip(270, s, "st") + "".join(txt(x, 318, a, 40, 800, RED if x > 700 else INK) + txt(x, 360, b, 33, 500, GRAY) for x, a, b in zip((156, 476, 800), *zip(*v["items"])))
    return svg(372, s)
def s_fisher(v):
    s = C_(96, 66, 36, YEL) + turb(716, 262, 150, 40) + turb(866, 250, 124, 80) + wave(236, "#94BFE9", 412) + f'<path d="M130 262H470L420 342H176Z" fill="{BLUE}" {OUT}/><path d="M130 262H470L460 280H142Z" fill="#fff" {OUT}/>' + face(250, 176, .72, "#4A342A", "#F0B92E", "flat", "#F0B92E") + R_(350, 180, 82, 82, "#fff", 4, OUT) + R_(364, 196, 54, 28, LB, 3, OUT)
    s += P_("M150 262L84 180", WOOD, 8) + P_("M84 180Q40 260 62 356", INK, 3) + wave(312, "#5593D2", 412)
    fish = lambda x, y, k, c: G_(x, y, k, f'<ellipse rx="34" ry="19" fill="{c}"/><path d="M28 0L58 -18V18Z" fill="{c}"/>' + C_(-18, -4, 4, INK)); s += fish(120, 372, .9, YEL) + fish(330, 380, .8, "#fff") + fish(560, 362, .9, "#F9A66C") + fish(780, 380, .8, YEL)
    s += "".join(P_(f"M{x} 356q16 -20 32 0t32 0M{x} 374q16 -20 32 0t32 0", "#DCEBFA", 0) for x in (0,))
    return svg(412, clip(412, s, "fs") + bubble(420, 82, 172, 64, v["bubble"], (330, 124, 288, 162, 376, 140), 36))
VIS |= dict(subs=s_subs, blueprint=s_blueprint, road=s_road, belt=s_belt, usbox=s_usbox, bags=s_bags, lsmap=s_lsmap, gangway=s_gangway, growth=s_growth, thermo=s_thermo, coins=s_coins, shop=s_shop, bids=s_bids, queue=s_queue, tags=s_tags, gantt=s_gantt, buoys=s_buoys, hurdles=s_hurdles, seatime=s_seatime, fisher=s_fisher)
