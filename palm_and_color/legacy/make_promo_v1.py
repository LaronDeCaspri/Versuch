"""Palm and Color - Promo (1080x1920, 30fps).
Find it. Edit it. Download it.  Nutzt Logo/Designs/Schriften von palmandcolor.com."""
import os, sys, wave, subprocess, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
W, H, FPS = 1080, 1920, 30
DUR = 27.5
NF = int(DUR * FPS)

NAVY = (29, 37, 71)
CREAM = (255, 249, 238)
CYAN = (0, 176, 240)
PINK = (255, 80, 160)
ORANGE = (255, 150, 30)
PURPLE = (150, 90, 220)
GREEN = (50, 200, 120)
YELLOW = (255, 205, 40)
BRAND = [CYAN, PINK, ORANGE, PURPLE, GREEN, YELLOW]

BOUNDS = [0, 3.2, 8.2, 13.2, 18.2, 23.2, DUR]
SCENE_COL = [CYAN, PINK, ORANGE, PURPLE, GREEN, CYAN]

def F(name, size):
    return ImageFont.truetype(os.path.join(A, name), size, layout_engine=ImageFont.Layout.RAQM)
ANTON = lambda s: F("anton-400-normal-latin.ttf", s)
CAIRO = lambda s: F("cairo-700-normal-latin.ttf", s)
CAIRO_AR = lambda s: F("cairo-700-normal-arabic.ttf", s)
PACI = lambda s: F("pacifico-400-normal-latin.ttf", s)

def ease_out_cubic(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def ease_in_out(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def ease_out_back(x):
    x = min(1, max(0, x)); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

@lru_cache(None)
def load(name):
    return Image.open(os.path.join(A, name)).convert("RGBA")

def fit(im, box):
    s = min(box / im.width, box / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

@lru_cache(None)
def design(name, box):
    return fit(load(name), box)

@lru_cache(None)
def hue_shifted(name, box, shift):
    im = design(name, box)
    r, g, b, a = im.split()
    hsv = np.array(Image.merge("RGB", (r, g, b)).convert("HSV"))
    hsv[..., 0] = (hsv[..., 0].astype(int) + shift) % 256
    rgb = Image.fromarray(hsv, "HSV").convert("RGB")
    out = rgb.copy(); out.putalpha(a)
    return out

@lru_cache(None)
def card_sprite(w, h, r=48, shadow=True):
    pad = 60
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 14, pad + w, pad + h + 14], r, fill=(29, 37, 71, 70))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(im).rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=(255, 255, 255, 255))
    return im

