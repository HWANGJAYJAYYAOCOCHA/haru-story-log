"""2027-01-01 기사에 맞춰 새로 그린 장면. 다른 날에는 잘 맞을 때만 적당히 쓴다."""
from scenes_1231 import *
from scenes_1231 import BOLT, arr, rack2, batt, box_city, drum
from scenes_1230 import R_, C_, P_, G_, OUT, LB, LG, GRN, WOOD, SKIN, SH, ground, head, sun, face, doc, panel, crate, wave, clip, korea, ACW
from news_art import VIS, bubble, transformer, tower, turb, svg, txt
import math
PINK, CU = "#FFF0EF", "#D9853B"
mill = lambda x, y, k, c=RED: G_(x - 42 * k, y - 150 * k, k, SH["mill"][2](c))
def house(x, y, k=1, c=BLUE, lit=True): return G_(x, y, k, R_(-52, -76, 104, 76, "#fff", 0, OUT) + f'<path d="M-68 -72L0 -130L68 -72Z" fill="{c}" {OUT} stroke-linejoin="round"/>' + R_(-32, -56, 30, 28, YEL if lit else "#5B6472", 2, f'stroke="{INK}" stroke-width="3"') + R_(12, -50, 26, 50, WOOD))
def apt(x, y, w, n, lit=lambda i, j: True, cols=4):
    s = R_(x, y - n * 44 - 20, w, n * 44 + 20, "#F6F7F9", 4, OUT); g = w / cols
    for j in range(n):
        for i in range(cols): s += R_(x + g * i + g * .2, y - n * 44 - 6 + j * 44, g * .6, 28, YEL if lit(i, j) else "#5B6472", 3, f'stroke="{INK}" stroke-width="3"')
    return s

# ===== 1 변전소와 민간
def s_turtle(v):
    s = ground(396) + "".join(P_(f"M{40+i*70} 370H{70+i*70}", "#C9CED8", 7) for i in range(3))
    s += "".join(f'<ellipse cx="{x}" cy="372" rx="30" ry="20" fill="{GRN}" {OUT}/>' + C_(x - 12, 394, 9, INK) + C_(x + 12, 394, 9, INK) for x in (330, 560)) + f'<path d="M640 330Q700 300 716 262Q732 210 784 220Q832 234 820 284Q800 340 690 364Z" fill="{GRN}" {OUT}/>' + C_(790, 258, 7, INK) + P_("M800 286Q784 300 768 292", INK, 5)
    s += f'<path d="M244 366Q250 230 444 226Q640 230 650 366Z" fill="#8AC29F" {OUT}/>' + P_("M330 252L370 366M444 226V366M560 250L520 366M262 310H636", "#5FA37B", 6)
    s += R_(372, 138, 150, 92, "#fff", 4, OUT) + f'<path d="M356 142L447 88L538 142Z" fill="{BLUE}" {OUT}/>' + BOLT(447, 186, 1) + P_("M400 100V60M494 100V60M384 64H416M478 64H510", INK, 6)
    return svg(412, s + bubble(790, 104, 150, 72, v["bubble"], (780, 172, 794, 214, 824, 170), 36))
def s_school(v):
    s = ground(330)
    for i in range(7):
        k = .44 + i * .052; x = 96 + i * 124; c = [YEL, "#F9A66C", GRN, "#9CC3EC", BLUE, NAVY, RED][i]; h = 128 * k
        s += face(x, 330 - h, k, ["#4A342A", NAVY][i % 2], c) + txt(x, 374, f"{i+1}년" if i < 6 else "+2개월", 34, 800, RED if i == 6 else INK)
    s += G_(840, 330 - 128 * .752 - 58, .8, f'<path d="M-56 0L0 -24L56 0L0 24Z" fill="{NAVY}" {OUT}/>' + P_("M44 4V36", YEL, 6)) + R_(20, 24, 590, 76, "#F3F6FA", 14) + txt(315, 75, "변전소 한 곳 짓는 시간 74개월", 38, 800, NAVY)
    return svg(388, s)
def s_relay(v):
    s = R_(0, 232, W, 148, "#E9A58F", 14) + P_("M0 282H952M0 332H952", "#fff", 5) + "".join(P_(f"M{x} 232V380", "#fff", 6) for x in (90, 860))
    for x, c, h, t in ((230, GRN, "#4A342A", "민간"), (640, BLUE, NAVY, "한전")): s += face(x, 150, 1, h, c) + txt(x, 262, t, 36, 800, "#fff") + P_(f"M{x-28} 278L{x-64} 346M{x+20} 278L{x+66} 330L{x+50} 366", INK, 16)
    s += P_("M290 236L404 204", SKIN, 20) + P_("M582 236L508 210", SKIN, 20) + R_(392, 184, 134, 38, YEL, 19, OUT) + txt(459, 212, "송전망", 29, 800) + arr(404, 140, 524, 140, RED) + txt(464, 110, "다 지으면 바로", 34, 800, RED)
    return svg(386, s)
def s_seesaw(v):
    s = ground(384) + f'<path d="M476 262L416 384H536Z" fill="{YEL}" {OUT}/><g transform="rotate(-4 476 256)">{R_(66,246,820,20,WOOD,8,OUT)}' + R_(96, 130, 300, 114, BLUE, 12, OUT) + txt(246, 178, "한전 혼자서는", 36, 800, "#fff") + txt(246, 222, "돈도 사람도 부족", 34, 700, "#fff") + R_(556, 130, 300, 114, RED, 12, OUT) + txt(706, 178, "민간에 맡기면", 36, 800, "#fff") + txt(706, 222, "민영화될까 걱정", 34, 700, "#fff") + '</g>'
    return svg(398, s + txt(476, 56, "전력망은 급한데", 44, 800, INK))
