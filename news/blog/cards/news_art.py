"""뉴스 카드의 삽화와 그래프. make_news_cards.py가 불러 쓴다."""
import html, math
e = html.escape
INK, GRAY, RULE, RED, BLUE, NAVY, YEL = "#111", "#6B7078", "#D9DCE1", "#F03A34", "#2F6DB5", "#1D2F52", "#FFD25E"
W = 952
svg = lambda h, s: f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}">{s}</svg>'
def txt(x, y, s, size=36, w=600, fill=INK, a="middle"): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{e(s)}</text>'
def vt(v): return f'<h2>{e(v["title"])}' + (f'<small>{e(v["unit"])}</small>' if v.get("unit") else "") + "</h2>" if v.get("title") else ""

# ---- 삽화
def bubble(cx, cy, rx, ry, lines, tail, size=40):
    s = f'<path d="M{tail[0]} {tail[1]}L{tail[2]} {tail[3]}L{tail[4]} {tail[5]}Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    s += f'<path d="M{tail[0]} {tail[1]}L{tail[2]} {tail[3]}L{tail[4]} {tail[5]}Z" fill="#fff"/>'
    for i, l in enumerate(lines): s += txt(cx, cy + 14 + (i - (len(lines) - 1) / 2) * size * 1.3, l, size, 600)
    return s
def transformer(x, y, k=1):
    """왼쪽 아래 기준점 (x, y). 폭 약 330, 높이 약 330."""
    s = '<ellipse cx="170" cy="0" rx="200" ry="20" fill="#E3E7EE"/>'
    s += '<path d="M270 -190L322 -216V-34L270 -8Z" fill="#234E86"/><path d="M20 -190L72 -216H322L270 -190Z" fill="#7FA9DA"/><rect x="20" y="-190" width="250" height="182" rx="4" fill="#3F7DC4"/>'
    s += "".join(f'<rect x="{34+i*28}" y="-160" width="16" height="136" rx="5" fill="#2F6DB5"/><rect x="{34+i*28}" y="-160" width="5" height="136" rx="2" fill="#6A9FDC"/>' for i in range(8))
    s += '<rect x="8" y="-14" width="276" height="14" rx="4" fill="#1D2F52"/>'
    for bx in (92, 168, 244):
        s += f'<rect x="{bx-5}" y="-318" width="10" height="112" fill="#8A929F"/>' + "".join(f'<rect x="{bx-w/2}" y="{yy}" width="{w}" height="11" rx="5.5" fill="{RED}"/>' for w, yy in ((26, -296), (31, -280), (36, -264), (41, -248), (46, -232))) + f'<circle cx="{bx}" cy="-320" r="9" fill="#8A929F"/>'
    s += f'<path d="M145 -112L122 -72H142L134 -40L166 -84H146L156 -112Z" fill="{YEL}" stroke="#1D2F52" stroke-width="4" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'
def tower(x, base, h, col=NAVY, w=5):
    top = base - h; arms = [(top + h * .15, h * .2), (top + h * .28, h * .27), (top + h * .41, h * .22)]
    leg = h * .19; neck = arms[-1][0] + 8; nw = leg * .34; prev = None
    s = f"M{x} {top}L{x-nw} {neck}L{x-leg} {base}M{x} {top}L{x+nw} {neck}L{x+leg} {base}"
    for i in range(5):
        t = i / 4; y = neck + (base - neck) * t; q = nw + (leg - nw) * t
        if prev: s += f"M{x-prev[1]} {prev[0]}L{x+q} {y}M{x+prev[1]} {prev[0]}L{x-q} {y}"
        if i < 4: s += f"M{x-q} {y}H{x+q}"
        prev = (y, q)
    for y, q in arms: s += f"M{x-q} {y}H{x+q}L{x} {y-18}L{x-q} {y}"
    return f'<path d="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>', arms
def v_hero(v):
    t, arms = tower(800, 372, 352); wires = ""
    for y, q in arms: wires += f'<path d="M{800+q} {y}Q940 {y+34} 1040 {y+30}M{800-q} {y}Q600 {y+80} 440 {y+70}" fill="none" stroke="#9AA3B2" stroke-width="3"/>'
    return svg(400, f'<ellipse cx="800" cy="374" rx="120" ry="16" fill="#E3E7EE"/>{t}' + transformer(20, 374, 1.02) + bubble(520, 118, 158, 92, v["bubble"], (398, 150, 340, 214, 450, 188), 40))
