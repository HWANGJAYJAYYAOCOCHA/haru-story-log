"""2026-12-31 기사에 맞춰 새로 그린 장면. 다른 날에는 잘 맞을 때만 적당히 쓴다."""
from scenes_1230 import *
from scenes_1230 import R_, C_, P_, G_, OUT, LB, LG, GRN, WOOD, SKIN, SH, ground, head, sun, face, doc, panel, crate, wave, clip, korea, ACW
from news_art import VIS, bubble, transformer, tower, turb, svg, txt
import math
BOLT = lambda x, y, k=1, f=YEL: f'<path transform="translate({x} {y}) scale({k})" d="M8 -34L-18 6H-2L-8 36L20 -8H4Z" fill="{f}" stroke="{INK}" stroke-width="{4/k if k<.6 else 4}" stroke-linejoin="round"/>'
def arr(x1, y1, x2, y2, c=RED, w=9):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6
    return P_(f"M{x1} {y1}L{x2} {y2}M{x2-h*math.cos(a-.6):.0f} {y2-h*math.sin(a-.6):.0f}L{x2} {y2}L{x2-h*math.cos(a+.6):.0f} {y2-h*math.sin(a+.6):.0f}", c, w)
def rack2(x, y, k=1, mood="smile"):
    m = dict(smile="M-14 8Q0 22 14 8", sad="M-12 20Q0 6 12 20", oh="M-6 12a6 7 0 1 0 12 0a6 7 0 1 0 -12 0")[mood]
    return G_(x, y, k, R_(-44, -130, 88, 130, NAVY, 10, OUT) + "".join(R_(-34, -120 + j * 18, 68, 12, "#34507F", 3) + C_(24, -114 + j * 18, 3.5, "#7BE0B0") for j in range(2)) + R_(-34, -80, 68, 52, "#fff", 8) + C_(-14, -60, 5, INK) + C_(14, -60, 5, INK) + f'<g transform="translate(0 -56)">{P_(m, INK, 4)}</g>' + R_(-34, -20, 68, 10, "#34507F", 3))
