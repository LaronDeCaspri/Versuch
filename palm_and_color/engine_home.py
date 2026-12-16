# -*- coding: utf-8 -*-
"""Startseiten-Video "experience" (ohne Figur) in drei Formaten.
Nutzt die Hilfsfunktionen aus engine.py; Layout passt sich dem Format an.
Aufruf:  python3 engine_home.py render experience <en|ar> <wide|tall|square> [--stills]
Bilder/Daten stammen von palmandcolor.com (siehe fetch_site.py, assets/site/)."""
import json, math, os, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
import content

SITE = os.path.join(E.A, "site")
FORMATS = {"wide": (1920, 1080), "tall": (1080, 1920), "square": (1080, 1080)}
DATA = json.load(open(os.path.join(SITE, "site_data.json"), encoding="utf8"))
CATS = json.load(open(os.path.join(SITE, "categories.json"), encoding="utf8"))
ORDER = ["10049", "10224", "10324", "10354", "10396", "10439", "10585", "10597", "10014"]
DES = [f"design_{n}.webp" for n in ORDER]
COVERS = ["bundle_0beaff1a.webp", "bundle_1315d7c4.webp", "bundle_29043ba1.webp", "bundle_5c5ef6b7.webp",
          "bundle_8f21713b.webp", "bundle_caf682db.webp", "bundle_f80425eb.webp", "bundle_fec44594.webp"]
# Mockups: Datei, Mittelpunkt (x, y) und Breite der Druckflaeche als Anteil des Bildes, Beschriftung EN/AR
MOCKS = [("full_1276cde3.webp", 0.50, 0.45, 0.30, "T-shirt", "قميص"),
         ("full_cfc0ca7b.webp", 0.41, 0.56, 0.24, "Mug", "كوب"),
         ("full_dc12d6d1.webp", 0.49, 0.62, 0.13, "Bottle", "زجاجة"),
         ("full_929382b7.webp", 0.50, 0.55, 0.34, "Cushion", "وسادة")]

@lru_cache(None)
def sload(name): return Image.open(os.path.join(SITE, name)).convert("RGBA")

@lru_cache(None)
def sdesign(name, box): return E.fit(sload(name), box)

@lru_cache(None)
def sdom_hue(name):
    im = sload(name).resize((96, 96)); a = np.array(im)
    hsv = np.array(Image.fromarray(a[..., :3]).convert("HSV")).astype(float)
    m = (a[..., 3] > 200) & (hsv[..., 1] > 90) & (hsv[..., 2] > 90)
    if m.sum() < 20: return 20
    hist, _ = np.histogram(hsv[..., 0][m], bins=32, range=(0, 256), weights=(hsv[..., 1] * hsv[..., 2])[m])
    return int(np.argmax(hist) * 8 + 4)

@lru_cache(None)
def shue(name, box, shift):
    im = sdesign(name, box); r, g, b, a = im.split()
    hsv = np.array(Image.merge("RGB", (r, g, b)).convert("HSV"))
    hsv[..., 0] = (hsv[..., 0].astype(int) + shift) % 256
    rgb = Image.fromarray(hsv, "HSV").convert("RGB"); rgb.putalpha(a)
    return rgb

@lru_cache(None)
def rounded(name, size, r=34):
    pad = 40
    base = E.card_sprite(size + 16, size + 16, r + 6).copy()
    cov = sload(name).resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1], r, fill=255)
    base.paste(cov, (60 + 8, 60 + 8), m)
    return base

@lru_cache(None)
def mockup(name, size):
    im = sload(name).convert("RGB").resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1], 40, fill=255)
    im.putalpha(m); return im

# ------------------------------------------------------------------ Layout
def zones():
    W, H = E.W, E.H
    if W >= H * 1.3:
        pad = W * 0.04; tw = W * 0.36
        tx = W - pad - tw if E.C.rtl else pad
        vx = pad if E.C.rtl else pad + tw + pad * 0.4
        return dict(wide=True, x=tx, y=0, w=tw, h=H, vx=vx, vy=H * 0.04, vw=W - tw - 2.2 * pad, vh=H * 0.92)
    if H > W * 1.3:
        return dict(wide=False, x=0, y=H * 0.05, w=W, h=H * 0.24, vx=0, vy=H * 0.30, vw=W, vh=H * 0.64)
    return dict(wide=False, x=0, y=H * 0.02, w=W, h=H * 0.26, vx=0, vy=H * 0.29, vw=W, vh=H * 0.66)

