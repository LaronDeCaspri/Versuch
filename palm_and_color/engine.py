# -*- coding: utf-8 -*-
"""Palm and Color - Video-Engine (1080x1920, 30fps), Sprachen EN/AR, Sprecherstimme + eigene Musik.
Aufruf:  python3 engine.py render <video-id> <en|ar> [--novoice] [--stills]
Alle Klaenge sind selbst synthetisiert (keine fremde Musik), die Stimme kommt aus voice/*.wav (Chatterbox, MIT)."""
import os, sys, re, math, wave, struct, subprocess, hashlib, colorsys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content

A = os.path.join(HERE, "assets")
VOICE = os.path.join(HERE, "voice")
OUT = os.path.join(HERE, "videos")
W, H, FPS = 1080, 1920, 30

NAVY = (29, 37, 71); CREAM = (255, 249, 238); WHITE = (255, 255, 255)
CYAN = (0, 176, 240); PINK = (255, 80, 160); ORANGE = (255, 150, 30)
PURPLE = (150, 90, 220); GREEN = (50, 200, 120); YELLOW = (255, 205, 40)
GOLD = (255, 196, 60); TEAL = (30, 190, 175); INDIGO = (110, 90, 230)

THEMES = {
    "bright": dict(ink=NAVY, sub=NAVY, scene=[CYAN, PINK, ORANGE, PURPLE, GREEN, CYAN], a1=PINK, a2=CYAN,
                   chips=[CYAN, ORANGE, PINK], blobs=[CYAN, PINK, YELLOW, GREEN]),
    "night": dict(ink=(255, 238, 205), sub=(255, 238, 205), scene=[GOLD, INDIGO, TEAL, GOLD, PINK, GOLD],
                  a1=GOLD, a2=(150, 220, 255), chips=[GOLD, TEAL, INDIGO], blobs=[INDIGO, GOLD, TEAL, PURPLE]),
}

# ------------------------------------------------------------------ Kontext
class Ctx:
    lang = "en"; theme = "bright"; rtl = False
C = Ctx()

def TH(): return THEMES[C.theme]
def mx(x): return W - x if C.rtl else x

# ------------------------------------------------------------------ Schriften / Text
def F(name, size):
    return ImageFont.truetype(os.path.join(A, name), size, layout_engine=ImageFont.Layout.RAQM)

def is_ar(s): return any("؀" <= ch <= "ۿ" for ch in s)

def clean_ar(s):
    s = s.replace(" · ", "، ").replace("·", "،").replace(": ", "، ").replace("، ،", "،")
    s = re.sub(r"[\.\!]\s+", "، ", s)
    return re.sub(r"[\.\!:]+$", "", s)

def font_for(s, size, kind="body"):
    if is_ar(s):
        return F("cairo-700-normal-arabic.ttf", int(size * (0.84 if kind == "head" else 1.0)))
    if kind == "head": return F("anton-400-normal-latin.ttf", size)
    if kind == "script": return F("pacifico-400-normal-latin.ttf", size)
    return F("cairo-700-normal-latin.ttf", size)

def disp(s):
    return clean_ar(s) if is_ar(s) else s

def txt(img, xy, s, size, fill, kind="body", anchor="mm", alpha=1.0, stroke=0, stroke_fill=None):
    if alpha <= 0 or not s: return
    s = disp(s); f = font_for(s, size, kind)
    if alpha < 1.0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text(xy, s, font=f, fill=tuple(fill) + (int(255 * alpha),), anchor=anchor,
                                 stroke_width=stroke, stroke_fill=tuple(stroke_fill or fill) + (int(255 * alpha),))
        img.alpha_composite(lay)
    else:
        ImageDraw.Draw(img).text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke,
                                 stroke_fill=stroke_fill or fill)

def tlen(s, size, kind="body"):
    s = disp(s)
    return ImageDraw.Draw(Image.new("L", (4, 4))).textlength(s, font=font_for(s, size, kind))

def wrap(s, size, maxw, kind="body"):
    s = disp(s); words = s.split(" "); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if tlen(t, size, kind) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ------------------------------------------------------------------ Easing / Sprites