def v_operator(v):
    s = '<ellipse cx="300" cy="394" rx="290" ry="18" fill="#E3E7EE"/>'
    s += f'<path d="M190 392V308Q190 236 270 236H330Q410 236 410 308V392Z" fill="{BLUE}"/><path d="M268 236L300 282L332 236Z" fill="#fff"/><rect x="278" y="200" width="44" height="52" rx="18" fill="#F0BE9A"/>'
    s += f'<circle cx="300" cy="150" r="68" fill="#F7CDAC"/><path d="M230 154Q222 66 300 66Q378 66 370 154Q356 110 318 108Q262 112 230 154Z" fill="{NAVY}"/><path d="M232 150A68 68 0 0 1 368 150" fill="none" stroke="#555D6B" stroke-width="10"/><rect x="220" y="138" width="22" height="42" rx="10" fill="#555D6B"/><rect x="358" y="138" width="22" height="42" rx="10" fill="#555D6B"/><path d="M369 178Q364 208 326 204" fill="none" stroke="#555D6B" stroke-width="7" stroke-linecap="round"/>'
    s += f'<circle cx="278" cy="152" r="6" fill="{INK}"/><circle cx="322" cy="152" r="6" fill="{INK}"/><ellipse cx="300" cy="184" rx="8" ry="10" fill="#A8443C"/>'
    s += f'<rect x="30" y="286" width="190" height="112" rx="10" fill="{NAVY}"/><path d="M50 340H84L98 312L118 372L134 340H200" fill="none" stroke="#7BE0B0" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<rect x="384" y="286" width="190" height="112" rx="10" fill="{NAVY}"/><path d="M404 320H444M444 320L474 306M480 320H554M404 364H554" fill="none" stroke="{YEL}" stroke-width="6" stroke-linecap="round"/><circle cx="474" cy="306" r="7" fill="{RED}"/>'
    # AI 로봇
    s += f'<ellipse cx="800" cy="394" rx="110" ry="14" fill="#E3E7EE"/><path d="M800 212V186" stroke="#8A929F" stroke-width="8"/><circle cx="800" cy="180" r="12" fill="{RED}"/><rect x="706" y="210" width="188" height="124" rx="34" fill="{RED}"/><rect x="726" y="232" width="148" height="80" rx="22" fill="#fff"/><circle cx="772" cy="268" r="11" fill="{INK}"/><circle cx="828" cy="268" r="11" fill="{INK}"/><path d="M784 290Q800 302 816 290" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M742 392V368Q742 346 764 346H836Q858 346 858 368V392Z" fill="{RED}"/>' + txt(800, 386, "AI", 34, 800, "#fff")
    s += bubble(586, 92, 178, 84, v["bubble"], (640, 160, 706, 220, 690, 140), 38)
    return svg(412, s)