def s_desk(v):
    s = R_(0, 2, W, 286, NAVY, 16) + "".join(R_(x, 28, 272, 170, "#fff", 10) for x in (30, 340, 650)) + txt(166, 82, "서남권 반도체", 34, 700) + txt(166, 152, "6.3GW", 60, 800, BLUE) + txt(476, 82, "AI 데이터센터", 34, 700) + txt(476, 152, "8GW 이상", 54, 800, RED) + tower(786, 190, 150, NAVY, 4)[0] + txt(786 + 0, 190, "", 10)
    s += face(300, 268, .86, "#8A5A3A", GRN) + face(476, 268, .86, "#4A342A", YEL) + face(652, 268, .86, "#8A5A3A", RED) + R_(60, 340, 832, 56, WOOD, 8, OUT) + txt(476, 380, "첨단산업전력공급과", 36, 800, "#fff")
    return svg(400, s)

# ===== 2 아파트 전기료
def s_bill(v):
    s = ground(400) + apt(40, 400, 330, 7, lambda i, j: (i, j) != (2, 3)) + C_(245, 248, 40, "none", f'stroke="{RED}" stroke-width="9"') + P_("M288 252Q380 250 452 290", RED, 6, x_='stroke-dasharray="4 14"')
    s += face(560, 272, 1, mood="sad") + P_("M610 350L680 300", BLUE, 24) + f'<g transform="rotate(7 750 290)">{R_(672,196,170,196,"#fff",6,OUT)}{txt(757,246,"관리비",36,800)}{P_("M694 266H820M694 292H820","#C9CED8",5)}{txt(757,352,"그대로?",40,800,RED)}</g>'
    return svg(412, s + bubble(596, 92, 176, 70, v["bubble"], (560, 160, 560, 206, 612, 160), 38))
def s_baskets(v):
    bk = lambda x, y, w, c: f'<path d="M{x} {y}H{x+w}L{x+w-28} {y+104}H{x+28}Z" fill="{c}" {OUT} stroke-linejoin="round"/>' + P_(f"M{x+16} {y}Q{x+w/2} {y-150} {x+w-16} {y}", INK, 8) + "".join(P_(f"M{x+30+i*(w-60)/4} {y+14}V{y+90}", "#fff", 5, x_='opacity=".55"') for i in range(5))
    lift = lambda x, y: R_(x - 26, y - 70, 52, 70, "#D5DAE2", 4, OUT) + P_(f"M{x} {y-68}V{y-2}M{x-12} {y-42}l6 -10l6 10M{x+2} {y-32}l6 10l6 -10", INK, 4)
    s = R_(0, 2, 464, 366, "#EAF2FB", 18) + R_(488, 2, 464, 366, PINK, 18) + txt(232, 52, "단일계약", 44, 800, BLUE) + txt(720, 52, "종합계약", 44, 800, RED)
    s += house(180, 196, .8) + lift(284, 196) + bk(92, 190, 280, BLUE) + txt(232, 346, "한 가지 요금표로", 36, 700) + house(606, 196, .74) + bk(516, 190, 184, "#9CC3EC") + lift(826, 196) + bk(736, 190, 184, "#F9A66C") + txt(720, 346, "요금표를 따로따로", 36, 700)
    return svg(372, s)
def s_31apt(v):
    s = ""
    for i in range(31):
        x = 8 + i % 11 * 86; y = 96 + i // 11 * 104; c = BLUE if i < 17 else "#C9CED8"; s += R_(x, y - 84, 60, 84, c, 4, OUT) + "".join(R_(x + 10 + a * 24, y - 74 + b * 24, 15, 13, "#fff", 2) for a in range(2) for b in range(3))
    s += R_(4, 334, 34, 34, BLUE, 6) + txt(50, 365, "단일계약이 싼 17곳", 38, 800, BLUE, "start") + R_(500, 334, 34, 34, "#C9CED8", 6) + txt(546, 365, "그렇지 않은 14곳", 38, 800, GRAY, "start")
    return head(v) + svg(378, s)
def s_split2(v):
    s = ground(330); K = 262 / 52600
    for i, (n, a, b, la, lb) in enumerate(v["items"]):
        x = 130 + i * 430; ha, hb = a * K, b * K; s += R_(x, 330 - ha, 270, ha, BLUE, 4, OUT) + R_(x, 330 - ha - hb, 270, hb, RED, 4, OUT) + txt(x + 135, 330 - ha / 2 + 4, "집 안 전기", 34, 700, "#fff") + txt(x + 135, 330 - ha / 2 + 48, la, 40, 800, "#fff")
        s += (txt(x + 135, 330 - ha - hb - 16, f"나눠 내는 돈 {lb}", 34, 800, RED) if hb < 40 else txt(x + 135, 330 - ha - hb / 2 + 13, f"{lb}", 38, 800, "#fff") + txt(x + 135, 330 - ha - hb - 16, "나눠 내는 돈", 34, 800, RED)) + txt(x + 135, 380, n, 36, 700)
    return head(v) + svg(394, s)
def s_twohomes(v):
    s = ground(360) + house(200, 358, 1.5, BLUE, False) + house(752, 358, 1.5, RED) + txt(200, 404, "덜 쓰는 집", 38, 800, BLUE) + txt(752, 404, "많이 쓰는 집", 38, 800, RED) + txt(200, 128, "더 낸다", 46, 800, INK) + txt(752, 128, "덜 낸다", 46, 800, INK) + arr(330, 104, 330, 44, BLUE, 11) + arr(624, 44, 624, 104, RED, 11)
    s += P_("M344 250H608M374 226L344 250L374 274M578 226L608 250L578 274", GRAY, 8) + txt(476, 212, "차이가 약", 34, 700) + txt(476, 320, "1만1000원 줄었다", 36, 800, RED)
    return svg(416, s)