def head_and_sub(img, sc, lt, z):
    W, H = E.W, E.H; col = E.CUR_COL["c"]; wide = z["wide"]
    size = 150 if wide else (130 if H > W else 110)
    cx = z["x"] + z["w"] / 2; cy = H * 0.38 if wide else z["y"] + z["h"] * 0.34
    p = E.ease_out_back(lt / 0.5)
    if p > 0:
        sp = E.pill_sprite(sc["head"], size, col, E.NAVY if E.lum(col) > 150 else E.WHITE, "head")
        k = min(1.0, z["w"] * 0.94 / sp.width)
        E.put(img, sp, cx, cy, scale=p * k, rot=(1 - p) * -6 + math.sin(lt * 2) * 0.6)
    s = sc.get("sub", "")
    if s:
        fs = 54 if wide else (46 if H > W else 40)
        ls = E.wrap(s, fs, z["w"] * 0.9, "body")
        y0 = H * 0.38 + size * 0.95 if wide else z["y"] + z["h"] * 0.72
        for j, ln in enumerate(ls):
            a = E.ease_out_cubic((lt - 0.3 - 0.1 * j) / 0.5)
            E.txt(img, (cx, y0 + j * fs * 1.3 + (1 - a) * 30), ln, fs, E.TH()["sub"], "body", alpha=a)
    if sc.get("foot"):
        fs = 30 if not wide else 34
        a = E.ease_out_cubic((lt - 1.2) / 0.6)
        ls = E.wrap(sc["foot"], fs, (z["w"] if wide else W) * 0.9, "body")
        y0 = H * 0.86 if wide else H * 0.965 - (len(ls) - 1) * fs * 0.6
        fx = cx if wide else W / 2
        for j, ln in enumerate(ls): E.txt(img, (fx, y0 + j * fs * 1.3), ln, fs, E.TH()["sub"], "body", alpha=a * 0.85)

def visual(img, z, fn, lt, t, sc):
    vc = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0)); fn(vc, lt, t, sc)
    s = min(z["vw"], z["vh"]) / 1000.0
    if abs(s - 1) > 0.01: vc = vc.resize((int(1000 * s), int(1000 * s)), Image.LANCZOS)
    img.alpha_composite(vc, (int(z["vx"] + z["vw"] / 2 - vc.width / 2), int(z["vy"] + z["vh"] / 2 - vc.height / 2)))

def mx(x): return 1000 - x if E.C.rtl else x

# ------------------------------------------------------------------ Szenen (zonen)
def v_browse(v, lt, t, sc):
    for i, f in enumerate(COVERS[:6]):
        col, row = i % 3, i // 3
        cx, cy = mx(180 + col * 320), 210 + row * 330
        p = E.ease_out_back((lt - 0.2 - i * 0.12) / 0.55)
        E.put(v, rounded(f, 290), cx, cy + math.sin(t * 1.8 + i) * 7, scale=p, rot=(1 - p) * 10)
    names = CATS[E.C.lang]; idx = int(max(0, lt - 0.5) / 0.55) % len(names); lt2 = (max(0, lt - 0.5) % 0.55)
    col = E.TH()["scene"][idx % 6]
    sp = E.pill_sprite(names[idx], 54, col, E.NAVY if E.lum(col) > 150 else E.WHITE, "body")
    k = min(1.0, 900 / sp.width); pp = E.ease_out_back(lt2 / 0.25) if lt > 0.5 else 0
    E.put(v, sp, 500, 880, scale=pp * k)
    for i in range(len(names)):
        r = 9 if i == idx else 6
        cxd = 500 + (i - (len(names) - 1) / 2) * 34
        ImageDraw.Draw(v).ellipse([cxd - r, 960 - r, cxd + r, 960 + r], fill=col if i == idx else (190, 196, 220, 255))