@lru_cache(None)
def checker(w, h, r=36, sq=36):
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(0, h, sq):
        for x in range(0, w, sq):
            c = (236, 238, 244) if ((x // sq + y // sq) % 2) else (255, 255, 255)
            d.rectangle([x, y, x + sq, y + sq], fill=c)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    im.putalpha(m)
    return im

def put(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0 or scale <= 0:
        return
    if scale != 1.0:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if rot:
        sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        sp = sp.copy(); a = sp.getchannel("A").point(lambda v: int(v * alpha)); sp.putalpha(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def txt(img, xy, s, font, fill, anchor="mm", stroke=0, stroke_fill=None, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 1.0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).text(xy, s, font=font, fill=fill + (int(255 * alpha),), anchor=anchor,
                                   stroke_width=stroke, stroke_fill=(stroke_fill or fill) + (int(255 * alpha),))
        img.alpha_composite(layer)
    else:
        ImageDraw.Draw(img).text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke,
                                 stroke_fill=stroke_fill or fill)

def headline(img, s, lt, col, y=300, size=190):
    """Anton-Headline auf farbigem Marker, springt ein."""
    p = ease_out_back(lt / 0.5)
    if p <= 0: return
    f = ANTON(size)
    d = ImageDraw.Draw(img)
    bb = d.textbbox((0, 0), s, font=f, anchor="lt")
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + 110, th + 70
    sp = Image.new("RGBA", (pw + 40, ph + 40), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sp)
    sd.rounded_rectangle([20, 26, 20 + pw, 26 + ph], 44, fill=(29, 37, 71, 60))
    sd.rounded_rectangle([20, 14, 20 + pw, 14 + ph], 44, fill=col)
    sd.text((20 + pw / 2, 14 + ph / 2 + 4), s, font=f, fill=(255, 255, 255), anchor="mm")
    put(img, sp, W / 2, y, scale=p, rot=(1 - p) * -6 + math.sin(lt * 2) * 0.6)

def sub(img, s, lt, y, size=56, col=NAVY, delay=0.0):
    p = ease_out_cubic((lt - delay) / 0.5)
    txt(img, (W / 2, y + (1 - p) * 40), s, CAIRO(size), col, alpha=p)

def background(t, col):
    """Creme + weiche Farbblobs, leicht bewegt."""
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, c in enumerate([col, PINK, YELLOW, CYAN]):
        cx = W * (0.15 + 0.7 * ((i * 0.37) % 1)) + math.sin(t * 0.6 + i) * 70
        cy = H * (0.12 + 0.25 * i) + math.cos(t * 0.5 + i * 2) * 60
        r = 360 + 40 * i
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (46,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(120)))
    return img

def confetti(img, t0, t, n=70, origin=(W / 2, 900), seed=1, spread=1.0):
    lt = t - t0
    if lt < 0 or lt > 2.6: return
    rng = np.random.default_rng(seed)
    d = ImageDraw.Draw(img)
    for i in range(n):
        ang = rng.uniform(0, 2 * math.pi); sp = rng.uniform(250, 900) * spread
        c = BRAND[i % len(BRAND)]
        x = origin[0] + math.cos(ang) * sp * lt * 0.55
        y = origin[1] + math.sin(ang) * sp * lt * 0.55 + 900 * lt * lt * 0.5
        a = 1 - max(0, (lt - 1.6) / 1.0)
        s = rng.uniform(10, 22)
        if a > 0:
            if i % 3 == 0:
                d.ellipse([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=c + (int(255 * a),))
            else:
                d.rounded_rectangle([x - s, y - s / 3, x + s, y + s / 3], 4, fill=c + (int(255 * a),))

# ------------------------------------------------------------- Szenen
def scene_intro(img, lt, t):
    logo = load("logo.png")
    p = ease_out_back(lt / 0.8)
    put(img, fit(logo, 860), W / 2, 820, scale=p, rot=(1 - p) * 8 + math.sin(t * 2) * 1.2)
    sub(img, "Digital designs.", lt, 1260, 84, NAVY, 0.7)
    sub(img, "Instant download.", lt, 1370, 84, PINK, 0.9)
    confetti(img, 0.25, t, 80, (W / 2, 820), seed=3)

def scene_find(img, lt, t):
    headline(img, "FIND IT.", lt, CYAN, 270)
    sub(img, "Hundreds of ready-made designs", lt, 440, 50, NAVY, 0.3)
    names = ["d1.png", "d2.png", "d3.png", "d4.png", "d6.png", "d8.png"]
    for i, nm in enumerate(names):
        col, row = i % 2, i // 2
        cx, cy = 300 + col * 480, 760 + row * 400
        p = ease_out_back((lt - 0.35 - i * 0.12) / 0.55)
        if p <= 0: continue
        fy = math.sin(t * 2 + i) * 8
        put(img, card_sprite(380, 340), cx, cy + fy, scale=p)
        put(img, design(nm, 270), cx, cy + fy - 4, scale=p, rot=math.sin(t * 1.6 + i) * 2)

HUES = [(-0, BRAND[0]), (-149, (255, 70, 70)), (-64, GREEN), (49, PURPLE), (-128, ORANGE), (85, PINK)]
# shift 0 = Original-Blau; Swatch-Farben
SWATCH = [(0, (45, 120, 230)), (-149, (240, 60, 60)), (-64, (50, 200, 110)), (49, (150, 90, 220)), (-128, (255, 150, 30)), (85, (255, 80, 160))]

def scene_edit(img, lt, t):
    headline(img, "EDIT IT.", lt, ORANGE, 270)
    sub(img, "Change every colour", lt, 440, 50, NAVY, 0.3)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 900), W / 2, 960, scale=cp)
    # aktive Swatch-Nummer / Tween
    step, per = 0.75, 0.75
    k = int(max(0, lt - 0.9) // step)
    k = min(k, len(SWATCH) - 1)
    tl = max(0, lt - 0.9) - k * step
    prev = SWATCH[max(0, k - 1)][0] if k > 0 else SWATCH[0][0]
    cur = SWATCH[k][0]
    tw = ease_in_out(tl / 0.3) if k > 0 else 1
    shift = int(round(prev + (cur - prev) * tw)) % 256
    if cp > 0.3:
        put(img, hue_shifted("d5.png", 640, shift), W / 2, 850, scale=cp, rot=math.sin(t * 1.4) * 2)
    # Swatch-Leiste
    for i, (sh, c) in enumerate(SWATCH):
        sx = 190 + i * 140
        sp_ = ease_out_back((lt - 0.5 - i * 0.07) / 0.4)
        if sp_ <= 0: continue
        active = (i == k and lt > 0.9)
        r = 46 * (1.2 if active else 1.0) * sp_
        d = ImageDraw.Draw(img)
        if active:
            d.ellipse([sx - r - 12, 1340 - r - 12, sx + r + 12, 1340 + r + 12], outline=NAVY, width=7)
        d.ellipse([sx - r, 1340 - r, sx + r, 1340 + r], fill=c)

def scene_text(img, lt, t):
    headline(img, "ADD YOUR TEXT.", lt, PURPLE, 270, 160)
    sub(img, "Arabic or English – both done right", lt, 440, 48, NAVY, 0.3)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 880), W / 2, 940, scale=cp)
    if cp > 0.3:
        put(img, design("d4.png", 500), W / 2, 740, scale=cp, rot=math.sin(t * 1.5) * 1.5)
    s = "Happy Birthday, Lina!"
    n = int(max(0, (lt - 1.0)) * 14)
    shown = s[:min(len(s), n)]
    if shown or lt > 0.9:
        caret = "|" if int(t * 2.5) % 2 == 0 and n < len(s) + 6 else ""
        txt(img, (W / 2, 1090), shown + caret, PACI(84), PINK)
    if lt > 2.9:
        p = ease_out_cubic((lt - 2.9) / 0.5)
        txt(img, (W / 2, 1230 + (1 - p) * 30), "عيد ميلاد سعيد", CAIRO_AR(96), CYAN, alpha=p)

