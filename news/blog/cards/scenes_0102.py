"""2027-01-02 기사에 맞춰 새로 그린 장면. 다른 날에는 잘 맞을 때만 적당히 쓴다."""
from scenes_0101 import *
from scenes_0101 import BOLT, arr, rack2, batt, box_city, drum, house, mill, coil, apt, PINK, CU
from scenes_1230 import R_, C_, P_, G_, OUT, LB, LG, GRN, WOOD, SKIN, SH, ground, head, sun, face, doc, panel, crate, wave, clip, korea, ACW
from news_art import VIS, bubble, transformer, tower, turb, svg, txt
import math
def chimney(x, y, k=1, c="#C9CED8", smoke=True, mark=None):
    s = f'<path d="M-16 0L-11 -86H11L16 0Z" fill="{c}" {OUT} stroke-linejoin="round"/>' + R_(-12, -76, 24, 12, "#fff") + (P_("M0 -98q-14 -14 2 -26t0 -22", "#AEB7C5", 7) if smoke else "") + (P_("M-18 -58L18 -22M18 -58L-18 -22", RED, 8) if mark else "")
    return G_(x, y, k, s)
def pole(x, y, h=250): return R_(x - 8, y - h, 16, h, WOOD, 3, OUT) + R_(x - 62, y - h + 14, 124, 12, WOOD, 3, OUT) + "".join(R_(x + d - 6, y - h - 6, 12, 20, "#fff", 4, OUT) for d in (-50, 0, 50))

# ===== 1 데이터센터와 전기료
def s_mailbox(v):
    s = R_(0, 0, W, 412, LB) + R_(0, 340, W, 72, "#CFE6D4") + "".join(rack2(706 + i * 92, 344, 1.16, "smile") for i in range(3)) + house(170, 356, 1.7, RED) + P_("M402 356V262", INK, 11) + f'<path d="M352 262V222Q352 192 384 192H432Q462 192 462 222V262Z" fill="{BLUE}" {OUT}/>' + P_("M462 232H478V206", RED, 8)
    s += f'<g transform="rotate(-6 500 300)">{R_(428,244,158,118,"#fff",6,OUT)}{txt(507,284,"320달러",32,700,GRAY)}{P_("M452 273H562","#8A929F",5)}{txt(507,336,"411달러",40,800,RED)}</g>'
    return svg(412, clip(412, s, "mb") + bubble(360, 82, 210, 66, v["bubble"], (270, 140, 196, 190, 320, 146), 36))
