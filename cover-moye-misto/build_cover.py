#!/usr/bin/env python3
"""Генератор обложки «Моє місто» — Max Gordienko (prod. OST1N).

Метод: «чёрная линия + плоский цвет», гипердетальный мир-персонаж,
пустоглазый долговязый герой, панк-коллаж из скотча и наклеек.
Рисунок собирается как SVG (viewBox 1000x1000) и рендерится в PNG 3000x3000.

    python3 build_cover.py            # cover.html (с наклейкой prod. OST1N)
    python3 build_cover.py --clean    # cover_clean.html (без наклейки)
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLEAN = "--clean" in sys.argv
# анимация: --frame N --frames M  (T = N/M, петля 0..1)
FRAME = int(sys.argv[sys.argv.index("--frame") + 1]) if "--frame" in sys.argv else None
NF = int(sys.argv[sys.argv.index("--frames") + 1]) if "--frames" in sys.argv else 48
T = (FRAME or 0) / NF
ANIM = FRAME is not None
SIZE = int(sys.argv[sys.argv.index("--size") + 1]) if "--size" in sys.argv else 3000
TAU = 2 * math.pi
FONTS = HERE / "fonts"

# ---------- палитра ----------
INK = "#151311"
BONE = "#F2E8D0"
RUST = "#C8401E"
RUST_D = "#8C2914"
RUST_DD = "#5E1C10"
MUSTARD = "#EDB52F"
MUSTARD_D = "#C98F1C"
SKY = "#3B7774"
SKY_D = "#2F6461"
NAVY = "#1C2836"
NAVY_D = "#121B25"
SKIN = "#E7CDA2"
SKIN_D = "#C39A6B"
CONC = "#8A9C96"
CONC_D = "#5D706B"
SMOKE = "#8C7365"
SMOKE_D = "#6A5348"
DENIM = "#1B1B1D"

rnd = random.Random(7)
frnd = random.Random(1000 + (FRAME or 0))  # случайности конкретного кадра
out = []


def a(s):
    out.append(s)


def pts(p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def poly(p, fill, stroke=INK, sw=2.6, extra=""):
    a(f'<polygon points="{pts(p)}" fill="{fill}" stroke="{stroke}" '
      f'stroke-width="{sw}" stroke-linejoin="round" {extra}/>')


def line(x1, y1, x2, y2, stroke=INK, sw=2.2, extra=""):
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
      f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {extra}/>')


def pline(p, stroke=INK, sw=2.2, extra=""):
    a(f'<polyline points="{pts(p)}" fill="none" stroke="{stroke}" '
      f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def path(d, fill="none", stroke=INK, sw=2.2, extra=""):
    a(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
      f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


# ---------- перспектива моста ----------
HOR = 560.0
VPX = 330.0


def Lx(y):
    return VPX + (380 - VPX) * (y - HOR) / 440


def Rx(y):
    return VPX + (1000 - VPX) * (y - HOR) / 440


def depth(y):
    return (y - HOR) / 440


# ======================================================================
# 1. НЕБО + ЛАБИРИНТ
# ======================================================================
def sky():
    a(f'<rect x="0" y="0" width="1000" height="1000" fill="{SKY}"/>')
    # лабиринт (DFS), тоном по небу — «ходжу-броджу по лабіринтам»
    cs = 25
    cols, rows = 40, 24
    seen = [[False] * rows for _ in range(cols)]
    walls_v = [[True] * rows for _ in range(cols + 1)]   # вертикальные стенки
    walls_h = [[True] * (rows + 1) for _ in range(cols)]  # горизонтальные
    stack = [(20, 11)]
    seen[20][11] = True
    while stack:
        x, y = stack[-1]
        nb = [(x + dx, y + dy, dx, dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= x + dx < cols and 0 <= y + dy < rows and not seen[x + dx][y + dy]]
        if not nb:
            stack.pop()
            continue
        nx, ny, dx, dy = rnd.choice(nb)
        if dx == 1:
            walls_v[x + 1][y] = False
        if dx == -1:
            walls_v[x][y] = False
        if dy == 1:
            walls_h[x][y + 1] = False
        if dy == -1:
            walls_h[x][y] = False
        seen[nx][ny] = True
        stack.append((nx, ny))
    d = []
    for i in range(cols + 1):
        for j in range(rows):
            if walls_v[i][j]:
                d.append(f"M{i*cs} {j*cs}v{cs}")
    for i in range(cols):
        for j in range(rows + 1):
            if walls_h[i][j]:
                d.append(f"M{i*cs} {j*cs}h{cs}")
    a(f'<path d="{"".join(d)}" stroke="{SKY_D}" stroke-width="3.2" '
      f'stroke-linecap="square" fill="none"/>')

    # тёплое зарево над городом + растр
    a(f'<ellipse cx="300" cy="575" rx="700" ry="175" fill="url(#dotsOrange)"/>')
    a(f'<ellipse cx="300" cy="575" rx="560" ry="115" fill="#D9672A"/>')
    a(f'<ellipse cx="300" cy="580" rx="420" ry="70" fill="{MUSTARD}"/>')


# ======================================================================
# 2. ЛУНА — «над головою не рідне небо»
# ======================================================================
def moon():
    cx, cy, r = 700, 258, 122
    a(f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="none" stroke="{BONE}" '
      f'stroke-width="2.5" stroke-dasharray="3 9" stroke-linecap="round" '
      f'stroke-dashoffset="{-T*48:.2f}"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MUSTARD}" stroke="{INK}" stroke-width="3.4"/>')
    # растровая тень на луне
    a(f'<path d="M{cx-r} {cy} A{r} {r} 0 0 0 {cx+r*0.2} {cy+r*0.98} '
      f'A{r*1.05} {r*1.05} 0 0 1 {cx-r*0.55} {cy-r*0.84} A{r} {r} 0 0 0 {cx-r} {cy}Z" '
      f'fill="url(#dotsRust)"/>')
    for (x, y, rr) in ((745, 205, 18), (770, 300, 11), (670, 330, 14), (735, 345, 7), (790, 245, 8)):
        a(f'<ellipse cx="{x}" cy="{y}" rx="{rr}" ry="{rr*0.8}" fill="{MUSTARD_D}" '
          f'stroke="{INK}" stroke-width="1.6"/>')


# ======================================================================
# 3. ГОРОД — Кривий Ріг: копри, труби, домна, панельки
# ======================================================================
BASE = 588


def windows(x0, x1, ytop, ybot, cw=9, ch=11, gx=5, gy=6):
    y = ytop + 8
    while y + ch < ybot - 4:
        x = x0 + 6
        while x + cw < x1 - 4:
            lit = rnd.random() < 0.38
            if ANIM and frnd.random() < 0.035:
                lit = not lit
            a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" '
              f'fill="{MUSTARD if lit else NAVY}" stroke="{INK}" stroke-width="1"/>')
            x += cw + gx
        y += ch + gy


def block(x0, x1, ytop, fill=RUST):
    poly([(x0, BASE), (x0, ytop), (x1, ytop), (x1, BASE)], fill, sw=2.6)
    # крышные будки и антенны
    bx = x0 + (x1 - x0) * 0.6
    poly([(bx, ytop), (bx, ytop - 10), (bx + 14, ytop - 10), (bx + 14, ytop)], RUST_D, sw=2)
    line(x0 + 10, ytop, x0 + 10, ytop - 24, sw=1.6)
    line(x0 + 4, ytop - 18, x0 + 16, ytop - 18, sw=1.6)
    windows(x0, x1, ytop, BASE)


def chimney(cx, top, w=22):
    bands = 7
    h = BASE - top
    for i in range(bands):
        y0 = top + h * i / bands
        y1 = top + h * (i + 1) / bands
        t0 = w / 2 * (0.8 + 0.2 * i / bands)
        t1 = w / 2 * (0.8 + 0.2 * (i + 1) / bands)
        poly([(cx - t0, y0), (cx + t0, y0), (cx + t1, y1), (cx - t1, y1)],
             RUST if i % 2 == 0 else BONE, sw=0)
    poly([(cx - w * 0.4, top), (cx + w * 0.4, top), (cx + w / 2, BASE), (cx - w / 2, BASE)],
         "none", sw=2.8)
    poly([(cx - w * 0.5, top - 4), (cx + w * 0.5, top - 4), (cx + w * 0.45, top + 4), (cx - w * 0.45, top + 4)],
         INK, sw=1.5)


def headframe(x0, w, top):
    """Копер шахты: решётчатая башня, укосина и два шкива наверху."""
    tl, tr = x0 + w * 0.18, x0 + w * 0.48
    bl, br = x0, x0 + w * 0.62
    # укосина (подкос)
    poly([(x0 + w * 0.96, BASE), (x0 + w, BASE), (tr + 2, top + 40), (tr - 6, top + 46)], RUST_D, sw=2.4)
    poly([(bl, BASE), (tl, top), (tr, top), (br, BASE)], RUST, sw=2.8)
    # решётка
    n = 7
    for i in range(n):
        f0, f1 = i / n, (i + 1) / n
        ya, yb = top + (BASE - top) * f0, top + (BASE - top) * f1
        la, lb = tl + (bl - tl) * f0, tl + (bl - tl) * f1
        ra, rb = tr + (br - tr) * f0, tr + (br - tr) * f1
        line(la, ya, rb, yb, sw=1.4)
        line(ra, ya, lb, yb, sw=1.4)
        line(lb, yb, rb, yb, sw=1.4)
    # площадка и шкивы
    poly([(tl - 6, top), (tr + 6, top), (tr + 6, top - 7), (tl - 6, top - 7)], INK, sw=1)
    for k, cx in enumerate((tl + 4, tr - 2)):
        r = w * 0.2
        cy = top - 7 - r * 0.85
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{BONE}" stroke="{INK}" stroke-width="2.6"/>')
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.18:.1f}" fill="{INK}"/>')
        for s in range(6):
            ang = s * math.pi / 3 + k * 0.4
            line(cx, cy, cx + r * math.cos(ang), cy + r * math.sin(ang), sw=1.2)
    # трос со шкива вниз
    line(tl + 4 - w * 0.2, top - 7 - w * 0.17, tl - w * 0.1, BASE, sw=1)


def blast_furnace(x0):
    # кауперы
    for i, cx in enumerate((x0 + 92, x0 + 118)):
        poly([(cx - 11, BASE), (cx - 11, 470), (cx + 11, 470), (cx + 11, BASE)], CONC_D, sw=2.4)
        path(f"M{cx-11} 470 A11 11 0 0 1 {cx+11} 470", fill=CONC_D, sw=2.4)
        line(cx - 11, 500, cx + 11, 500, sw=1.2)
        line(cx - 11, 540, cx + 11, 540, sw=1.2)
    # сама домна
    poly([(x0 + 10, BASE), (x0 + 20, 470), (x0 + 30, 438), (x0 + 50, 438), (x0 + 60, 470), (x0 + 70, BASE)],
         RUST_D, sw=2.8)
    poly([(x0 + 30, 438), (x0 + 34, 410), (x0 + 46, 410), (x0 + 50, 438)], RUST, sw=2.4)
    for yy in (480, 505, 530, 555):
        line(x0 + 16, yy, x0 + 64, yy, sw=1.3)
    # газоотводы
    path(f"M{x0+37} 410 L{x0+37} 382 Q{x0+40} 368 {x0+60} 372 L{x0+92} 380 L{x0+92} 459",
         sw=5.5, stroke=INK)
    path(f"M{x0+37} 410 L{x0+37} 382 Q{x0+40} 368 {x0+60} 372 L{x0+92} 380 L{x0+92} 459",
         sw=3, stroke=CONC)
    path(f"M{x0+43} 410 L{x0+43} 392 Q{x0+48} 386 {x0+60} 388 L{x0+118} 398 L{x0+118} 459",
         sw=5.5, stroke=INK)
    path(f"M{x0+43} 410 L{x0+43} 392 Q{x0+48} 386 {x0+60} 388 L{x0+118} 398 L{x0+118} 459",
         sw=3, stroke=CONC)
    # наклонный скиповый подъёмник
    poly([(x0 - 40, BASE), (x0 - 30, BASE), (x0 + 34, 418), (x0 + 27, 416)], CONC, sw=2)
    for i in range(1, 8):
        t = i / 8
        line(x0 - 40 + 67 * t, BASE - 172 * t, x0 - 30 + 64 * t, BASE - 170 * t, sw=1)
    # вспышка факела
    fs = 1 + 0.25 * math.sin(TAU * T * 6) + (0.15 * frnd.random() if ANIM else 0)
    a(f'<g transform="translate({x0+46} 408) scale({fs:.3f}) translate({-x0-46} -408)">')
    path(f"M{x0+40} 408 Q{x0+28} 392 {x0+42} 378 Q{x0+40} 394 {x0+52} 386 Q{x0+56} 400 {x0+44} 408Z",
         fill=MUSTARD, sw=2)
    a('</g>')


def city():
    # дальний силуэт
    d = ["M0 590"]
    x = 0
    while x < 1000:
        w = rnd.uniform(18, 46)
        h = rnd.uniform(518, 560)
        d.append(f"L{x:.0f} {h:.0f} L{x+w:.0f} {h:.0f}")
        x += w
    d.append("L1000 590Z")
    a(f'<path d="{" ".join(d)}" fill="{RUST_DD}" stroke="{INK}" stroke-width="2"/>')

    block(-5, 62, 468)
    headframe(68, 82, 338)
    block(152, 252, 486)
    chimney(272, 292, 24)
    chimney(308, 336, 18)
    blast_furnace(350)
    headframe(468, 78, 382)
    block(548, 612, 498, fill=RUST_D)
    block(700, 768, 506)
    chimney(800, 372, 20)
    headframe(842, 96, 398)
    block(952, 1010, 488, fill=RUST_D)


# ======================================================================
# 4. ДЫМ — «над ним здіймається дим»
# ======================================================================
def smoke():
    puffs = []

    def trail(x0, y0, pts_, r0, r1, n):
        for i in range(n):
            t = i / (n - 1)
            # квадратичная кривая через опорные точки
            (cx, cy), (ex, ey) = pts_
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * ex
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * ey
            r = r0 + (r1 - r0) * t ** 0.9
            for _ in range(2):
                puffs.append((x + rnd.uniform(-r, r) * 0.55, y + rnd.uniform(-r, r) * 0.45,
                              r * rnd.uniform(0.7, 1.05)))

    trail(272, 284, ((250, 180), (90, 70)), 10, 120, 22)
    trail(308, 328, ((300, 240), (230, 140)), 8, 85, 16)
    trail(800, 365, ((800, 270), (610, 170)), 7, 48, 15)
    trail(390, 400, ((380, 340), (330, 300)), 5, 32, 8)
    # большое облако за названием
    for (x, y, r) in ((60, 120, 130), (200, 70, 120), (340, 110, 110), (120, 250, 115),
                      (300, 245, 105), (440, 200, 90), (30, 330, 90), (470, 70, 80), (520, 300, 60)):
        puffs.append((x, y, r))
    # дыхание дыма: каждый клуб пульсирует и дрейфует по кругу (петля)
    if ANIM:
        moved = []
        for i, (x, y, r) in enumerate(puffs):
            ph = TAU * (T + i * 0.137)
            amp = min(r, 120) * 0.07
            moved.append((x + amp * math.cos(ph) - 0.5 * amp, y + amp * math.sin(ph),
                          r * (1 + 0.06 * math.sin(ph + 1.3))))
        puffs = moved
    # контур: сначала все круги с толстой обводкой, потом заливка поверх
    a('<g>')
    for x, y, r in puffs:
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{INK}" stroke="{INK}" stroke-width="6"/>')
    for x, y, r in puffs:
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{SMOKE_D}"/>')
    for x, y, r in puffs:
        a(f'<circle cx="{x - r*0.18:.1f}" cy="{y - r*0.2:.1f}" r="{r*0.78:.1f}" fill="{SMOKE}"/>')
    a('</g>')
    # завитки-штрихи в дыму
    for x, y, r in puffs[::3]:
        if r > 25:
            path(f"M{x-r*0.4:.1f} {y+r*0.1:.1f} q{r*0.25:.1f} {-r*0.35:.1f} {r*0.55:.1f} {-r*0.1:.1f}",
                 stroke=SMOKE_D, sw=2.2)


# ======================================================================
# 5. БЕРЕГ, ВОДА, ОБЛОМКИ
# ======================================================================
def water_and_bank():
    a(f'<rect x="0" y="592" width="1000" height="410" fill="{NAVY}"/>')
    # дальний берег — красная криворожская руда
    poly([(-5, BASE - 2), (1005, BASE - 4), (1005, 600), (700, 604), (400, 598), (-5, 606)], RUST, sw=2.6)
    # отражения огней
    for _ in range(46):
        x = rnd.uniform(0, 1000)
        y = rnd.uniform(612, 760)
        w = rnd.uniform(6, 22) * (y - 560) / 120
        x += 4 * math.sin(TAU * (2 * T) + y * 0.15) if ANIM else 0
        line(x, y, x + w, y, stroke=MUSTARD if rnd.random() < 0.45 else BONE,
             sw=1.8, extra='opacity="0.85"')
    for _ in range(40):
        x = rnd.uniform(0, 340)
        y = rnd.uniform(700, 1000)
        w = rnd.uniform(14, 40)
        x += 7 * math.sin(TAU * T + y * 0.05) if ANIM else 0
        path(f"M{x:.0f} {y:.0f} q{w/4:.0f} -5 {w/2:.0f} 0 t{w/2:.0f} 0", stroke="#3A5266", sw=2.4)


def far_stub():
    y0, y1 = 588, 606
    poly([(Lx(y0) - 2, y0), (Rx(y0) + 2, y0), (Rx(y1), y1), (Rx(y1) - 9, y1 + 4),
          (Rx(y1) - 20, y1 - 1), (Lx(y1) + 12, y1 + 5), (Lx(y1), y1)], CONC, sw=2)
    poly([(Lx(y1), y1), (Lx(y1) + 12, y1 + 5), (Lx(y1) + 12, y1 + 11), (Lx(y1), y1 + 8)], CONC_D, sw=1.6)
    # опора
    poly([(352, 606), (364, 606), (366, 640), (350, 640)], CONC_D, sw=2)


def fallen_chunk():
    poly([(268, 668), (330, 606), (398, 622), (352, 690)], CONC, sw=2.8)
    poly([(268, 668), (352, 690), (350, 702), (270, 680)], CONC_D, sw=2.4)
    for i in range(5):
        x = 296 + i * 14
        line(x, 640 - i * 2, x - 12, 625 - i * 4, sw=1.6)
    for dx in (0, 1, 2):
        path(f"M{250 + dx*6} {686 + dx*9} q{55 + dx*10} {14} {120 + dx*12} 4",
             stroke=BONE, sw=1.8, extra='opacity="0.7"')


# ======================================================================
# 6. БЛИЖНИЙ ПРОЛЁТ МОСТА — «попри впалі мости»
# ======================================================================
BREAK = 662


def near_deck():
    ys = [BREAK + i for i in range(0, 339, 6)] + [1000]
    # опорный пилон
    poly([(372, 760), (402, 760), (408, 1000), (366, 1000)], CONC_D, sw=2.6)
    # боковая грань
    side = [(Lx(y), y) for y in ys] + [(Lx(y) - 2, y + 58 * depth(y)) for y in reversed(ys)]
    poly(side, CONC_D, sw=2.6)
    # обрыв: зубчатый край
    jag = [(Lx(BREAK), BREAK)]
    n = 9
    for i in range(1, n):
        t = i / n
        x = Lx(BREAK) + (Rx(BREAK) - Lx(BREAK)) * t
        jag.append((x, BREAK + rnd.uniform(-9, 9)))
    jag.append((Rx(BREAK), BREAK))
    surface = jag + [(Rx(1000), 1000), (Lx(1000), 1000)]
    poly(surface, CONC, sw=2.8)
    # ржавые подтёки
    for (x, y, rx, ry) in ((520, 760, 50, 9), (760, 940, 90, 14), (450, 870, 40, 8), (880, 980, 60, 10)):
        a(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{RUST}" opacity="0.35"/>')
    # трещины
    for _ in range(14):
        y = rnd.uniform(BREAK + 10, 990)
        x = rnd.uniform(Lx(y) + 10, Rx(y) - 10)
        p = [(x, y)]
        for _ in range(4):
            x += rnd.uniform(-22, 22)
            y += rnd.uniform(-8, 8)
            p.append((x, y))
        pline(p, sw=1.3)
    # разметка
    for k0 in (0.25, 0.33, 0.43, 0.56, 0.72, 0.92):
        k1 = k0 + 0.05 + 0.06 * k0
        y0, y1 = HOR + 440 * k0, HOR + 440 * min(k1, 1)
        c0 = (Lx(y0) + Rx(y0)) / 2
        c1 = (Lx(y1) + Rx(y1)) / 2
        w0, w1 = 7 * k0, 7 * k1
        poly([(c0 - w0, y0), (c0 + w0, y0), (c1 + w1, y1), (c1 - w1, y1)], MUSTARD, sw=1.4)
    # арматура из обрыва
    for x, y in jag[1:-1:2]:
        pline([(x, y), (x - 3, y - 14), (x + 4, y - 22), (x + 1, y - 30)], sw=1.8)


def railing(edge, side_sign):
    ks = [1.0, 0.8, 0.64, 0.51, 0.41, 0.33, 0.27, 0.235]
    tops = []
    for k in ks:
        y = HOR + 440 * k
        x = edge(y)
        h = 105 * k
        w = 5 * k
        poly([(x - w, y), (x + w, y), (x + w, y - h), (x - w, y - h)], RUST_D, sw=1.8)
        tops.append((x, y, h))
    for i in range(len(tops) - 1):
        x0, y0, h0 = tops[i]
        x1, y1, h1 = tops[i + 1]
        line(x0, y0 - h0, x1, y1 - h1, sw=3.4 * ks[i])
        line(x0, y0 - h0 / 2, x1, y1 - h1 / 2, sw=2.2 * ks[i])
        line(x0, y0 - h0, x1, y1 - h1 / 2, sw=1.4 * ks[i])
    # оборванные перила
    x, y, h = tops[-1]
    pline([(x, y - h), (x - 5 * side_sign, y - h - 8), (x - 2 * side_sign, y - h - 16)], sw=1.6)


def city_limit_sign():
    """Знак конца населённого пункта: «КРИВИЙ РІГ» перечёркнут."""
    line(372, 905, 372, 760, sw=5)
    line(372, 905, 372, 760, stroke=CONC, sw=2)
    a('<g transform="rotate(-4 372 735)">')
    poly([(296, 706), (452, 706), (452, 764), (296, 764)], BONE, sw=3.4)
    poly([(302, 712), (446, 712), (446, 758), (302, 758)], "none", sw=1.6)
    a(f'<text x="374" y="745" text-anchor="middle" font-family="OSW" font-weight="700" '
      f'font-size="27" fill="{INK}" letter-spacing="0.5">КРИВИЙ РІГ</text>')
    line(300, 760, 448, 710, stroke=RUST, sw=6)
    a('</g>')
    # наклейки/граффити на столбе
    poly([(366, 820), (380, 818), (381, 834), (365, 835)], MUSTARD, sw=1.2)


def wires_and_crows():
    path("M-10 392 Q 420 520 1010 300", stroke=INK, sw=2)
    path("M-10 412 Q 430 548 1010 322", stroke=INK, sw=1.6)
    # опора ЛЭП справа
    # вороны на проводе
    for x, flip in ((462, 1), (502, -1), (836, 1)):
        t = None
        # точка на кривой M-10 392 Q420 520 1010 300 — подбираем t по x
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            xm = (1 - mid) ** 2 * -10 + 2 * (1 - mid) * mid * 420 + mid ** 2 * 1010
            if xm < x:
                lo = mid
            else:
                hi = mid
        t = lo
        y = (1 - t) ** 2 * 392 + 2 * (1 - t) * t * 520 + t ** 2 * 300
        s = flip
        a(f'<g transform="translate({x:.1f} {y:.1f}) scale({s} 1)">'
          f'<path d="M0 0 C-4 -6 -6 -14 -2 -22 C2 -28 10 -29 13 -24 L20 -22 L13 -19 '
          f'C14 -12 10 -4 4 0 L-10 10 L-6 2 Z" fill="{INK}"/>'
          f'<circle cx="7" cy="-23" r="1.6" fill="{MUSTARD}"/>'
          f'<line x1="2" y1="0" x2="1" y2="4" stroke="{INK}" stroke-width="1.4"/></g>')


# ======================================================================
# 7. ГЕРОЙ — пустые глаза, долговязый, хорошо одет («я є не я»)
# ======================================================================
def hero():
    # тень на пролёте (свет луны сзади-справа)
    poly([(566, 948), (752, 950), (700, 975), (520, 1000), (420, 1000)], NAVY_D, sw=0,
         extra='opacity="0.55"')

    # ---- ноги (узкие чёрные джинсы, угловатые колени) ----
    lleg = [(602, 624), (606, 700), (612, 758), (604, 830), (600, 902),
            (624, 902), (630, 830), (642, 758), (642, 700), (650, 626)]
    rleg = [(708, 624), (704, 700), (698, 758), (706, 830), (712, 902),
            (688, 902), (682, 830), (666, 758), (664, 700), (658, 626)]
    poly(lleg, DENIM, sw=2.8)
    poly(rleg, DENIM, sw=2.8)
    # блики-штрихи на джинсах
    for p in ([(632, 640), (636, 700), (632, 745)], [(625, 790), (620, 850)],
              [(676, 640), (674, 700), (678, 745)], [(690, 790), (694, 850)]):
        pline(p, stroke="#3B4757", sw=2)
    # рваные колени
    for hole in ([(610, 750), (632, 745), (636, 764), (612, 770)],
                 [(670, 750), (694, 746), (697, 764), (674, 768)]):
        poly(hole, SKIN_D, sw=1.8)
        x0 = hole[0][0]
        for k in range(3):
            line(x0 + 1, 754 + k * 5, x0 + 24, 752 + k * 5, stroke=BONE, sw=1.2)
    # подвороты и носки
    for x0, x1 in ((600, 624), (688, 712)):
        poly([(x0 - 2, 884), (x1 + 2, 884), (x1 + 2, 900), (x0 - 2, 900)], "#2E3A48", sw=2)
        poly([(x0 + 1, 900), (x1 - 1, 900), (x1 - 1, 910), (x0 + 1, 910)], MUSTARD, sw=1.6)
        line(x0 + 1, 905, x1 - 1, 905, stroke=RUST, sw=1.6)

    # ---- кеды (массивные) ----
    lshoe = [(598, 906), (628, 905), (640, 918), (646, 934), (642, 946), (566, 950), (556, 940), (562, 926), (584, 918)]
    rshoe = [(686, 906), (716, 906), (728, 918), (750, 928), (756, 944), (748, 952), (680, 952), (674, 938)]
    for sh in (lshoe, rshoe):
        poly(sh, BONE, sw=2.8)
    poly([(556, 938), (646, 934), (642, 946), (566, 950)], MUSTARD, sw=2.2)
    poly([(674, 938), (756, 940), (748, 952), (680, 952)], MUSTARD, sw=2.2)
    for x in (594, 604, 614):
        line(x, 913, x + 12, 925, sw=1.4)
        line(x + 12, 913, x, 925, sw=1.4)
    for x in (690, 700, 710):
        line(x, 913, x + 12, 925, sw=1.4)
        line(x + 12, 913, x, 925, sw=1.4)
    pline([(572, 932), (590, 930)], sw=1.4)
    pline([(732, 934), (748, 937)], sw=1.4)

    # ---- куртка (оверсайз парка) ----
    hood = [(602, 414), (628, 392), (676, 392), (704, 414), (694, 428), (612, 428)]
    poly(hood, "#2A3A4C", sw=2.6)
    torso = [(578, 426), (620, 410), (686, 410), (730, 426), (744, 448), (750, 520), (754, 600),
             (746, 624), (700, 632), (655, 627), (610, 632), (558, 624), (551, 600), (555, 520), (563, 448)]
    poly(torso, NAVY, sw=3)
    # тень куртки слева
    poly([(578, 426), (600, 440), (596, 520), (602, 630), (558, 624), (551, 600), (555, 520), (563, 448)],
         NAVY_D, sw=0)
    poly(torso, "none", sw=3)
    # молния, карманы, нашивка
    line(653, 428, 655, 624, sw=2)
    poly([(650, 470), (658, 470), (658, 484), (650, 484)], MUSTARD, sw=1.4)
    pline([(578, 560), (624, 566)], sw=2)
    pline([(686, 566), (730, 560)], sw=2)
    a(f'<circle cx="684" cy="474" r="14" fill="{RUST}" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="684" y="480" text-anchor="middle" font-family="OSW" font-weight="700" '
      f'font-size="15" fill="{BONE}">КР</text>')
    # складки
    for p in ([(610, 600), (626, 612), (640, 604)], [(668, 606), (684, 614), (700, 604)],
              [(700, 440), (712, 470)], [(606, 444), (596, 470)]):
        pline(p, sw=1.6)

    # рукава, руки в карманах
    lsl = [(576, 426), (602, 452), (588, 520), (592, 562), (610, 594), (592, 614), (562, 604),
           (542, 568), (538, 515), (556, 450)]
    rsl = [(730, 426), (704, 452), (718, 520), (714, 562), (698, 594), (716, 614), (744, 604),
           (762, 566), (764, 515), (750, 450)]
    poly(lsl, NAVY_D, sw=3)
    poly(rsl, NAVY, sw=3)
    for p in ([(548, 520), (566, 528), (576, 520)], [(552, 548), (570, 552)],
              [(752, 520), (736, 528), (726, 520)], [(748, 548), (730, 552)]):
        pline(p, sw=1.6)
    # контровой свет от луны
    pline([(750, 456), (761, 516), (759, 564), (742, 600)], stroke=MUSTARD, sw=2.6)
    pline([(732, 430), (744, 448)], stroke=MUSTARD, sw=2.4)
    pline([(748, 470), (752, 560)], stroke=SKY, sw=2)

    # ---- шарф, рвущийся на ветру влево ----
    tail = [(620, 402), (585, 394), (548, 378), (508, 390), (474, 370), (446, 384), (424, 374),
            (434, 390), (418, 398), (436, 404), (424, 416), (452, 412), (480, 422), (512, 412),
            (548, 424), (584, 418), (612, 426)]
    def flap(px, py):
        k = max(0.0, (612 - px) / 190)          # у шеи не двигается, к концу сильнее
        return px + 6 * k * math.sin(TAU * 3 * T + px * 0.05), \
            py + 16 * k * math.sin(TAU * 3 * T - px * 0.045)
    tail = [flap(px, py) for px, py in tail]
    poly(tail, MUSTARD, sw=2.6)
    for x in (470, 520, 568):
        x0, y0 = flap(x, 372 + (x - 470) * 0.1)
        x1, y1 = flap(x - 6, 422 - (x - 470) * 0.04)
        line(x0, y0, x1, y1, stroke=RUST, sw=6)
    wrap = [(606, 398), (690, 392), (700, 414), (692, 428), (612, 432), (602, 418)]
    poly(wrap, MUSTARD, sw=2.8)
    line(626, 396, 622, 430, stroke=RUST, sw=6)
    line(676, 393, 680, 428, stroke=RUST, sw=6)
    poly(wrap, "none", sw=2.8)

    # ---- шея ----
    poly([(636, 362), (664, 362), (668, 400), (632, 400)], SKIN_D, sw=2.6)
    line(650, 378, 653, 388, sw=1.4)

    # ---- уши ----
    poly([(603, 290), (590, 284), (585, 302), (592, 320), (604, 320)], SKIN, sw=2.6)
    poly([(705, 290), (719, 286), (722, 306), (714, 322), (703, 322)], SKIN, sw=2.6)
    pline([(592, 296), (597, 308)], sw=1.4)
    pline([(716, 296), (711, 310)], sw=1.4)

    # ---- голова: угловатая, с выступающей «обезьяньей» мордочкой ----
    head = [(604, 268), (618, 250), (650, 244), (688, 248), (703, 268), (708, 300), (703, 330),
            (690, 350), (676, 364), (652, 372), (628, 366), (614, 352), (606, 330), (600, 300)]
    poly(head, SKIN, sw=3)
    poly([(604, 268), (618, 252), (624, 290), (621, 330), (630, 364), (614, 352), (606, 330), (600, 300)],
         SKIN_D, sw=0)
    poly(head, "none", sw=3)
    muzzle = [(624, 336), (650, 328), (677, 334), (684, 352), (670, 368), (650, 374), (630, 368), (620, 352)]
    poly(muzzle, SKIN, sw=2.6)
    poly([(624, 336), (634, 334), (632, 360), (640, 371), (630, 368), (620, 352)], SKIN_D, sw=0)
    # пустые глаза
    a(f'<ellipse cx="630" cy="300" rx="14" ry="17" fill="{INK}"/>')
    a(f'<ellipse cx="673" cy="297" rx="15.5" ry="18.5" fill="{INK}"/>')
    # моргание: два кадра за петлю
    if ANIM and FRAME in (NF // 2, NF // 2 + 1):
        lid = 1.0 if FRAME == NF // 2 + 1 else 0.6
        for cx, cy, rx, ry in ((630, 300, 14, 17), (673, 297, 15.5, 18.5)):
            a(f'<path d="M{cx-rx-2} {cy-ry-2} H{cx+rx+2} V{cy - ry + 2*ry*lid + 1:.1f} H{cx-rx-2}Z" '
              f'fill="{SKIN}" stroke="{INK}" stroke-width="2.4"/>')
    # брови, мешки под глазами
    poly([(610, 278), (646, 284), (645, 290), (612, 284)], INK, sw=1)
    poly([(658, 284), (696, 272), (697, 278), (659, 290)], INK, sw=1)
    path("M617 323 Q630 330 643 322", sw=1.6)
    path("M659 321 Q673 329 689 318", sw=1.6)
    # нос
    poly([(648, 300), (664, 330), (656, 338), (641, 335)], SKIN, sw=2.4)
    line(650, 334, 653, 335, sw=2)
    # рот с кривым зубом
    path("M632 353 Q651 360 671 350", sw=2.8)
    poly([(645, 355), (652, 357), (651, 364), (646, 362)], BONE, sw=1.6)
    # щетина
    for _ in range(26):
        x = rnd.uniform(628, 676)
        y = rnd.uniform(358, 370)
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="0.9" fill="{INK}"/>')
    pline([(612, 318), (618, 335)], sw=1.4)

    # ---- волосы, сдуваемые ветром влево ----
    hair = [(708, 284), (713, 262), (700, 238), (676, 225), (650, 220), (620, 222), (590, 228),
            (556, 220), (584, 240), (546, 250), (582, 258), (550, 272), (588, 272), (556, 292),
            (598, 288), (604, 268), (618, 250), (650, 244), (688, 248), (703, 268)]
    hair = [(px + (2.5 * math.sin(TAU * 4 * T + py) if px < 600 else 0),
             py + (5 * math.sin(TAU * 4 * T + px * 0.1) if px < 600 else 0)) for px, py in hair]
    poly(hair, INK, sw=2)
    fringe = [(618, 250), (652, 243), (692, 249), (684, 264), (670, 256), (658, 270), (646, 256),
              (632, 268), (626, 256)]
    poly(fringe, INK, sw=2)
    for p in ([(690, 232), (705, 252)], [(660, 226), (690, 236)], [(600, 232), (566, 226)]):
        pline(p, stroke=MUSTARD, sw=2)


# ======================================================================
# 8. ВЕТЕР — «в Кривому Розі холодний вітер»
# ======================================================================
def wind():
    for (x, y, l, c) in ((1000, 470, 190, BONE), (990, 520, 140, BONE), (1000, 660, 210, BONE),
                         (960, 700, 120, BONE), (520, 450, 110, BONE), (540, 655, 80, BONE),
                         (1000, 180, 150, BONE), (980, 215, 90, BONE)):
        op = 1.0
        if ANIM:
            ph = (T * 2 + (x * 0.0007 + y * 0.0031)) % 1      # бегут справа налево
            x = x + 140 - ph * 320
            op = math.sin(math.pi * ph) ** 0.6
        o = f'opacity="{op:.2f}"'
        path(f"M{x:.1f} {y} q{-l/2:.0f} 10 {-l} -6", stroke=INK, sw=5.5, extra=o)
        path(f"M{x:.1f} {y} q{-l/2:.0f} 10 {-l} -6", stroke=c, sw=2.6, extra=o)
    # летящие листки
    for i, (x, y, r) in enumerate(((505, 610, -18), (800, 120, 24))):
        if ANIM:
            ph = (T + i * 0.5) % 1
            x = 1080 - ph * 1200
            y = y + 30 * math.sin(TAU * (ph * 2 + i * 0.3))
            r = r - 720 * ph
        a(f'<g transform="translate({x} {y}) rotate({r})">')
        poly([(-16, -11), (16, -13), (15, 11), (-15, 12)], BONE, sw=2)
        for k in range(4):
            line(-11, -6 + k * 5, 10 - (k == 3) * 8, -7 + k * 5, stroke="#6A7A86", sw=1.2)
        a('</g>')


# ======================================================================
# 9. ТИПОГРАФИКА — скотч, рукодельные буквы, наклейка
# ======================================================================
def lettering():
    # скотч с именем артиста
    a('<g transform="rotate(-3 250 72)">')
    poly([(30, 44), (38, 50), (32, 58), (40, 66), (31, 74), (38, 82), (32, 100), (470, 100),
          (462, 92), (470, 84), (461, 74), (469, 64), (462, 54), (470, 44)], INK, sw=0)
    a(f'<text x="250" y="85" text-anchor="middle" font-family="RMO" font-size="31" '
      f'fill="{BONE}" textLength="400" lengthAdjust="spacingAndGlyphs">MAX GORDIENKO</text>')
    a('</g>')

    def title(txt, x, y, size, length, rot):
        common = (f'x="{x}" y="{y}" font-family="RMO" font-size="{size}" '
                  f'textLength="{length}" lengthAdjust="spacingAndGlyphs" rotate="{rot}"')
        a(f'<text {common} transform="translate(9 9)" fill="{RUST}" stroke="{INK}" '
          f'stroke-width="10" paint-order="stroke" stroke-linejoin="round">{txt}</text>')
        a(f'<text {common} fill="{BONE}" stroke="{INK}" stroke-width="10" '
          f'paint-order="stroke" stroke-linejoin="round">{txt}</text>')

    title("МОЄ", 40, 238, 150, 390, "-5 3 -2")
    title("МІСТО", 34, 382, 128, 520, "3 -3 2 -4 2")

    if CLEAN:
        return
    # наклейка продюсера
    a('<g transform="rotate(9 178 852)">')
    a(f'<circle cx="182" cy="858" r="104" fill="{INK}"/>')
    a(f'<circle cx="178" cy="852" r="104" fill="{MUSTARD}" stroke="{INK}" stroke-width="4.5"/>')
    a(f'<circle cx="178" cy="852" r="90" fill="none" stroke="{INK}" stroke-width="2" '
      f'stroke-dasharray="6 6"/>')
    a(f'<text x="178" y="818" text-anchor="middle" font-family="PM" font-size="34" '
      f'fill="{INK}">prod.</text>')
    a(f'<text x="178" y="878" text-anchor="middle" font-family="RMO" font-size="46" '
      f'fill="{RUST}" stroke="{INK}" stroke-width="5" paint-order="stroke" stroke-linejoin="round" '
      f'textLength="160" lengthAdjust="spacingAndGlyphs">OST1N</text>')
    a(f'<text x="178" y="912" text-anchor="middle" font-family="OSW" font-weight="700" '
      f'font-size="15" letter-spacing="3" fill="{INK}">ARRANGE · MIX</text>')
    a('</g>')
    # кусок скотча поверх наклейки
    a(f'<g transform="rotate(-24 120 760)"><rect x="70" y="744" width="104" height="30" '
      f'fill="{BONE}" opacity="0.72"/></g>')


# ======================================================================
# сборка
# ======================================================================
_b = ((FRAME or 0) // 2) % 3 if ANIM else 0
BOIL = (4 + _b, 9 + _b, 2 + _b)
DEFS = f"""
<defs>
  <pattern id="dotsOrange" width="9" height="9" patternUnits="userSpaceOnUse">
    <circle cx="4.5" cy="4.5" r="2" fill="#D9672A"/></pattern>
  <pattern id="dotsRust" width="7" height="7" patternUnits="userSpaceOnUse">
    <circle cx="3.5" cy="3.5" r="1.7" fill="{RUST_D}" opacity="0.8"/></pattern>
  <filter id="rough" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="{BOIL[0]}" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="roughText" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="{BOIL[1]}" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="{BOIL[2]}" stitchTiles="stitch"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.08  0 0 0 0 0.07  0 0 0 0 0.06  0 0 0 -2.2 1.35"/>
  </filter>
  <filter id="paper" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="11"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.95  0 0 0 0 0.9  0 0 0 0 0.8  0 0 0 0.9 -0.35"/>
  </filter>