def scene_download(img, lt, t):
    headline(img, "DOWNLOAD IT.", lt, GREEN, 270, 170)
    cp = ease_out_back((lt - 0.25) / 0.6)
    put(img, card_sprite(880, 760), W / 2, 880, scale=cp)
    if cp > 0.3:
        ck = checker(800, 680)
        put(img, ck, W / 2, 880, scale=cp)
        put(img, design("d8.png", 560), W / 2, 880, scale=cp, rot=math.sin(t * 1.5) * 2)
    # Button
    bw, bh = 640, 150
    press = 0.94 if 1.3 < lt < 1.5 else 1.0
    prog = ease_in_out((lt - 1.5) / 1.1)
    done = lt > 2.6
    bp = ease_out_back((lt - 0.7) / 0.5)
    if bp > 0:
        b = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0))
        bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([20, 30, 20 + bw, 30 + bh], 75, fill=(29, 37, 71, 70))
        bd.rounded_rectangle([20, 20, 20 + bw, 20 + bh], 75, fill=(35, 200, 110) if done else PINK)
        if 1.5 < lt <= 2.6:
            bd.rounded_rectangle([20, 20 + bh - 14, 20 + int(bw * prog), 20 + bh - 4], 6, fill=(255, 255, 255))
        label = "Done!" if done else ("Downloading…" if lt > 1.5 else "Download PNG")
        bd.text((20 + bw / 2, 20 + bh / 2 - 4), label, font=CAIRO(62), fill=(255, 255, 255), anchor="mm")
        if done:
            ImageDraw.Draw(b).line([(20 + bw / 2 + 80, 20 + bh / 2), (20 + bw / 2 + 100, 20 + bh / 2 + 22), (20 + bw / 2 + 140, 20 + bh / 2 - 24)], fill=(255, 255, 255), width=12, joint="curve")
        put(img, b, W / 2, 1390, scale=bp * press)
    # Chips
    chips = ["Transparent PNG", "Up to 5000 px", "Instant download"]
    for i, c in enumerate(chips):
        p = ease_out_back((lt - 2.6 - i * 0.15) / 0.45)
        if p <= 0: continue
        cw = 330 if i < 2 else 520
        cx = [280, 700, 540][i] if i < 2 else 540
        cy = 1530 if i < 2 else 1630
        ch = Image.new("RGBA", (cw + 20, 90), (0, 0, 0, 0))
        ImageDraw.Draw(ch).rounded_rectangle([10, 6, 10 + cw, 84], 40, fill=BRAND[(i * 2) % 6])
        ImageDraw.Draw(ch).text((10 + cw / 2, 46), c, font=CAIRO(40), fill=(255, 255, 255), anchor="mm")
        put(img, ch, cx, cy, scale=p)
    confetti(img, BOUNDS[4] + 0.1 + 2.6, t, 70, (W / 2, 1390), seed=7, spread=0.9)