def ease_out_cubic(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def ease_in_out(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def ease_out_back(x):
    x = min(1, max(0, x)); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

@lru_cache(None)
def load(name): return Image.open(os.path.join(A, name)).convert("RGBA")

def fit(im, box):
    s = min(box / im.width, box / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

@lru_cache(None)
def design(name, box): return fit(load(name), box)

@lru_cache(None)
def dom_hue(name):
    im = load(name).resize((96, 96)); a = np.array(im)
    hsv = np.array(Image.fromarray(a[..., :3]).convert("HSV")).astype(float)
    m = (a[..., 3] > 200) & (hsv[..., 1] > 90) & (hsv[..., 2] > 90)
    if m.sum() < 20: return 20
    hist, _ = np.histogram(hsv[..., 0][m], bins=32, range=(0, 256), weights=(hsv[..., 1] * hsv[..., 2])[m])
    return int(np.argmax(hist) * 8 + 4)

@lru_cache(None)
def hue_shifted(name, box, shift):
    im = design(name, box); r, g, b, a = im.split()
    hsv = np.array(Image.merge("RGB", (r, g, b)).convert("HSV"))
    hsv[..., 0] = (hsv[..., 0].astype(int) + shift) % 256
    rgb = Image.fromarray(hsv, "HSV").convert("RGB"); rgb.putalpha(a)
    return rgb

def hue_color(h256, s=0.78, v=0.98):
    r, g, b = colorsys.hsv_to_rgb((h256 % 256) / 256.0, s, v)
    return (int(r * 255), int(g * 255), int(b * 255))

@lru_cache(None)
def card_sprite(w, h, r=48):
    pad = 60
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 14, pad + w, pad + h + 14], r, fill=(10, 14, 40, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(im).rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=(255, 255, 255, 255))
    return im

@lru_cache(None)
def checker(w, h, r=36, sq=36):
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for y in range(0, h, sq):
        for x in range(0, w, sq):
            d.rectangle([x, y, x + sq, y + sq], fill=(236, 238, 244) if ((x // sq + y // sq) % 2) else (255, 255, 255))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    im.putalpha(m); return im

def put(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0 or scale <= 0: return
    if scale != 1.0: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def lum(c): return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]

@lru_cache(None)
def pill_sprite(s, size, col, ptxt, kind):
    s = disp(s); f = font_for(s, size, kind)
    d = ImageDraw.Draw(Image.new("L", (4, 4)))
    bb = d.textbbox((0, 0), s, font=f, anchor="lt")
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + 110, th + 78
    sp = Image.new("RGBA", (pw + 40, ph + 40), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
    sd.rounded_rectangle([20, 26, 20 + pw, 26 + ph], 44, fill=(0, 0, 0, 70))
    sd.rounded_rectangle([20, 14, 20 + pw, 14 + ph], 44, fill=col)
    sd.text((20 + pw / 2, 14 + ph / 2 + (4 if not is_ar(s) else -6)), s, font=f, fill=ptxt, anchor="mm")
    return sp

def headline(img, s, lt, col, y=270, size=190):
    p = ease_out_back(lt / 0.5)
    if p <= 0: return
    ptxt = NAVY if lum(col) > 150 else WHITE
    sp = pill_sprite(s, size, col, ptxt, "head")
    maxw = W - 80
    sc = min(1.0, maxw / sp.width)
    put(img, sp, W / 2, y, scale=p * sc, rot=(1 - p) * -6 + math.sin(lt * 2) * 0.6)

def sub(img, s, lt, y, size=52, col=None, delay=0.0, kind="body"):
    p = ease_out_cubic((lt - delay) / 0.5)
    txt(img, (W / 2, y + (1 - p) * 40), s, size, col or TH()["sub"], kind, alpha=p)

# ------------------------------------------------------------------ Hintergrund
@lru_cache(None)
def stars_layer():
    rng = np.random.default_rng(11)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(140):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(1.2, 3.2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 210, int(rng.uniform(80, 200))))
    return im

def background(t, scol):
    th = THEMES[C.theme]
    if C.theme == "night":
        y = np.linspace(0, 1, H)[:, None]
        top = np.array([36, 28, 96]); bot = np.array([8, 8, 34])
        arr = (top * (1 - y) + bot * y)[:, None, :].repeat(W, 1).astype(np.uint8)
        img = Image.fromarray(arr).convert("RGBA")
    else:
        img = Image.new("RGBA", (W, H), CREAM + (255,))
    small = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(small)
    cols = [scol] + th["blobs"]
    for i, c in enumerate(cols[:4]):
        cx = (W * (0.15 + 0.7 * ((i * 0.37) % 1)) + math.sin(t * 0.6 + i) * 70) / 4
        cy = (H * (0.12 + 0.25 * i) + math.cos(t * 0.5 + i * 2) * 60) / 4
        r = (360 + 40 * i) / 4
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(c) + ((60 if C.theme == "night" else 46),))
    blob = small.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(blob)
    if C.theme == "night":
        img.alpha_composite(stars_layer())
        d = ImageDraw.Draw(img)
        for i in range(10):
            x = (i * 197 + 80) % W; y = (i * 331 + 120) % 1500
            a = 0.5 + 0.5 * math.sin(t * 2.2 + i * 1.7); r = 4 + 8 * a
            d.polygon([(x, y - r * 2), (x + r * .5, y - r * .5), (x + r * 2, y), (x + r * .5, y + r * .5),
                       (x, y + r * 2), (x - r * .5, y + r * .5), (x - r * 2, y), (x - r * .5, y - r * .5)],
                      fill=(255, 235, 170, int(120 + 100 * a)))
    return img

def confetti(img, t0, t, n=70, origin=(W / 2, 900), seed=1, spread=1.0, cols=None):
    lt = t - t0
    if lt < 0 or lt > 2.6: return
    rng = np.random.default_rng(seed); d = ImageDraw.Draw(img)
    cols = cols or [CYAN, PINK, ORANGE, PURPLE, GREEN, YELLOW]
    for i in range(n):
        ang = rng.uniform(0, 2 * math.pi); sp = rng.uniform(250, 900) * spread
        c = cols[i % len(cols)]
        x = origin[0] + math.cos(ang) * sp * lt * 0.55
        y = origin[1] + math.sin(ang) * sp * lt * 0.55 + 900 * lt * lt * 0.5
        a = 1 - max(0, (lt - 1.6) / 1.0); s = rng.uniform(10, 22)
        if a > 0:
            if i % 3 == 0: d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=tuple(c) + (int(255 * a),))
            else: d.rounded_rectangle([x - s, y - s / 3, x + s, y + s / 3], 4, fill=tuple(c) + (int(255 * a),))

def glow(img, cx, cy, r, col, a=110):
    sp = Image.new("RGBA", (int(r * 2), int(r * 2)), (0, 0, 0, 0))
    yy, xx = np.mgrid[-r:r, -r:r]; dd = np.hypot(xx, yy) / r
    al = (np.clip(1 - dd, 0, 1) ** 2 * a).astype(np.uint8)
    arr = np.zeros((int(r * 2), int(r * 2), 4), np.uint8); arr[..., :3] = col; arr[..., 3] = al
    img.alpha_composite(Image.fromarray(arr, "RGBA"), (int(cx - r), int(cy - r)))

# ------------------------------------------------------------------ Szenen
def sc_hero(img, lt, t, sc):
    art = sc["art"]; lines = sc["lines"]
    if art == "logo":
        logo = load("logo.png"); p = ease_out_back(lt / 0.8)
        put(img, fit(logo, 860), W / 2, 820, scale=p, rot=(1 - p) * 8 + math.sin(t * 2) * 1.2)
        sub(img, lines[0], lt, 1260, 84, NAVY if C.theme == "bright" else TH()["ink"], 0.7, "head")
        sub(img, lines[1], lt, 1380, 84, TH()["a1"], 0.9, "head")
        confetti(img, T0["cur"] + 0.35, t, 80, (W / 2, 820), seed=3, cols=TH()["blobs"] + [YELLOW, PINK])
        return
    if "sub" in sc:  # Gruss-Hero (Ramadan)
        glow(img, W / 2, 760, 520, TH()["a1"], 120)
        specs = [(art[0], 330, -300, 820, -9), (art[2], 330, 300, 820, 9), (art[1], 600, 0, 720, 0)]
        for i, (nm, box, dx, cy, rot) in enumerate(specs):
            p = ease_out_back((lt - 0.15 - i * 0.18) / 0.6)
            put(img, design(nm, box), W / 2 + dx, cy + math.sin(t * 1.8 + i) * 12, scale=p, rot=rot + math.sin(t * 1.4 + i) * 2)
        p = ease_out_back((lt - 0.7) / 0.6)
        s = lines[0]; size = 150 if not is_ar(s) else 190
        kind = "script" if not is_ar(s) else "head"
        while size > 60 and tlen(s, size, kind) > 940: size -= 6
        txt(img, (W / 2, 1200), s, size, TH()["a1"], kind, alpha=min(1, p))
        sub(img, sc["sub"], lt, 1370, 56, TH()["ink"], 1.0)
        confetti(img, T0["cur"] + 0.5, t, 60, (W / 2, 760), seed=5, cols=[GOLD, (255, 230, 150), WHITE, INDIGO])
        return
    # Hook-Hero
    gap = min(330, 920 // max(1, len(art))); box = int(min(300, gap * 0.92))
    for i, nm in enumerate(art):
        cx = W / 2 + (i - (len(art) - 1) / 2) * gap
        p = ease_out_back((lt - 0.1 - i * 0.15) / 0.6)
        put(img, design(nm, box), cx, 560 + math.sin(t * 2 + i * 1.3) * 18, scale=p, rot=math.sin(t * 1.3 + i) * 5)
    for i, s in enumerate(lines):
        p = ease_out_cubic((lt - 0.5 - i * 0.35) / 0.5)
        col = TH()["ink"] if i == 0 else TH()["a1"]
        size = 120 if len(s) < 24 else 96
        ls = wrap(s, size, W - 120, "head") if is_ar(s) else [s]
        for j, ln in enumerate(ls):
            txt(img, (W / 2, 980 + i * 190 + j * 120 + (1 - p) * 40), ln, size, col, "head", alpha=p)

def sc_grid(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270)
    sub(img, sc["sub"], lt, 440, 50, TH()["sub"], 0.3)
    for i, nm in enumerate(sc["designs"]):
        col, row = i % 2, i // 2
        cx, cy = mx(300 + col * 480), 760 + row * 400
        p = ease_out_back((lt - 0.35 - i * 0.12) / 0.55)
        if p <= 0: continue
        fy = math.sin(t * 2 + i) * 8
        put(img, card_sprite(380, 340), cx, cy + fy, scale=p)
        put(img, design(nm, 270), cx, cy + fy - 4, scale=p, rot=math.sin(t * 1.6 + i) * 2)

SW_SHIFTS = [0, 45, 90, 135, 180, 220]
def sc_recolor(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270)
    sub(img, sc["sub"], lt, 440, 50, TH()["sub"], 0.3)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 900), W / 2, 960, scale=cp)
    step = 0.65; k = int(max(0, lt - 0.9) // step); k = min(k, len(SW_SHIFTS) - 1)
    tl = max(0, lt - 0.9) - k * step
    prev = SW_SHIFTS[k - 1] if k > 0 else 0; cur = SW_SHIFTS[k]
    tw = ease_in_out(tl / 0.3) if k > 0 else 1
    shift = int(round(prev + (cur - prev) * tw)) % 256
    nm = sc["design"]
    if cp > 0.3: put(img, hue_shifted(nm, 640, shift), W / 2, 850, scale=cp, rot=math.sin(t * 1.4) * 2)
    h0 = dom_hue(nm); d = ImageDraw.Draw(img)
    for i, sh in enumerate(SW_SHIFTS):
        sx = mx(190 + i * 140)
        sp_ = ease_out_back((lt - 0.5 - i * 0.07) / 0.4)
        if sp_ <= 0: continue
        active = (i == k and lt > 0.9); r = 46 * (1.2 if active else 1.0) * sp_
        if active: d.ellipse([sx - r - 12, 1340 - r - 12, sx + r + 12, 1340 + r + 12], outline=NAVY, width=7)
        d.ellipse([sx - r, 1340 - r, sx + r, 1340 + r], fill=hue_color(h0 + sh))

def sc_type(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 160)
    sub(img, sc["sub"], lt, 440, 48, TH()["sub"], 0.3)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 880), W / 2, 940, scale=cp)
    if cp > 0.3: put(img, design(sc["design"], 500), W / 2, 740, scale=cp, rot=math.sin(t * 1.5) * 1.5)
    s1, s2 = disp(sc["text1"]), disp(sc["text2"])
    k1 = "script" if not is_ar(s1) else "head"; size1 = 84 if not is_ar(s1) else 100
    n = int(max(0, lt - 1.0) * 12); shown = s1[:min(len(s1), n)]
    caret = "|" if (int(t * 2.5) % 2 == 0 and n < len(s1) + 6 and lt > 0.9) else ""
    f1 = font_for(s1, size1, k1); full = ImageDraw.Draw(Image.new("L", (4, 4))).textlength(s1, font=f1)
    if shown or caret:
        if is_ar(s1): txt(img, (W / 2 + full / 2, 1090), shown, size1, TH()["a1"] if C.theme == "night" else PINK, k1, "rm")
        else: txt(img, (W / 2 - full / 2, 1090), shown + caret, size1, PINK if C.theme == "bright" else GOLD, k1, "lm")
    if lt > 2.9:
        p = ease_out_cubic((lt - 2.9) / 0.5)
        k2 = "script" if not is_ar(s2) else "head"
        txt(img, (W / 2, 1230 + (1 - p) * 30), s2, 80 if not is_ar(s2) else 100, CYAN if C.theme == "bright" else (110, 80, 200), k2, alpha=p)

def sc_download(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 170)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 760), W / 2, 880, scale=cp)
    if cp > 0.3:
        put(img, checker(800, 680), W / 2, 880, scale=cp)
        put(img, design(sc["design"], 560), W / 2, 880, scale=cp, rot=math.sin(t * 1.5) * 2)
    bw, bh = 640, 150; press = 0.94 if 1.3 < lt < 1.5 else 1.0
    prog = ease_in_out((lt - 1.5) / 1.1); done = lt > 2.6; bp = ease_out_back((lt - 0.7) / 0.5)
    if bp > 0:
        b = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([20, 30, 20 + bw, 30 + bh], 75, fill=(0, 0, 0, 80))
        bd.rounded_rectangle([20, 20, 20 + bw, 20 + bh], 75, fill=(35, 200, 110) if done else (PINK if C.theme == "bright" else (230, 90, 150)))
        if 1.5 < lt <= 2.6: bd.rounded_rectangle([20, 20 + bh - 14, 20 + int(bw * prog), 20 + bh - 4], 6, fill=WHITE)
        label = sc["btn"][2] if done else (sc["btn"][1] if lt > 1.5 else sc["btn"][0])
        label = disp(label); f = font_for(label, 62)
        off = 0
        if done:
            bd.line([(20 + bw / 2 + 110, 20 + bh / 2), (20 + bw / 2 + 132, 20 + bh / 2 + 22), (20 + bw / 2 + 172, 20 + bh / 2 - 24)], fill=WHITE, width=12, joint="curve")
            off = -50
        bd.text((20 + bw / 2 + off, 20 + bh / 2 - 4), label, font=f, fill=WHITE, anchor="mm")
        put(img, b, W / 2, 1390, scale=bp * press)
    for i, c in enumerate(sc["chips"]):
        p = ease_out_back((lt - 2.6 - i * 0.15) / 0.45)
        if p <= 0: continue
        c = disp(c); f = font_for(c, 40)
        cw = int(ImageDraw.Draw(Image.new("L", (4, 4))).textlength(c, font=f)) + 90
        cx, cy = ([mx(290), mx(790), 540][i]), ([1530, 1530, 1630][i])
        ch = Image.new("RGBA", (cw + 20, 90), (0, 0, 0, 0)); col = TH()["chips"][i % 3]
        ImageDraw.Draw(ch).rounded_rectangle([10, 6, 10 + cw, 84], 40, fill=col)
        ImageDraw.Draw(ch).text((10 + cw / 2, 46), c, font=f, fill=NAVY if lum(col) > 150 else WHITE, anchor="mm")
        put(img, ch, cx, cy, scale=p)
    confetti(img, T0["cur"] + 2.7, t, 70, (W / 2, 1390), seed=7, spread=0.9, cols=TH()["blobs"] + [YELLOW])