</defs>
"""


def build():
    a('<g filter="url(#rough)">')
    sky()
    moon()
    a('</g>')
    a('<g filter="url(#rough)">')
    water_and_bank()
    city()
    smoke()
    far_stub()
    fallen_chunk()
    near_deck()
    railing(Lx, 1)
    railing(Rx, -1)
    city_limit_sign()
    wires_and_crows()
    hero()
    wind()
    a('</g>')
    a('<g filter="url(#roughText)">')
    lettering()
    a('</g>')
    # фактура бумаги и печати
    a('<rect width="1000" height="1000" filter="url(#paper)" opacity="0.35" style="mix-blend-mode:multiply"/>')
    a('<rect width="1000" height="1000" filter="url(#grain)" opacity="0.5" style="mix-blend-mode:multiply"/>')


def font_face(name, file):
    return f"@font-face{{font-family:'{name}';src:url('{'../' if ANIM else ''}fonts/{file}');}}"


def main():
    build()
    css = "".join([
        font_face("RMO", "RubikMonoOne-Regular.ttf"),
        font_face("PM", "PermanentMarker-Regular.ttf"),
        font_face("OSW", "Oswald-Bold.ttf"),
    ])
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Моє місто</title>
<style>{css}html,body{{margin:0;background:{INK}}}svg{{display:block}}</style></head>
<body><svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 1000 1000">
{DEFS}{"".join(out)}</svg></body></html>"""
    name = "cover_clean.html" if CLEAN else "cover.html"
    if ANIM:
        (HERE / "frames").mkdir(exist_ok=True)
        name = f"frames/f{FRAME:03d}.html"
    (HERE / name).write_text(html, encoding="utf-8")
    print("wrote", name)


if __name__ == "__main__":
    main()