def scene_cta(img, lt, t):
    logo = load("logo.png")
    p = ease_out_back(lt / 0.7)
    # orbit mit Designs
    names = ["d1.png", "d2.png", "d3.png", "d4.png", "d5.png", "d6.png", "d7.png", "d8.png"]
    for i, nm in enumerate(names):
        a = t * 0.5 + i * 2 * math.pi / 8
        cx = W / 2 + math.cos(a) * 430; cy = 700 + math.sin(a) * 400
        pp = ease_out_back((lt - 0.2 - i * 0.08) / 0.5)
        put(img, design(nm, 210), cx, cy, scale=pp * 0.9, rot=math.sin(t + i) * 8)
    put(img, card_sprite(760, 520, 60), W / 2, 700, scale=p)
    put(img, fit(logo, 640), W / 2, 700, scale=p, rot=math.sin(t * 2) * 1.2)
    sub(img, "palmandcolor.com", lt, 1240, 84, NAVY, 0.6)
    sub(img, "Find it. Edit it. Download it.", lt, 1350, 54, PINK, 0.9)
    sub(img, "Digital designs · English & Arabic", lt, 1430, 44, NAVY, 1.1)

SCENES = [scene_intro, scene_find, scene_edit, scene_text, scene_download, scene_cta]

def frame(f):
    t = f / FPS
    s = max(i for i in range(6) if t >= BOUNDS[i] - (0.25 if i > 0 else 0) + 0.0 and True)
    # Szene wechselt exakt an der Grenze (Wipe deckt den Schnitt)
    s = max(i for i in range(6) if t >= BOUNDS[i])
    lt = t - BOUNDS[s] - (0.1 if s > 0 else 0)
    img = background(t, SCENE_COL[s])
    SCENES[s](img, max(0, lt), t)
    # Wipe an den Grenzen 1..5
    for i in range(1, 6):
        d = t - (BOUNDS[i] - 0.25)
        if 0 <= d <= 0.5:
            p = d / 0.5
            left = -W + 2 * W * ease_in_out(p) * 1.0
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.polygon([(left + 120, 0), (left + W + 120, 0), (left + W - 120, H), (left - 120, H)],
                       fill=SCENE_COL[i] + (255,))
            img.alpha_composite(lay)
    return img.convert("RGB")

# ------------------------------------------------------------- Audio
SR = 44100
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

