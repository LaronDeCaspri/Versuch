"""Plinko-Wettlauf: 'Welche Farbe gewinnt?' - YouTube Short (1080x1920, 30fps).
Eigene Mini-Physik, Sound aus Kollisionen, Seed-Suche fuer ein knappes Finale."""
import sys, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
SUB = 4
G = 1800.0
BR, PR = 15, 12
GOAL = 60
BIN_TOP, BIN_BOT = 1450, 1760
BINW = W // 4
SPAWN_START = 75            # Frame, ab dem Murmeln fallen
OUTRO = 120                 # Frames nach dem Sieg
NAMES = ["ROT", "BLAU", "GRÜN", "GELB"]
COLS = [(255, 70, 85), (60, 140, 255), (50, 220, 120), (255, 205, 40)]

def build_pegs():
    pegs = []
    for r in range(9):
        y = 560 + r * 98
        off = 60 if r % 2 else 0
        for c in range(10):
            x = 60 + c * 120 + off
            if x < W - 40:
                pegs.append((x, y))
    for k in (1, 2, 3):
        pegs.append((k * BINW, BIN_TOP))
    return np.array(pegs, dtype=float)

PEGS = build_pegs()

def simulate(seed, record=False):
    rng = np.random.default_rng(seed)
    N = 500
    px = np.zeros(N); py = np.zeros(N); vx = np.zeros(N); vy = np.zeros(N)
    alive = np.zeros(N, bool)
    n = 0
    counts = np.zeros(4, int)
    hist, balls_hist, hits, lands = [], [], [], []
    acc = 0.0
    frame = 0
    win_frame = None
    winner = None
    while True:
        if win_frame is None and frame >= SPAWN_START:
            t = (frame - SPAWN_START) / FPS
            rate = 4.0 + 9.0 * min(1.0, t / 22.0)
            acc += rate / FPS
            while acc >= 1 and n < N:
                acc -= 1
                px[n] = rng.uniform(90, 990); py[n] = 400
                vx[n] = rng.uniform(-80, 80); vy[n] = 0
                alive[n] = True; n += 1
        dt = 1.0 / FPS / SUB
        for _ in range(SUB):
            a = alive
            vy[a] += G * dt
            px[a] += vx[a] * dt; py[a] += vy[a] * dt
            m = a & (px < BR);  px[m] = BR;     vx[m] = abs(vx[m]) * 0.5
            m = a & (px > W - BR); px[m] = W - BR; vx[m] = -abs(vx[m]) * 0.5
            idx = np.nonzero(a & (py > 420) & (py < BIN_TOP + 60))[0]
            if len(idx):
                d = np.stack([px[idx, None] - PEGS[None, :, 0],
                              py[idx, None] - PEGS[None, :, 1]], -1)
                dist = np.hypot(d[..., 0], d[..., 1])
                ii, jj = np.nonzero(dist < BR + PR)
                for i, j in zip(ii, jj):
                    b = idx[i]
                    dd = max(dist[i, j], 1e-6)
                    nx, ny = d[i, j] / dd
                    ov = BR + PR - dd
                    px[b] += nx * ov; py[b] += ny * ov
                    vn = vx[b] * nx + vy[b] * ny
                    if vn < 0:
                        vx[b] -= (1 + 0.55) * vn * nx
                        vy[b] -= (1 + 0.55) * vn * ny
                        vx[b] += rng.uniform(-25, 25)
                        if record and -vn > 150:
                            hits.append((frame + _ / SUB, PEGS[j, 0], -vn))
            # Landung
            L = np.nonzero(a & (py > BIN_TOP + 55))[0]
            for b in L:
                alive[b] = False
                k = min(3, max(0, int(px[b] // BINW)))
                if win_frame is None:
                    counts[k] += 1
                    if record:
                        lands.append((frame + _ / SUB, k))
                    if counts[k] >= GOAL:
                        win_frame = frame; winner = k
        hist.append(counts.copy())
        if record:
            balls_hist.append(np.stack([px[alive], py[alive]], 1).copy())
        frame += 1
        if win_frame is not None and frame >= win_frame + OUTRO:
            break
        if frame > 3000:
            return None
    return dict(hist=np.array(hist), win_frame=win_frame, winner=winner,
                balls=balls_hist, hits=hits, lands=lands, frames=frame)

def score(res):
    if res is None:
        return -1
    h = res["hist"]; wf = res["win_frame"]
    fin = np.sort(h[wf])[::-1]
    gap = fin[0] - fin[1]
    lead = np.argmax(h[: wf + 1], axis=1)
    half = wf // 2 + SPAWN_START // 2
    changes = int((np.diff(lead[half:]) != 0).sum())
    last_change_from_end = wf - (np.nonzero(np.diff(lead))[0].max() if (np.diff(lead) != 0).any() else 0)
    dur = wf / FPS
    ok = 28 <= dur <= 45
    return (changes * 2 - gap * 3 - last_change_from_end / 30 + (6 if ok else -20))

# ----------------------------------------------------------------- Audio
SR = 44100
PENTA = [0, 2, 4, 7, 9]
def note_hz(i, base=220.0):
    return base * 2 ** ((PENTA[i % 5] + 12 * (i // 5)) / 12)

def make_audio(res, path):
    total = res["frames"] / FPS + 1.0
    out = np.zeros(int(total * SR) + SR)
    def add(t, sig):
        s = int(t * SR)
        out[s:s + len(sig)] += sig[: len(out) - s]
    def tone(f, dur, decay, amp, harm=0.3):
        x = np.arange(int(dur * SR)) / SR
        env = np.exp(-x * decay) * np.minimum(1, x * 400)
        return amp * env * (np.sin(2 * np.pi * f * x) + harm * np.sin(2 * np.pi * f * 2 * x))
    # Peg-Pings, pro Frame max 4 lauteste
    by = {}
    for t, x, v in res["hits"]:
        by.setdefault(int(t), []).append((v, t, x))
    for fr, lst in by.items():
        for v, t, x in sorted(lst, reverse=True)[:4]:
            i = int(x / W * 12)
            add(t / FPS, tone(note_hz(i, 330), 0.35, 11, min(0.22, v / 3500)))
    bin_note = [0, 3, 5, 7]
    for t, k in res["lands"]:
        add(t / FPS, tone(note_hz(bin_note[k], 110), 0.7, 5, 0.18))
        add(t / FPS, tone(note_hz(bin_note[k], 220), 0.5, 7, 0.10))
    # Drone mit Anschwellen
    t = np.arange(len(out)) / SR
    swell = np.clip(t / (res["win_frame"] / FPS), 0, 1) ** 1.5
    out += 0.05 * swell * np.sin(2 * np.pi * 55 * t) + 0.03 * swell * np.sin(2 * np.pi * 82.4 * t)
    # Sieg-Fanfare
    wt = res["win_frame"] / FPS
    for i, n_ in enumerate([0, 4, 7, 12, 16]):
        add(wt + i * 0.09, tone(261.6 * 2 ** (n_ / 12), 1.4, 3, 0.22, 0.4))
    out /= max(1.0, np.abs(out).max() / 0.9)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ----------------------------------------------------------------- Video
def font(sz):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
F = {s: font(s) for s in (34, 44, 60, 80, 120, 150)}

def background():
    y = np.linspace(0, 1, H)[:, None]
    top = np.array([18, 10, 45]); bot = np.array([5, 4, 20])
    img = (top * (1 - y) + bot * y)[:, None, :].repeat(W, 1)
    return Image.fromarray(img.astype(np.uint8))

def sprite(r, color, alpha_core=255):
    s = r * 4
    yy, xx = np.mgrid[-s:s, -s:s]
    d = np.hypot(xx, yy)
    a = np.clip(1 - (d - r) / (r * 2.2), 0, 1) ** 2 * 120
    a = np.where(d <= r, alpha_core, a)
    rgba = np.zeros((2 * s, 2 * s, 4), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a.astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")

BALL = sprite(BR, (255, 255, 255))
PEG_DIM = sprite(PR, (150, 140, 200))
PEG_HOT = [sprite(PR, c) for c in COLS]

def text(d, xy, s, fnt, fill, anchor="mm", stroke=0):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))

def render(res, path_mp4, wav):
    bg = background()
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
         "-c:a", "aac", "-b:a", "192k", "-shortest", path_mp4],
        stdin=subprocess.PIPE)
    hist, wf, win = res["hist"], res["win_frame"], res["winner"]
    heat = {}   # peg index -> (frame, color idx)
    hit_by_frame = {}
    for t, x, v in res["hits"]:
        hit_by_frame.setdefault(int(t), []).append(x)
    peg_last = np.full(len(PEGS), -999)
    peg_col = np.zeros(len(PEGS), int)
    land_flash = np.full(4, -999)
    for t, k in res["lands"]:
        pass
    lands_by = {}
    for t, k in res["lands"]:
        lands_by.setdefault(int(t), []).append(k)

    for f in range(res["frames"]):
        img = bg.copy()
        d = ImageDraw.Draw(img)
        counts = hist[f]
        lead = int(np.argmax(counts))
        for k in lands_by.get(f, []):
            land_flash[k] = f
        for x in hit_by_frame.get(f, []):
            j = int(np.argmin(np.abs(PEGS[:, 0] - x) + 0))   # grob; Farbe nach Spalte
            pass
        # Pegs
        for j, (x, y) in enumerate(PEGS):
            if y == BIN_TOP:
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(230, 230, 255))
                continue
            img.paste(PEG_DIM, (int(x - PEG_DIM.width / 2), int(y - PEG_DIM.height / 2)), PEG_DIM)
        # Bins
        for k in range(4):
            x0, x1 = k * BINW + 6, (k + 1) * BINW - 6
            d.rectangle([x0, BIN_TOP + 30, x1, BIN_BOT], fill=(14, 12, 34), outline=COLS[k], width=4)
            h = int((BIN_BOT - BIN_TOP - 36) * counts[k] / GOAL)
            fl = max(0, 1 - (f - land_flash[k]) / 6)
            col = tuple(int(c + (255 - c) * 0.6 * fl) for c in COLS[k])
            if h > 0:
                d.rectangle([x0 + 4, BIN_BOT - h, x1 - 4, BIN_BOT - 2], fill=col)
            cx = (x0 + x1) // 2
            text(d, (cx, BIN_BOT + 60), NAMES[k], F[44], COLS[k])
            text(d, (cx, BIN_TOP + 100) if h < 120 else (cx, BIN_BOT - h + 50), f"{counts[k]}", F[80], (255, 255, 255), stroke=4)
            if k == lead and counts[k] > 5 and f < wf:
                text(d, (cx, BIN_TOP - 40 - 0), "▼ FÜHRT", F[34], COLS[k])
        # Balls
        for (bx, by) in res["balls"][f]:
            img.paste(BALL, (int(bx - BALL.width / 2), int(by - BALL.height / 2)), BALL)
        # Titel
        if f < SPAWN_START:
            p = f / SPAWN_START
            text(d, (W // 2, 330), "WELCHE FARBE", F[120], (255, 255, 255), stroke=6)
            text(d, (W // 2, 470), "GEWINNT?", F[150], (255, 215, 60), stroke=6)
            sec = max(1, int(np.ceil((SPAWN_START - f) / FPS)))
            text(d, (W // 2, 700), "Tipp jetzt ab!", F[80], (255, 255, 255), stroke=4)
            text(d, (W // 2, 840), str(sec), F[150], COLS[(f // 8) % 4], stroke=6)
        else:
            text(d, (W // 2, 150), "WELCHE FARBE GEWINNT?", F[60], (255, 255, 255), stroke=4)
            text(d, (W // 2, 225), f"Erste Farbe mit {GOAL} Murmeln gewinnt", F[34], (190, 190, 230))
            if f < wf:
                text(d, (W // 2, 1860), "Dein Tipp? Schreib ihn in die Kommentare", F[34], (190, 190, 230))
        # Sieg
        if f >= wf:
            p = min(1, (f - wf) / 12)
            pulse = 1 + 0.06 * np.sin((f - wf) / 3)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * p)))
            img.paste(ov, (0, 0), ov)
            d = ImageDraw.Draw(img)
            text(d, (W // 2, 700), NAMES[win], font(int(190 * pulse)), COLS[win], stroke=8)
            text(d, (W // 2, 880), "GEWINNT!", F[120], (255, 255, 255), stroke=6)
            fin = np.sort(counts)[::-1]
            text(d, (W // 2, 1030), f"Nur {fin[0] - fin[1]} Murmel{'n' if fin[0]-fin[1] != 1 else ''} Vorsprung", F[60], (255, 215, 60), stroke=4)
            text(d, (W // 2, 1180), "Hattest du recht?", F[80], (255, 255, 255), stroke=5)
            text(d, (W // 2, 1280), "↓ Kommentar + Abo für Teil 2", F[44], (190, 190, 230))
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait()

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "search":
        seeds = range(int(sys.argv[2]), int(sys.argv[3]))
        best = []
        for s in seeds:
            r = simulate(s)
            sc_ = score(r)
            best.append((sc_, s))
        best.sort(reverse=True)
        print(best[:8])
    else:
        seed = int(sys.argv[2])
        res = simulate(seed, record=True)
        print("winner", NAMES[res["winner"]], "frames", res["frames"], "final", res["hist"][res["win_frame"]])
        out = "/home/user/Versuch/viral_video"
        make_audio(res, f"{out}/audio.wav")
        render(res, f"{out}/plinko_short.mp4", f"{out}/audio.wav")
        print("done")