# ===== 3 바레인
def s_desert(v):
    s = sun(840, 66, 40) + f'<path d="M0 250Q160 190 330 244T700 232T952 250V412H0Z" fill="#F1D9A4"/>' + wave(330, "#74AADF", 412) + "".join(f'<path d="M{x} 262V150Q{x+6} 130 {x+12} 150V262Z" fill="#fff" {OUT}/>' + P_(f"M{x+6} 120q-18 -20 4 -34t0 -30", "#AEB7C5", 8) for x in (330, 400)) + R_(300, 196, 270, 96, "#fff", 4, OUT) + R_(300, 196, 270, 28, BLUE) + BOLT(360, 262, .9) + txt(474, 268, "발전소", 38, 800)
    s += P_("M570 268H640V226H716", INK, 20) + P_("M570 268H640V226H716", "#9CC3EC", 12) + P_("M640 226V196M616 196H664", INK, 9) + "".join(f'<path d="M{x} {y}q-15 22 0 32q15 -10 0 -32Z" fill="{BLUE}"/>' for x, y in ((718, 246), (718, 292), (740, 268))) + f'<path d="M676 322H772L758 392H690Z" fill="#DCEBFA" {OUT}/><path d="M681 346H767L758 392H690Z" fill="{BLUE}"/>' + face(140, 250, .86, hat=YEL)
    return svg(412, clip(412, s, "ds") + bubble(150, 92, 142, 66, v["bubble"], (122, 152, 138, 190, 168, 154), 36))