@lru_cache(None)
def bundle_card(file, label, count, rtl, theme):
    w, h = 420, 560
    base = card_sprite(w, h, 44).copy(); pad = 60
    cov = load(file).resize((380, 380), Image.LANCZOS)
    m = Image.new("L", (380, 380), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 379, 379], 30, fill=255)
    base.paste(cov, (pad + 20, pad + 20), m)
    d = ImageDraw.Draw(base)
    l = disp(label); f = font_for(l, 56)
    d.text((pad + w / 2, pad + 450), l, font=f, fill=NAVY, anchor="mm")
    c = disp(count); fc = font_for(c, 38)
    d.text((pad + w / 2, pad + 508), c, font=fc, fill=(110, 118, 150), anchor="mm")
    return base

def sc_bundles(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 170)
    sub(img, sc["sub"], lt, 440, 50, TH()["sub"], 0.3)
    for i, (f, l, c) in enumerate(sc["bundles"]):
        col, row = i % 2, i // 2
        cx, cy = mx(290 + col * 500), 850 + row * 640
        p = ease_out_back((lt - 0.4 - i * 0.2) / 0.55)
        if p <= 0: continue
        put(img, bundle_card(f, l, c, C.rtl, C.theme), cx, cy + math.sin(t * 2 + i) * 8, scale=p, rot=(1 - p) * 8)

