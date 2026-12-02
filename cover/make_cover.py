"""Обкладинка «Моє місто» — Max Gordienko (prod. OST1N), методом Воргола:
фотоджерело -> двотональний трафарет -> плоскі кольори з розбіжністю приводки
-> шовкографічний чорний шар з нерівним прокатом -> серійна сітка 3x3."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

rng = np.random.default_rng(1966)
P = 1000            # панель
GAP = 0
W = 3 * P

def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255

# ---------- 1. «Фотографія»: промисловий Кривий Ріг ----------
def source():
    img = Image.new("L", (P, P), 0)
    sky = np.linspace(0.92, 0.62, P)[:, None] * np.ones((1, P))
    g = (sky * 255).astype(np.uint8)
    img = Image.fromarray(g)
    d = ImageDraw.Draw(img)
    masks = {k: Image.new("L", (P, P), 0) for k in ("smoke", "build", "ground")}
    md = {k: ImageDraw.Draw(v) for k, v in masks.items()}
    HOR = 700

    # дим: хмари з кіл, що здіймаються з труб і розносяться вітром праворуч
    smoke = np.zeros((P, P), np.float32)
    def plume(x0, y0, n, spread):
        nonlocal smoke
        lay = Image.new("L", (P, P), 0); ld = ImageDraw.Draw(lay)
        for i in range(n):
            t = i / n
            x = x0 + t * spread * 520 + rng.normal(0, 14)
            y = y0 - t * 430 - t * t * 80 + rng.normal(0, 10)
            r = 18 + t * 120 + rng.normal(0, 10)
            ld.ellipse([x - r, y - r, x + r, y + r], fill=int(255 * (1 - 0.35 * t)))
        smoke = np.maximum(smoke, np.asarray(lay, np.float32) / 255)
    stacks = [(140, 300, 16), (205, 270, 14), (610, 330, 18), (690, 300, 15)]
    for x, top, w in stacks:
        plume(x, top, 60, 1.0 + rng.random() * 0.3)
    smoke = blur(smoke, 6)
    sm = smoke > 0.35
    shade = blur(smoke, 25)
    arr = np.asarray(img, np.float32) / 255
    arr = np.where(sm, 0.80 - 0.45 * np.clip(shade - 0.5, 0, 1) + 0.12 * (np.linspace(0, 1, P)[None, :]), arr)
    img = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    masks["smoke"] = Image.fromarray((sm * 255).astype(np.uint8))
    md["smoke"] = ImageDraw.Draw(masks["smoke"])

    def box(xy, f, layer="build"):
        d.rectangle(xy, fill=f); md[layer].rectangle(xy, fill=255)
    def poly(pts, f, layer="build"):
        d.polygon(pts, fill=f); md[layer].polygon(pts, fill=255)

    # труби
    for x, top, w in stacks:
        poly([(x - w, HOR), (x - w * 0.6, top), (x + w * 0.6, top), (x + w, HOR)], 40)
        for yy in range(top + 30, HOR, 70):
            d.rectangle([x - w, yy, x + w, yy + 8], fill=200)
    # доменна піч: кауперы + шахта печі + похилий міст
    for i, cx in enumerate([300, 345, 390, 435]):
        box([cx - 18, 430, cx + 18, HOR], 55 + i * 6)
        d.ellipse([cx - 18, 418, cx + 18, 442], fill=55 + i * 6); md["build"].ellipse([cx - 18, 418, cx + 18, 442], fill=255)
        d.line([cx - 10, 440, cx - 10, HOR], fill=120, width=3)
    poly([(470, HOR), (480, 470), (500, 420), (540, 420), (560, 470), (570, HOR)], 30)
    box([505, 370, 535, 420], 30)
    d.line([505, 380, 440, 300], fill=20, width=6); md["build"].line([505, 380, 440, 300], fill=255, width=6)
    poly([(570, 470), (760, 640), (760, 660), (570, 500)], 35)
    for k in range(10):
        x = 570 + k * 19
        d.line([x, 470 + k * 17, x, HOR], fill=25, width=3); md["build"].line([x, 470 + k * 17, x, HOR], fill=255, width=3)
    # шахтний копер — символ Кривого Рогу
    hx = 820
    for a, b in [((hx - 60, HOR), (hx, 330)), ((hx + 60, HOR), (hx, 330)), ((hx - 30, HOR), (hx + 40, 400))]:
        d.line([a, b], fill=15, width=12); md["build"].line([a, b], fill=255, width=12)
    for yy in range(380, HOR, 45):
        t = (yy - 330) / (HOR - 330)
        d.line([hx - 60 * t, yy, hx + 60 * t, yy], fill=15, width=5); md["build"].line([hx - 60 * t, yy, hx + 60 * t, yy], fill=255, width=5)
    d.ellipse([hx - 34, 300, hx + 34, 368], outline=10, width=9); md["build"].ellipse([hx - 34, 300, hx + 34, 368], outline=255, width=9)
    box([hx - 6, 296, hx + 6, 372], 10)
    # дроти ЛЕП
    for k in range(3):
        pts = [(x, 520 + k * 14 + 0.00022 * (x - 500) ** 2) for x in range(0, P, 10)]
        d.line(pts, fill=20, width=3)
    # земля
    box([0, HOR, P, 1000], 175, "ground")
    for yy in range(HOR, 1000, 6):
        d.line([0, yy, P, yy + rng.integers(-3, 4)], fill=int(150 + 50 * rng.random()), width=2)
    # панельки на передньому плані
    for x0, w, h, f in [(-10, 230, 250, 185), (215, 190, 190, 205), (400, 130, 160, 160), (520, 260, 230, 175), (790, 230, 270, 195)]:
        top = 860 - h
        box([x0, top, x0 + w, 1000], f)
        for yy in range(top + 18, 1000, 34):
            for xx in range(x0 + 12, x0 + w - 14, 28):
                lit = rng.random() < 0.18
                d.rectangle([xx, yy, xx + 14, yy + 18], fill=245 if lit else 25)
        for xx in range(x0 + 40, x0 + w - 20, 84):
            d.rectangle([xx, top + 10, xx + 22, 1000], fill=max(f - 60, 0))
    # редраw передніх будинків поверх землі
    return img, masks

src, masks = source()
gray = np.asarray(src, np.float32) / 255
# зерно газетного фото
gray = np.clip(gray + rng.normal(0, 0.05, gray.shape).astype(np.float32), 0, 1)
gray = blur(gray, 1.2)

# напівтоновий растр 45°
yy, xx = np.mgrid[0:P, 0:P].astype(np.float32)
per = 11.0
u = (xx + yy) / np.sqrt(2) / per * 2 * np.pi
v = (xx - yy) / np.sqrt(2) / per * 2 * np.pi
screen = (np.cos(u) * np.cos(v) + 1) / 2

def ink_layer(thresh, fade, seed):
    r = np.random.default_rng(seed)
    base = gray < thresh + 0.22 * (screen - 0.5)
    # нерівний прокат ракеля: горизонтальні смуги + плями
    streak = r.random((P // 40 + 1, 1)).repeat(40, 0)[:P] * np.ones((1, P))
    streak = blur(streak.astype(np.float32), 18)
    blot = blur(r.random((P, P)).astype(np.float32), 30)
    blot = (blot - blot.min()) / (blot.max() - blot.min() + 1e-6)
    starve = 0.55 * streak + 0.45 * blot
    keep = starve > fade
    # дрібні виїдання
    pin = r.random((P, P)) > 0.015 + fade * 0.1
    return base & keep & pin

def flat(mask_img, dx, dy, seed):
    r = np.random.default_rng(seed)
    m = np.asarray(mask_img.filter(ImageFilter.MaxFilter(9)), np.float32) / 255
    m = blur(m, 14) > 0.4                  # обрізаний ножем ацетат — грубі контури
    m = np.roll(np.roll(m, dx, 1), dy, 0)  # розбіжність приводки
    return m

PALETTES = [  # небо, дим, будівлі, земля
    ("#ff4fa3", "#ffe14d", "#2ec4c8", "#ff7a1a"),
    ("#ffd21f", "#ffffff", "#e8202a", "#1a3fd6"),
    ("#6bd6ff", "#ff9ad5", "#ff5a1f", "#7c3cc7"),
    ("#b8ff3c", "#ff4fa3", "#1a1a6e", "#ffd21f"),
    ("#ff7a1a", "#9be3ff", "#c8102e", "#2ec46a"),
    ("#2a2aa8", "#ff4fa3", "#ffd21f", "#d23cff"),
    ("#c9c9cf", "#ffe14d", "#ff2e63", "#3a3a3a"),
    ("#0f8f8a", "#f4f1e8", "#ff6fb5", "#ff9a1a"),
]
def hexrgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)

def panel(i):
    pal = [hexrgb(c) for c in PALETTES[i]]
    out = np.ones((P, P, 3), np.float32) * pal[0]
    for k, (name, off) in enumerate([("smoke", (14, -9)), ("ground", (-11, 7)), ("build", (12, 10))]):
        m = flat(masks[name], off[0] + int(rng.integers(-6, 7)), off[1] + int(rng.integers(-6, 7)), 100 + i * 7 + k)
        out[m] = pal[k + 1]
    # серія вигорає: від густого відбитка до примари (як права половина Marilyn Diptych)
    fades = [0.0, 0.05, 0.12, 0.2, 0.3, 0.42, 0.55, 0.7]
    th = 0.52 if i != 2 else 0.62          # один «перелитий» відбиток
    ink = ink_layer(th, fades[i], 500 + i)
    jitter = (int(rng.integers(-4, 5)), int(rng.integers(-4, 5)))
    ink = np.roll(np.roll(ink, jitter[0], 1), jitter[1], 0)
    out[ink] = out[ink] * 0.08 + np.array([14, 12, 16]) * 0.92
    return out

# ---------- 2. Сітка 3x3, центр — порожня срібна клітина з назвою ----------
canvas = np.zeros((W, W, 3), np.float32)
order = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0)]  # по колу — лабіринт
for i, (r_, c_) in enumerate(order):
    canvas[r_ * P:(r_ + 1) * P, c_ * P:(c_ + 1) * P] = panel(i)

# срібло Factory
sy, sx = np.mgrid[0:P, 0:P].astype(np.float32)
silver = 0.70 + 0.18 * np.sin((sx * 0.6 + sy) / 170) + 0.06 * blur(rng.random((P, P)).astype(np.float32), 3)
canvas[P:2 * P, P:2 * P] = np.clip(silver, 0, 1)[..., None] * np.array([222, 224, 230])

img = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(img)
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

def ctext(txt, font, y, fill, cx=W // 2):
    b = d.textbbox((0, 0), txt, font=font)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], y - b[1]), txt, font=font, fill=fill)
    return b[3] - b[1]

def fit(txt, path, maxw, start):
    s = start
    while True:
        f = ImageFont.truetype(path, s)
        b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] <= maxw: return f
        s -= 4

x0 = P + 80; inner = P - 160
f_artist = fit("MAX GORDIENKO", BLACK, inner, 140)
ctext("MAX GORDIENKO", f_artist, P + 90, (16, 14, 18))
f_title = fit("МІСТО", BLACK, inner, 400)
# назва — двічі, з розбіжністю приводки: рожевий під чорним
for dx, dy, col in [(12, 10, (255, 79, 163)), (0, 0, (16, 14, 18))]:
    ctext("МОЄ", f_title, P + 270 + dy, col, W // 2 + dx)
    ctext("МІСТО", f_title, P + 540 + dy, col, W // 2 + dx)
f_prod = fit("prod. OST1N", BOLD, inner, 74)
ctext("prod. OST1N", f_prod, 2 * P - 150, (16, 14, 18))

# легка фактура паперу на всьому
noise = blur(rng.random((W, W)).astype(np.float32), 1.5)
arr = np.asarray(img, np.float32) * (0.95 + 0.07 * noise[..., None])
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
img.save("/home/user/GPT5/cover/moye_misto_cover_3000.png")
img.resize((1000, 1000), Image.LANCZOS).save("/home/user/GPT5/cover/moye_misto_preview.png")
print("ok")