def make_audio(path):
    out = np.zeros(int((DUR + 1) * SR))
    def add(t, sig, g=1.0):
        s = int(t * SR)
        if s < 0 or s >= len(out): return
        e = min(len(out), s + len(sig)); out[s:e] += g * sig[: e - s]
    def pluck(f, dur=0.5, decay=9, amp=0.2, harm=0.35):
        x = np.arange(int(dur * SR)) / SR
        env = np.exp(-x * decay) * np.minimum(1, x * 600)
        return amp * env * (np.sin(2 * np.pi * f * x) + harm * np.sin(4 * np.pi * f * x) + 0.12 * np.sin(6 * np.pi * f * x))
    def noise_sweep(dur, f0, f1, amp):
        n = int(dur * SR); x = np.arange(n) / SR
        rng = np.random.default_rng(5)
        nz = rng.standard_normal(n)
        # einfache 1-Pol-Tiefpass-Huellkurve: Rauschen * Sinus-Huelle
        ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR
        env = np.sin(np.pi * x / dur) ** 2
        return amp * env * (0.5 * nz * 0.3 + np.sin(ph) * 0.7)
    # Musik: C - Am - F - G, 120 bpm, 8tel-Arpeggios
    chords = [(48, [60, 64, 67, 72]), (45, [57, 60, 64, 69]), (41, [57, 60, 65, 69]), (43, [59, 62, 67, 71])]
    beat = 0.5; t = 0.0; bar = 0
    while t < DUR - 1.0:
        root, notes = chords[bar % 4]
        add(t, pluck(midi(root), 0.9, 4, 0.18, 0.2))
        for i in range(8):
            nt = notes[[0, 1, 2, 3, 2, 1, 2, 3][i]]
            add(t + i * beat / 2, pluck(midi(nt), 0.4, 11, 0.075))
        for h in range(4):
            tick = np.random.default_rng(h + bar).standard_normal(int(0.03 * SR)) * np.exp(-np.arange(int(0.03 * SR)) / (0.006 * SR))
            add(t + h * beat + beat / 2, tick, 0.03)
        t += 4 * beat; bar += 1
    # Wipes
    for i in range(1, 6):
        add(BOUNDS[i] - 0.25, noise_sweep(0.5, 300, 1800, 0.18))
    # Intro-Pop + Konfetti
    add(0.25, pluck(midi(84), 0.6, 6, 0.25)); add(0.25, pluck(midi(76), 0.6, 6, 0.2))
    # Szene 2: Karten poppen
    for i in range(6):
        add(BOUNDS[1] + 0.1 + 0.35 + i * 0.12, pluck(midi(72 + [0, 2, 4, 7, 9, 12][i]), 0.35, 10, 0.16))
    # Szene 3: Swatch-Klicks
    for k in range(6):
        add(BOUNDS[2] + 0.1 + 0.9 + k * 0.75, pluck(midi(76 + [0, 4, 7, 9, 12, 16][k]), 0.45, 8, 0.2))
        tk = np.random.default_rng(k).standard_normal(int(0.02 * SR)) * np.exp(-np.arange(int(0.02 * SR)) / (0.004 * SR))
        add(BOUNDS[2] + 0.1 + 0.9 + k * 0.75, tk, 0.12)
    # Szene 4: Tippen
    for c in range(21):
        tk = np.random.default_rng(c + 20).standard_normal(int(0.02 * SR)) * np.exp(-np.arange(int(0.02 * SR)) / (0.003 * SR))
        add(BOUNDS[3] + 0.1 + 1.0 + c / 14, tk, 0.10 + 0.04 * (c % 3))
    add(BOUNDS[3] + 0.1 + 2.9, pluck(midi(79), 0.8, 5, 0.22))
    # Szene 5: Klick, Fortschritt, Erfolg
    add(BOUNDS[4] + 0.1 + 1.3, pluck(midi(60), 0.2, 20, 0.25))
    for i in range(10):
        add(BOUNDS[4] + 0.1 + 1.5 + i * 0.11, pluck(midi(67 + i), 0.15, 25, 0.07))
    for i, n_ in enumerate([72, 76, 79, 84]):
        add(BOUNDS[4] + 0.1 + 2.6 + i * 0.08, pluck(midi(n_), 1.0, 4, 0.2))
    # CTA
    for i, n_ in enumerate([72, 76, 79, 84, 88]):
        add(BOUNDS[5] + 0.1 + 0.2 + i * 0.1, pluck(midi(n_), 1.2, 4, 0.16))
    # Fade-out
    fo = np.clip((DUR - np.arange(len(out)) / SR) / 1.0, 0, 1)
    out *= np.minimum(1, fo)
    out /= max(1.0, np.abs(out).max() / 0.85)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def render(out_mp4, wav, frames=None):
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
         "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", out_mp4], stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(frame(f).tobytes())
    ff.stdin.close(); ff.wait()

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "stills":
        os.makedirs(sys.argv[2], exist_ok=True)
        for t in [1.8, 5.5, 7.0, 9.5, 11.5, 13.0, 15.5, 17.5, 20.5, 22.0, 24.5, 26.5]:
            frame(int(t * FPS)).save(os.path.join(sys.argv[2], f"t{t:05.1f}.png"))
    else:
        make_audio(os.path.join(HERE, "audio.wav"))
        render(os.path.join(HERE, "palm_and_color_promo.mp4"), os.path.join(HERE, "audio.wav"))