@lru_cache(None)
def mock(kind, name, label):
    w = h = 420
    im = card_sprite(w, h, 44).copy(); pad = 60; d = ImageDraw.Draw(im)
    des = design(name, 190)
    cx, cy = pad + w // 2, pad + 190
    if kind == "card":
        d.rounded_rectangle([cx - 150, cy - 130, cx + 150, cy + 130], 18, fill=(255, 244, 230), outline=(230, 200, 170), width=4)
        d.line([(cx, cy - 130), (cx, cy + 130)], fill=(230, 200, 170), width=3)
        im.alpha_composite(des, (cx - des.width // 2 + 70, cy - des.height // 2))
    elif kind == "invite":
        d.rounded_rectangle([cx - 105, cy - 150, cx + 105, cy + 150], 16, fill=(250, 240, 255), outline=(200, 170, 230), width=4)
        im.alpha_composite(fit(load(name), 150), (cx - 75, cy - 130))
        for k in range(3): d.rounded_rectangle([cx - 70, cy + 40 + k * 28, cx + 70 - k * 22, cy + 52 + k * 28], 6, fill=(200, 170, 230))
    elif kind == "tag":
        d.polygon([(cx - 120, cy - 60), (cx + 60, cy - 60), (cx + 130, cy), (cx + 60, cy + 60), (cx - 120, cy + 60)], fill=(255, 236, 200), outline=(230, 190, 120))
        d.ellipse([cx + 66, cy - 12, cx + 90, cy + 12], fill=(255, 255, 255), outline=(230, 190, 120), width=3)
        d.line([(cx + 78, cy), (cx + 160, cy - 110)], fill=(230, 120, 160), width=6)
        im.alpha_composite(fit(load(name), 120), (cx - 112, cy - 60))
    else:  # phone
        d.rounded_rectangle([cx - 100, cy - 160, cx + 100, cy + 160], 30, fill=(30, 36, 70))
        d.rounded_rectangle([cx - 88, cy - 140, cx + 88, cy + 140], 18, fill=WHITE)
        im.alpha_composite(fit(load(name), 150), (cx - 75, cy - 120))
        for k in range(2): d.rounded_rectangle([cx - 70, cy + 50 + k * 26, cx + 70 - k * 30, cy + 60 + k * 26], 5, fill=(190, 196, 220))
    lab = disp(label); d.text((pad + w // 2, pad + 370), lab, font=font_for(lab, 44), fill=NAVY, anchor="mm")
    return im

def sc_usecases(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 150)
    for i, (label, kind, nm) in enumerate(sc["tiles"]):
        col, row = i % 2, i // 2
        cx, cy = mx(290 + col * 500), 800 + row * 560
        p = ease_out_back((lt - 0.4 - i * 0.25) / 0.55)
        if p <= 0: continue
        put(img, mock(kind, nm, label), cx, cy + math.sin(t * 2 + i) * 8, scale=p, rot=(1 - p) * -8)

def sc_license(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 170)
    icons = ["check", "tag"]
    for i, s in enumerate(sc["lines"]):
        p = ease_out_back((lt - 0.5 - i * 0.7) / 0.6)
        if p <= 0: continue
        y = 760 + i * 420
        row = Image.new("RGBA", (960, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(row)
        row.alpha_composite(card_sprite(880, 280, 44), (-20, -20))
        ix = 150 if not C.rtl else 810
        col = (35, 200, 110) if i == 0 else ORANGE
        d.ellipse([ix - 62, 170 - 62, ix + 62, 170 + 62], fill=col)
        if i == 0: d.line([(ix - 28, 172), (ix - 6, 196), (ix + 32, 146)], fill=WHITE, width=14, joint="curve")
        else:
            d.polygon([(ix - 34, 150), (ix + 10, 150), (ix + 36, 172), (ix + 10, 196), (ix - 34, 196)], fill=WHITE)
            d.ellipse([ix + 4, 166, ix + 16, 178], fill=col)
        lines = wrap(s, 50, 560, "body")
        for j, ln in enumerate(lines):
            tx = 530 if not C.rtl else 440
            d.text((tx, 170 + (j - (len(lines) - 1) / 2) * 66), ln, font=font_for(ln, 50), fill=NAVY, anchor="mm")
        put(img, row, W / 2, y, scale=p)

def sc_spotlight(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 150)
    cp = ease_out_back((lt - 0.25) / 0.6)
    glow(img, W / 2, 880, 560, GOLD, 90)
    put(img, card_sprite(880, 840), W / 2, 880, scale=cp)
    if cp > 0.3: put(img, design(sc["design"], 600), W / 2, 850, scale=cp, rot=math.sin(t * 1.4) * 2.5)
    d = ImageDraw.Draw(img)
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 2.4 + i * 1.3)
        x = [260, 820, 180, 880, 330, 760, 210, 860][i]; y = [560, 600, 900, 980, 1180, 1220, 760, 760][i]; r = (6 + 12 * a) * min(1, cp)
        d.polygon([(x, y - r * 2), (x + r * .5, y - r * .5), (x + r * 2, y), (x + r * .5, y + r * .5), (x, y + r * 2), (x - r * .5, y + r * .5), (x - r * 2, y), (x - r * .5, y - r * .5)], fill=(255, 215, 100, 255))
    p = ease_out_cubic((lt - 0.9) / 0.5)
    nm = sc["name"]; size = 64
    ls = wrap(nm, size, 820, "head" if is_ar(nm) else "body")
    for j, ln in enumerate(ls): txt(img, (W / 2, 1405 + j * 80 + (1 - p) * 30), ln, size, TH()["ink"], "body", alpha=p)
    q = ease_out_back((lt - 1.4) / 0.5)
    if q > 0:
        ch = pill_sprite(sc["cat"], 56, GOLD, NAVY, "body"); put(img, ch, W / 2, 1405 + len(ls) * 80 + 60, scale=q)

def sc_cta(img, lt, t, sc):
    logo = load("logo.png"); p = ease_out_back(lt / 0.7)
    names = sc.get("orbit") or (["r10293.png", "r10483.png", "r10485.png", "r10111.png", "r10143.png", "r10179.png", "r10116.png", "r10479.png"]
                                if C.theme == "night" else ["d1.png", "d2.png", "d3.png", "d4.png", "d5.png", "d6.png", "d7.png", "d8.png"])
    for i, nm in enumerate(names):
        a = t * 0.5 + i * 2 * math.pi / len(names)
        cx = W / 2 + math.cos(a) * 430; cy = 700 + math.sin(a) * 400
        pp = ease_out_back((lt - 0.2 - i * 0.08) / 0.5)
        put(img, design(nm, 210), cx, cy, scale=pp * 0.9, rot=math.sin(t + i) * 8)
    put(img, card_sprite(760, 520, 60), W / 2, 700, scale=p)
    put(img, fit(logo, 640), W / 2, 700, scale=p, rot=math.sin(t * 2) * 1.2)
    l = sc["lines"]
    sub(img, l[0], lt, 1240, 84, TH()["ink"], 0.6)
    sub(img, l[1], lt, 1350, 54, TH()["a1"], 0.9)
    sub(img, l[2], lt, 1430, 44, TH()["ink"], 1.1)


# ------------------------------------------------------------------ Figur "Palmy" (selbst gezeichnet, keine fremden Rechte)
TALK = {"a": 0.0}
ENVS = []
MW, MH = 760, 1000

def _frond(d, ox, oy, ang, length, wmax, droop, col, rib, SS):
    pts_l, pts_r, mid = [], [], []
    a = math.radians(ang); dx, dy = math.sin(a), -math.cos(a)
    nx, ny = -dy, dx
    for k in range(25):
        u = k / 24.0
        bx = ox + dx * u * length + (1 if dx >= 0 else -1) * droop * u * u * length * 0.55 * abs(math.cos(a)) * 0
        by = oy + dy * u * length + droop * u * u * length * 0.55
        bx += (1 if dx >= 0 else -1) * 0.12 * u * u * length * abs(dx) * 0.0
        w = wmax * (math.sin(math.pi * min(1, u * 1.05)) ** 0.7) * (1 - 0.15 * u)
        pts_l.append(((bx + nx * w) * SS, (by + ny * w) * SS)); pts_r.append(((bx - nx * w) * SS, (by - ny * w) * SS))
        mid.append((bx * SS, by * SS))
    d.polygon(pts_l + pts_r[::-1], fill=col)
    d.line(mid, fill=rib, width=int(5 * SS), joint="curve")

def palmy(t, talk=0.0, mood="talk"):
    """Gibt ein RGBA-Sprite (MW x MH) zurueck. talk = Mundoeffnung 0..1."""
    SS = 2
    im = Image.new("RGBA", (MW * SS, MH * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = MW / 2, 440; bob = math.sin(t * 2.2) * 6
    cy += bob
    def E(x0, y0, x1, y1, **k): d.ellipse([x0 * SS, y0 * SS, x1 * SS, y1 * SS], **k)
    def R(x0, y0, x1, y1, r, **k): d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], r * SS, **k)
    # Bodenschatten
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([(cx - 220) * SS, 905 * SS, (cx + 220) * SS, 965 * SS], fill=(20, 24, 60, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * SS)))
    d = ImageDraw.Draw(im)
    # hintere Wedel
    cols = [(46, 150, 84), (66, 176, 98)]
    ribs = [(30, 110, 62), (40, 130, 74)]
    order = [(-78, 300, 0), (78, 300, 1), (-48, 340, 1), (48, 340, 0)]
    for i, (a, L, c) in enumerate(order):
        sway = math.sin(t * 1.6 + i * 1.3) * 5
        _frond(d, cx, cy - 10, a + sway, L, 40, 0.9, cols[c], ribs[c], SS)
    # Koerper
    R(cx - 190, cy - 20, cx + 190, 930, 190, fill=(172, 108, 62))
    for k, yy in enumerate([700, 770, 840]):
        d.arc([(cx - 190) * SS, (yy - 40) * SS, (cx + 190) * SS, (yy + 40) * SS], 20, 160, fill=(138, 84, 46), width=int(8 * SS))
    for (px, py, col) in [(cx - 90, 880, (0, 176, 240)), (cx + 20, 905, (255, 80, 160)), (cx + 100, 870, (255, 205, 40))]:
        E(px - 24, py - 24, px + 24, py + 24, fill=col)
    # Gesicht
    E(cx - 150, cy + 60, cx + 150, cy + 330, fill=(255, 230, 196))
    # Arme
    wave = math.sin(t * 7) * 18 if mood == "wave" else 0
    ay = cy + 330
    d.line([((cx - 185) * SS, ay * SS), ((cx - 255) * SS, (ay + 90) * SS)], fill=(172, 108, 62), width=int(36 * SS))
    E(cx - 285, ay + 68, cx - 225, ay + 128, fill=(255, 230, 196))
    if mood == "wave":
        ex, ey = cx + 270 + wave, ay - 150
        d.line([((cx + 185) * SS, ay * SS), (ex * SS, ey * SS)], fill=(172, 108, 62), width=int(36 * SS))
        E(ex - 32, ey - 52, ex + 32, ey + 6, fill=(255, 230, 196))
    elif mood == "cta":
        ex, ey = cx + 255, ay - 60 + math.sin(t * 3) * 10
        d.line([((cx + 185) * SS, ay * SS), (ex * SS, ey * SS)], fill=(172, 108, 62), width=int(36 * SS))
        E(ex - 32, ey - 40, ex + 32, ey + 22, fill=(255, 230, 196))
    else:
        d.line([((cx + 185) * SS, ay * SS), ((cx + 255) * SS, (ay + 90) * SS)], fill=(172, 108, 62), width=int(36 * SS))
        E(cx + 225, ay + 68, cx + 285, ay + 128, fill=(255, 230, 196))
    # vordere Wedel
    for i, (a, L, c) in enumerate([(-18, 360, 0), (18, 360, 1), (0, 300, 0)]):
        sway = math.sin(t * 1.6 + i * 2.1 + 1) * 4
        _frond(d, cx, cy - 10, a + sway, L, 38, 0.7, cols[c], ribs[c], SS)
    # Augen
    blink = (t % 3.4) > 3.28
    for sx in (-62, 62):
        ex, ey = cx + sx, cy + 150
        h = 6 if blink else 40
        E(ex - 32, ey - h, ex + 32, ey + h, fill=WHITE, outline=(60, 40, 40), width=int(3 * SS))
        if not blink:
            E(ex - 17, ey - 22, ex + 17, ey + 20, fill=(40, 30, 50)); E(ex - 8, ey - 16, ex + 2, ey - 6, fill=WHITE)
        d.arc([(ex - 34) * SS, (ey - 84) * SS, (ex + 34) * SS, (ey - 30) * SS], 200, 340, fill=(110, 70, 50), width=int(7 * SS))
    E(cx - 128, cy + 196, cx - 74, cy + 236, fill=(255, 160, 170)); E(cx + 74, cy + 196, cx + 128, cy + 236, fill=(255, 160, 170))
    # Mund
    my = cy + 262; a = max(0.0, min(1.0, talk))
    if a < 0.08 and mood != "cta":
        d.arc([(cx - 44) * SS, (my - 28) * SS, (cx + 44) * SS, (my + 28) * SS], 15, 165, fill=(120, 50, 60), width=int(8 * SS))
    else:
        a = max(a, 0.35) if mood == "cta" and a < 0.35 else a
        hgt = 10 + 62 * a; wd = 34 + 18 * a
        E(cx - wd, my - hgt / 2, cx + wd, my + hgt / 2, fill=(120, 36, 56))
        E(cx - wd * 0.6, my + hgt * 0.05, cx + wd * 0.6, my + hgt / 2 - 1, fill=(240, 110, 120))
    return im.resize((MW, MH), Image.LANCZOS)

def bubble(img, lines, lt, cy, size=84, col=None, delay=0.1):
    p = ease_out_back((lt - delay) / 0.5)
    if p <= 0: return
    ls = []
    for s in lines: ls += wrap(s, size, 820, "head" if is_ar(s) else "body")
    bw, bh = 900, 70 + len(ls) * (size + 22)
    sp = Image.new("RGBA", (bw + 100, bh + 200), (0, 0, 0, 0))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([50, 66, 50 + bw, 66 + bh], 60, fill=(10, 14, 40, 80))
    sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    dd = ImageDraw.Draw(sp)
    dd.rounded_rectangle([50, 50, 50 + bw, 50 + bh], 60, fill=WHITE)
    dd.polygon([(50 + bw / 2 - 40, 49 + bh), (50 + bw / 2 + 40, 49 + bh), (50 + bw / 2, 49 + bh + 80)], fill=WHITE)
    for j, ln in enumerate(ls):
        c = col or (NAVY if j == 0 else TH()["a1"])
        f = font_for(ln, size, "head" if is_ar(ln) else "body")
        dd.text((50 + bw / 2, 50 + 35 + (j + 0.5) * (size + 22) - 4), disp(ln), font=f, fill=NAVY if j == 0 or len(ls) == 1 else c, anchor="mm")
    put(img, sp, W / 2, cy, scale=p)

def sc_mascot(img, lt, t, sc):
    mood = sc["mood"]; talk = TALK["a"]
    glow(img, W / 2, 1380, 520, TH()["a2"], 70)
    if mood in ("wave", "cta"):
        logo = load("logo.png"); p = ease_out_back(lt / 0.7)
        put(img, fit(logo, 560), W / 2, 400, scale=p, rot=math.sin(t * 2) * 1.2)
        by = 880
    else:
        by = 780
        for i, nm in enumerate(sc.get("art", [])):
            pp = ease_out_back((lt - 0.3 - i * 0.2) / 0.55)
            put(img, design(nm, 330), W / 2 + (-1 if i == 0 else 1) * 270, 360 + math.sin(t * 2 + i) * 14, scale=pp, rot=math.sin(t * 1.4 + i) * 5)
    bubble(img, sc["bubble"], lt, by, 76 if mood != "cta" else 88)
    pm = ease_out_back((lt - 0.05) / 0.6)
    put(img, palmy(t, talk, mood), W / 2, 1390, scale=0.88 * pm)
    if sc.get("foot"):
        fl = wrap(sc["foot"], 34, 900, "body")
        for j, ln in enumerate(fl): txt(img, (W / 2, 612 + j * 42), ln, 34, TH()["sub"], "body", alpha=ease_out_cubic((lt - 1.0) / 0.5))
    if mood == "cta": confetti(img, T0["cur"] + 0.6, t, 70, (W / 2, 1100), seed=9, cols=TH()["blobs"] + [YELLOW, PINK])

def sc_points(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 170)
    cols = [GREEN, ORANGE, PINK]
    for i, s in enumerate(sc["points"]):
        p = ease_out_back((lt - 0.5 - i * 0.55) / 0.6)
        if p <= 0: continue
        y = 700 + i * 300
        row = Image.new("RGBA", (960, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(row)
        row.alpha_composite(card_sprite(880, 200, 44), (-20, 0))
        ix = 150 if not C.rtl else 810
        d.ellipse([ix - 58, 140 - 58, ix + 58, 140 + 58], fill=cols[i % 3])
        d.line([(ix - 26, 142), (ix - 6, 164), (ix + 30, 118)], fill=WHITE, width=13, joint="curve")
        ls = wrap(s, 50, 560, "body")
        for j, ln in enumerate(ls):
            d.text((540 if not C.rtl else 430, 140 + (j - (len(ls) - 1) / 2) * 62), disp(ln), font=font_for(ln, 50), fill=NAVY, anchor="mm")
        put(img, row, W / 2, y + 40, scale=p)
    sub(img, sc["sub"], lt, 1640, 56, TH()["a1"], 2.3, "body")

def sc_fresh(img, lt, t, sc):
    headline(img, sc["head"], lt, CUR_COL["c"], 270, 170)
    sub(img, sc["sub"], lt, 440, 50, TH()["sub"], 0.3)
    ds = sc["designs"]; slots = 6
    for i, nm in enumerate(ds):
        slot = i % slots; t_in = 0.5 + i * 0.55
        # alte Karte im Slot wird von der neuen ersetzt
        nxt = (0.5 + (i + slots) * 0.55) if i + slots < len(ds) else 1e9
        if lt < t_in or lt >= nxt: continue
        p = ease_out_back((lt - t_in) / 0.5)
        col, row = slot % 2, slot // 2
        cx, cy = mx(300 + col * 480), 760 + row * 400
        fy = math.sin(t * 2 + slot) * 8
        put(img, card_sprite(380, 340), cx, cy + fy, scale=p)
        put(img, design(nm, 270), cx, cy + fy - 4, scale=p, rot=math.sin(t * 1.6 + slot) * 2)
        if lt - t_in < 1.4:
            bp = ease_out_back((lt - t_in - 0.2) / 0.35)
            put(img, pill_sprite(sc["badge"], 40, GOLD, NAVY, "body"), cx + (-1 if C.rtl else 1) * 130, cy - 170 + fy, scale=bp * 0.8, rot=-8)

SCENES = dict(mascot=sc_mascot, points=sc_points, fresh=sc_fresh, hero=sc_hero, grid=sc_grid, recolor=sc_recolor, type=sc_type, download=sc_download,
              bundles=sc_bundles, usecases=sc_usecases, license=sc_license, spotlight=sc_spotlight, cta=sc_cta)
MIN_DUR = dict(mascot=3.6, points=7.5, fresh=6.0, hero=3.6, grid=4.6, recolor=5.6, type=5.4, download=5.4, bundles=5.2, usecases=5.2,
               license=5.2, spotlight=4.6, cta=4.4)

# ------------------------------------------------------------------ WAV / Timeline
def read_wav(path):
    with open(path, "rb") as f: b = f.read()
    assert b[:4] == b"RIFF"
    pos = 12; fmt = None; data = None
    while pos < len(b) - 8:
        cid = b[pos:pos + 4]; sz = struct.unpack("<I", b[pos + 4:pos + 8])[0]
        body = b[pos + 8:pos + 8 + sz]
        if cid == b"fmt ": fmt = struct.unpack("<HHIIHH", body[:16])
        elif cid == b"data": data = body
        pos += 8 + sz + (sz & 1)
    tag, ch, sr, _, _, bits = fmt
    if tag == 3 and bits == 32: x = np.frombuffer(data, "<f4").astype(np.float64)
    elif tag == 1 and bits == 16: x = np.frombuffer(data, "<i2").astype(np.float64) / 32768
    elif tag == 1 and bits == 32: x = np.frombuffer(data, "<i4").astype(np.float64) / 2 ** 31
    elif tag == 0xFFFE and bits == 32: x = np.frombuffer(data, "<f4").astype(np.float64)
    else: raise ValueError(f"WAV-Format {fmt}")
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    return x, sr

def vkey(lang, text): return hashlib.sha1(f"{lang}|{text}".encode("utf8")).hexdigest()[:16]

def clean_voice(x, sr):
    """Entfernt Klicks: kurze Ein-/Ausblendungen an Rand und an jeder Satzluecke (exakte Nullen)."""
    x = x.copy(); n = int(0.012 * sr)
    def fade_in(a):
        m = min(n, len(x) - a)
        if m > 0: x[a:a + m] *= np.linspace(0, 1, m)
    def fade_out(b):
        m = min(n, b)
        if m > 0: x[b - m:b] *= np.linspace(1, 0, m)
    z = np.concatenate([[0], (np.abs(x) < 1e-9).astype(int), [0]]); d = np.diff(z)
    for st, en in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        if en - st >= 0.2 * sr:
            fade_out(st); fade_in(en)
    fade_in(0); fade_out(len(x))
    return np.concatenate([x, np.zeros(int(0.05 * sr))])

def voice_for(lang, text, novoice):
    p = os.path.join(VOICE, vkey(lang, text) + ".wav")
    if novoice or not os.path.exists(p):
        if not novoice: print("FEHLT:", lang, text[:40])
        n = max(2.0, len(text.split()) * 0.48)
        return np.zeros(int(n * 24000)), 24000
    x, sr = read_wav(p)
    return clean_voice(x, sr), sr

T0 = {"cur": 0.0}
CUR_COL = {"c": CYAN}
LEAD = 0.55

def build_timeline(vid, lang, novoice):
    scenes = content.VIDEOS[vid][lang]; bounds = [0.0]; voices = []
    for sc in scenes:
        x, sr = voice_for(lang, content.vtext(lang, sc), novoice); voices.append((x, sr))
        dur = max(MIN_DUR[sc["kind"]], LEAD + len(x) / sr + 1.1)
        bounds.append(bounds[-1] + dur)
    ENVS.clear()
    for x, sr in voices:
        hop = int(sr / FPS); n = len(x) // hop
        e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) if n else np.zeros(1)
        e = np.clip(e / (np.percentile(e, 90) + 1e-9), 0, 1) if e.max() > 0 else e
        e = np.convolve(e, np.ones(3) / 3, mode="same"); ENVS.append(e)
    return scenes, bounds, voices

# ------------------------------------------------------------------ Frame
def frame(f, scenes, bounds):
    t = f / FPS
    s = max(i for i in range(len(scenes)) if t >= bounds[i])
    sc = scenes[s]
    col = TH()["scene"][s % len(TH()["scene"])]
    CUR_COL["c"] = col; T0["cur"] = bounds[s]
    lt = max(0, t - bounds[s] - (0.1 if s > 0 else 0))
    k = int((t - (bounds[s] + LEAD)) * FPS)
    TALK["a"] = float(ENVS[s][k]) if ENVS and 0 <= k < len(ENVS[s]) else 0.0
    img = background(t, col)
    SCENES[sc["kind"]](img, lt, t, sc)
    for i in range(1, len(scenes)):
        d = t - (bounds[i] - 0.25)
        if 0 <= d <= 0.5:
            p = d / 0.5; left = -W + 2 * W * ease_in_out(p)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).polygon([(left + 120, 0), (left + W + 120, 0), (left + W - 120, H), (left - 120, H)],
                                        fill=tuple(TH()["scene"][i % len(TH()["scene"])]) + (255,))
            img.alpha_composite(lay)
    return img.convert("RGB")

# ------------------------------------------------------------------ Audio (alles selbst synthetisiert)
SR = 44100
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

def make_audio(path, scenes, bounds, voices):
    dur = bounds[-1]; out = np.zeros(int((dur + 1) * SR)); vox = np.zeros_like(out)
    def add(buf, t, sig, g=1.0):
        s = int(t * SR)
        if s < 0 or s >= len(buf): return
        e = min(len(buf), s + len(sig)); buf[s:e] += g * sig[: e - s]
    def pad(f, d=2.2, amp=0.05):
        x = np.arange(int(d * SR)) / SR
        env = (1 - np.exp(-x / 0.18)) * np.exp(-x * 1.1) * np.minimum(1, (d - x) / 0.2)
        return amp * env * (np.sin(2 * np.pi * f * x) + 0.2 * np.sin(4 * np.pi * f * x))
    def pluck(f, d=0.5, decay=9, amp=0.2, harm=0.35):
        x = np.arange(int(d * SR)) / SR; env = np.exp(-x * decay) * (1 - np.exp(-x / 0.02))
        return amp * env * (np.sin(2 * np.pi * f * x) + harm * np.sin(4 * np.pi * f * x) + 0.12 * np.sin(6 * np.pi * f * x))
    night = (C.theme == "night")
    chords = ([(45, [57, 60, 64, 69]), (41, [53, 57, 60, 65]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 67])] if night
              else [(48, [60, 64, 67, 72]), (45, [57, 60, 64, 69]), (41, [57, 60, 65, 69]), (43, [59, 62, 67, 71])])
    beat = 0.5; t = 0.0; bar = 0
    while t < dur - 0.8:
        root, notes = chords[bar % 4]
        add(out, t, pad(midi(root), 2.2, 0.05))
        for i in range(8):
            add(out, t + i * beat / 2, pluck(midi(notes[[0, 1, 2, 3, 2, 1, 2, 3][i]]), 0.45, 8, 0.04))
        t += 4 * beat; bar += 1
    # Stimme + Ducking
    duck = np.ones(len(out)); spans = []
    for (x, sr), b in zip(voices, bounds):
        if len(x) == 0: continue
        y = np.interp(np.arange(int(len(x) * SR / sr)) / SR * sr, np.arange(len(x)), x)
        st = b + LEAD; add(vox, st, y, 1.5); spans.append((st, st + len(y) / SR))
    for a, e in spans: duck[int(max(0, a - 0.2) * SR):int((e + 0.3) * SR)] = 0.55
    w = int(0.45 * SR); cs = np.cumsum(np.pad(duck, (w // 2, w - w // 2), mode="edge")); duck = (cs[w:w + len(duck)] - cs[:len(duck)]) / w
    # Effekte: weich, ohne harte Einsaetze; nie in den 0,45 s direkt nach Satzende (dort entstand frueher der Eindruck von Klicken)
    fx = np.zeros_like(out); rng = np.random.default_rng(5)
    def safe(t):
        for a, e in spans:
            if e <= t < e + 0.8: return e + 0.8
        return t
    def whoosh(d=0.6, amp=0.055):
        n = int(d * SR); u = np.arange(n) / n; nz = rng.standard_normal(n); y = np.zeros(n); s = 0.0
        al = 0.02 + 0.22 * np.sin(np.pi * u) ** 2
        for i in range(n): s += al[i] * (nz[i] - s); y[i] = s
        y /= (np.abs(y).max() + 1e-9)
        return amp * y * np.sin(np.pi * u) ** 2
    def bloop(f, d=0.26, amp=0.045):
        x = np.arange(int(d * SR)) / SR; u = x / d; ph = 2 * np.pi * np.cumsum(f * (1 + 0.5 * u)) / SR
        return amp * np.sin(ph) * (1 - np.exp(-x / 0.012)) * np.exp(-x * 11) * np.minimum(1, (d - x) / 0.03)
    def chime(f=1046.5, amp=0.035):
        out_ = np.zeros(int(1.3 * SR))
        for k_, r in enumerate([1.0, 1.26, 1.5, 2.0]):
            x = np.arange(int(0.9 * SR)) / SR; s = amp * np.sin(2 * np.pi * f * r * x) * (1 - np.exp(-x / 0.01)) * np.exp(-x * 4.5) * np.minimum(1, (0.9 - x) / 0.1)
            o = int(k_ * 0.07 * SR); out_[o:o + len(s)] += s
        return out_
    for i in range(1, len(scenes)):
        add(fx, bounds[i] - 0.3, whoosh())
    for s_i, sc in enumerate(scenes):
        t0 = bounds[s_i] + (0.1 if s_i > 0 else 0)
        if sc["kind"] in ("recolor", "x_edit"):
            for k_ in range(1, 6): add(fx, safe(t0 + 0.9 + k_ * 0.65 + 0.1), bloop(520 * 1.12 ** k_))
        if sc["kind"] in ("download", "x_download"): add(fx, safe(t0 + 2.6), chime(), 1.0)
        if sc["kind"] in ("x_open", "x_cta") or (sc["kind"] == "hero" and sc.get("art") == "logo"): add(fx, safe(bounds[s_i] + 0.35), chime(784), 1.0)
        if sc["kind"] == "mascot" and sc.get("mood") == "cta": add(fx, safe(bounds[s_i] + 0.6), chime(784), 1.0)
        if sc["kind"] in ("fresh", "x_fresh"):
            for j in range(len(sc.get("designs", range(4)))): add(fx, safe(t0 + 0.5 + j * 0.55), bloop(660 + 40 * (j % 4), 0.2, 0.03))
    if os.environ.get("NOFX") == "1": fx[:] = 0  # Effekte abschaltbar: NOFX=1 python3 engine.py render ...
    mix = out * 0.42 * duck + vox + fx
    mix *= np.minimum(1, np.clip((dur - np.arange(len(mix)) / SR) / 1.0, 0, 1))
    mix /= max(1.0, np.abs(mix).max() / 0.9)
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return spans

def srt_time(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def write_srt(path, scenes, spans):
    with open(path, "w", encoding="utf8") as f:
        for i, (sc, (a, e)) in enumerate(zip(scenes, spans), 1):
            text = sc["voice"].replace(content.URL_EN, "palmandcolor.com").replace(content.URL_AR, "palmandcolor.com")
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(e)}\n{text}\n\n")

def render(vid, lang, novoice=False, stills=False):
    C.lang = lang; C.rtl = (lang == "ar"); C.theme = content.VIDEOS[vid]["theme"]
    scenes, bounds, voices = build_timeline(vid, lang, novoice)
    nf = int(bounds[-1] * FPS)
    os.makedirs(OUT, exist_ok=True); base = os.path.join(OUT, f"{vid}_{lang}{os.environ.get('SUFFIX', '')}")
    if stills:
        d = os.path.join(os.environ.get("STILLS_DIR", "/tmp"), f"{vid}_{lang}{os.environ.get('SUFFIX', '')}"); os.makedirs(d, exist_ok=True)
        for i, sc in enumerate(scenes):
            for j, off in enumerate([1.2, 2.6, 3.4]):
                tt = bounds[i] + off
                if tt < bounds[i + 1]: frame(int(tt * FPS), scenes, bounds).save(os.path.join(d, f"s{i}_{sc['kind']}_{j}.png"))
        print("stills", d, "dauer", round(bounds[-1], 1)); return
    wav = base + ".tmp.wav"
    spans = make_audio(wav, scenes, bounds, voices)
    write_srt(base + ".srt", scenes, spans)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", "-preset", "medium",
                           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", base + ".mp4"], stdin=subprocess.PIPE)
    for f in range(nf):
        ff.stdin.write(frame(f, scenes, bounds).tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav)
    print("fertig", base + ".mp4", round(bounds[-1], 1), "s")

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "render":
        render(a[2], a[3], "--novoice" in a, "--stills" in a)