SH["pool"] = (76, 48, lambda c: R_(2, 2, 72, 44, c, 7) + P_("M10 17H66M10 31H66", "#fff", 3, x_='stroke-dasharray="6 6"'))
def s_pools(v):
    s = "".join(G_(4 + i % 11 * 86.4, 4 + i // 11 * 58, 1, SH["pool"][2](BLUE)) for i in range(55)) + txt(476, 346, "하루 약 13만6400㎥", 48, 800, BLUE)
    return head(v) + svg(364, s)
def s_boo(v):
    ic = [P_("M-40 44V-34H34", YEL, 13) + P_("M-40 -34L-16 -56M24 -34V-4", YEL, 8) + R_(0, -4, 48, 36, CU, 4, OUT), G_(0, 34, .8, house(0, 0, .8)) , C_(0, 0, 44, "#fff", OUT) + "".join(f'<rect x="-9" y="-58" width="18" height="24" rx="4" fill="{RED}" transform="rotate({a})"/>' for a in range(0, 360, 45)) + C_(0, 0, 18, RED)]
    s = ""
    for i, (a, b) in enumerate((("짓고", "발전소와 담수시설"), ("갖고", "한전이 주인으로"), ("굴린다", "전기와 물을 판다"))):
        x = 4 + i * 320; s += R_(x, 4, 300, 300, PINK if i == 2 else "#EAF2FB", 20) + G_(x + 150, 110, 1.25, ic[i]) + txt(x + 150, 232, a, 46, 800, RED if i == 2 else BLUE) + txt(x + 150, 280, b, 32, 600)
        if i < 2: s += f'<path d="M{x+296} 132L{x+326} 154L{x+296} 176Z" fill="{INK}"/>'
    return svg(310, s)
def s_switch(v):
    s = ""
    for i, (a, b, on) in enumerate(v["items"]):
        x = 2 + i * 482; c = BLUE if i == 0 else RED; s += R_(x, 2, 466, 340, "#F3F6FA" if i == 0 else PINK, 20) + R_(x + 40, 60, 130, 210, "#fff", 16, OUT) + R_(x + 76, 90, 58, 150, LG, 10, OUT) + R_(x + 76, 90, 58, 74, c, 10, OUT) + txt(x + 105, 138, "켜짐", 25, 800, "#fff") + txt(x + 318, 110, a, 44, 800, c)
        s += txt(x + 318, 172, b[0], 36, 700) + txt(x + 318, 220, b[1], 36, 700) + "".join(BOLT(x + 222 + j * 48, 286, .95, YEL if j < (2, 5)[i] else "#D5DAE2") for j in range(5))
    return svg(346, s)
def s_camel(v):
    s = R_(0, 0, W, 400, "#FBEBC8") + sun(120, 70, 36, "#F0B92E") + f'<path d="M0 320Q240 260 480 310T952 300V400H0Z" fill="#E7B96A"/>'
    cam = f'<path d="M210 330V238Q216 196 262 196Q280 150 318 150Q352 152 360 196H410Q440 196 452 232Q478 210 486 160Q486 124 522 122Q566 124 560 150Q548 166 520 162Q514 250 456 268V330H434V272H236V330Z" fill="#C79052" {OUT} stroke-linejoin="round"/>' + C_(530, 138, 5, INK)
    s += G_(20, 14, 1, cam) + R_(250, 96, 168, 92, WOOD, 8, OUT) + txt(334, 155, "투자비", 42, 800, "#fff") + f'<ellipse cx="800" cy="330" rx="120" ry="26" fill="{BLUE}" {OUT}/>' + "".join(P_(f"M{x} 316V220", WOOD, 13) + P_(f"M{x} 222q-44 -24 -56 12M{x} 222q44 -24 56 12M{x} 222q-10 -44 -44 -36M{x} 222q10 -44 44 -36", GRN, 11) for x in (720, 880)) + txt(800, 130, "전기와 물을 팔아", 34, 800) + txt(800, 172, "20~25년 동안 회수", 34, 800, RED)
    return svg(400, clip(400, s, "cm"))

# ===== 4 미국 진출과 보안
def s_airport(v):
    s = R_(0, 0, W, 412, LB) + R_(0, 318, W, 94, "#C9CED8") + G_(700, 120, 1.15, f'<path d="M-170 0Q-180 -34 -140 -36H110Q170 -34 180 0Q168 30 110 32H-130Z" fill="#fff" {OUT}/><path d="M-150 -34L-182 -96H-146L-104 -36Z" fill="{RED}" {OUT}/><path d="M-20 14L-88 92H-46L56 20Z" fill="#AEB7C5" {OUT}/>' + "".join(C_(x, -8, 9, LB, OUT) for x in range(-90, 110, 34)))
    for x, c, h, t in ((210, RED, NAVY, "남부발전"), (400, BLUE, "#4A342A", "한전KDN")): s += face(x, 262, 1, h, c) + txt(x, 380, t, 29, 800, "#fff")
    for x, c in ((98, YEL), (520, GRN)): s += P_(f"M{x-16} 290V256H{x+16}V290", INK, 7) + R_(x - 42, 290, 84, 100, c, 10, OUT) + C_(x - 24, 396, 9, INK) + C_(x + 24, 396, 9, INK) + BOLT(x, 340, .8)
    return svg(412, clip(412, s, "ap") + bubble(300, 92, 186, 68, v["bubble"], (270, 154, 252, 200, 318, 156), 38))
US = [(-124.7,48.4),(-123,46.2),(-124.2,43),(-124.2,40.3),(-122.4,37.2),(-120.6,34.6),(-117.1,32.5),(-111,31.3),(-106.5,31.8),(-104.5,29.6),(-102.5,29.8),(-99.5,27.5),(-97.2,25.9),(-97.3,28),(-94.7,29.4),(-91,29.2),(-89.4,30.3),(-84.3,30),(-82.7,28),(-81,25.2),(-80.1,26.8),(-81.3,30.7),(-79,33.5),(-75.6,35.3),(-76,37.5),(-74,40.5),(-70,41.8),(-70.7,43.2),(-67,44.8),(-69.2,47.4),(-71.5,45),(-75,45),(-79,43.3),(-82.4,42),(-82.5,45.3),(-84.8,46.2),(-88,48.2),(-95.2,49),(-123,49)]
def s_usmap(v):
    q = lambda lo, la: (116 + (lo + 125) * 12.6, 20 + (49.4 - la) * 15.6); s = P_("M" + "L".join("%.0f %.0f" % q(*p) for p in US) + "Z", "#AEB7C5", 4, "#E9EDF3")
    for lo, la, n, d, c, dx, dy, a in v["items"]:
        x, y = q(lo, la); s += f'<path d="M{x} {y}L{x-20} {y-34}A25 25 0 1 1 {x+20} {y-34}Z" fill="{c}" {OUT}/>' + C_(x, y - 46, 9, "#fff") + txt(x + dx, y + dy, n, 36, 800, c, a) + txt(x + dx, y + dy + 42, d, 31, 600, INK, a)
    return svg(402, s)
def s_castle(v):
    s = ground(396) + R_(330, 170, 300, 226, "#F3F6FA", 0, OUT) + "".join(R_(326 + i * 62, 140, 44, 40, "#F3F6FA", 0, OUT) for i in range(5)) + R_(290, 110, 66, 286, "#E3E7EE", 0, OUT) + R_(604, 110, 66, 286, "#E3E7EE", 0, OUT) + "".join(f'<path d="M{x-12} 110L{x+33} 48L{x+78} 110Z" fill="{BLUE}" {OUT}/>' for x in (290, 604)) + R_(440, 306, 80, 90, WOOD, 6, OUT)
    s += f'<path d="M480 176Q520 196 556 190V238Q550 284 480 304Q410 284 404 238V190Q440 196 480 176Z" fill="{YEL}" {OUT}/>' + BOLT(480, 242, 1.3) + txt(480, 120, "발전소", 40, 800, NAVY)
    bot = lambda x, y, f=1: G_(x, y, f, P_("M0 -44V-62", GRAY, 6) + C_(0, -66, 7, RED) + R_(-46, -44, 92, 72, "#5B6472", 16, OUT) + P_("M-28 -22L-8 -12M28 -22L8 -12", RED, 7) + C_(-16, -4, 6, "#fff") + C_(16, -4, 6, "#fff") + P_("M-16 16H16", "#fff", 5) + R_(-30, 28, 60, 40, "#5B6472", 8, OUT))
    return svg(410, s + bot(90, 320) + bot(200, 320, .8) + bot(780, 320, .8) + bot(884, 320) + "".join(arr(x, y, x2, y, RED, 7) for x, y, x2 in ((110, 200, 250), (846, 200, 710))) + txt(150, 166, "AI 공격", 36, 800, RED) + txt(806, 166, "AI 공격", 36, 800, RED))
def s_threats(v):
    s = R_(0, 0, W, 392, NAVY, 18) + "".join(C_(x, y, 3.5, "#fff") for x, y in ((40, 40), (150, 90), (300, 30), (700, 50), (820, 110), (910, 30))) + tower(476, 372, 320, "#fff", 6)[0] + P_("M300 372H952", "#5B6472", 10)
    s += P_("M90 120H230M90 120V102M230 120V102M64 100H116M204 100H256", "#C9CED8", 8) + R_(126, 112, 68, 40, RED, 12, OUT) + txt(160, 204, "드론", 38, 800, "#fff") + G_(790, 168, .9, face(0, 0, .8, "#111", "#111", "flat") + R_(-42, -12, 84, 22, INK, 6) + C_(-14, 0, 6, "#fff") + C_(14, 0, 6, "#fff")) + txt(790, 314, "무단 침입", 38, 800, "#fff")
    s += R_(92, 236, 136, 76, "#5B6472", 6, OUT) + txt(160, 288, "01101", 36, 800, "#7BE0B0") + R_(72, 312, 176, 14, "#C9CED8", 4) + txt(160, 364, "해킹", 36, 800, "#fff")
    return svg(394, s)
def s_lockbox(v):
    s = ground(384) + R_(330, 150, 292, 234, "#E7C887", 6, OUT) + P_("M330 210H622M476 150V210", INK, 4) + f'<path d="M424 274V254Q424 216 476 216Q528 216 528 254V274" fill="none" stroke="{INK}" stroke-width="14"/>' + R_(404, 268, 144, 100, YEL, 12, OUT) + C_(476, 308, 13, INK) + P_("M476 314V338", INK, 10)
    s += face(150, 252, 1, coat=BLUE) + txt(150, 370, "한전KDN", 28, 800, "#fff") + P_("M214 340L330 300", SKIN, 20) + arr(650, 268, 760, 268, RED, 11) + P_("M800 384V120", INK, 9) + f'<path d="M800 120H936V204H800Z" fill="#fff" {OUT}/>' + "".join(R_(802, 122 + i * 24, 132, 12, RED) for i in range(4)) + R_(802, 122, 56, 46, BLUE) + "".join(C_(814 + i * 16, 134 + j * 18, 3, "#fff") for i in range(3) for j in range(2))
    return svg(398, s + bubble(250, 70, 214, 58, v["bubble"], (190, 122, 166, 188, 236, 126), 38))
VIS |= dict(turtle=s_turtle, school=s_school, relay=s_relay, seesaw=s_seesaw, desk=s_desk, bill=s_bill, baskets=s_baskets, apt31=s_31apt, split2=s_split2, twohomes=s_twohomes, desert=s_desert, pools=s_pools, boo=s_boo, switch=s_switch, camel=s_camel, airport=s_airport, usmap=s_usmap, castle=s_castle, threats=s_threats, lockbox=s_lockbox)

# ===== 5 춘천 AI 데이터센터
def s_footbath(v):
    s = f'<path d="M0 176L180 60L340 170L520 40L720 176L860 90L952 160V230H0Z" fill="#B5D8BF"/>' + wave(214, "#94BFE9", 412)
    for i, x in enumerate((420, 560, 700)): s += P_(f"M{x-22} 250V330M{x+22} 250V330", INK, 15) + rack2(x, 262, 1.02)
    s += wave(292, "#5593D2", 412) + "".join(G_(x, y, 1, f'<path d="M-20 0H20M0 -20V20M-14 -14L14 14M14 -14L-14 14" stroke="#fff" stroke-width="5" stroke-linecap="round"/>') for x, y in ((90, 330), (260, 366), (850, 340), (520, 380))) + txt(840, 260, "소양강", 40, 800, NAVY)
    return svg(412, clip(412, s, "fb") + bubble(186, 92, 170, 70, v["bubble"], (270, 146, 372, 196, 316, 128), 38))
def s_plugs(v):
    s = ""
    for i in range(10):
        x = 8 + i % 5 * 190; y = 8 + i // 5 * 152; c = RED if i < 7 else "#C9CED8"; s += R_(x, y, 172, 134, "#F3F6FA", 12) + rack2(x + 48, y + 122, .8) + R_(x + 100, y + 30, 56, 84, c, 8, OUT) + BOLT(x + 127, y + 74, .8, "#fff")
    s += R_(8, 318, 34, 34, RED, 6) + txt(56, 349, "LS일렉트릭 약 70%", 38, 800, RED, "start") + R_(510, 318, 34, 34, "#C9CED8", 6) + txt(558, 349, "다른 회사", 38, 800, GRAY, "start")
    return head(v) + svg(364, s)
def s_three(v):
    s = ground(300)
    for i, (a, b, st) in enumerate(v["items"]):
        x = 40 + i * 310; dash = f'stroke="{RED if st<2 else INK}" stroke-width="5"' + (' stroke-dasharray="12 10"' if st < 2 else ""); s += R_(x, 90, 240, 210, "#EAF2FB", 6, dash) + "".join(R_(x + 24 + j * 68, 116 + k * 58, 54, 40, NAVY, 4) + C_(x + 40 + j * 68, 136 + k * 58, 5, "#7BE0B0") + C_(x + 58 + j * 68, 136 + k * 58, 5, YEL) for j in range(3) for k in range(2)) + txt(x + 120, 282, "80MW", 42, 800, BLUE) + txt(x + 120, 350, a, 40, 800, RED if i == 0 else INK) + txt(x + 120, 392, b, 32, 600, GRAY)
    return svg(404, s + txt(476, 50, "80MW × 3동 = 240MW", 46, 800, INK))
def s_dam(v):
    s = R_(0, 0, W, 392, LB) + f'<path d="M0 70H420V392H0Z" fill="#74AADF"/><path d="M0 210H420V392H0Z" fill="#3F7DC4"/><path d="M420 40H470L540 392H420Z" fill="#AEB7C5" {OUT}/>' + P_("M180 320H600V250H660", INK, 24) + P_("M180 320H600V250H660", "#DCEBFA", 14) + txt(200, 130, "겉물", 36, 700, "#fff") + txt(200, 270, "깊은 물 평균 9.5도", 38, 800, "#fff")
    s += "".join(rack2(714 + i * 92, 300, .96) for i in range(3)) + R_(660, 300, 292, 92, "#CFE6D4") + txt(806, 356, "데이터센터", 38, 800, NAVY) + arr(330, 320, 400, 320, RED, 8) + txt(800, 74, "냉방 전력", 36, 700) + txt(800, 130, "약 64% 감소", 48, 800, RED)
    return svg(392, clip(392, s, "dm"))
def s_pue(v):
    s = ""
    for i, (n, val, c) in enumerate(v["items"]):
        y = 14 + i * 176; k = 440; s += txt(0, y + 34, n, 38, 700, INK, "start") + txt(W, y + 36, f"PUE {val:.2f}", 50, 800, c, "end") + R_(0, y + 56, k, 84, BLUE, 8, OUT) + txt(k / 2, y + 110, "컴퓨터가 쓰는 전기 1", 36, 800, "#fff") + R_(k, y + 56, k * (val - 1), 84, c, 8, OUT) + (txt(k + k * (val - 1) / 2, y + 110, "냉방 등 0.76", 36, 800, "#fff") if val > 1.5 else txt(k + k * (val - 1) + 18, y + 110, "냉방 등 0.2", 36, 800, c, "start"))
    return svg(344, s)

# ===== 6 구리 관세
coil = lambda x, y, k=1: G_(x, y, k, "".join(f'<ellipse cx="0" cy="{-j*15}" rx="56" ry="19" fill="{CU}" stroke="#8F4F1C" stroke-width="4"/>' for j in range(4)) + '<ellipse cx="0" cy="-45" rx="24" ry="8" fill="#8F4F1C"/>')
def s_toll(v):
    s = R_(0, 330, W, 82, "#8A929F") + "".join(R_(x, 368, 60, 8, "#fff", 3) for x in range(16, 950, 110)) + R_(560, 60, 360, 62, NAVY, 8, OUT) + txt(740, 104, "미국 관세소", 40, 800, "#fff") + R_(590, 122, 26, 210, "#5B6472") + R_(850, 122, 26, 210, "#5B6472") + R_(650, 180, 120, 152, "#fff", 4, OUT) + face(710, 230, .6, coat=BLUE, mood="flat", hat=NAVY) + R_(644, 290, 132, 42, BLUE, 0, OUT)
    s += P_("M600 268L470 208", "#fff", 20) + P_("M600 268L470 208", RED, 20, x_='stroke-dasharray="28 28"') + C_(602, 268, 17, INK) + R_(780, 190, 130, 84, RED, 10, OUT) + txt(845, 248, "15%", 50, 800, "#fff")
    s += R_(60, 262, 270, 70, "#9CC3EC", 6, OUT) + f'<path d="M330 332V214H398L436 272V332Z" fill="{RED}" {OUT}/><path d="M346 230H390L416 272H346Z" fill="{LB}" {OUT}/>' + C_(122, 338, 27, INK) + C_(268, 338, 27, INK) + C_(386, 338, 27, INK) + coil(126, 256) + coil(252, 256)
    return svg(412, clip(412, s, "tl") + bubble(250, 84, 190, 66, v["bubble"], (330, 138, 372, 210, 376, 128), 38))
def s_jump(v):
    s = ground(360)
    for i, (n, val, l, c) in enumerate(v["items"]):
        x = 236 + i * 480; h = val * 11.2; y = 300 - h; s += coil(x, 336, 1.2) + P_(f"M{x-80} 330V{y+40}M{x+80} 330V{y+40}", "#C9CED8", 6, x_='stroke-dasharray="14 14"') + C_(x, y, 56, CU, 'stroke="#8F4F1C" stroke-width="5"') + C_(x, y, 42, "none", 'stroke="#fff" stroke-width="4"') + txt(x, y + 15, "Cu", 42, 800, "#fff") + txt(x + 166, y + 16, f"+{val}%", 50, 800, c) + txt(x, 404, n, 36, 700)
    return head(v) + svg(416, s)
def s_magnet(v):
    s = R_(0, 0, W, 392, "#F3F6FA", 18) + f'<path d="M700 74H800A108 108 0 0 1 800 290H700V226H800A44 44 0 0 0 800 138H700Z" fill="{RED}" {OUT}/>' + R_(700, 74, 44, 64, "#fff", 0, OUT) + R_(700, 226, 44, 64, "#fff", 0, OUT) + txt(810, 344, "미국", 46, 800, RED)
    s += "".join(coil(x, y, k) for x, y, k in ((620, 150, .7), (600, 272, .7), (490, 180, .62), (470, 290, .62), (360, 220, .54))) + "".join(P_(f"M{x-70} {y}H{x-36}", "#AEB7C5", 7) for x, y in ((470, 166), (450, 276), (340, 206)))
    s += "".join(R_(40, y, 200, 12, WOOD, 3) for y in (150, 224, 298)) + P_("M46 90V330M234 90V330", WOOD, 9) + txt(140, 130, "텅", 40, 800, GRAY) + txt(140, 372, "다른 나라", 38, 800)
    return svg(396, s)
def s_wirecut(v):
    a = .64 * 2 * math.pi; cx, cy, r = 220, 186, 164; s = C_(cx, cy, r + 14, INK) + C_(cx, cy, r, "#9CC3EC") + f'<path d="M{cx} {cy}V{cy-r}A{r} {r} 0 1 1 {cx+r*math.sin(a):.1f} {cy-r*math.cos(a):.1f}Z" fill="{CU}"/>' + C_(cx, cy, 72, "#fff", OUT) + txt(cx, cy + 20, "64%", 54, 800, "#B4601F")
    s += R_(440, 36, 34, 34, CU, 6) + txt(490, 68, "주요 원재료 2조9003억원", 38, 800, "#B4601F", "start") + R_(440, 100, 34, 34, "#9CC3EC", 6) + txt(490, 132, "그 밖의 1조6229억원", 38, 800, INK, "start")
    s += f'<path d="M440 226H760L800 190V302L760 338H440Z" fill="none"/>' + R_(440, 210, 380, 120, NAVY, 60) + C_(820, 270, 60, "#D5DAE2", OUT) + "".join(C_(820 + 30 * math.cos(t), 270 + 30 * math.sin(t), 14, CU, 'stroke="#8F4F1C" stroke-width="3"') for t in [j * math.pi / 3 for j in range(6)]) + C_(820, 270, 14, CU, 'stroke="#8F4F1C" stroke-width="3"') + txt(610, 284, "전선 속은 구리", 40, 800, "#fff")
    return svg(376, s)
def s_stock(v):
    s = ground(330); u = .1216 * 10
    for i, (n, val, l, c) in enumerate(v["items"]):
        x = 60 + i * 450; m = val / .2; k = 0
        for j in range(math.ceil(m)):
            q = min(1, m - j); cx = x + 46 + j % 4 * 92; cy = 318 - j // 4 * 82; s += f'<g opacity="{1 if q>.9 else .45}">{coil(cx, cy, .74)}</g>'
        s += txt(x + 184, 330 - math.ceil(math.ceil(m) / 4) * 82 - 22, l, 46, 800, c) + txt(x + 184, 380, n, 36, 700)
    return head(v) + svg(394, s)

# ===== 7 변압기 2막
def s_stage(v):
    s = R_(0, 0, W, 412, "#3A2A33", 18) + f'<path d="M330 0L230 360H722L622 0Z" fill="{YEL}" opacity=".35"/>' + R_(0, 344, W, 68, WOOD) + "".join(transformer(x, 356, k) for x, k in ((220, .46), (566, .46))) + transformer(376, 372, .66)
    s += "".join(f'<path d="M{a} 0H{b}Q{(a+b)/2+d} 200 {b-d*1.2} 366H{a}Z" fill="{RED}" {OUT}/>' for a, b, d in ((0, 190, 40),)) + f'<path d="M952 0H762Q817 200 810 366H952Z" fill="{RED}" {OUT}/>' + "".join(P_(f"M{x} 10V350", "#B5241F", 6) for x in (50, 100, 860, 910)) + "".join(f'<path d="M{i*119} 0H{(i+1)*119}Q{i*119+59} 84 {i*119} 0Z" fill="#C92C27" {OUT}/>' for i in range(8))
    return svg(412, f'<defs><clipPath id="sg"><rect width="{W}" height="412" rx="18"/></clipPath></defs><g clip-path="url(#sg)">{s}</g>' + bubble(476, 112, 150, 56, v["bubble"], (450, 162, 476, 196, 502, 162), 40))
def s_horses(v):
    def horse(x, y, k, c): return G_(x, y, k, f'<path d="M0 0V-64Q0 -100 40 -100H130Q150 -102 160 -130L176 -172L190 -152Q226 -150 236 -118L214 -104Q196 -112 190 -96Q182 -66 170 -56V0H148V-44H26V0Z" fill="{c}" {OUT} stroke-linejoin="round"/><path d="M0 -84Q-30 -70 -26 -30" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' + C_(200, -130, 5, INK))
    s = ""
    for i, (n, a, b) in enumerate(v["items"]):
        y = i * 196; s += R_(0, y, W, 184, "#F3F6FA" if i == 0 else PINK, 16) + txt(22, y + 46, n, 36, 800, GRAY if i == 0 else RED, "start") + P_(f"M20 {y+164}H932", "#C9B79A", 8) + R_(40, y + 78, 170, 66, WOOD, 6, OUT) + C_(80, y + 150, 17, INK) + C_(170, y + 150, 17, INK) + txt(125, y + 122, "수출", 32, 800, "#fff")
        ka, kb = .42 + a / 90, .42 + b / 90; xa, xb = 270, 560; s += P_(f"M210 {y+110}H{xa}", INK, 5) + horse(xa, y + 160, ka * .82, BLUE) + horse(xb, y + 160, kb * .82, RED) + txt(xa + 196 * ka + 14, y + 74, f"값 +{a}%", 31, 800, BLUE, "start") + txt(930, y + 136, f"물량 +{b}%", 36, 800, RED, "end")
    return head(v) + svg(384, s)
def s_short(v):
    s = "".join((transformer(14 + i % 10 * 95, 146 + i // 10 * 142, .24) if i < 17 else R_(10 + i % 10 * 95, 62 + i // 10 * 142, 80, 86, "#fff", 8, f'stroke="{RED}" stroke-width="5" stroke-dasharray="10 9"') + txt(50 + i % 10 * 95, 120 + i // 10 * 142, "?", 44, 800, RED)) for i in range(20))
    return head(v) + svg(312, s)
def s_pots(v):
    s = ground(330)
    for i, (n, a, b, h1, h2, c) in enumerate(v["items"]):
        x = 160 + i * 316; s += P_(f"M{x} 262V{262-h2}", GRN, 12) + "".join(f'<path d="M{x} {y}q{d*22} -34 {d*62} -22q-14 34 -{"" if d>0 else "-"}0 22z" fill="{GRN}"/>' if False else f'<ellipse cx="{x+d*34}" cy="{y}" rx="32" ry="14" fill="{GRN}" transform="rotate({-d*24} {x+d*34} {y})"/>' for y, d in ((238, 1), (206, -1), (174, 1)) if y > 262 - h2 + 20) + transformer(x - 44, 262 - h2 + 8, .27) + f'<path d="M{x-62} 262H{x+62}L{x+46} 330H{x-46}Z" fill="{CU}" {OUT}/>' + txt(x, 378, n, 36, 800, c) + txt(x, 420, a, 30, 600, GRAY) + txt(x, 462, b, 31, 800, INK)
    return svg(474, s)
def s_full(v):
    s = ground(396) + R_(330, 90, 400, 306, "#F6E7C8", 0, OUT) + R_(310, 50, 440, 62, NAVY, 8, OUT) + txt(530, 94, "변압기 공장", 40, 800, "#fff") + R_(360, 140, 150, 110, LB, 4, OUT) + transformer(388, 246, .28) + R_(560, 140, 130, 256, WOOD, 4, OUT) + G_(625, 226, 1, f'<g transform="rotate(-5)">{R_(-58,-42,116,84,"#fff",6,OUT)}{txt(0,14,"만석",42,800,RED)}</g>')
    for i, x in enumerate((90, 200)): s += face(x, 292, .8, ["#4A342A", NAVY][i], [GRN, YEL][i], "sad") + doc(x + 20, 306, .7)
    return svg(408, s + face(840, 272, .96, hat=YEL, mood="flat") + bubble(830, 112, 120, 68, v["bubble"], (820, 178, 838, 204, 858, 174), 34))

# ===== 8 제주 한동평대
def s_haenyeo(v):
    s = R_(0, 0, W, 412, LB) + f'<path d="M0 214Q130 120 250 150T470 214Z" fill="#B5D8BF"/>' + "".join(turb(150 + i * 78, 222 + (i % 2) * 20, 92, i * 17) for i in range(11)) + wave(206 + 24, "#74AADF", 412)
    for x, c in ((210, INK), (400, "#2B3A55")): s += face(x, 282, .92, "#111", c) + f'<path d="M{x-50} 284Q{x-54} 226 {x} 224Q{x+54} 226 {x+50} 284Q{x+40} 252 {x} 252Q{x-40} 252 {x-50} 284Z" fill="#111"/>' + R_(x - 36, 268, 72, 30, LB, 14, OUT) + C_(x - 15, 284, 5, INK) + C_(x + 15, 284, 5, INK)
    s += C_(620, 330, 40, "#F9A66C", OUT) + P_("M584 350Q620 412 660 350", WOOD, 7) + wave(350, "#3F7DC4", 412)
    return svg(412, clip(412, s, "hn") + bubble(560, 48, 176, 42, v["bubble"], (470, 80, 440, 226, 516, 88), 36))
def s_olle(v):
    s = R_(0, 0, W, 330, "#CFE6D4", 18) + P_("M70 270C250 270 240 120 420 130S600 260 760 200L880 120", "#F3DFB4", 46) + P_("M70 270C250 270 240 120 420 130S600 260 760 200L880 120", "#fff", 5, x_='stroke-dasharray="14 16"') + "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="12" fill="#5B6472" {OUT}/>' for x, y in ((150, 190), (180, 176), (212, 164), (520, 106), (552, 116), (584, 128)))
    s += P_("M70 250V150", INK, 7) + f'<path d="M70 150H200V206H70Z" fill="{BLUE}" {OUT}/>' + txt(135, 190, "출발", 34, 800, "#fff") + P_("M880 110V16", INK, 7) + f'<path d="M880 16H760V72H880Z" fill="{RED}" {OUT}/>' + txt(820, 56, "도착", 34, 800, "#fff") + txt(206, 316, "2026년 12월 22일", 36, 800, BLUE) + txt(790, 272, "2031년 4월 30일", 36, 800, RED) + txt(420, 226, "6195억원", 54, 800, INK)
    return svg(334, s)
def s_third(v):
    s = ""
    for i, (a, ok) in enumerate((("첫 번째", 0), ("두 번째", 0), ("세 번째", 1))):
        x = 6 + i * 320; s += f'<g transform="rotate({(-2, 1.5, 0)[i]} {x+150} 180)">{R_(x,20,296,300,"#fff" if not ok else PINK,12,OUT)}{txt(x+148,80,a,42,800,RED if ok else GRAY)}{P_(f"M{x+30} 104H{x+266}","#C9CED8",5)}' + (P_(f"M{x+96} 150L{x+200} 254M{x+200} 150L{x+96} 254", "#8A929F", 20) if not ok else C_(x + 148, 186, 54, "none", f'stroke="{RED}" stroke-width="18"')) + txt(x + 148, 304, "탈락" if not ok else "선정", 38, 800, RED if ok else GRAY) + '</g>'
    return head(v) + svg(334, s)
def s_puzzle(v):
    pc = lambda x, y, c, d: f'<path d="M{x} {y}H{x+30}q-8 -20 10 -20t10 20H{x+80}V{y+30}q20 -8 20 10t-20 10V{y+80}H{x}Z" fill="{c}" {"" if not d else ""} stroke="{INK if c!="#fff" else "#AEB7C5"}" stroke-width="4"/>'; s = ""
    for r, (n, k, l, c) in enumerate(v["items"]):
        y = r * 176; s += txt(0, y + 36, n, 36, 700, INK, "start") + txt(W, y + 38, l, 46, 800, c, "end") + "".join(pc(4 + i * 92, y + 76, c if i < k else "#fff", 0) for i in reversed(range(10)))
    return head(v) + svg(340, s)
def s_sunrise(v):
    s = R_(0, 0, W, 412, "#FBD9B0") + C_(476, 236, 150, "#F9A66C") + C_(476, 236, 112, RED) + "".join(P_(f"M{476+176*math.cos(a):.0f} {236-176*math.sin(a):.0f}L{476+216*math.cos(a):.0f} {236-216*math.sin(a):.0f}", "#F9A66C", 11) for a in [math.pi * j / 8 for j in range(1, 8)])
    s += "".join(turb(x, y, h, a) for x, y, h, a in ((120, 250, 150, 10), (250, 244, 120, 50), (720, 246, 120, 80), (850, 252, 150, 30))) + wave(236, "#3F7DC4", 412) + P_("M400 290H552M420 326H532M440 362H512", "#F9A66C", 11) + wave(380, "#2F6DB5", 412)
    return svg(412, clip(412, s, "sr") + bubble(476, 62, 190, 50, v["bubble"], (456, 108, 470, 140, 498, 108), 36))
VIS |= dict(footbath=s_footbath, plugs=s_plugs, three=s_three, dam=s_dam, pue=s_pue, toll=s_toll, jump=s_jump, magnet=s_magnet, wirecut=s_wirecut, stock=s_stock, stage=s_stage, horses=s_horses, short=s_short, pots=s_pots, full=s_full, haenyeo=s_haenyeo, olle=s_olle, third=s_third, puzzle=s_puzzle, sunrise=s_sunrise)