def s_buffet(v):
    s = ground(360)
    for i, (n, val, l, c) in enumerate(v["items"]):
        x = 70 + i * 400; k = 1 + i * .4; s += rack2(x, 360, k); m = val / 10
        for j in range(math.ceil(m)):
            q = min(1, m - j); px = x + 120 + i * 24 + (j // 6) * 108; py = 350 - (j % 6) * 26; s += f'<g opacity="{1 if q>.9 else .5}"><ellipse cx="{px}" cy="{py}" rx="46" ry="11" fill="#fff" {OUT}/><ellipse cx="{px}" cy="{py-3}" rx="26" ry="6" fill="{c}"/></g>'
        s += txt(x + 160 + i * 60, 152 if i == 0 else 152, l, 46, 800, c) + txt(x + 110 + i * 60, 406, n, 36, 700)
    return head(v) + svg(418, s)
def s_ticket(v):
    s = ground(398) + R_(600, 110, 320, 288, "#F6E7C8", 0, OUT) + R_(580, 62, 360, 62, NAVY, 8, OUT) + txt(760, 106, "내일 쓸 전기 예약", 36, 800, "#fff") + R_(640, 156, 240, 120, LB, 4, OUT) + face(760, 222, .7, coat=BLUE) + R_(620, 272, 280, 22, WOOD, 5, OUT) + txt(760, 354, "자리가 모자라요", 36, 800, RED)
    s += "".join(rack2(70 + i * 104, 396, 1, "oh" if i == 3 else "smile") for i in range(4)) + house(508, 396, .8, GRN)
    return svg(410, s + bubble(226, 130, 210, 72, v["bubble"], (210, 196, 176, 258, 262, 196), 36))
def s_suspects(v):
    s = R_(0, 20, W, 320, "#F3F6FA", 12) + "".join(P_(f"M0 {y}H952", "#DDE3EC", 4) for y in (80, 140, 200, 260)) + R_(0, 330, W, 16, "#8A929F", 4)
    s += rack2(130, 330, 1.35, "oh") + tower(370, 330, 236, "#8A929F", 5)[0] + P_("M400 190L440 176M396 214l34 30", RED, 6)
    s += G_(604, 224, 1.05, C_(-46, 6, 38, "#8A929F") + C_(4, -18, 52, "#8A929F") + C_(52, 8, 36, "#8A929F") + R_(-60, 4, 130, 40, "#8A929F", 20) + C_(-12, 2, 5, INK) + C_(20, 2, 5, INK) + P_("M-30 60l-12 26M4 60l-12 26M38 60l-12 26", BLUE, 8)) + R_(752, 190, 150, 140, CU, 6, OUT) + BOLT(828, 262, 1.5) + C_(794, 220, 5, INK) + C_(860, 220, 5, INK)
    for x, t, c in ((130, "데이터센터", RED), (370, "낡은 전력망", INK), (604, "이상기후", INK), (828, "설비 투자", INK)): s += txt(x, 392, t, 36, 800, c)
    return svg(404, s)
def s_twolanes(v):
    s = ground(398)
    for i, (t, c) in enumerate((("데이터센터 전용", RED), ("집과 가게", BLUE))):
        x = 2 + i * 470; s += R_(x + 200, 246, 230, 152, WOOD, 6, OUT) + R_(x + 190, 232, 250, 20, "#6E573E", 5, OUT) + P_(f"M{x+220} 232V100M{x+410} 232V100", INK, 6) + R_(x + 176, 52, 278, 60, c, 8, OUT) + txt(x + 315, 94, t, 35, 800, "#fff") + R_(x + 270, 160, 96, 72, "#D5DAE2", 6, OUT) + R_(x + 282, 172, 72, 26, NAVY, 3)
    s += rack2(110, 398, 1.25) + txt(317, 332, "최소 85%는", 36, 800, "#fff") + txt(317, 376, "꼭 낸다", 36, 800, "#fff") + house(570, 398, .96, GRN) + txt(787, 332, "남의 몫은", 36, 800, "#fff") + txt(787, 376, "안 낸다", 36, 800, "#fff")
    return svg(410, s)

# ===== 2 석탄발전소
def s_closing(v):
    s = ground(398) + R_(40, 236, 330, 162, "#D5DAE2", 0, OUT) + chimney(110, 236, 1.7, "#C9CED8", False) + chimney(230, 236, 1.7, "#C9CED8", False) + f'<g transform="rotate(-5 205 312)">{R_(90,272,230,84,"#fff",6,OUT)}{txt(205,328,"문 닫음",46,800,RED)}</g>'
    for x, h, c in ((500, NAVY, BLUE), (640, "#4A342A", BLUE)): s += face(x, 270, .98, h, c)
    for x, h, c in ((800, NAVY, "#F0B92E"),): s += face(x, 270, .98, h, c, "sad", YEL)
    s += R_(456, 350, 90, 48, "#E7C887", 4, OUT) + R_(596, 350, 90, 48, "#E7C887", 4, OUT) + txt(570, 206, "93명", 40, 800, BLUE) + txt(900, 300, "83명", 40, 800, RED)
    return svg(410, s + bubble(790, 88, 150, 64, v["bubble"], (770, 148, 790, 158, 812, 148), 36))
def s_bus(v):
    s = R_(0, 300, W, 90, "#8A929F", 10) + "".join(R_(x, 340, 60, 8, "#fff", 3) for x in range(20, 940, 110)) + R_(60, 120, 520, 196, BLUE, 26, OUT) + R_(60, 232, 520, 20, YEL) + "".join(R_(90 + i * 96, 146, 78, 74, LB, 8, OUT) + face(129 + i * 96, 192, .42, ["#4A342A", NAVY][i % 2], [GRN, YEL, RED, "#F9A66C"][i]) + R_(86 + i * 96, 220, 86, 12, BLUE) for i in range(4)) + R_(484, 146, 74, 110, LB, 8, OUT) + "".join(C_(x, 320, 32, INK) + C_(x, 320, 13, "#C9CED8") for x in (160, 470))
    s += P_("M760 300V40", INK, 9)
    for i, t in enumerate(("태안 다른 발전기", "당진", "영흥", "서인천")): s += f'<path d="M640 {36+i*62}H900L926 {62+i*62}L900 {88+i*62}H640Z" fill="{"#fff" if i else YEL}" {OUT}/>' + txt(772, 75 + i * 62, t, 34, 800)
    return svg(394, s + txt(320, 84, "1호기 협력사 사람들", 38, 800, NAVY))
def s_60(v):
    s = ""
    for i in range(60):
        c = RED if i < 23 else YEL if i >= 51 else "#C9CED8"; s += chimney(28 + i % 15 * 64, 78 + i // 15 * 84, .78, c, False)
    for x, c, t in ((4, RED, "2032년까지 23기"), (384, YEL, "비상용 최대 9기"), (736, "#C9CED8", "그 밖")): s += R_(x, 356, 32, 32, c, 6) + txt(x + 44, 386, t, 36, 800, INK, "start")
    return head(v) + svg(400, s)
def s_93(v):
    s = ""; p = SH["person"][2]
    for x0, n, c, a, cols in ((0, 93, BLUE, "석탄 93명", 16), (620, 35, RED, "LNG 35명", 9)):
        s += txt(x0 + (290 if x0 == 0 else 166), 44, a, 46, 800, c) + "".join(G_(x0 + 4 + i % cols * 36.5, 66 + i // cols * 54, .46, p(c)) for i in range(n))
    return head(v) + svg(392, s + arr(592, 200, 616, 200, INK, 9))
def s_deal(v):
    s = ground(398) + f'<g transform="rotate(-3 330 210)">{R_(150,30,360,350,"#fff",8,OUT)}{txt(330,88,"업무협약서",42,800)}{P_("M180 108H480",INK,4)}' + "".join(txt(182, 166 + i * 58, t, 34, 700, INK, "start") + (P_(f"M440 {156+i*58}l9 12l18 -26", GRN, 8) if ok else P_(f"M440 {140+i*58}l24 24M464 {140+i*58}l-24 24", RED, 8)) for i, (t, ok) in enumerate((("고용현황 파악", 1), ("직무 전환 계획", 1), ("고용승계", 0), ("고용유지", 0)))) + '</g>'
    s += face(770, 268, 1.02, coat="#F0B92E", hat=YEL, mood="flat") + C_(600, 290, 54, LB, f'stroke="{INK}" stroke-width="11" fill-opacity=".5"') + P_("M640 330L700 372", INK, 17)
    return svg(410, s + bubble(760, 100, 176, 72, v["bubble"], (750, 168, 770, 208, 796, 166), 36))

# ===== 3 단선 검출
def s_broken(v):
    s = R_(0, 0, W, 412, LB) + R_(0, 356, W, 56, "#B5D8BF") + "".join(f'<path d="M{x-46} 360L{x} {360-h}L{x+46} 360Z" fill="{GRN}"/>' for x, h in ((70, 120), (150, 90), (620, 100), (900, 130))) + pole(300, 360) + pole(800, 360) + P_("M250 128Q525 176 750 128M300 124Q550 170 800 124", INK, 5) + P_("M350 128Q440 160 470 344", INK, 6) + P_("M850 128Q760 190 742 250", INK, 6)
    s += "".join(P_(d, RED, 7) for d in ("M492 322l34 -22M500 350h40M462 308l-12 -36")) if False else "".join(P_(d, RED, 7) for d in ("M492 322l34 -22", "M500 348h40", "M452 312l-26 -28")) + BOLT(520, 270, .9)
    s += R_(250, 226, 100, 84, "#fff", 8, OUT) + C_(300, 252, 15, RED) + P_("M270 288H330", "#8A929F", 7)
    return svg(412, clip(412, s, "bk") + bubble(176, 74, 158, 58, v["bubble"], (214, 124, 262, 220, 252, 120), 36))
def s_quiet(v):
    s = ""
    for i, (t, a, c, b) in enumerate((("합선", 78, RED, "크게 튀어서 바로 안다"), ("끊어진 전선", 15, BLUE, "조금만 변해서 놓치기 쉽다"))):
        y = i * 196; s += R_(0, y, W, 184, PINK if i == 0 else "#EAF2FB", 18) + txt(24, y + 50, t, 42, 800, c, "start") + txt(24, y + 160, b, 33, 600, INK, "start") + P_(f"M470 {y+36}H930", GRAY, 5, x_='stroke-dasharray="12 10"') + txt(930, y + 26, "알람 선", 26, 700, GRAY, "end")
        s += P_(f"M470 {y+110}q14 -12 28 0t28 0t28 0t28 0L600 {y+110-a}L622 {y+110+a*.6}L644 {y+110-a*.9}L666 {y+110+a*.5}L688 {y+110}q14 -12 28 0t28 0t28 0t28 0t28 0t28 0t28 0", c, 7)
    return svg(384, s)
def s_three3(v):
    s = ""
    for i, (t, hs, c) in enumerate((("평소", (150, 150, 150), BLUE), ("전선이 끊어지면", (168, 60, 150), RED))):
        x = 2 + i * 482; s += R_(x, 2, 466, 366, "#EAF2FB" if i == 0 else PINK, 20) + txt(x + 233, 54, t, 42, 800, c) + P_(f"M{x+50} 292H{x+416}", INK, 6) + "".join(R_(x + 84 + j * 112, 288 - h, 76, h, c if (i == 0 or j != 1) else "#fff", 6, OUT if (i == 0 or j != 1) else f'stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"') for j, h in enumerate(hs)) + txt(x + 233, 342, "세 가닥이 고르다" if i == 0 else "균형이 깨진다", 38, 800)
    return svg(372, s)
def s_gifts(v):
    s = "".join(G_(x, 20, 1, R_(0, 40, 130, 100, [RED, BLUE, GRN, "#9CC3EC", "#F9A66C"][i], 8, OUT) + R_(54, 40, 22, 100, YEL) + P_("M65 40Q20 -10 24 24Q30 42 65 40Q110 42 106 24Q104 -10 65 40", YEL, 9) + txt(65, 176, "등록" if i < 3 else "출원", 32, 700, GRAY)) for i, x in enumerate((70, 242, 414, 586, 758))) + arr(476, 222, 476, 266, RED, 10)
    s += "".join(R_(22 + i * 156, 296, 128, 92, "#F3F6FA", 6, OUT) + "".join(R_(36 + i * 156 + j * 36, 312, 24, 22, YEL, 3, f'stroke="{INK}" stroke-width="3"') for j in range(3)) + txt(86 + i * 156, 376, "중소기업", 25, 700) for i in range(6))
    return head(v) + svg(394, s)
def s_forest(v):
    s = R_(0, 0, W, 392, LB) + f'<path d="M0 300L180 110L330 260L520 70L720 270L850 160L952 250V392H0Z" fill="#8AC29F"/>' + "".join(f'<path d="M{x-30} {y}L{x} {y-76}L{x+30} {y}Z" fill="{GRN}"/>' + R_(x - 5, y, 10, 16, WOOD) for x, y in ((60, 330), (130, 350), (214, 322), (650, 330), (724, 352), (800, 326), (888, 350))) + pole(320, 380, 190) + pole(560, 380, 190) + P_("M270 198Q440 236 510 198M370 198Q480 232 610 198", INK, 4)
    s += f'<path d="M380 352Q380 300 440 288Q500 300 500 352V362H380Z" fill="{BLUE}" {OUT}/>' + C_(440, 326, 20, "#fff", OUT) + C_(440, 326, 8, INK) + txt(440, 120, "산불 특별 감시지역", 42, 800, NAVY)
    return svg(392, clip(392, s, "fr"))

# ===== 4 서해안 해저케이블 입찰
def s_swim(v):
    s = R_(0, 0, W, 412, LB) + R_(0, 190, W, 222, "#5593D2") + "".join(P_(f"M0 {y}H952", "#fff", 9, x_='stroke-dasharray="26 20"') for y in (236, 344)) + R_(0, 176, W, 20, "#D5DAE2")
    for x, c, t, h in ((250, GRN, "LS전선", NAVY), (700, RED, "대한전선", "#4A342A")): s += R_(x - 84, 150, 168, 40, "#fff", 6, OUT) + txt(x, 182, t, 34, 800, c) + face(x, 46, .8, h, c) + R_(x - 34, 36, 68, 22, NAVY, 11) + C_(x - 14, 47, 8, LB) + C_(x + 14, 47, 8, LB)
    s += P_("M60 386Q260 358 476 386T892 380", YEL, 17) + P_("M60 386Q260 358 476 386T892 380", "#F0B92E", 5, x_='stroke-dasharray="14 12"') + txt(476, 310, "1조2000억원", 58, 800, "#fff")
    return svg(412, clip(412, s, "sw") + bubble(476, 92, 104, 46, v["bubble"], (454, 132, 476, 168, 500, 132), 38))
def s_shirts(v):
    s = P_("M20 60Q476 130 932 60", INK, 8) + R_(8, 40, 16, 330, WOOD, 4, OUT) + R_(928, 40, 16, 330, WOOD, 4, OUT)
    for i, (a, b, c) in enumerate(v["items"]):
        x = 62 + i * 288; y = 92 + (12 if i == 1 else 0); s += f'<path d="M{x+60} {y}H{x+194}L{x+254} {y+46}L{x+222} {y+92}L{x+198} {y+76}V{y+236}H{x+56}V{y+76}L{x+32} {y+92}L{x} {y+46}Z" fill="{c}" {OUT} stroke-linejoin="round"/>' + P_(f"M{x+98} {y}Q{x+127} {y+34} {x+156} {y}", INK, 4) + R_(x + 66, y - 16, 10, 30, YEL, 3, OUT) + R_(x + 178, y - 16, 10, 30, YEL, 3, OUT) + txt(x + 127, y + 134, a, 37, 800, "#fff") + txt(x + 127, y + 184, b, 26, 700, "#fff")
    return svg(374, s)
def s_warranty(v):
    s = ""
    for i, (a, b, n, c) in enumerate(v["items"]):
        y = 6 + i * 184; s += txt(0, y + 36, a, 38, 800, c, "start") + txt(W, y + 36, b, 36, 700, INK, "end") + "".join(R_(j * 95 + 2, y + 58, 88, 92, c if j < n else "#F3F6FA", 8, OUT if j < n else 'stroke="#D5DAE2" stroke-width="4"') + txt(j * 95 + 46, y + 116, f"{j+1}년", 32, 800, "#fff" if j < n else "#C9CED8") for j in range(10))
    return head(v) + svg(350, s)
def s_players(v):
    s = ""
    for i, (t, c, rows, h) in enumerate(v["items"]):
        x = 30 + i * 460; s += f'<g transform="rotate({(-2,2)[i]} {x+216} 200)">{R_(x,8,432,382,c,18,OUT)}{R_(x+16,76,400,298,"#fff",10)}{txt(x+216,58,t,44,800,"#fff")}' + face(x + 86, 148, .76, h, c) + "".join(txt(x + 166, 136 + j * 46, r, 32, 700, INK, "start") for j, r in enumerate(rows[:2])) + "".join(txt(x + 216, 306 + j * 46, r, 33, 700 if j else 800, INK if j else c) for j, r in enumerate(rows[2:])) + '</g>'
    return svg(400, s)
def s_stones(v):
    s = wave(150, "#94BFE9", 392) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="112" ry="40" fill="#8A929F" {OUT}/><ellipse cx="{x}" cy="{y-10}" rx="100" ry="30" fill="#AEB7C5"/>' + txt(x, y + 2, t, 32, 800) for x, y, t in ((150, 300, "첫 사업"), (420, 250, "다음 서해안"), (700, 200, "세계 바다")))
    s += face(150, 142, .9, hat=YEL, coat=BLUE) + P_("M222 170Q300 90 380 180M356 166L382 184L392 154", RED, 9) + P_("M490 190Q560 80 650 140M624 130L654 142L658 110", RED, 9) + P_("M860 190V60", INK, 7) + f'<path d="M860 60H760L784 88L760 116H860Z" fill="{YEL}" {OUT}/>' + wave(350, "#5593D2", 392)
    return svg(392, clip(392, R_(0, 0, W, 392, LB) + s, "sn"))
VIS |= dict(mailbox=s_mailbox, buffet=s_buffet, ticket=s_ticket, suspects=s_suspects, twolanes=s_twolanes, closing=s_closing, bus=s_bus, c60=s_60, p93=s_93, deal=s_deal, broken=s_broken, quiet=s_quiet, three3=s_three3, gifts=s_gifts, forest=s_forest, swim=s_swim, shirts=s_shirts, warranty=s_warranty, players=s_players, stones=s_stones)

# ===== 5 힘센엔진
def engine(x, y, k=1, mood="smile", arms=True):
    m = dict(smile="M-16 4Q0 20 16 4", flat="M-12 10H12", oh="M-6 8a6 7 0 1 0 12 0a6 7 0 1 0 -12 0")[mood]
    s = R_(-110, -96, 220, 96, GRN, 12, OUT) + "".join(R_(-98 + i * 52, -138, 40, 44, "#8A929F", 6, OUT) + R_(-90 + i * 52, -154, 24, 18, RED, 4, OUT) for i in range(4)) + R_(-124, -14, 248, 20, "#5B6472", 6, OUT) + R_(-50, -84, 100, 62, "#fff", 12, OUT) + C_(-20, -60, 6, INK) + C_(20, -60, 6, INK) + f'<g transform="translate(0 -50)">{P_(m, INK, 5)}</g>'
    if arms: s += P_("M-110 -56Q-168 -50 -160 -104", GRN, 26) + P_("M110 -56Q168 -50 160 -104", GRN, 26) + C_(-160, -114, 19, SKIN, OUT) + C_(160, -114, 19, SKIN, OUT)
    return G_(x, y, k, s)
def s_shipoff(v):
    s = R_(0, 0, W, 412, LB) + wave(300, "#5593D2", 412) + f'<path d="M-20 196H300L256 340H-20Z" fill="{RED}" {OUT}/>' + R_(20, 110, 150, 88, "#fff", 4, OUT) + "".join(C_(x, 152, 15, LB, OUT) for x in (52, 96, 140)) + R_(560, 300, 400, 112, "#C9B79A") + P_("M286 214L590 306", WOOD, 17) + "".join(rack2(x, 304, 1.12) for x in (760, 872)) + txt(816, 128, "AI 데이터센터", 36, 800, NAVY)
    return svg(412, clip(412, s, "so") + engine(440, 252, .84) + bubble(470, 62, 170, 50, v["bubble"], (440, 104, 440, 122, 482, 110), 38))
def s_lift(v):
    s = ground(398) + engine(476, 392, 1.35, "flat", False) + P_("M330 318Q262 300 286 196M622 318Q690 300 666 196", GRN, 34) + P_("M120 176H832", "#5B6472", 15) + C_(286, 180, 24, SKIN, OUT) + C_(666, 180, 24, SKIN, OUT) + "".join(R_(x, y, w, h, c, 10, OUT) for x, y, w, h, c in ((70, 86, 48, 180, NAVY), (124, 112, 34, 128, BLUE), (834, 86, 48, 180, NAVY), (794, 112, 34, 128, BLUE)))
    return svg(410, s + txt(476, 96, "22MW", 88, 800, RED))
def s_treadmill(v):
    s = ground(390) + R_(190, 330, 520, 34, "#5B6472", 17, OUT) + "".join(C_(210 + i * 48, 347, 7, "#C9CED8") for i in range(11)) + P_("M690 330L740 150", INK, 15) + R_(700, 104, 128, 76, NAVY, 10, OUT) + txt(764, 154, "7일째", 36, 800, "#7BE0B0") + engine(430, 312, .96, "oh") + P_("M380 318L350 332M480 318L514 330", INK, 14) + "".join(f'<path d="M{x} {y}q-12 18 0 26q12 -8 0 -26Z" fill="#9CC3EC"/>' for x, y in ((250, 150), (226, 200), (620, 160), (640, 210))) + "".join(P_(f"M{x} 250H{x+54}", "#C9CED8", 8) for x in (60, 90))
    return svg(402, s + bubble(200, 74, 160, 56, v["bubble"], (270, 120, 344, 186, 312, 110), 36))
def s_300(v):
    s = "".join(R_(4 + i % 30 * 31.5, 4 + i // 30 * 30, 25, 24, RED if i == 0 else BLUE, 4) for i in range(300)) + R_(4, 324, 32, 32, RED, 5) + txt(48, 354, "2001년 4대", 40, 800, RED, "start") + R_(440, 324, 32, 32, BLUE, 5) + txt(484, 354, "지금 한 해 1200여 대", 40, 800, BLUE, "start")
    return head(v) + svg(368, s)
def s_gold(v):
    s = ground(338)
    for i, (n, val, l, c) in enumerate(v["items"]):
        m = val / 1000; full = math.ceil(m)
        for j in range(full):
            q = min(1, m - j); x = 62 + i * 470 + (j % 3) * 112 + (j // 3 % 2) * 0; y = 336 - (j // 3) * 56; s += f'<g opacity="{1 if q > .9 else .45}"><path d="M{x+12} {y-50}H{x+92}L{x+104} {y}H{x}Z" fill="{YEL}" {OUT} stroke-linejoin="round"/>' + txt(x + 52, y - 14, "1천억", 27, 800, WOOD) + '</g>'
        s += txt(62 + i * 470 + 164, 336 - math.ceil(full / 3) * 56 - 20, l, 46, 800, c) + txt(62 + i * 470 + 164, 388, n, 36, 700)
    return head(v) + svg(402, s)

# ===== 6 두산퓨얼셀
def s_fuelcell(v):
    s = ground(398) + R_(330, 170, 290, 228, "#fff", 14, OUT) + R_(330, 170, 290, 52, BLUE, 14, OUT) + txt(475, 208, "연료전지", 38, 800, "#fff") + C_(428, 290, 8, INK) + C_(522, 290, 8, INK) + P_("M446 316Q475 342 504 316", INK, 6)
    s += C_(110, 190, 52, "#9CC3EC", OUT) + txt(110, 204, "수소", 36, 800) + C_(110, 330, 52, "#CFE6D4", OUT) + txt(110, 344, "산소", 36, 800) + arr(176, 196, 316, 246, BLUE) + arr(176, 328, 316, 316, GRN) + arr(634, 246, 744, 196, RED) + arr(634, 316, 744, 330, BLUE) + C_(812, 186, 56, YEL, OUT) + BOLT(812, 192, 1.4) + f'<path d="M812 280q-38 52 0 78q38 -26 0 -78Z" fill="{BLUE}" {OUT}/>' + txt(906, 200, "전기", 36, 800) + txt(896, 340, "물", 36, 800)
    return svg(410, s + bubble(476, 76, 196, 60, v["bubble"], (456, 130, 474, 166, 502, 130), 38))
def s_luggage(v):
    s = ground(338)
    xs = (30, 440, 760)
    for (n, val, l, c), x in zip(v["items"], xs):
        k = math.sqrt(val / 5014); w, h = 300 * k, 220 * k; y = 330 - h; s += P_(f"M{x+w*.36} {y}V{y-34*k}H{x+w*.64}V{y}", INK, 9) + R_(x, y, w, h, c, 16, OUT) + P_(f"M{x+w*.16} {y}V{y+h}M{x+w*.84} {y}V{y+h}", "#fff", 5, x_='opacity=".6"') + txt(x + w / 2, y + h / 2 + 14, l, max(30, 46 * k), 800, "#fff") + txt(x + w / 2, 386, n, 34, 700)
    return head(v) + svg(400, s)
def s_stack(v):
    s = R_(0, 2, 464, 366, "#EAF2FB", 18) + R_(488, 2, 464, 366, PINK, 18) + txt(232, 54, "미국에는 완성품", 40, 800, BLUE) + txt(720, 54, "독일에는 핵심 부품", 40, 800, RED)
    s += R_(122, 100, 220, 200, "#fff", 12, OUT) + R_(122, 100, 220, 46, BLUE, 12, OUT) + BOLT(232, 228, 1.7) + txt(232, 346, "발전 설비 통째로", 34, 700) + "".join(f'<path d="M600 {272-j*26}L720 {300-j*26}L840 {272-j*26}L720 {244-j*26}Z" fill="{[CU,"#fff"][j%2]}" {OUT} stroke-linejoin="round"/>' for j in range(7)) + txt(720, 346, "전기를 만드는 층(스택)", 34, 700)
    return svg(372, s)
def s_piggy(v):
    def pig(x, y, k, c): return G_(x, y, k, f'<ellipse cx="0" cy="0" rx="120" ry="84" fill="{c}" {OUT}/>' + "".join(R_(d, 62, 26, 44, c, 6, OUT) for d in (-70, 44)) + f'<path d="M58 -76L96 -112L104 -56Z" fill="{c}" {OUT}/><ellipse cx="116" cy="8" rx="26" ry="32" fill="#F7B5B0" {OUT}/>' + C_(110, 8, 4, INK) + C_(124, 8, 4, INK) + C_(72, -18, 7, INK) + R_(-34, -86, 62, 11, INK, 5))
    s = ground(330)
    for i, (n, l, c, holes) in enumerate(v["items"]):
        x = 220 + i * 480; s += pig(x, 222, 1, "#F9C9C5") + "".join(P_(f"M{x-40+h*34} 262l10 20l-12 12l12 20", INK, 6) + C_(x - 36 + h * 34, 322 - (h % 2) * 8, 16, YEL, OUT) for h in range(holes)) + txt(x, 62, l, 46, 800, c) + txt(x, 104, "영업손실", 32, 600, GRAY) + txt(x, 380, n, 36, 700)
    return head(v) + svg(394, s)
def s_rope(v):
    s = R_(0, 0, W, 400, LB) + f'<path d="M0 220H190V400H0Z" fill="#8AC29F" {OUT}/><path d="M762 220H952V400H762Z" fill="#8AC29F" {OUT}/>' + P_("M180 222Q476 262 772 222", INK, 7) + txt(95, 300, "주문", 46, 800, "#fff") + txt(857, 300, "이익", 46, 800, "#fff") + R_(420, 138, 104, 104, "#fff", 12, OUT) + R_(420, 138, 104, 26, BLUE, 10, OUT) + C_(454, 192, 6, INK) + C_(490, 192, 6, INK) + P_("M460 212H484", INK, 5) + P_("M300 176L644 196", WOOD, 11)
    s += "".join(R_(x - 62, y, 124, 50, c, 8, OUT) + txt(x, y + 36, t, 32, 800, "#fff") + P_(f"M{x} {y-16 if i else y-12}V{y}", INK, 4) for i, (x, y, t, c) in enumerate(((306, 192, "제조비", RED), (640, 212, "정비", BLUE)))) + P_("M792 220V110", INK, 7) + f'<path d="M792 110H892L868 138L892 166H792Z" fill="{YEL}" {OUT}/>'
    return svg(400, clip(400, s, "rp") + bubble(470, 66, 150, 50, v["bubble"], (452, 112, 468, 132, 492, 112), 36))

# ===== 7 원전 기기
def s_forge(v):
    s = R_(0, 0, W, 412, "#3B3540", 18) + R_(0, 348, W, 64, "#5B4B45") + f'<path d="M40 348V180Q40 120 110 120Q180 120 180 180V348Z" fill="#6E573E" {OUT}/><path d="M70 348V230Q70 190 110 190Q150 190 150 230V348Z" fill="#F9A66C"/><path d="M84 348Q76 280 110 236Q146 284 136 348Z" fill="{RED}"/>'
    s += f'<path d="M400 250H680V286H620L600 348H480L460 286H400Z" fill="#8A929F" {OUT}/>' + f'<path d="M450 250V176Q450 128 540 128Q630 128 630 176V250Z" fill="#F9A66C" {OUT}/>' + P_("M470 180H610M470 214H610", "#fff", 5, x_='opacity=".6"') + "".join(P_(d, YEL, 7) for d in ("M640 140l44 -30", "M656 172h48", "M440 140l-40 -28", "M424 176h-46"))
    s += face(800, 236, 1.05, hat=YEL) + P_("M742 318L690 214", SKIN, 22) + G_(676, 176, 1, f'<g transform="rotate(-38)">{R_(-9,-8,18,110,WOOD,4,OUT)}{R_(-54,-48,108,52,"#C9CED8",8,OUT)}</g>') + txt(540, 394, "경남 창원", 38, 800, "#fff")
    return svg(412, clip(412, s, "fg") + bubble(280, 82, 130, 54, v["bubble"], (370, 110, 440, 140, 384, 84), 40))
def dome(x, y, k, c="#D5DAE2"): return G_(x, y, k, f'<path d="M-50 0V-70Q-50 -120 0 -120Q50 -120 50 -70V0Z" fill="{c}" {OUT}/>' + P_("M-50 -66H50", INK, 4) + BOLT(0, -26, .9))
def s_lego(v):
    s = R_(0, 2, 464, 366, "#F3F6FA", 18) + R_(488, 2, 464, 366, PINK, 18) + txt(232, 52, "큰 원전", 42, 800, GRAY) + txt(720, 52, "작은 원전(SMR)", 42, 800, RED) + dome(232, 306, 1.75) + txt(232, 348, "한 기에 보통 1000MW 넘게", 32, 700)
    brick = lambda x, y, c: R_(x, y, 104, 62, c, 6, OUT) + R_(x + 14, y - 14, 28, 16, c, 4, OUT) + R_(x + 62, y - 14, 28, 16, c, 4, OUT)
    s += brick(560, 240, RED) + brick(668, 240, BLUE) + brick(776, 240, GRN) + brick(614, 176, YEL) + brick(722, 176, "#F9A66C") + G_(0, 0, 1, f'<g transform="rotate(-9 720 106)">{brick(668, 92, "#9CC3EC")}</g>') + txt(720, 348, "한 기에 300MW 이하", 32, 700)
    return svg(372, s)
def s_stamps(v):
    s = ""
    for i, (a, b, d) in enumerate(v["items"]):
        x = 8 + i * 318; s += R_(x, 8, 300, 356, "#fff", 10, OUT) + txt(x + 150, 62, a, 38, 800) + P_(f"M{x+26} 84H{x+274}", "#C9CED8", 5) + dome(x + 150, 192, .76, [LB, "#CFE6D4", "#F7E3B0"][i]) + txt(x + 150, 240, b, 35, 800, BLUE) + f'<g transform="rotate(-12 {x+150} 314)">{R_(x+48,280,204,64,"#fff",10,f"""stroke="{RED}" stroke-width="7" """)}{txt(x+150,326,d+" 허가",33,800,RED)}</g>'
    return svg(370, s)
def s_snails(v):
    snail = lambda x, y, c: G_(x, y, 1, f'<path d="M-62 0Q-70 -18 -46 -20H34Q50 -22 54 -52Q74 -58 78 -38Q80 0 50 0Z" fill="#F0CFA0" {OUT}/>' + C_(-8, -38, 36, c, OUT) + P_("M-8 -38m-18 0a18 18 0 1 1 18 18a9 9 0 1 1 -4 -18", "#fff", 5) + P_("M60 -54L54 -80M70 -54L78 -78", INK, 4) + C_(66, -42, 4, INK))
    s = ""
    for i, (n, m, c) in enumerate(v["items"]):
        y = 104 + i * 122; X = 330 + m * 8; s += txt(0, y - 22, n, 36, 800, INK, "start") + P_(f"M300 {y+4}H{X}", c, 13) + snail(X, y, c) + txt(300, y - 26, f"{m}개월", 38, 800, c, "start")
    return head(v) + svg(364, s)
def s_eight(v):
    s = ground(296) + "".join(dome(66 + i * 117, 294, .98, BLUE if i < 6 else RED) for i in range(8)) + txt(358, 142, "미국형 6기", 42, 800, BLUE) + txt(826, 142, "한국형 2기", 42, 800, RED) + P_("M20 166H698M716 166H932", GRAY, 5) + txt(476, 364, "최대 1200억달러 (약 160조원)", 46, 800, INK) + txt(476, 60, "미국에 짓자는 큰 원전", 38, 700, GRAY)
    return svg(378, s)

# ===== 8 독일 해상풍력
def s_return(v):
    s = ground(398) + R_(560, 236, 360, 162, WOOD, 6, OUT) + R_(540, 218, 400, 24, "#6E573E", 6, OUT) + R_(580, 60, 320, 62, NAVY, 8, OUT) + txt(740, 104, "반납 창구", 40, 800, "#fff") + P_("M600 122V218M880 122V218", INK, 7) + face(740, 158, .8, "#4A342A", BLUE, "flat") + txt(740, 336, "독일 정부", 40, 800, "#fff")
    s += face(210, 268, 1, coat=GRN, mood="sad") + R_(300, 250, 200, 148, "#E7C887", 6, OUT) + P_("M300 300H500M400 250V300", INK, 4) + mill(400, 250, 1.0) + P_("M268 340L306 330", SKIN, 20) + txt(400, 366, "바다 사업권", 31, 800)
    return svg(410, s + bubble(190, 94, 172, 70, v["bubble"], (176, 160, 200, 204, 234, 158), 38))
def s_auction(v):
    s = R_(0, 0, W, 392, "#F3E3E1", 18) + R_(350, 200, 250, 192, WOOD, 6, OUT) + face(476, 116, .9, NAVY, INK) + G_(604, 190, 1, f'<g transform="rotate(-34)">{R_(-8,-6,16,86,WOOD,4,OUT)}{R_(-40,-38,80,40,"#8A5A3A",6,OUT)}</g>') + txt(476, 290, "바다 네 곳", 40, 800, "#fff") + txt(476, 340, "7GW", 48, 800, YEL)
    for x, t, c, h in ((70, "더!", BLUE, NAVY), (212, "더!!", GRN, "#4A342A"), (716, "더!!", RED, NAVY), (850, "더!", "#F0B92E", "#4A342A")): s += face(x, 300, .82, h, c) + P_(f"M{x+30} 350V200", SKIN, 15) + R_(x - 20, 134, 100, 74, "#fff", 10, OUT) + txt(x + 30, 184, t, 38, 800, c)
    return svg(392, clip(392, s, "au", "#F3E3E1") + txt(476, 46, "모두 126억유로", 40, 800, INK) if False else clip(392, s + R_(20, 20, 300, 62, "#fff", 12, OUT) + txt(170, 64, "모두 126억유로", 38, 800, RED), "au", "#F3E3E1"))
def s_gap(v):
    s = R_(0, 0, W, 392, LB) + "".join(turb(x, 270, h, a) for x, h, a in ((110, 128, 10), (230, 112, 60), (340, 124, 90))) + wave(256, "#5593D2", 392) + P_("M110 300H440Q480 300 486 262", YEL, 13) + G_(490, 236, 1, R_(-26, -30, 52, 46, YEL, 10, OUT) + P_("M-11 -30V-52M11 -30V-52", INK, 8)) + R_(740, 220, 230, 180, "#CFE6D4", 0, OUT) + tower(850, 230, 150, NAVY, 5)[0] + P_("M740 262H690", INK, 11) + R_(630, 236, 62, 56, "#fff", 12, OUT) + C_(650, 264, 5, INK) + C_(672, 264, 5, INK)
    s += txt(230, 52, "2030년쯤 가동 계획", 38, 800, BLUE) + txt(740, 52, "2034년 2월 연결", 38, 800, RED) + txt(566, 196, "4년", 50, 800, RED) + P_("M530 214H610", RED, 7)
    return svg(392, clip(392, s, "gp"))
def s_exit(v):
    s = ground(384) + R_(560, 50, 260, 334, GRN, 8, OUT) + R_(584, 76, 212, 308, "#fff", 4, OUT) + R_(600, 90, 180, 54, GRN, 6) + txt(690, 130, "나가는 문", 34, 800, "#fff") + G_(690, 260, 1.15, C_(10, -60, 18, GRN) + P_("M4 -36L-10 10L24 34L12 74M-10 10L-30 50L-58 52M2 -28L-34 -6M2 -28L40 -4", GRN, 15)) + R_(440, 262, 90, 122, "#5B6472", 8, OUT) + R_(456, 280, 58, 34, NAVY, 4) + txt(485, 306, "위약금", 20, 800, "#7BE0B0") + P_("M530 318H566", RED, 15)
    s += mill(180, 384, 1.5, BLUE) + mill(310, 384, 1.5, BLUE) + txt(250, 62, "바다 여섯 곳, 9.5GW", 42, 800, BLUE) + txt(250, 112, "딱 한 번만", 38, 800, RED)
    return svg(396, s)
def s_shovels(v):
    shv = lambda x, y, c: G_(x, y, 1, R_(-6, -96, 12, 74, WOOD if c != "#D5DAE2" else "#D5DAE2", 3) + P_("M-18 -98H18", WOOD if c != "#D5DAE2" else "#D5DAE2", 9) + f'<path d="M-24 -30H24V-6Q24 26 0 36Q-24 26 -24 -6Z" fill="{c}" {OUT if c!="#D5DAE2" else ""}/>')
    s = "".join(shv(48 + i % 10 * 95, 112 + i // 10 * 150, RED if i < 3 else "#D5DAE2") for i in range(20)) + R_(4, 322, 32, 32, RED, 6) + txt(48, 352, "착공했거나 다 지은 3곳", 38, 800, RED, "start") + R_(560, 322, 32, 32, "#D5DAE2", 6) + txt(604, 352, "아직인 17곳", 38, 800, GRAY, "start")
    return head(v) + svg(366, s)
VIS |= dict(shipoff=s_shipoff, lift=s_lift, treadmill=s_treadmill, c300=s_300, gold=s_gold, fuelcell=s_fuelcell, luggage=s_luggage, stack=s_stack, piggy=s_piggy, rope=s_rope, forge=s_forge, lego=s_lego, stamps=s_stamps, snails=s_snails, eight=s_eight, returns=s_return, auction=s_auction, gap=s_gap, exit=s_exit, shovels=s_shovels)