SW = [0, 45, 90, 135, 180, 220]
def v_edit(v, lt, t, sc):
    p = E.ease_out_back((lt - 0.1) / 0.6)
    win = E.card_sprite(900, 820, 48); E.put(v, win, 500, 500, scale=p)
    d = ImageDraw.Draw(v)
    if p < 0.3: return
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([110 + i * 36 - 11, 125 - 11, 110 + i * 36 + 11, 125 + 11], fill=c)
    cv = E.checker(560, 600, 28, 36); E.put(v, cv, mx(340), 530, scale=p)
    name = "design_10049.webp"; h0 = sdom_hue(name)
    step = 0.65; k = int(max(0, lt - 0.9) // step); k = min(k, len(SW) - 1)
    tl = max(0, lt - 0.9) - k * step
    prev = SW[k - 1] if k > 0 else 0; cur = SW[k]; tw = E.ease_in_out(tl / 0.3) if k > 0 else 1
    shift = int(round(prev + (cur - prev) * tw)) % 256
    E.put(v, shue(name, 500, shift), mx(340), 520 + math.sin(t * 1.5) * 5, scale=p)
    for i, sh in enumerate(SW):
        sy = 250 + i * 100; sx = mx(740)
        active = (i == k and lt > 0.9)
        if active: d.ellipse([sx - 48, sy - 48, sx + 48, sy + 48], outline=E.NAVY, width=6)
        d.ellipse([sx - 36, sy - 36, sx + 36, sy + 36], fill=E.hue_color(h0 + sh))
    # Mauszeiger bewegt sich zum naechsten Farbfeld
    nk = min(len(SW) - 1, (int(max(0, lt - 0.9 + 0.35) // step)) ) if lt > 0.2 else 0
    tgt = (mx(740) + 26, 250 + nk * 100 + 26)
    prevt = (mx(740) + 26, 250 + max(0, nk - 1) * 100 + 26)
    ph = E.ease_in_out(((max(0, lt - 0.9 + 0.35) % step) / 0.35)) if lt > 0.2 else 1
    cx = prevt[0] + (tgt[0] - prevt[0]) * ph; cy = prevt[1] + (tgt[1] - prevt[1]) * ph
    d.polygon([(cx, cy), (cx, cy + 46), (cx + 13, cy + 35), (cx + 24, cy + 56), (cx + 33, cy + 50), (cx + 22, cy + 30), (cx + 38, cy + 28)], fill=E.NAVY, outline=E.WHITE)

def v_text(v, lt, t, sc):
    p = E.ease_out_back((lt - 0.1) / 0.6)
    E.put(v, E.card_sprite(900, 840, 48), 500, 500, scale=p)
    if p < 0.3: return
    E.put(v, sdesign("design_10224.webp", 470), 500, 300 + math.sin(t * 1.5) * 4, scale=p)
    s1, s2 = E.disp(sc["text1"]), E.disp(sc["text2"])
    k1 = "script" if not E.is_ar(s1) else "head"; size1 = 80 if not E.is_ar(s1) else 96
    n = int(max(0, lt - 1.0) * 12); shown = s1[:min(len(s1), n)]
    caret = "|" if (int(t * 2.5) % 2 == 0 and n < len(s1) + 6 and lt > 0.9) else ""
    f1 = E.font_for(s1, size1, k1); full = ImageDraw.Draw(Image.new("L", (4, 4))).textlength(s1, font=f1)
    col1 = E.PINK
    if shown or caret:
        if E.is_ar(s1): E.txt(v, (500 + full / 2, 640), shown, size1, col1, k1, "rm")
        else: E.txt(v, (500 - full / 2, 640), shown + caret, size1, col1, k1, "lm")
    if lt > 3.2:
        a = E.ease_out_cubic((lt - 3.2) / 0.5); k2 = "script" if not E.is_ar(s2) else "head"
        E.txt(v, (500, 770 + (1 - a) * 30), s2, 76 if not E.is_ar(s2) else 92, E.CYAN, k2, alpha=a)

def v_products(v, lt, t, sc):
    seg = 1.5; i = int(max(0, lt - 0.3) // seg) % len(MOCKS); tl = max(0, lt - 0.3) % seg
    f, px, py, pw, en, ar = MOCKS[i]
    p = E.ease_out_back((lt - 0.1) / 0.6)
    size = 860
    sp = mockup(f, size); a = 1.0 if tl > 0.25 or lt < 0.4 else tl / 0.25
    E.put(v, E.card_sprite(size + 20, size + 20, 44), 500, 470, scale=p)
    E.put(v, sp, 500, 470, scale=p * (1.0 + 0.02 * math.sin(t)), alpha=a)
    dsn = sdesign(DES[(i * 3 + 1) % len(DES)], int(pw * size))
    dp = E.ease_out_back((tl - 0.15) / 0.5) if lt > 0.4 else E.ease_out_back((lt - 0.6) / 0.5)
    ox, oy = 500 - size / 2 + px * size, 470 - size / 2 + py * size
    E.put(v, dsn, ox, oy, scale=max(0, dp) * p, alpha=a)
    lab = ar if E.C.lang == "ar" else en
    E.put(v, E.pill_sprite(lab, 48, E.TH()["chips"][i % 3], E.NAVY if E.lum(E.TH()["chips"][i % 3]) > 150 else E.WHITE, "body"), 500, 940, scale=min(1, p))

def v_download(v, lt, t, sc):
    p = E.ease_out_back((lt - 0.1) / 0.6)
    E.put(v, E.card_sprite(860, 560, 48), 500, 300, scale=p)
    if p > 0.3:
        E.put(v, E.checker(780, 480, 30, 36), 500, 300, scale=p)
        E.put(v, sdesign("design_10354.webp", 440), 500, 300, scale=p, rot=math.sin(t * 1.5) * 2)
    bw, bh = 640, 130; press = 0.94 if 1.3 < lt < 1.5 else 1.0
    prog = E.ease_in_out((lt - 1.5) / 1.1); done = lt > 2.6; bp = E.ease_out_back((lt - 0.7) / 0.5)
    if bp > 0:
        b = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([20, 30, 20 + bw, 30 + bh], 65, fill=(0, 0, 0, 80))
        bd.rounded_rectangle([20, 20, 20 + bw, 20 + bh], 65, fill=(35, 200, 110) if done else E.PINK)
        if 1.5 < lt <= 2.6: bd.rounded_rectangle([20, 20 + bh - 14, 20 + int(bw * prog), 20 + bh - 4], 6, fill=E.WHITE)
        label = sc["btn"][2] if done else (sc["btn"][1] if lt > 1.5 else sc["btn"][0]); label = E.disp(label)
        off = 0
        if done:
            bd.line([(20 + bw / 2 + 110, 20 + bh / 2), (20 + bw / 2 + 130, 20 + bh / 2 + 20), (20 + bw / 2 + 166, 20 + bh / 2 - 22)], fill=E.WHITE, width=11, joint="curve"); off = -50
        bd.text((20 + bw / 2 + off, 20 + bh / 2 - 4), label, font=E.font_for(label, 58), fill=E.WHITE, anchor="mm")
        E.put(v, b, 500, 660, scale=bp * press)
    pos = [(mx(280), 810), (mx(720), 810), (500, 910)]
    for i, c in enumerate(sc["chips"]):
        pp = E.ease_out_back((lt - 2.6 - i * 0.15) / 0.45)
        if pp <= 0: continue
        col = E.TH()["chips"][i % 3]
        E.put(v, E.pill_sprite(c, 38, col, E.NAVY if E.lum(col) > 150 else E.WHITE, "body"), pos[i][0], pos[i][1], scale=pp * 0.85)
    E.confetti(v, E.T0["cur"] + 2.7, t, 60, (500, 660), seed=7, spread=0.8, cols=E.TH()["blobs"] + [E.YELLOW])

def v_trust(v, lt, t, sc):
    cols = [(35, 200, 110), E.ORANGE, E.PINK]
    for i, s in enumerate(sc["lines"]):
        p = E.ease_out_back((lt - 0.4 - i * 0.7) / 0.6)
        if p <= 0: continue
        y = 190 + i * 290
        row = Image.new("RGBA", (960, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(row)
        row.alpha_composite(E.card_sprite(880, 220, 44), (-20, 0))
        ix = 140 if not E.C.rtl else 820
        d.ellipse([ix - 58, 150 - 58, ix + 58, 150 + 58], fill=cols[i])
        if i == 0: d.line([(ix - 26, 152), (ix - 6, 174), (ix + 30, 128)], fill=E.WHITE, width=13, joint="curve")
        elif i == 1:
            d.polygon([(ix - 30, 130), (ix + 10, 130), (ix + 34, 152), (ix + 10, 174), (ix - 30, 174)], fill=E.WHITE); d.ellipse([ix + 2, 146, ix + 14, 158], fill=cols[i])
        else:
            d.arc([ix - 30, 120, ix + 30, 180], 40, 330, fill=E.WHITE, width=11); d.polygon([(ix + 26, 112), (ix + 40, 142), (ix + 8, 138)], fill=E.WHITE)
        ls = E.wrap(s, 44, 560, "body")
        for j, ln in enumerate(ls):
            d.text((520 if not E.C.rtl else 430, 150 + (j - (len(ls) - 1) / 2) * 56), E.disp(ln), font=E.font_for(ln, 44), fill=E.NAVY, anchor="mm")
        E.put(v, row, 500, y + 60, scale=p)

def v_fresh(v, lt, t, sc):
    slots = 6
    for i, nm in enumerate(DES):
        slot = i % slots; t_in = 0.4 + i * 0.55
        nxt = (0.4 + (i + slots) * 0.55) if i + slots < len(DES) else 1e9
        if lt < t_in or lt >= nxt: continue
        p = E.ease_out_back((lt - t_in) / 0.5); col, row = slot % 3, slot // 3
        cx, cy = mx(180 + col * 320), 330 + row * 380; fy = math.sin(t * 2 + slot) * 7
        E.put(v, E.card_sprite(290, 330), cx, cy + fy, scale=p)
        E.put(v, sdesign(nm, 230), cx, cy + fy - 4, scale=p, rot=math.sin(t * 1.6 + slot) * 2)
        if lt - t_in < 1.4:
            bp = E.ease_out_back((lt - t_in - 0.2) / 0.35)
            E.put(v, E.pill_sprite(sc["badge"], 36, E.GOLD, E.NAVY, "body"), cx + (-1 if E.C.rtl else 1) * 80, cy - 150 + fy, scale=bp * 0.8, rot=-8)

def zoned(vfn):
    def sc_fn(img, lt, t, sc):
        z = zones(); head_and_sub(img, sc, lt, z); visual(img, z, vfn, lt, t, sc)
    return sc_fn

# ------------------------------------------------------------------ Vollbild-Szenen
def orbit(img, lt, t, cx, cy, rx, ry, size, n=9, pop0=0.2):
    items = []
    for i in range(n):
        a = t * 0.35 + i * 2 * math.pi / n; depth = (math.sin(a) + 1) / 2
        items.append((depth, i, a))
    for depth, i, a in sorted(items):
        p = E.ease_out_back((lt - pop0 - i * 0.08) / 0.5)
        sz = int(size * (0.72 + 0.34 * depth))
        E.put(img, sdesign(DES[i % len(DES)], sz), cx + math.cos(a) * rx, cy + math.sin(a) * ry * 0.9, scale=p, rot=math.sin(t + i) * 8, alpha=0.75 + 0.25 * depth)

def full_logo(img, lt, t, sc, chime_conf):
    W, H = E.W, E.H; u = min(W, H); wide = W > H * 1.3; tall = H > W * 1.3
    cy = H * (0.38 if wide else 0.36 if tall else 0.38)
    ry = H * (0.30 if wide else 0.20 if tall else 0.24)
    ty = H * (0.84 if wide else 0.72 if tall else 0.78)
    orbit(img, lt, t, W / 2, cy, W * 0.40, ry, u * (0.19 if wide else 0.17))
    p = E.ease_out_back(lt / 0.7); cw = min(W * 0.46, H * 0.44) if wide else W * 0.60
    E.put(img, E.card_sprite(int(cw * 1.1), int(cw * 0.78), 60), W / 2, cy, scale=p)
    E.put(img, E.fit(E.load("logo.png"), int(cw)), W / 2, cy, scale=p, rot=math.sin(t * 2) * 1.2)
    fs = int(min(96, W * (0.05 if wide else 0.085)))
    a = E.ease_out_cubic((lt - 0.7) / 0.5)
    E.txt(img, (W / 2, ty + (1 - a) * 30), sc["title"], fs, E.TH()["ink"], "head", alpha=a)
    a2 = E.ease_out_cubic((lt - 1.0) / 0.5); fs2 = int(fs * 0.58)
    for j, ln in enumerate(E.wrap(sc["sub"], fs2, W * 0.9, "body")):
        E.txt(img, (W / 2, ty + fs * 1.1 + j * fs2 * 1.3 + (1 - a2) * 30), ln, fs2, E.TH()["a1"], "body", alpha=a2)
    if chime_conf: E.confetti(img, E.T0["cur"] + 0.4, t, 80, (W / 2, cy), seed=3, cols=E.TH()["blobs"] + [E.YELLOW, E.PINK])

def sc_open(img, lt, t, sc): full_logo(img, lt, t, sc, True)
def sc_cta(img, lt, t, sc): full_logo(img, lt, t, sc, True)

SCENES = {"x_open": sc_open, "x_browse": zoned(v_browse), "x_edit": zoned(v_edit), "x_text": zoned(v_text),
          "x_products": zoned(v_products), "x_download": zoned(v_download), "x_trust": zoned(v_trust),
          "x_fresh": zoned(v_fresh), "x_cta": sc_cta}
MIN = {"x_open": 4.2, "x_browse": 4.8, "x_edit": 5.2, "x_text": 6.0, "x_products": 5.6, "x_download": 5.4,
       "x_trust": 7.2, "x_fresh": 5.6, "x_cta": 5.0}

def main():
    a = sys.argv
    if len(a) < 5 or a[1] != "render":
        print(__doc__); return
    vid, lang, fmt = a[2], a[3], a[4]
    E.W, E.H = FORMATS[fmt]
    E.SCENES.update(SCENES); E.MIN_DUR.update(MIN)
    os.environ["SUFFIX"] = "_" + fmt
    E.render(vid, lang, "--novoice" in a, "--stills" in a)

if __name__ == "__main__":
    main()