def v_sea(v):
    n = v["count"]; cols = 20; r = f'<rect x="0" y="0" width="{W}" height="356" rx="18" fill="#DCEBFA"/>'
    rows = -(-n // cols)
    for j in range(rows):
        y0 = 72 + j * 72; k = .8 + .07 * j
        r += f'<path d="M0 {y0+38}' + "".join(f"q12 -9 23.8 0t23.8 0" for _ in range(20)) + f'V356H0Z" fill="{["#B4D3F1","#94BFE9","#74AADF","#5593D2","#3F7DC4"][min(j,4)]}"/>'
        for i in range(cols):
            m = j * cols + i
            if m >= n: break
            x = (i + .5) * W / cols
            r += f'<path d="M{x-2} {y0}L{x-3} {y0+44}H{x+3}L{x+2} {y0}Z" fill="#fff"/><g transform="translate({x} {y0}) rotate({m*47%120}) scale({k})">' + "".join(f'<path d="M0 0L-3.5 -9L0 -29L3.5 -9Z" fill="{RED}" transform="rotate({q})"/>' for q in (0, 120, 240)) + '<circle r="3.5" fill="#fff"/></g>'
    r = f'<defs><clipPath id="c"><rect width="{W}" height="356" rx="18"/></clipPath></defs><g clip-path="url(#c)">{r}</g>'
    return f'<h2>{e(v["label"])}</h2>' + svg(356, r)
# ---- 그래프
def v_share(v):
    cols, g = 19, 8; s = (W - g * (cols - 1)) / cols; n = v["total"]; rows = -(-n // cols)
    r = "".join(f'<rect x="{i%cols*(s+g):.1f}" y="{i//cols*(s+g):.1f}" width="{s:.1f}" height="{s:.1f}" rx="6" fill="{RED if i < v["part"] else "#D5DAE2"}"/>' for i in range(n))
    h = rows * (s + g)
    return vt(v) + svg(h + 50, r + f'<rect x="0" y="{h+14}" width="28" height="28" rx="5" fill="{RED}"/>' + txt(42, h + 41, v["label"], 36, 800, RED, "start"))
def v_bars(v):
    Y = v["years"]; h = 400; bw = 200; r = ""; y0 = 340; u = 300 / Y
    for i in range(0, Y + 1): r += f'<path d="M60 {y0-i*u}H{W}" stroke="{INK if i == 0 else RULE}" stroke-width="{3 if i == 0 else 2}"/>' + (txt(44, y0 - i * u + 11, f"{i}년", 30, 500, GRAY, "end") if i % 2 == 0 and i else "")
    for i, (name, m, label, col) in enumerate(v["items"]):
        x = 190 + i * 390; hh = m / 12 * u
        r += f'<path d="M{x} {y0}V{y0-hh+12}Q{x} {y0-hh} {x+12} {y0-hh}H{x+bw-12}Q{x+bw} {y0-hh} {x+bw} {y0-hh+12}V{y0}Z" fill="{col}"/>' + f'<rect x="{x-10}" y="{y0-hh-62}" width="{bw+20}" height="54" fill="#fff"/>' + txt(x + bw / 2, y0 - hh - 18, label, 46, 800, col) + txt(x + bw / 2, y0 + 46, name, 38, 700)
    return vt(v) + f'<svg width="{W}" height="{h}" viewBox="0 -10 {W} {h}" style="overflow:visible">{r}</svg>'
def v_split(v):
    t = sum(i[1] for i in v["items"]); x = 0; r = ""
    for n, q, l, c in v["items"]:
        w = W * q / t; r += f'<rect x="{x}" y="0" width="{w-4}" height="116" fill="{c}"/>' + txt(x + 22, 48, n, 34, 700, "#fff", "start") + txt(x + 22, 96, l, 46, 800, "#fff", "start"); x += w
    return vt(v) + svg(116, r)
def v_route(v):
    a, m, b = 110, 476, 842; y = 130
    wave = "M" + "L".join(f"{x} {y-26*math.sin((x-m-118)/(b-m-232)*math.pi*4):.1f}" for x in range(m + 118, b - 113))
    s = f'<path d="M{a+110} {y}H{m-118}" stroke="{BLUE}" stroke-width="10"/><path d="{wave}" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    for x, t, c in (((a+m)/2, "직류", BLUE), ((m+b)/2, "교류", RED)): s += txt(x, y - 50, t, 44, 800, c)
    s += f'<circle cx="{a}" cy="{y}" r="96" fill="#DCEBFA"/><circle cx="{m}" cy="{y}" r="104" fill="{NAVY}"/><circle cx="{b}" cy="{y}" r="96" fill="{YEL}"/>'
    s += f'<g fill="{NAVY}"><path d="M{a-54} {y+44}V{y-4}L{a-20} {y-26}V{y-4}L{a+14} {y-26}V{y+44}Z"/><path d="M{a+22} {y+44}L{a+27} {y-52}H{a+47}L{a+54} {y+44}Z"/></g><g fill="{NAVY}"><rect x="{b-56}" y="{y-14}" width="34" height="58"/><rect x="{b-18}" y="{y-54}" width="38" height="98"/><rect x="{b+24}" y="{y+2}" width="32" height="42"/></g><g fill="{YEL}">' + "".join(f'<rect x="{b+p}" y="{y+q}" width="8" height="10"/>' for p in (-10, 5) for q in (-42, -22, -2, 18)) + "</g>"
    s += f'<g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"><path d="M{m-44} {y+44}L{m+44} {y-44}M{m-54} {y-36}H{m-14}M{m-54} {y-20}H{m-14}"/><path d="M{m+8} {y+32}q11 -24 22 0t22 0"/></g>'
    for x, n, u in zip((a, m, b), v["nodes"], v["subs"]): s += txt(x, y + 154, n, 42, 800) + txt(x, y + 198, u, 33, 500, GRAY)
    return svg(346, s)
def person(x, y, vest=YEL, hat=YEL, band="#F0B92E", happy=False):
    """발 대신 허리 아래를 자른 상반신. (x, y)는 아래 가운데."""
    s = f'<path d="M-108 0V-84Q-108 -152 -32 -152H32Q108 -152 108 -84V0Z" fill="{BLUE}"/><path d="M-62 0V-148M62 0V-148" stroke="{vest}" stroke-width="20"/><path d="M-108 -44H108" stroke="{vest}" stroke-width="16"/><rect x="-21" y="-186" width="42" height="50" rx="18" fill="#F0BE9A"/><circle cx="0" cy="-232" r="64" fill="#F7CDAC"/>'
    s += f'<path d="M-68 -246Q-66 -318 0 -318Q66 -318 68 -246Z" fill="{hat}"/><rect x="-84" y="-254" width="168" height="16" rx="8" fill="{band}"/><path d="M-12 -318H12V-254H-12Z" fill="{band}"/>'
    s += f'<circle cx="-22" cy="-222" r="6" fill="{INK}"/><circle cx="22" cy="-222" r="6" fill="{INK}"/><path d="{"" if happy else "M-34 -240L-14 -236M34 -240L14 -236"}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="{"M-18 -200Q0 -182 18 -200" if happy else "M-13 -192Q0 -202 13 -192"}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y})">{s}</g>'
def up(x, y, c, k=1): return f'<path transform="translate({x} {y}) scale({k})" d="M-14 60V6H-36L0 -40L36 6H14V60Z" fill="{c}"/>'
def v_donut(v):
    r, cx, cy, p = 158, 250, 200, v["part"] / v["total"]; a = 2 * math.pi * p; L = 2 * math.pi * r
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#D5DAE2" stroke-width="58"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="58" stroke-dasharray="{L*p:.1f} {L:.1f}" transform="rotate(-90 {cx} {cy})"/>'
    s += transformer(cx - 87, cy + 82, .5)
    for y, (n, l), c, z in ((150, v["a"], RED, 52), (270, v["b"], GRAY, 40)): s += f'<rect x="490" y="{y-62}" width="26" height="26" rx="5" fill="{RED if c == RED else "#D5DAE2"}"/>' + txt(530, y - 37, n, 36, 700, c, "start") + txt(490, y + 20, l, z, 800, c if c == RED else INK, "start")
    return f'<div style="text-align:center">{vt(v)}</div>' + svg(396, s)
def v_factory(v):
    s = ""
    for i, (n, val, c, k) in enumerate(v["items"]):
        x = 40 + i * 470; b = 350
        s += f'<ellipse cx="{x+205}" cy="{b}" rx="220" ry="18" fill="#E3E7EE"/><rect x="{x+300}" y="70" width="46" height="150" fill="#8A929F"/><rect x="{x+294}" y="70" width="58" height="16" rx="4" fill="#6B7078"/><g fill="#D5DAE2"><circle cx="{x+326}" cy="46" r="20"/><circle cx="{x+352}" cy="26" r="26"/><circle cx="{x+388}" cy="14" r="18"/></g>'
        s += f'<path d="M{x} {b}V178L{x+92} 122V178L{x+184} 122V178L{x+276} 122V178H{x+370}V{b}Z" fill="{c}"/><path d="M{x+370} 178L{x+404} 160V{b-16}L{x+370} {b}Z" fill="{INK}" opacity=".45"/><path d="M{x+370} 178L{x+404} 160V{b-16}L{x+370} {b}Z" fill="{c}" opacity=".6"/>'
        s += txt(x + 185, 250, n, 38, 700, "#fff") + txt(x + 185, 328, val, 78, 800, "#fff")
    return f'<div style="text-align:center">{vt(v)}</div>' + f'<svg width="{W}" height="372" viewBox="0 -6 {W} 372" style="overflow:visible">{s}</svg>'
def v_price(v):
    s = transformer(330, 396, .86)
    for i, (n, val, per, c) in enumerate(v["items"]):
        x = 0 if i == 0 else 664
        s += f'<rect x="{x}" y="176" width="288" height="220" rx="18" fill="{"#FFF0EF" if i == 0 else "#EAF2FB"}"/>' + txt(x + 144, 232, n, 35, 700) + txt(x + 144, 312, val, 64, 800, c) + txt(x + 144, 366, per, 32, 500, GRAY)
    return svg(416, s + bubble(716, 84, 160, 76, v["bubble"], (640, 124, 588, 190, 700, 152), 38))
def v_site(v):
    t, _ = tower(850, 400, 370)
    s = f'<rect x="0" y="398" width="{W}" height="12" rx="6" fill="#C9B79A"/>{t}<rect x="372" y="180" width="300" height="214" rx="10" fill="#F6F7F9" stroke="#9AA3B2" stroke-width="5" stroke-dasharray="18 13"/>' + txt(522, 280, "변압기 자리", 38, 700, GRAY) + txt(522, 330, "(비어 있음)", 34, 500, GRAY)
    s += person(170, 398) + bubble(430, 84, 172, 78, v["bubble"], (310, 122, 246, 166, 358, 146), 38)
    return svg(412, s)
VIS = dict(donut=v_donut, factory=v_factory, price=v_price, site=v_site, share=v_share, bars=v_bars, split=v_split, route=v_route, sea=v_sea, hero=v_hero, operator=v_operator)

# ---- 게시글용 그래프와 장면
def head_c(v): return f'<div style="text-align:center">{vt(v)}</div>' if v.get("title") else ""
def v_cols(v):
    """items: [이름, 값, 표시글, 색, (작은 설명)]. 세로 막대, 0에서 시작."""
    it = v["items"]; n = len(it); top = max(i[1] for i in it); y0, H = 316, 236; slot = W / n; bw = min(200, slot * .62); s = f'<path d="M0 {y0}H{W}" stroke="{INK}" stroke-width="3"/>'
    for k, i in enumerate(it):
        cx = slot * (k + .5); h = H * i[1] / top
        s += f'<path d="M{cx-bw/2} {y0}V{y0-h+10}q0 -10 10 -10h{bw-20}q10 0 10 10V{y0}Z" fill="{i[3]}"/>' + txt(cx, y0 - h - 18, i[2], 46 if n < 4 else 40, 800, i[3]) + txt(cx, y0 + 44, i[0], 36, 700)
        if len(i) > 4: s += txt(cx, y0 + 84, i[4], 30, 500, GRAY)
    h = 406 if any(len(i) > 4 for i in it) else 366
    return head_c(v) + svg(h, s)
def v_flow(v):
    """items: [제목 줄 목록, 작은 설명, 강조 여부]"""
    it = v["items"]; n = len(it); gap = 58; bw = (W - gap * (n - 1)) / n; s = ""
    for k, (t, sub, hot) in enumerate(it):
        x = k * (bw + gap); s += f'<rect x="{x}" y="6" width="{bw}" height="220" rx="20" fill="{RED if hot else "#EAF2FB"}"/>'; c = "#fff" if hot else INK
        y = 100 - (len(t) - 1) * 24
        for j, l in enumerate(t): s += txt(x + bw / 2, y + j * 50, l, 40, 800, c)
        s += txt(x + bw / 2, 190, sub, 31, 500, c if hot else GRAY)
        if k < n - 1: s += f'<path d="M{x+bw+12} 116H{x+bw+gap-14}M{x+bw+gap-28} 100L{x+bw+gap-12} 116L{x+bw+gap-28} 132" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return head_c(v) + svg(232, s)
def v_span(v):
    """착수, 목표, 실제 시점을 한 줄에 놓는다. points: [연도(소수), 이름, 시점]"""
    p = v["points"]; lo, hi = p[0][0], p[-1][0]; X = lambda t: 90 + (W - 180) * (t - lo) / (hi - lo); y = 150
    s = f'<rect x="{X(p[0][0])}" y="{y-22}" width="{X(p[1][0])-X(p[0][0])}" height="44" fill="{BLUE}"/><rect x="{X(p[1][0])}" y="{y-22}" width="{X(p[2][0])-X(p[1][0])}" height="44" fill="{RED}"/>'
    s += txt((X(p[0][0]) + X(p[1][0])) / 2, y - 48, v["a"], 40, 800, BLUE) + txt((X(p[1][0]) + X(p[2][0])) / 2, y - 48, v["b"], 40, 800, RED)
    for t, n, w in p: s += f'<circle cx="{X(t)}" cy="{y}" r="20" fill="#fff" stroke="{INK}" stroke-width="7"/>' + txt(X(t), y + 74, n, 38, 800) + txt(X(t), y + 118, w, 33, 500, GRAY)
    return head_c(v) + svg(286, s)
def suit(x, y, coat, hair, tie, mouth="flat"):
    m = {"flat": "M-14 -196H14", "sad": "M-14 -192Q0 -204 14 -192", "smile": "M-17 -202Q0 -184 17 -202"}[mouth]
    return f'<g transform="translate({x} {y})"><path d="M-108 0V-84Q-108 -152 -32 -152H32Q108 -152 108 -84V0Z" fill="{coat}"/><path d="M-34 -152L0 -70L34 -152Z" fill="#fff"/><path d="M-10 -146H10L6 -122L14 -84L0 -62L-14 -84L-6 -122Z" fill="{tie}"/><rect x="-21" y="-186" width="42" height="46" rx="18" fill="#F0BE9A"/><circle cy="-232" r="64" fill="#F7CDAC"/><path d="M-66 -226Q-76 -306 0 -306Q76 -306 66 -226Q54 -264 20 -270Q-34 -272 -66 -226Z" fill="{hair}"/><circle cx="-22" cy="-222" r="6" fill="{INK}"/><circle cx="22" cy="-222" r="6" fill="{INK}"/><path d="{m}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
def v_duo(v):
    s = f'<rect y="428" width="{W}" height="10" rx="5" fill="#C9CED8"/>' + suit(190, 428, NAVY, "#2B2B2B", BLUE) + suit(762, 428, "#5B6472", "#4A342A", RED, "sad")
    for x, n in ((190, v["names"][0]), (762, v["names"][1])): s += f'<rect x="{x-88}" y="368" width="176" height="52" rx="10" fill="#fff" stroke="{INK}" stroke-width="4"/>' + txt(x, 406, n, 36, 800)
    s += bubble(360, 66, 170, 62, v["a"], (268, 108, 246, 140, 312, 122), 38) + bubble(540, 214, 142, 64, v["b"], (650, 194, 698, 212, 654, 232), 38)
    return svg(440, s)
def v_calendar(v):
    s = ""
    for x, a, b, c, cross in ((70, *v["old"], "#9AA3B2", 1), (560, *v["new"], RED, 0)):
        s += f'<rect x="{x+8}" y="38" width="320" height="310" rx="22" fill="#E3E7EE"/><rect x="{x}" y="30" width="320" height="310" rx="22" fill="#fff" stroke="{INK}" stroke-width="5"/><path d="M{x} 110V52Q{x} 30 {x+22} 30H{x+298}Q{x+320} 30 {x+320} 52V110Z" fill="{c}" stroke="{INK}" stroke-width="5"/>' + "".join(f'<rect x="{x+q}" y="8" width="16" height="48" rx="8" fill="{INK}"/>' for q in (70, 234)) + txt(x + 160, 88, a, 38, 800, "#fff") + txt(x + 160, 256, b, 100, 800, GRAY if cross else INK)
        if cross: s += f'<path d="M{x+60} 150L{x+260} 310M{x+260} 150L{x+60} 310" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
    s += f'<path d="M420 188H522M496 160L526 188L496 216" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(356, s)
def v_waiting(v):
    s = f'<rect y="396" width="{W}" height="12" rx="6" fill="#C9B79A"/>'; t, a = tower(130, 398, 330); s += t
    for x in (500, 820): t, q = tower(x, 398, 330, "#B4BBC7", 4); s += f'<g stroke-dasharray="11 11">{t.replace("<path", "<path stroke-dasharray=" + chr(34) + "11 11" + chr(34), 1)}</g>'
    for y, q in a: s += f'<path d="M{130+q} {y}Q230 {y+26} 262 {y+58}" fill="none" stroke="{NAVY}" stroke-width="4"/>'
    return svg(410, s + bubble(395, 74, 178, 72, v["bubble"], (296, 104, 226, 142, 330, 132), 38))
def truck(x, y, k=1):
    s = f'<rect x="0" y="-92" width="330" height="56" rx="8" fill="{BLUE}"/><path d="M330 -36V-150H396Q420 -150 428 -128L446 -84V-36Z" fill="{YEL}"/><path d="M352 -132H392Q404 -132 408 -120L418 -90H352Z" fill="#DCEBFA"/>'
    for cx in (74, 372): s += f'<circle cx="{cx}" cy="-32" r="34" fill="{INK}"/><circle cx="{cx}" cy="-32" r="14" fill="#D5DAE2"/>'
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'
def v_truck(v):
    s = f'<rect y="418" width="{W}" height="12" rx="6" fill="#C9B79A"/><rect x="800" y="60" width="22" height="360" fill="#8A6F52"/><rect x="716" y="92" width="190" height="16" rx="4" fill="#8A6F52"/>' + "".join(f'<rect x="{x}" y="66" width="14" height="28" rx="5" fill="{RED}"/><path d="M{x+7} 66Q{x-300} 116 {x-820} 54M{x+7} 66Q{x+120} 84 1040 70" fill="none" stroke="{INK}" stroke-width="4"/>' for x in (730, 878))
    s += truck(70, 420) + f'<path d="M190 326L330 250L560 236" fill="none" stroke="#F0B92E" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/><circle cx="330" cy="250" r="15" fill="{INK}"/><g transform="translate(612 262) scale(.5)">{person(0, 0)}</g><path d="M552 214H672L662 300H562Z" fill="#fff" stroke="{INK}" stroke-width="5"/><rect x="420" y="276" width="44" height="30" rx="6" fill="{INK}"/><circle cx="452" cy="291" r="8" fill="{RED}"/>'
    return svg(432, s + bubble(250, 176, 186, 64, v["bubble"], (400, 206, 544, 232, 424, 176), 38))
def v_satellite(v):
    s = f'<rect y="378" width="{W}" height="10" rx="5" fill="#C9B79A"/>' + truck(0, 380, .62)
    s += f'<g transform="translate(476 74) rotate(-14)"><rect x="-150" y="-26" width="104" height="52" fill="{BLUE}" stroke="{INK}" stroke-width="4"/><rect x="46" y="-26" width="104" height="52" fill="{BLUE}" stroke="{INK}" stroke-width="4"/><path d="M-115 -26V26M-81 -26V26M81 -26V26M115 -26V26M-46 0H46" stroke="{INK}" stroke-width="4"/><rect x="-36" y="-38" width="72" height="76" rx="10" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cy="0" r="14" fill="{RED}"/></g>'
    s += f'<path d="M200 262L380 122M572 122L752 214" stroke="{RED}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/>'
    s += f'<path d="M476 378L456 262H496Z" fill="none" stroke="#9AA3B2" stroke-width="7" stroke-linejoin="round"/><circle cx="476" cy="252" r="10" fill="#9AA3B2"/><path d="M430 208L522 300M522 208L430 300" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>' + txt(476, 356 + 66, v["labels"][1], 34, 700, GRAY)
    s += f'<rect x="688" y="222" width="230" height="136" rx="12" fill="{NAVY}"/><rect x="704" y="238" width="198" height="104" rx="4" fill="#DCEBFA"/>{truck(724, 330, .34)}<rect x="786" y="356" width="34" height="24" fill="{NAVY}"/>' + txt(140, 422, v["labels"][0], 36, 800) + txt(803, 422, v["labels"][2], 36, 800)
    return svg(436, s)
def rack(x, y, w, h, n=4):
    s = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{NAVY}"/>'; g = (h - 16) / n
    for i in range(n): s += f'<rect x="{x+10}" y="{y-h+12+i*g}" width="{w-20}" height="{g-9}" rx="4" fill="#34507F"/><circle cx="{x+26}" cy="{y-h+12+i*g+(g-9)/2}" r="5" fill="#7BE0B0"/><circle cx="{x+42}" cy="{y-h+12+i*g+(g-9)/2}" r="5" fill="{YEL}"/>'
    return s
def v_datacenter(v):
    s = f'<ellipse cx="720" cy="388" rx="226" ry="16" fill="#E3E7EE"/>' + transformer(20, 388, .98) + "".join(rack(540 + i * 122, 388, 112, 246, 5) for i in range(3))
    s += f'<path d="M336 330H536" stroke="{YEL}" stroke-width="12"/><path d="M432 292L408 334H430L418 372L458 322H436L448 292Z" fill="{YEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + bubble(560, 70, 190, 64, v["bubble"], (600, 118, 622, 146, 660, 104), 38)
    return svg(408, s)
def v_floating(v):
    wave = lambda y, c: f'<path d="M0 {y}' + "q30 -16 59.5 0t59.5 0" * 8 + f'V400H0Z" fill="{c}"/>'
    s = f'<rect width="{W}" height="400" fill="#DCEBFA"/>' + wave(290, "#94BFE9") + "".join(rack(250 + i * 116, 252, 106, 104, 3) for i in range(4)) + f'<rect x="716" y="150" width="86" height="102" rx="6" fill="#fff" stroke="{INK}" stroke-width="4"/><rect x="732" y="168" width="54" height="24" fill="{BLUE}"/><path d="M190 252H856L812 336H236Z" fill="{RED}"/><path d="M190 252H856L846 272H200Z" fill="#fff"/>' + wave(322, "#5593D2")
    s = f'<defs><clipPath id="f"><rect width="{W}" height="400" rx="18"/></clipPath></defs><g clip-path="url(#f)">{s}</g>'
    return svg(400, s + bubble(420, 66, 200, 60, v["bubble"], (470, 112, 500, 146, 530, 106), 36))
def turb(x, y, h, a=0, ghost=False):
    st = f'fill="none" stroke="#7F93AE" stroke-width="4" stroke-dasharray="9 8"' if ghost else 'fill="#fff"'
    return f'<path d="M{x-6} {y-h}L{x-10} {y}H{x+10}L{x+6} {y-h}Z" {st}/><g transform="translate({x} {y-h}) rotate({a})">' + "".join(f'<path d="M0 0L-11 -26L0 {-h*.52}L11 -26Z" transform="rotate({q})" {st if ghost else f"fill={chr(34)}{RED}{chr(34)}"}/>' for q in (0, 120, 240)) + f'<circle r="11" {st}/></g>'
def v_wind(v):
    wave = lambda y, c: f'<path d="M0 {y}' + "q30 -16 59.5 0t59.5 0" * 8 + f'V400H0Z" fill="{c}"/>'
    s = f'<rect width="{W}" height="400" fill="#DCEBFA"/>' + wave(316, "#94BFE9") + turb(150, 350, 214, 14) + turb(560, 350, 200, 40, True) + turb(800, 350, 200, 80, True) + wave(342, "#5593D2")
    s = f'<defs><clipPath id="w"><rect width="{W}" height="400" rx="18"/></clipPath></defs><g clip-path="url(#w)">{s}</g>'
    return svg(400, s + bubble(390, 72, 170, 62, v["bubble"], (270, 104, 190, 136, 300, 126), 38))
def v_solo(v):
    s = f'<ellipse cx="800" cy="384" rx="140" ry="14" fill="#E3E7EE"/>' + transformer(20, 384, 1.04)
    if v.get("prop") == "plant":
        s += "".join(f'<path d="M{x} 262L{x+8} 128H{x+40}L{x+48} 262Z" fill="#D5DAE2" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{x+6} 160H{x+42}L{x+44} 184H{x+4}Z" fill="{RED}"/><circle cx="{x+30}" cy="98" r="16" fill="#EEF1F5"/><circle cx="{x+54}" cy="80" r="22" fill="#EEF1F5"/>' for x in (724, 812)) + f'<rect x="636" y="258" width="284" height="124" rx="8" fill="#fff" stroke="{INK}" stroke-width="5"/>' + txt(778, 334, v["label"], 38, 800)
    else: s += f'<g transform="translate(800 384)">{person(0, 0)}</g>'
    return svg(404, s + bubble(520, 92, 176, 72, v["bubble"], (404, 128, 340, 208, 452, 156), 40))
VIS |= dict(cols=v_cols, flow=v_flow, span=v_span, duo=v_duo, calendar=v_calendar, waiting=v_waiting, truck=v_truck, satellite=v_satellite, datacenter=v_datacenter, floating=v_floating, wind=v_wind, solo=v_solo)

# ---- 2026-12-29 추가 장면
def v_ship(v):
    wave = lambda y, c: f'<path d="M0 {y}' + "q30 -16 59.5 0t59.5 0" * 8 + f'V420H0Z" fill="{c}"/>'
    s = f'<rect width="{W}" height="420" fill="#DCEBFA"/>' + wave(268, "#94BFE9")
    s += f'<path d="M300 214H842L790 306H338Z" fill="{RED}"/><path d="M300 214H842L832 234H308Z" fill="#fff"/><rect x="680" y="126" width="112" height="88" rx="6" fill="#fff" stroke="{INK}" stroke-width="4"/><rect x="696" y="142" width="80" height="24" fill="{BLUE}"/><rect x="722" y="92" width="26" height="34" fill="#8A929F"/>'
    s += f'<ellipse cx="520" cy="206" rx="112" ry="16" fill="#8A6F52"/><path d="M420 150V204M620 150V204" stroke="#8A6F52" stroke-width="10"/><rect x="430" y="142" width="180" height="62" rx="8" fill="{YEL}" stroke="{INK}" stroke-width="4"/><path d="M430 158H610M430 173H610M430 188H610" stroke="{INK}" stroke-width="3"/>'
    s += f'<circle cx="306" cy="212" r="20" fill="#8A929F" stroke="{INK}" stroke-width="4"/>'
    s += wave(294, "#5593D2") + f'<path d="M0 392Q240 372 480 390T952 384V420H0Z" fill="#C9B79A"/><path d="M430 164Q340 160 296 200Q262 262 214 336Q180 384 0 388" fill="none" stroke="{INK}" stroke-width="13"/><path d="M430 164Q340 160 296 200Q262 262 214 336Q180 384 0 388" fill="none" stroke="{YEL}" stroke-width="7"/>'
    s = f'<defs><clipPath id="sh"><rect width="{W}" height="420" rx="18"/></clipPath></defs><g clip-path="url(#sh)">{s}</g>'
    return svg(420, s + bubble(190, 78, 166, 62, v["bubble"], (318, 112, 440, 136, 338, 88), 38))
def house(x, y, c):
    return f'<rect x="{x}" y="{y-70}" width="104" height="70" fill="#F6F7F9" stroke="{INK}" stroke-width="4"/><path d="M{x-14} {y-68}L{x+52} {y-122}L{x+118} {y-68}Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><rect x="{x+42}" y="{y-40}" width="24" height="40" fill="#8A6F52"/><rect x="{x+12}" y="{y-54}" width="22" height="20" fill="{YEL}"/>'
def v_village(v):
    s = f'<rect y="396" width="{W}" height="12" rx="6" fill="#C9B79A"/>'; t, a = tower(110, 398, 330); s += t
    t2, _ = tower(842, 398, 330, "#B4BBC7", 4); s += t2.replace("<path", '<path stroke-dasharray="11 11"', 1)
    for y, q in a: s += f'<path d="M{110+q} {y}Q476 {y+120} {842-q} {y}" fill="none" stroke="#9AA3B2" stroke-width="4" stroke-dasharray="12 12"/>'
    s += house(300, 396, RED) + house(440, 396, BLUE) + house(580, 396, "#F0B92E")
    return svg(410, s + bubble(476, 66, 190, 62, v["bubble"], (450, 118, 492, 270, 506, 116), 38))
def v_money(v):
    s = f'<rect y="396" width="{W}" height="12" rx="6" fill="#C9B79A"/>'; t, _ = tower(800, 398, 360); s += t
    for x, n in ((60, 3), (190, 5), (320, 7)):
        for i in range(n):
            y = 380 - i * 32; s += f'<path d="M{x} {y-20}V{y}A56 15 0 0 0 {x+112} {y}V{y-20}Z" fill="#F0B92E" stroke="{INK}" stroke-width="4"/><ellipse cx="{x+56}" cy="{y-20}" rx="56" ry="15" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
        s += txt(x + 56, 380 - (n - 1) * 32 - 10, "₩", 26, 800)
    s += f'<path d="M478 300H620M590 268L624 300L590 332" fill="none" stroke="{RED}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(410, s + bubble(540, 84, 176, 70, v["bubble"], (690, 104, 758, 142, 660, 132), 38))
VIS |= dict(ship=v_ship, village=v_village, money=v_money)