def batt(x, y, w, h, f=1, c=GRN): return R_(x, y, w, h, "#fff", 10, OUT) + R_(x + w, y + h * .32, 10, h * .36, INK, 3) + R_(x + 6, y + 6, (w - 12) * f, h - 12, c, 6)
def box_city(x, y): return "".join(R_(x + a, y - h, 40, h, "#CBD3DF", 3) + "".join(R_(x + a + 8 + i * 14, y - h + 10 + j * 18, 9, 9, YEL) for i in range(2) for j in range(int((h - 14) // 18))) for a, h in ((0, 74), (46, 112), (92, 60)))
def turbs(x, y, h, c=RED): return turb(x, y, h, 20)

# ===== 1 저장설비
def s_bucket(v):
    s = ground(402) + sun(240, 84, 58) + C_(222, 78, 5, INK) + C_(258, 78, 5, INK) + P_("M222 98Q240 114 258 98", INK, 4.5)
    s += P_("M316 96Q470 96 492 204", YEL, 46) + P_("M316 86Q486 84 506 200", "#fff", 6, x_='opacity=".6"')
    s += f'<path d="M392 214H620L588 400H424Z" fill="#9CC3EC" {OUT} stroke-linejoin="round"/><path d="M402 230H610L582 392H430Z" fill="{YEL}"/><ellipse cx="506" cy="214" rx="116" ry="24" fill="{YEL}" {OUT}/>' + txt(506, 322, "저장설비", 40, 800, NAVY)
    s += "".join(P_(d, YEL, 20) for d in ("M392 218Q352 250 354 330", "M620 218Q664 246 660 344", "M378 224Q330 240 318 290")) + f'<ellipse cx="340" cy="396" rx="70" ry="12" fill="{YEL}"/><ellipse cx="674" cy="396" rx="62" ry="12" fill="{YEL}"/>'
    s += "".join(BOLT(x, y, .42) for x, y in ((348, 300), (662, 306), (420, 118)))
    return svg(414, s + face(840, 272, 1, hat=YEL, mood="flat") + bubble(790, 84, 154, 70, v["bubble"], (800, 148, 832, 200, 846, 144), 36))
def s_dayhill(v):
    X = lambda h: 20 + h * 38; s = R_(0, 0, W, 320, NAVY, 18) + f'<path d="M{X(6)} 0H{X(18)}V320H{X(6)}Z" fill="{LB}"/>'
    H = [(h, 300 - 236 * max(0, math.sin((h - 6) / 12 * math.pi)) ** 1.1) for h in [6 + i * .5 for i in range(25)]]
    s += "".join(C_(x, y, 3.5, "#fff") for x, y in ((60, 60), (130, 130), (190, 40), (90, 190), (790, 60), (850, 150), (910, 50), (760, 170)))
    hill = "M%.0f 300" % X(6) + "".join(f"L{X(h):.0f} {y:.0f}" for h, y in H) + f"L{X(18):.0f} 300Z"
    s += f'<path d="{hill}" fill="{YEL}"/><defs><clipPath id="hl"><path d="{hill}"/></clipPath></defs><g clip-path="url(#hl)">{R_(0,0,W,176,RED)}</g>' + P_("M20 196Q180 214 300 176T640 176T932 150", "#8A929F", 7)
    s += txt(X(12), 146, "남는 전기", 40, 800, "#fff") + txt(X(12), 262, "태양광", 38, 800, INK) + txt(60, 240, "쓰는 전기", 32, 700, "#fff", "start")
    s += P_(f"M{X(14.2)} 84Q{X(18)} 10 {X(20)} 84", RED, 9) + P_(f"M{X(20)-22} 66L{X(20)} 90L{X(20)+20} 62", RED, 9) + batt(X(18.9), 104, 92, 52, .9) + f'<path d="M100 74a34 34 0 1 0 34 44a28 28 0 0 1 -34 -44" fill="{YEL}"/>'
    s = f'<defs><clipPath id="dh"><rect width="{W}" height="320" rx="18"/></clipPath></defs><g clip-path="url(#dh)">{s}</g>'
    return head(v) + svg(364, s + "".join(txt(X(h), 356, t, 34, 700) for h, t in ((2.2, "밤"), (12, "한낮"), (21.8, "밤"))))
def s_halt(v):
    s = ground(392) + panel(40, 236, 1.35) + panel(250, 236, 1.35) + "".join(P_(f"M{x} 214l22 -26M{x+34} 208l10 -34", "#C9CED8", 6) for x in (110, 320))
    s += P_("M560 392V168", INK, 10) + f'<path d="M526 64H594L642 112V180L594 228H526L478 180V112Z" fill="{RED}" {OUT}/><path d="M532 76H588L630 118V174L588 216H532L490 174V118Z" fill="none" stroke="#fff" stroke-width="5"/>' + txt(560, 162, "멈춤", 46, 800, "#fff")
    s += txt(812, 84, "2025년 한 해", 36, 700, GRAY) + txt(812, 156, "82일", 72, 800, BLUE) + txt(812, 238, "2026년 11/28까지", 36, 700, GRAY) + txt(812, 322, "89일", 86, 800, RED)
    return svg(404, s + bubble(232, 86, 206, 66, v["bubble"], (200, 148, 172, 230, 250, 150), 36))
SH["cell"] = (58, 92, lambda c: R_(18, 0, 22, 12, c, 3) + R_(2, 10, 54, 80, c, 9) + f'<path d="M32 22L16 54H28L24 78L44 44H31Z" fill="#fff"/>')
def s_bessite(v):
    s = R_(0, 300, W, 112, "#B5D8BF") + f'<path d="M0 300Q200 230 430 290T952 262V412H0Z" fill="#CFE6D4"/>' + sun(92, 74, 40) + panel(20, 190, .8) + panel(140, 200, .8)
    s += "".join(R_(270 + i % 3 * 112, 236 + i // 3 * 74, 100, 60, "#fff", 5, OUT) + R_(280 + i % 3 * 112, 246 + i // 3 * 74, 44, 40, GRN, 3) + BOLT(346 + i % 3 * 112, 267 + i // 3 * 74, .5) for i in range(6)) + txt(434, 214, "고흥 배터리 96MW", 40, 800, RED)
    s += P_("M196 294H262M606 300H650", BLUE, 9) + R_(656, 236, 112, 118, "#fff", 4, OUT) + f'<path d="M644 238L712 194L780 238Z" fill="{BLUE}" {OUT}/>' + BOLT(712, 294, .9) + txt(712, 392, "154kV 변전소", 34, 800) + tower(878, 372, 270, NAVY, 5)[0] + P_("M768 266Q820 250 850 176", NAVY, 4)
    return svg(412, clip(412, s, "bs"))

# ===== 2 회생전력
def train(x, y, k=1, c=BLUE, mood="smile"):
    s = f'<path d="M0 0V-104Q0 -118 14 -118H430Q540 -118 602 -28Q612 0 590 0Z" fill="#fff" {OUT}/><path d="M0 0V-36H598Q612 0 590 0Z" fill="{c}"/><path d="M462 -104Q528 -96 562 -52H470Z" fill="{NAVY}"/>' + "".join(R_(24 + i * 84, -94, 60, 38, LB, 8, OUT) for i in range(5)) + "".join(C_(cx, 6, 17, INK) + C_(cx, 6, 7, "#C9CED8") for cx in (60, 110, 300, 350, 500, 550)) + P_("M200 -118L230 -150L200 -178M176 -180H226", INK, 6)
    return G_(x, y, k, s)
def s_brake(v):
    s = P_("M0 112H952", GRAY, 5) + "".join(P_(f"M{x} 112V400", "#AEB7C5", 9) for x in (30, 926)) + ground(388, "#8A929F") + "".join(R_(x, 392, 26, 14, WOOD) for x in range(10, 950, 62))
    s += train(70, 364, 1.12) + "".join(BOLT(x, y, k) for x, y, k in ((116, 408 - 80, .0001),)) + "".join(P_(d, RED, 7) for d in ("M786 330l34 -20M790 356h42M784 380l32 14",)) + BOLT(330, 74, .95) + BOLT(420, 60, .7) + BOLT(240, 56, .6)
    return svg(412, s + bubble(716, 82, 206, 68, v["bubble"], (660, 144, 652, 224, 720, 148), 38))
def s_motor(v):
    s = ""
    for i, (a, b, c) in enumerate((("달릴 때", "전기를 써서 바퀴를 돌린다", BLUE), ("멈출 때", "바퀴가 돌며 전기를 만든다", RED))):
        y = 2 + i * 188; s += R_(0, y, W, 176, "#EAF2FB" if i == 0 else "#FFF0EF", 18) + txt(28, y + 64, a, 46, 800, c, "start") + txt(28, y + 118, b, 32, 600, INK, "start")
        s += BOLT(566, y + 88, 1.3) + C_(716, y + 88, 52, "#fff", f'stroke="{c}" stroke-width="8"') + txt(716, y + 103, "모터", 36, 800) + C_(874, y + 88, 54, INK) + C_(874, y + 88, 30, "#C9CED8") + C_(874, y + 88, 9, INK)
        s += (arr(604, y + 88, 652, y + 88, c) + arr(778, y + 88, 812, y + 88, c, 8)) if i == 0 else (arr(652, y + 88, 606, y + 88, c) + arr(810, y + 88, 778, y + 88, c, 8))
    return svg(370, s)
def s_cars(v):
    x = 0; s = P_("M0 214H952", GRAY, 7)
    for i, (n, p, c, l) in enumerate(v["items"]):
        w = W * p / 100 - 8; s += R_(x, 84, w, 104, c, 14, OUT) + "".join(R_(x + 18 + j * 62, 100, 42, 34, "#fff", 6) for j in range(int((w - 20) // 62))) + "".join(C_(cx, 200, 15, INK) for cx in ([x + w * .2, x + w * .8] if w > 90 else [x + w / 2]))
        lx = x + w / 2; s += txt(lx, 172, l, 36, 800, "#fff") if w > 90 else ""
        s += (txt(lx, 48, n, 38, 800, c) if w > 90 else P_(f"M{lx} 222V262", GRAY, 4) + txt(lx, 300, n, 36, 700, INK)); x += w + 8
    return head(v) + svg(316, s)
def s_meters(v):
    s = ""
    for i, (a, b, r, c) in enumerate((("한전이 재는 방법", "보낸 전기만 센다", 0, BLUE), ("코레일이 바라는 방법", "돌아온 전기는 뺀다", 1, RED))):
        x = 2 + i * 482; s += R_(x, 2, 466, 366, "#F3F6FA" if i == 0 else "#FFF0EF", 20) + txt(x + 233, 52, a, 38, 800, c) + C_(x + 233, 178, 92, "#fff", OUT) + P_(f"M{x+165} 196A70 70 0 1 1 {x+301} 196", "#D5DAE2", 14) + P_(f"M{x+233} 190L{x+(276 if i==0 else 222)} {138 if i==0 else 124}", RED, 8) + C_(x + 233, 190, 10, INK) + txt(x + 233, 242, "계량기", 30, 700)
        s += arr(x + 20, 162, x + 128, 162, BLUE) + ("" if i == 0 else arr(x + 128, 206, x + 20, 206, RED)) + arr(x + 338, 162, x + 446, 162, BLUE) + ("" if i == 0 else arr(x + 446, 206, x + 338, 206, RED)) + txt(x + 233, 330, b, 38, 800)
    return svg(372, s)
def s_ring(v):
    s = R_(40, 356, 872, 46, "#C9CED8", 6, OUT) + "".join(R_(x, 170, 20, 190, RED if x < 400 else BLUE, 4, OUT) for x in (46, 886)) + "".join(P_(f"M66 {y}H886", c, 6) for y, c in ((206, RED), (258, "#C9CED8"), (310, BLUE)))
    s += P_("M318 252L306 116", BLUE, 30) + C_(304, 104, 25, SKIN, OUT) + face(270, 232, .97, coat=BLUE) + face(478, 232, .97, "#4A342A", "#C3CAD6") + P_("M436 318L334 128", "#C3CAD6", 24) + R_(470, 300, 16, 24, INK, 3) + face(716, 232, .97, NAVY, "#5B6472", "sad")
    s += txt(270, 344, "한전", 32, 800, "#fff") + txt(716, 344, "코레일", 32, 800, "#fff") + txt(478, 348, "전기위원회", 28, 800)
    return svg(412, s + bubble(600, 84, 196, 70, v["bubble"], (540, 148, 502, 176, 596, 152), 36))

# ===== 3 도매가격
def s_market(v):
    s = ground(400) + "".join(R_(20 + i * 214, 236, 194, 164, WOOD, 4, OUT) + f'<path d="M{8+i*214} 96H{226+i*214}V130Q{199+i*214} 158 {172+i*214} 130Q{145+i*214} 158 {118+i*214} 130Q{90+i*214} 158 {62+i*214} 130Q{36+i*214} 158 {8+i*214} 130Z" fill="{c}" {OUT}/>' + P_(f"M{30+i*214} 150V236M{204+i*214} 150V236", INK, 5) for i, c in enumerate((YEL, "#9CC3EC", "#F9A66C")))
    s += sun(117, 198, 24) + G_(306, 152, .56, SH["mill"][2](RED)) + G_(545, 236, .62, f'<path d="M-50 0L-38 -110H38L50 0Z" fill="#D5DAE2" {OUT}/><path d="M-30 -122q-14 -26 10 -38t40 6q20 16 -6 32z" fill="#EEF0F4" {OUT}/>')
    for i, t in enumerate(("태양광", "풍력", "열병합")): s += txt(117 + i * 214, 290, t, 36, 800, "#fff") + R_(62 + i * 214, 312, 110, 60, "#fff", 6, OUT) + txt(117 + i * 214, 354, "?원", 36, 800, RED)
    s += face(812, 268, 1.02, coat=BLUE) + txt(812, 384, "한전", 34, 800, "#fff") + G_(712, 342, 1, f'<path d="M-40 0H40L30 54H-30Z" fill="#E7C887" {OUT}/>' + P_("M-28 0Q0 -58 28 0", WOOD, 7))
    return svg(412, s + bubble(792, 104, 156, 70, v["bubble"], (780, 170, 812, 204, 836, 168), 36))
def s_discount(v):
    q = [("서울·경기 남부", "거의 그대로", "#D5DAE2", INK, 0), ("경기 북부·인천", "4.4~7.4원", "#CFE0F3", INK, 7.4), ("중부권", "9.5~13.5원", "#7FA9DA", INK, 13.5), ("남부권", "12.4~16.4원", RED, "#fff", 16.4)]; s = ""
    for i, (a, b, c, t, m) in enumerate(q):
        y = 4 + i * 86; w = 440 + i * 170; s += f'<path d="M{(W-w)/2+20} {y}H{(W+w)/2-20}L{(W+w)/2+30} {y+78}H{(W-w)/2-30}Z" fill="{c}" stroke="#fff" stroke-width="3"/>' + (txt(W / 2, y + 36, a, 33, 700, t) + txt(W / 2, y + 71, b, 34, 800, t) if i == 0 else txt(W / 2 - 14, y + 53, a, 38, 700, t, "end") + txt(W / 2 + 14, y + 54, b, 42, 800, t, "start"))
    return head(v) + svg(352, s + "")
def s_jam(v):
    s = R_(0, 150, W, 150, "#5B6472") + "".join(R_(x, 222, 46, 7, "#fff", 3) for x in range(10, 560, 90)) + f'<path d="M560 150Q650 150 680 186H952V264H680Q650 300 560 300Z" fill="#5B6472"/><path d="M560 146H952V186H680Q650 150 560 150ZM560 304H952V264H680Q650 300 560 304Z" fill="#fff"/>' + P_("M0 150H560Q650 150 680 186H952M0 300H560Q650 300 680 264H952", INK, 5)
    car = lambda x, y, c: G_(x, y, 1, f'<path d="M0 0V-22Q0 -30 12 -30L24 -50H62L78 -30Q92 -30 92 -18V0Z" fill="{c}" {OUT}/>' + C_(22, 0, 10, INK) + C_(70, 0, 10, INK) + BOLT(46, -22, .42))
    s += "".join(car(x, y, c) for x, y, c in ((16, 208, YEL), (126, 210, "#9CC3EC"), (236, 208, YEL), (346, 210, "#F9A66C"), (456, 210, YEL), (40, 284, "#F9A66C"), (150, 286, YEL), (260, 284, "#9CC3EC"), (370, 286, YEL), (480, 284, "#9CC3EC"), (610, 244, YEL), (764, 244, YEL)))
    s += panel(20, 26, .8) + G_(160, 20, .8, SH["mill"][2](RED)) + txt(330, 118, "비수도권", 42, 800, BLUE) + box_city(790, 144) + txt(742, 118, "수도권", 42, 800, BLUE, "end") + txt(476, 352, "막히는 쪽은 도매가격이 내려갈 수 있어요", 38, 800, RED)
    return svg(366, s)
def s_potato(v):
    s = ground(398) + face(130, 268, 1, coat=GRN) + face(822, 268, 1, NAVY, BLUE) + txt(130, 384, "발전업계", 32, 800, "#fff") + txt(822, 384, "정부", 34, 800, "#fff") + P_("M206 352L330 304M746 352L622 304", SKIN, 26)
    s += f'<g transform="rotate(-5 476 262)">{R_(376,186,200,166,"#fff",6,OUT)}{txt(476,232,"청구서",36,800)}{P_("M396 248H556","#C9CED8",4)}{txt(476,296,"2조5000억",40,800,RED)}{txt(476,334,"해마다",28,600,GRAY)}</g>' + "".join(P_(f"M{x} 170q-12 -16 0 -30t0 -30", RED, 6) for x in (430, 476, 522))
    return svg(410, s + bubble(182, 90, 178, 68, v["a"], (110, 150, 128, 206, 172, 156), 34) + bubble(770, 90, 178, 68, v["b"], (780, 156, 822, 206, 842, 148), 34))
def s_fork(v):
    s = f'<path d="M406 400L452 252Q456 226 420 210L120 96L170 40L440 150Q476 166 512 150L782 40L832 96L532 210Q496 226 500 252L546 400Z" fill="#D5DAE2" {OUT} stroke-linejoin="round"/>' + P_("M476 390V260", "#fff", 6, x_='stroke-dasharray="22 18"')
    s += R_(20, 176, 300, 176, "#EAF2FB", 16) + txt(170, 232, "스웨덴", 44, 800, BLUE) + txt(170, 282, "2011년부터", 34, 600) + txt(170, 326, "4개 권역으로 나눔", 34, 700)
    s += R_(632, 176, 300, 176, "#FFF0EF", 16) + txt(782, 232, "영국", 44, 800, RED) + txt(782, 282, "도입하려다", 34, 600) + txt(782, 326, "2025년에 접음", 34, 700)
    s += P_("M80 120V10", INK, 6) + f'<path d="M80 10H196V82H80Z" fill="{BLUE}" {OUT}/><path d="M112 10V82M80 46H196" stroke="{YEL}" stroke-width="13"/>' + P_("M874 120V10", INK, 6) + f'<path d="M758 10H874V82H758Z" fill="{NAVY}" {OUT}/><path d="M758 10L874 82M874 10L758 82" stroke="#fff" stroke-width="11"/><path d="M816 10V82M758 46H874" stroke="#fff" stroke-width="22"/><path d="M816 10V82M758 46H874" stroke="{RED}" stroke-width="11"/>'
    return svg(410, s + G_(476, 330, .62, face(0, 0, 1, hat=None)))

# ===== 4 한일 전기섬
def isle(x, y, w, name, c, flip=False): return f'<path d="M{x} {y}Q{x+w*.1} {y-70} {x+w*.4} {y-66}T{x+w} {y}Z" fill="#B5D8BF" {OUT}/>' + txt(x + w * .5, y - 18, name, 38, 800, NAVY)
def s_isles(v):
    s = wave(210, "#94BFE9", 412) + box_city(110, 192) + tower(286, 200, 120, NAVY, 4)[0] + box_city(760, 192) + tower(700, 200, 120, NAVY, 4)[0] + isle(40, 266, 330, "한국", BLUE) + isle(590, 266, 330, "일본", RED) + wave(258, "#74AADF", 412)
    s += P_("M330 236Q392 236 396 292", INK, 11) + G_(396, 318, 1, R_(-28, -30, 56, 46, YEL, 10, OUT) + P_("M-12 18V40M12 18V40", INK, 8)) + P_("M640 236Q566 236 562 300", INK, 11) + G_(562, 326, 1, R_(-34, -26, 68, 58, "#fff", 14, OUT) + C_(-12, 4, 6, INK) + C_(12, 4, 6, INK)) + txt(479, 356, "뚝", 44, 800, RED)
    return svg(412, clip(412, s, "il") + bubble(478, 82, 196, 68, v["bubble"], (420, 144, 404, 278, 474, 150), 36))
def s_seabed(v):
    s = R_(0, 0, W, 120, LB) + wave(112, "#74AADF", 400) + f'<path d="M0 90H150Q190 210 330 300Q480 356 620 300Q770 210 802 90H952V400H0Z" fill="#D9C29A" {OUT}/>' + P_("M130 100Q186 200 330 288Q480 342 622 288Q764 200 822 100", RED, 11) + R_(60, 30, 76, 64, "#fff", 4, OUT) + BOLT(98, 62, .7) + R_(816, 30, 76, 64, "#fff", 4, OUT) + BOLT(854, 62, .7)
    s += txt(98, 160, "부산", 44, 800) + txt(858, 160, "규슈", 44, 800) + arr(476, 200, 476, 124, "#fff", 6) + arr(476, 236, 476, 314, "#fff", 6) + txt(476, 230, "가장 깊은 곳 120m", 34, 800, "#fff") + txt(476, 382, "바다 밑 전선 220km", 40, 800, RED)
    return svg(400, clip(400, s, "sb"))
def s_clock(v):
    cx, cy, r = 220, 190, 168; a = .68 * 2 * math.pi; s = C_(cx, cy, r + 14, INK) + C_(cx, cy, r, "#E9EDF3") + f'<path d="M{cx} {cy}V{cy-r}A{r} {r} 0 1 1 {cx+r*math.sin(a):.1f} {cy-r*math.cos(a):.1f}Z" fill="{RED}"/>' + "".join(P_(f"M{cx+(r-20)*math.sin(i*math.pi/6):.0f} {cy-(r-20)*math.cos(i*math.pi/6):.0f}L{cx+(r-6)*math.sin(i*math.pi/6):.0f} {cy-(r-6)*math.cos(i*math.pi/6):.0f}", INK, 6) for i in range(12)) + C_(cx, cy, 70, "#fff", OUT) + txt(cx, cy + 20, "68%", 54, 800, RED)
    s += R_(440, 44, 34, 34, RED, 6) + txt(490, 76, "규슈 전기가 더 쌌던 시간", 40, 800, RED, "start") + R_(440, 112, 34, 34, "#D5DAE2", 6) + txt(490, 144, "그 밖의 시간", 40, 800, INK, "start")
    s += R_(430, 196, 216, 130, "#EAF2FB", 16) + txt(538, 250, "한국", 40, 800, BLUE) + R_(730, 196, 216, 130, "#FFF0EF", 16) + txt(838, 250, "일본", 40, 800, RED) + txt(538, 300, "남으면 팔고", 32, 600) + txt(838, 300, "싸면 사 오고", 32, 600) + arr(656, 236, 722, 236, BLUE) + arr(722, 286, 656, 286, RED)
    return svg(386, s)
def s_dusty(v):
    s = R_(24, 250, 904, 22, WOOD, 5, OUT) + f'<path d="M280 60H670V232H280Z" fill="#F3DFB4" {OUT}/><path d="M280 60q-34 0 -34 22t34 22M670 232q34 0 34 -22t-34 -22" fill="#E7C887" {OUT}/>' + f'<ellipse cx="380" cy="140" rx="48" ry="30" fill="#B5D8BF" {OUT}/><ellipse cx="570" cy="152" rx="56" ry="26" fill="#B5D8BF" {OUT}/>' + P_("M428 142Q476 170 514 152", RED, 7, x_='stroke-dasharray="3 14"') + txt(475, 100, "슈퍼그리드", 34, 800, NAVY)
    s += "".join(P_(f"M670 60L{x} {y}", "#AEB7C5", 3) for x, y in ((600, 60), (606, 96), (640, 126), (670, 134))) + P_("M622 60Q628 92 670 102M646 60Q650 78 670 82", "#AEB7C5", 3) + G_(150, 214, 1, f'<ellipse rx="26" ry="20" cy="12" fill="#5B6472" {OUT}/>' + "".join(P_(f"M{a*20} 6q{a*18} -20 {a*32} 6M{a*22} 16q{a*20} -6 {a*30} 16", INK, 4) for a in (-1, 1)) + C_(-8, 8, 4, "#fff") + C_(8, 8, 4, "#fff")) + P_("M150 0V206", "#AEB7C5", 3)
    s += "".join(C_(x, y, r, "#E3E7EE") for x, y, r in ((760, 236, 14), (786, 226, 22), (816, 236, 16), (300, 46, 9), (326, 40, 14), (352, 48, 9)))
    for i, (a, b) in enumerate(v["items"]): s += txt(120 + i * 237, 324, a, 40, 800, RED if i == 3 else INK) + txt(120 + i * 237, 368, b, 31, 600, GRAY)
    return svg(382, s)
def s_trust(v):
    s = ground(398) + face(150, 262, 1, coat=BLUE) + face(802, 262, 1, "#4A342A", RED) + txt(150, 380, "한국", 34, 800, "#fff") + txt(802, 380, "일본", 34, 800, "#fff") + P_("M214 352Q300 380 360 330", INK, 10) + P_("M738 352Q652 380 592 330", INK, 10) + G_(388, 316, 1, f'<g transform="rotate(-62)">{R_(-26,-30,52,44,YEL,10,OUT)}{P_("M-11 16V36M11 16V36", INK, 7)}</g>') + G_(566, 316, 1, R_(-30, -32, 60, 60, "#fff", 14, OUT) + C_(-11, 0, 5, INK) + C_(11, 0, 5, INK)) + txt(478, 330, "?", 60, 800, RED)
    return svg(410, s + bubble(200, 88, 186, 70, v["a"], (130, 150, 146, 200, 190, 156), 35) + bubble(752, 88, 186, 70, v["b"], (762, 156, 804, 200, 826, 150), 35))
VIS |= dict(bucket=s_bucket, dayhill=s_dayhill, halt=s_halt, bessite=s_bessite, brake=s_brake, motor=s_motor, cars=s_cars, meters=s_meters, ring=s_ring, market=s_market, discount=s_discount, jam=s_jam, potato=s_potato, fork=s_fork, isles=s_isles, seabed=s_seabed, clock68=s_clock, dusty=s_dusty, trust=s_trust)

# ===== 5 LS일렉트릭·블룸
def s_backyard(v):
    s = ground(400) + "".join(rack2(70 + i * 92, 398, .96) for i in range(3)) + txt(162, 246, "AI 데이터센터", 34, 800, NAVY)
    s += "".join(R_(440 + i * 96, 268, 84, 130, "#fff", 8, OUT) + R_(452 + i * 96, 284, 60, 12, GRN, 4) + BOLT(482 + i * 96, 346, .9) for i in range(2)) + txt(530, 246, "연료전지", 34, 800, GRN) + P_("M430 366H320M348 350L322 366L348 382", RED, 9)
    s += R_(690, 120, 6, 280, GRAY) + tower(860, 398, 250, "#AEB7C5", 4)[0] + P_("M696 398V120", "#C9CED8", 5, x_='stroke-dasharray="4 14"') + txt(800, 116, "전력망 공사 중", 34, 800, GRAY)
    return svg(412, s + bubble(218, 92, 206, 72, v["bubble"], (150, 156, 160, 206, 214, 164), 36))
def s_queue2(v):
    s = R_(0, 2, W, 178, "#F3F6FA", 18) + R_(0, 194, W, 178, "#FFF0EF", 18) + txt(24, 46, "전력망을 기다리면", 36, 800, GRAY, "start") + txt(24, 238, "그 자리에서 만들면", 36, 800, RED, "start")
    s += "".join(rack2(90 + i * 98, 168, .72, "sad") for i in range(6)) + R_(736, 40, 190, 126, "#fff", 8, OUT) + R_(736, 40, 190, 40, GRAY, 8) + txt(831, 70, "전력망 연결", 29, 800, "#fff") + txt(831, 134, "대기 중", 38, 800, GRAY)
    s += rack2(120, 360, .72) + rack2(218, 360, .72) + arr(470, 312, 290, 312) + R_(490, 252, 160, 104, "#fff", 8, OUT) + BOLT(570, 304, 1.3) + txt(790, 300, "데이터센터 옆", 34, 700) + txt(790, 344, "연료전지", 40, 800, RED)
    return svg(376, s)
def s_kitchen(v):
    s = R_(0, 300, W, 100, WOOD, 6) + R_(0, 292, W, 16, "#6E573E", 6)
    s += face(126, 174, 1, "#4A342A", "#F6F7F9") + f'<path d="M72 146V104Q50 100 54 74Q64 48 92 58Q112 30 140 44Q170 30 182 60Q206 70 192 96Q184 106 178 104V146Z" fill="#fff" {OUT}/>' + face(456, 174, 1, coat=BLUE) + f'<path d="M430 246L456 260L430 274ZM482 246L456 260L482 274Z" fill="{RED}"/>'
    s += R_(208, 206, 104, 86, "#5B6472", 8, OUT) + P_("M312 226H342", INK, 9) + BOLT(260, 248, 1) + "".join(P_(f"M{x} 192q-10 -14 0 -26t0 -26", "#C9CED8", 6) for x in (236, 262, 288))
    s += f'<ellipse cx="596" cy="250" rx="74" ry="14" fill="#D5DAE2" {OUT}/>' + "".join(BOLT(x, 222, .72) for x in (556, 596, 636)) + P_("M520 268L540 258", SKIN, 20) + rack2(826, 292, 1.18)
    for x, a, b in ((150, "블룸에너지", "전기를 만든다"), (490, "LS일렉트릭", "바꾸고 나눈다"), (826, "데이터센터", "맛있게 쓴다")): s += txt(x, 344, a, 36, 800, "#fff") + txt(x, 384, b, 31, 600, YEL)
    return svg(404, s)
def s_receipts(v):
    s = R_(120, 6, 712, 24, INK, 12)
    for i, (a, val, l, c) in enumerate(v["items"]):
        x = 180 + i * 320; h = 60 + val / 1853 * 296; s += f'<path d="M{x} 18V{18+h}' + "".join(f"l13.6 {12 if j%2==0 else -12}" for j in range(20)) + f'V18Z" fill="#fff" {OUT}/>' + txt(x + 136, 62, a, 36, 700) + (txt(x + 136, h - 4, l, 48, 800, c)) + "".join(P_(f"M{x+34} {y}H{x+238}", "#C9CED8", 5) for y in range(98, int(h) - 50, 34))
    return head(v) + svg(394, s)
def s_pizza(v):
    cx, cy, r = 236, 202, 176; a = 5000 / 18778 * 2 * math.pi; e_ = lambda t, q=r: (cx + q * math.sin(t), cy - q * math.cos(t)); x1, y1 = e_(a)
    s = C_(cx, cy, r + 8, "#D9A45B", OUT) + C_(cx, cy, r - 12, "#F7D77E") + "".join(C_(*e_(t, q), 17, "#E08A3C") for t, q in ((2.2, 120), (2.9, 60), (3.4, 130), (4.2, 80), (4.6, 136), (5.4, 100), (5.9, 140)))
    s += G_(20, -12, 1, f'<path d="M{cx} {cy}V{cy-r-8}A{r+8} {r+8} 0 0 1 {e_(a, r+8)[0]:.1f} {e_(a, r+8)[1]:.1f}Z" fill="{RED}" {OUT} stroke-linejoin="round"/>') + txt(cx + 86, cy - 62, "북미", 42, 800, "#fff")
    s += txt(500, 76, "3분기 전체 매출", 36, 700, GRAY, "start") + txt(500, 130, "1조 8778억원", 52, 800, INK, "start") + txt(500, 214, "그중 북미", 36, 700, RED, "start") + txt(500, 270, "약 5000억원", 52, 800, RED, "start") + txt(500, 330, "1년 전보다 75% 증가", 36, 700, INK, "start")
    return svg(388, s)

# ===== 6 LS전선
def s_climb(v):
    s = R_(0, 0, W, 412, LB) + f'<path d="M0 412L260 250L400 300L700 66L952 300V412Z" fill="#8FA3BF"/><path d="M700 66L606 140L660 152L700 124L748 158L790 150Z" fill="#fff"/><path d="M0 412V360L200 330L520 380L952 340V412Z" fill="#CFE6D4"/>'
    s += P_("M700 66V6", INK, 7) + f'<path d="M700 6H862L836 34L862 62H700Z" fill="{RED}" {OUT}/>' + txt(772, 46, "10조원", 34, 800, "#fff") + P_("M560 196Q440 330 250 352T40 384", INK, 13) + P_("M560 196Q440 330 250 352T40 384", YEL, 7) + face(546, 176, .72, hat=YEL, coat=BLUE) + P_("M586 232L624 150", SKIN, 13)
    s += R_(560, 290, 372, 92, "#fff", 14, OUT) + txt(746, 350, "9월까지 7조1873억원", 37, 800, BLUE)
    return svg(412, clip(412, s, "cl") + bubble(240, 100, 200, 72, v["bubble"], (350, 148, 488, 166, 318, 154), 38))
def drum(x, y, c, k=1): return G_(x, y, k, R_(18, 8, 124, 124, c, 0, OUT) + "".join(P_(f"M{xx} 10V130", "#fff", 3, x_='opacity=".5"') for xx in range(34, 140, 14)) + f'<ellipse cx="18" cy="70" rx="18" ry="70" fill="{WOOD}" {OUT}/><ellipse cx="142" cy="70" rx="18" ry="70" fill="{WOOD}" {OUT}/><ellipse cx="142" cy="70" rx="6" ry="22" fill="{INK}"/>')
def s_drums(v):
    s = "".join(drum(6 + i % 5 * 190, 4 + i // 5 * 152, RED if i < 2 else BLUE, .98) for i in range(10))
    s += R_(4, 322, 34, 34, RED, 6) + txt(50, 353, "계열사 2조1213억", 38, 800, RED, "start") + R_(470, 322, 34, 34, BLUE, 6) + txt(516, 353, "LS전선 7조8705억", 38, 800, BLUE, "start")
    return head(v) + svg(366, s)
def s_busduct(v):
    s = R_(0, 2, 464, 366, "#F3F6FA", 18) + R_(488, 2, 464, 366, "#FFF0EF", 18) + txt(232, 50, "전선 다발", 40, 800, GRAY) + txt(720, 50, "버스덕트", 40, 800, RED)
    s += "".join(P_(d, c, 11) for d, c in (("M40 90C160 90 120 220 240 200S360 120 430 230", INK), ("M40 130C140 260 220 90 300 170S380 270 430 260", BLUE), ("M40 170C120 110 180 260 260 230S340 90 430 200", "#5B6472"), ("M40 210C160 230 160 110 270 130S330 270 430 290", RED), ("M40 250C130 160 220 300 290 250S390 170 430 170", YEL)))
    s += f'<path d="M530 140L560 108H930L900 140Z" fill="#C9CED8" {OUT}/><path d="M900 140L930 108V214L900 246Z" fill="#8A929F" {OUT}/>' + R_(530, 140, 370, 106, "#E3E7EE", 0, OUT) + "".join(R_(546, 154 + i * 22, 338, 12, "#E08A3C", 3) for i in range(4)) + "".join(P_(f"M{x} 246V282", INK, 8) for x in (590, 716, 842))
    s += txt(232, 338, "자리를 많이 차지한다", 34, 700) + txt(720, 338, "금속 막대에 모아 보낸다", 34, 700)
    return svg(372, s)
def s_postcards(v):
    s = ""; ic = [f'<path d="M0 60Q-8 -20 0 -60Q8 -20 0 60Z M-10 20Q-44 22 -40 -20 M10 0Q44 4 40 -40" fill="{GRN}" stroke="{GRN}" stroke-width="18" stroke-linecap="round"/>', f'<path d="M-62 24L0 -46L62 24Q0 4 -62 24Z" fill="{YEL}" {OUT}/>', R_(-40, 0, 80, 16, "#8A929F") + f'<path d="M-24 0L-14 -40H14L24 0Z" fill="{GRN}"/><circle cx="0" cy="-52" r="14" fill="{GRN}"/>' + P_("M12 -36L40 -70", GRN, 12) + C_(42, -78, 9, YEL)]
    for i, (n, a, b) in enumerate(v["items"]):
        s += f'<g transform="translate({[14,324,634][i]} {[14,2,14][i]}) rotate({[-2.5,0,2.5][i]} 150 170)">{R_(0,0,304,342,"#fff",10,OUT)}{R_(16,16,272,150,[LB,"#CFE6D4","#FFF0EF"][i],6)}<g transform="translate(152 100)">{ic[i]}</g>{txt(152,216,n,42,800,RED if i==2 else INK)}{txt(152,264,a,33,700)}{txt(152,308,b,31,600,GRAY)}</g>'
    return svg(368, s)
def s_pack(v):
    s = f'<path d="M0 386L{W} 236V398H0Z" fill="#CFE6D4"/>'
    for i, (n, val, c) in enumerate(v["items"]):
        x = 130 + i * 320; y = 366 - x * .157; k = val / 374; w = 130 * k; h = 170 * k; s += face(x + 76, y - 116, .78, coat="#5B6472", mood=["smile", "flat", "sad"][i]) + R_(x - w + 40, y - 14 - h, w, h, c, 22, OUT) + R_(x - w + 56, y - 14 - h * .5, w - 32, h * .36, "#fff", 8, OUT) + txt(x - w / 2 + 40, y - 14 - h * .24, "빚", 34 * k + 4, 800) + txt(x + 10, y - 34 - h, f"{val}%", 46, 800, c) + txt(x + 24, 392 if i == 0 else y + 46, n, 33, 700)
    return head(v) + svg(404, s)

# ===== 7 미국 전력장비 심사
def s_passport(v):
    s = ground(400) + R_(476, 236, 300, 164, "#5B6472", 6, OUT) + R_(456, 220, 340, 24, WOOD, 6, OUT) + R_(476, 96, 300, 8, INK) + P_("M480 100V220M772 100V220", INK, 7) + R_(500, 24, 252, 62, NAVY, 8, OUT) + txt(626, 66, "전력장비 심사", 34, 800, "#fff") + face(626, 156, .86, "#4A342A", BLUE, "flat") + f'<path d="M578 118Q580 86 626 86Q672 86 674 118Z" fill="{NAVY}" {OUT}/>' + txt(626, 334, "미국 입구", 40, 800, "#fff")
    s += transformer(130, 392, .84) + C_(196, 286, 7, INK) + C_(300, 286, 7, INK) + P_("M396 316L430 262", BLUE, 14) + f'<g transform="rotate(-10 428 224)">{R_(400,184,62,82,RED,7,OUT)}{C_(431,218,14,YEL)}{P_("M412 246H450","#fff",5)}</g>' + "".join(P_(f"M{850+i*0} {y}H930", "#C9CED8", 9) for i, y in enumerate((300, 340))) + P_("M890 270V396", GRAY, 9)
    return svg(412, s + bubble(214, 58, 190, 54, v["bubble"], (376, 60, 566, 140, 372, 84), 36))
def s_trophy(v):
    s = ground(330)
    for i, (n, val, l, c) in enumerate(v["items"]):
        cx = 236 + i * 480; m = math.ceil(val); rows = [4, 3, 2, 1] if m <= 10 else [5, 4, 3, 2]; k = 0; y = 330
        full = math.floor(val); left = val
        w0 = 78
        for rr in ([4, 2, 1] if i == 0 else [5, 4, 2]):
            y -= 60
            for j in range(rr):
                q = min(1, left); left -= q; x = cx - rr * w0 / 2 + j * w0; s += R_(x + 2, y + 2, w0 - 4, 56, "#E9EDF3", 5, OUT) + (R_(x + 4, y + 4, (w0 - 8) * q, 52, c, 4) if q > 0 else "") + txt(x + w0 / 2, y + 42, "$", 34, 800, "#fff")
        s += txt(cx, y - 22, l, 46, 800, c) + txt(cx, 384, n, 36, 700)
    return head(v) + svg(398, s)
def s_cardhand(v):
    s = R_(0, 0, W, 392, "#2F6B4F", 18) + C_(476, 440, 330, "#3A7D5E")
    for i, (a, b, rot, dx) in enumerate((("희토류", "◆", -15, -250), ("약 원료", "●", 0, 0), ("변압기", "", 15, 250))):
        hot = i == 2; x = 476 + dx; y = 204 + abs(rot) * 1.6 - (0 if not hot else 26); s += f'<g transform="translate({x} {y}) rotate({rot})">{R_(-108,-160,216,320,"#fff",18,f"""stroke="{RED if hot else INK}" stroke-width="{9 if hot else 4}" """)}{txt(0,-96,a,44,800,RED if hot else INK)}' + (transformer(-68, 92, .42) + txt(0, 138, "세계의 약 60%", 29, 800, RED) if hot else (f'<path d="M-46 20L0 -34L46 20L0 84Z" fill="#9CC3EC" {OUT}/><path d="M-46 20H46M0 -34V84" {OUT}/>' if i == 0 else f'<g transform="rotate(-35 0 24)">{R_(-60,-4,120,56,"#F9A66C",28,OUT)}{R_(-60,-4,60,56,"#fff",28,OUT)}</g>')) + '</g>'
    return svg(396, clip(392, s, "ch"))
def s_jars(v):
    s = ""
    for i, (n, m, c) in enumerate(v["items"]):
        x = 60 + i * 460; s += R_(x + 40, 6, 292, 30, WOOD, 8, OUT) + R_(x, 34, 372, 290, "#F6FAFE", 34, f'stroke="{INK}" stroke-width="6"')
        for j in range(100):
            red = (j * 37 + 11) % 100 < m; cx = x + 34 + j % 10 * 33.8; cy = 62 + j // 10 * 26; s += C_(cx, cy, 11.5, RED if red else "#AFC3DC")
        s += txt(x + 186, 376, f"{n} {m}%", 46, 800, c)
    return head(v) + svg(388, s)
def s_xray(v):
    s = R_(0, 2, 420, 376, NAVY, 20) + "".join(P_(f"M{x} 2V378", "#34507F", 2) for x in range(30, 420, 40)) + "".join(P_(f"M0 {y}H420", "#34507F", 2) for y in range(30, 376, 40)) + G_(0, 0, 1, transformer(62, 336, .92)) + C_(276, 236, 74, "#fff", f'stroke="{YEL}" stroke-width="14" fill-opacity=".9"') + P_("M330 288L388 348", YEL, 22) + txt(276, 250, "부품", 42, 800, RED)
    for i, (a, b) in enumerate(v["items"]):
        y = 20 + i * 122; s += R_(450, y, 500, 106, "#F3F6FA", 14) + C_(500, y + 53, 28, "#fff", f'stroke="{BLUE}" stroke-width="7"') + P_(f"M488 {y+53}l9 12l18 -24", RED, 8) + txt(548, y + 46, a, 38, 800, INK, "start") + txt(548, y + 88, b, 31, 600, GRAY, "start")
    return svg(382, s)

# ===== 8 추자 해상풍력
def s_wanted(v):
    s = sun(600, 50, 26) + "".join(turb(x, y, h, 25, True) for x, y, h in ((670, 230, 120), (770, 244, 140), (880, 232, 120))) + wave(212, "#94BFE9", 412) + f'<path d="M-20 330Q90 214 290 236T590 330Z" fill="#B5D8BF" {OUT}/>' + wave(306, "#74AADF", 412)
    s += P_("M490 340V176", WOOD, 13) + f'<g transform="rotate(-4 490 140)">{R_(376,92,228,104,"#fff",8,OUT)}{txt(490,136,"회사 구함",40,800,RED)}{txt(490,178,"세 번째 모집",31,700)}</g>' + face(138, 208, .74, coat=GRN, mood="flat") + P_("M508 372H600M640 384H760M800 366H880", "#DCEBFA", 7)
    return svg(412, clip(412, s, "wt") + bubble(188, 74, 170, 58, v["bubble"], (140, 126, 140, 160, 184, 130), 35))
def s_boulder(v):
    s = ground(396) + P_("M590 396V120M880 396V120", INK, 14) + R_(566, 84, 338, 62, BLUE, 8, OUT) + txt(735, 128, "추자 해상풍력", 40, 800, "#fff") + "".join(turb(x, 396, h, 30, True) for x, h in ((680, 190), (790, 190)))
    s += f'<path d="M212 384Q168 300 226 232Q290 172 372 204Q452 230 456 308Q458 366 420 392H232Z" fill="#8A929F" {OUT}/>' + P_("M258 270l28 -26M396 250l22 30", "#B4BBC7", 7) + txt(334, 300, "1300억원", 50, 800, "#fff") + txt(334, 346, "해마다 최소", 32, 700, "#fff") + face(540, 268, .9, hat=YEL) + P_("M494 350L452 320", SKIN, 20) + "".join(P_(d, "#C9CED8", 7) for d in ("M150 260H96", "M140 310H70", "M156 358H104"))
    return svg(408, s + txt(150, 90, "영차!", 48, 800, RED))
def s_exam(v):
    s = ""
    for i, (t, rows, c) in enumerate(v["items"]):
        x = 6 + i * 482; s += R_(x, 4, 458, 372, "#fff", 8, OUT) + txt(x + 28, 56, t, 40, 800, c, "start") + P_(f"M{x+28} 76H{x+430}", INK, 4); y = 86
        for a, p in rows:
            h = 5.5 * p if i == 0 else 5.6 * p; s += R_(x + 28, y, 402, h - 6, c if i == 1 else "#C9CED8", 6) + txt(x + 46, y + h / 2 + 9, a, 33, 700, "#fff" if i == 1 else INK, "start") + txt(x + 412, y + h / 2 + 10, f"{p}점", 36, 800, "#fff" if i == 1 else INK, "end"); y += h
    return head(v) + svg(384, s)
def s_twoway(v):
    s = R_(0, 0, W, 396, "#94BFE9") + f'<path d="M0 0H952V54Q800 104 640 74T330 92T0 60Z" fill="#B5D8BF" {OUT}/><path d="M0 396V346Q240 268 476 280T952 346V396Z" fill="#B5D8BF" {OUT}/>' + txt(150, 50, "육지", 44, 800, NAVY) + txt(476, 356, "제주 본섬", 44, 800, NAVY) + f'<ellipse cx="470" cy="186" rx="66" ry="30" fill="#CFE6D4" {OUT}/>' + txt(470, 199, "추자도", 32, 800)
    s += turb(610, 216, 96, 20) + turb(690, 222, 96, 70) + turb(770, 214, 96, 100) + P_("M590 226C560 256 520 262 500 284", "#fff", 8, x_='stroke-dasharray="4 15"') + txt(742, 268, "종전에는 꼭 제주로", 32, 700, NAVY) + P_("M600 200C540 130 430 130 380 96M402 92L374 90L384 118", RED, 10) + txt(196, 152, "이제 육지로 바로", 36, 800, RED)
    return svg(396, clip(396, s, "tw"))
def s_board(v):
    pts = [(120, 300), (350, 300), (580, 300), (810, 300)]; s = P_("M60 300H880", "#E7C887", 74) + P_("M60 300H880", "#fff", 4, x_='stroke-dasharray="16 16"')
    for i, ((x, y), (a, b)) in enumerate(zip(pts, v["items"])):
        c = RED if i == 3 else BLUE; s += C_(x, y, 50, c, OUT) + txt(x, y + 15, str(i + 1), 44, 800, "#fff") + txt(x, y - 118 if i % 2 else y - 118, a, 40, 800, c) + txt(x, y - 74, b, 32, 600)
    s += G_(30, 214, .5, "") + f'<path d="M810 134V30H912L890 58L912 86H810" fill="{YEL}" {OUT}/>' + G_(120, 58, 1, f'<g transform="rotate(12)">{R_(-38,-38,76,76,"#fff",14,OUT)}{C_(-17,-17,8,RED)}{C_(17,17,8,RED)}{C_(0,0,8,RED)}</g>') + txt(200, 74, "2027년 일정", 40, 800, INK, "start")
    return svg(366, s)
VIS |= dict(backyard=s_backyard, queue2=s_queue2, kitchen=s_kitchen, receipts=s_receipts, pizza=s_pizza, climb=s_climb, drums=s_drums, busduct=s_busduct, postcards=s_postcards, pack=s_pack, passport=s_passport, trophy=s_trophy, cardhand=s_cardhand, jars=s_jars, xray=s_xray, wanted=s_wanted, boulder=s_boulder, exam=s_exam, twoway=s_twoway, board=s_board)
