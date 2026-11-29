"""Rautenzug – eigene Konstruktion. Jeder Buchstabe wird aus selbst definierten
Mittellinien (Skeletons) gebaut und per Strichbreite 80 zu einer Kontur aufgeblasen.
Keine Vorlage aus einer bestehenden Schrift, kein Import fremder Outlines.
Markenzeichen: rautenförmige Punkte (i, j, Umlaute, Satzzeichen)."""
import math, sys
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from shapely import affinity
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

OUT, FAMILY, T, HOLE = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
D = T - 40
HR = 33           # Lochradius
HD = 120          # Lochabstand
STEP = 3          # Grad pro Bogensegment

def arc(cx, cy, rx, ry, a0, a1):
    n = max(2, int(abs(a1 - a0) / STEP))
    return [(cx + rx*math.cos(math.radians(a0 + (a1-a0)*i/n)),
             cy + ry*math.sin(math.radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]

def join(*parts):
    pts = []
    for p in parts:
        pts += p if not pts or pts[-1] != p[0] else p[1:]
    return pts

def P(pts, clip=None): return ("p", pts, clip)
def RING(cx, cy, rx, ry): return ("p", arc(cx, cy, rx, ry, 0, 360), None)
def DOT(cx, cy, r=58): return ("dot", cx, cy, r)

def build(item):
    if item[0] == "dot":
        _, cx, cy, r = item
        r = r + D*0.9
        return Polygon([(cx, cy-r), (cx+r, cy), (cx, cy+r), (cx-r, cy)])
    _, pts, clip = item
    pts = list(pts)
    for e, nb in ((0, 1), (-1, -2)):
        x, y = pts[e]; nx, ny = pts[nb]
        if abs(x - nx) < 0.5:
            for ref, dl in ((0, -D), (-200, -D), (500, D), (700, D), (720, D)):
                if abs(y - ref) < 0.5 and ((dl < 0 and y <= ny) or (dl > 0 and y >= ny)):
                    pts[e] = (x, y + dl)
    g = LineString(pts).buffer(T, cap_style=2, join_style=2, mitre_limit=6)
    if clip: g = g.intersection(box(-2000, clip[0]-D, 4000, clip[1]+D))
    return g

C = (0, 700); L = (0, 500)
G = {}

# ---------- Großbuchstaben ----------
G['A'] = [P([(30,-30),(320,730)], C), P([(610,-30),(320,730)], C), P([(135,200),(505,200)])]
G['B'] = [P([(70,0),(70,700)], C),
          P(join([(70,660),(260,660)], arc(260,505,155,155,90,-90), [(70,350)])),
          P(join([(70,350),(290,350)], arc(290,195,155,155,90,-90), [(70,40)]))]
G['C'] = [P(arc(320,350,250,310,42,318))]
G['D'] = [P([(70,0),(70,700)], C), P(join([(70,660),(250,660)], arc(250,350,280,310,90,-90), [(70,40)]))]
G['E'] = [P([(70,0),(70,700)], C), P([(70,660),(480,660)]), P([(70,350),(430,350)]), P([(70,40),(480,40)])]
G['F'] = [P([(70,0),(70,700)], C), P([(70,660),(480,660)]), P([(70,350),(430,350)])]
G['G'] = [P(join(arc(320,350,250,310,42,360), [(330,350)]))]
G['H'] = [P([(70,0),(70,700)], C), P([(530,0),(530,700)], C), P([(70,350),(530,350)])]
G['I'] = [P([(70,0),(70,700)], C)]
G['J'] = [P(join([(430,700)], [(430,200)], arc(290,200,140,160,0,-170)))]
G['K'] = [P([(70,0),(70,700)], C), P([(520,740),(80,330)], C), P([(190,430),(530,-30)], C)]
G['L'] = [P([(70,0),(70,700)], C), P([(70,40),(450,40)])]
G['M'] = [P([(70,0),(70,700)], C), P([(690,0),(690,700)], C), P([(70,740),(380,250),(690,740)], C)]
G['N'] = [P([(70,0),(70,700)], C), P([(530,0),(530,700)], C), P([(70,740),(530,-40)], C)]
G['O'] = [RING(310,350,270,310)]
G['P'] = [P([(70,0),(70,700)], C), P(join([(70,660),(260,660)], arc(260,495,165,165,90,-90), [(70,330)]))]
G['Q'] = [RING(310,350,270,310), P([(390,190),(570,-80)], (-100,700))]
G['R'] = [P([(70,0),(70,700)], C), P(join([(70,660),(260,660)], arc(260,495,165,165,90,-90), [(70,330)])),
          P([(220,330),(550,-30)], C)]
G['S'] = [P(join(arc(300,505,230,155,28,270), arc(300,195,250,155,90,-152)))]
G['T'] = [P([(290,0),(290,700)], C), P([(30,660),(550,660)])]
G['U'] = [P(join([(70,700)], [(70,220)], arc(300,220,230,180,180,360), [(530,700)]))]
G['V'] = [P([(30,740),(310,-40),(590,740)], C)]
G['W'] = [P([(30,740),(240,-40),(460,540),(680,-40),(890,740)], C)]
G['X'] = [P([(40,740),(560,-40)], C), P([(560,740),(40,-40)], C)]
G['Y'] = [P([(40,740),(300,330)], C), P([(560,740),(300,330)], C), P([(300,340),(300,0)], C)]
G['Z'] = [P([(30,660),(550,660)]), P([(545,720),(35,-20)], C), P([(30,40),(550,40)])]

# ---------- Kleinbuchstaben ----------
G['a'] = [RING(240,250,200,210), P([(440,500),(440,0)], L)]
G['b'] = [P([(70,0),(70,720)], (0,720)), RING(270,250,200,210)]
G['c'] = [P(arc(260,250,210,210,45,315))]
G['d'] = [P([(440,0),(440,720)], (0,720)), RING(240,250,200,210)]
G['e'] = [P(arc(260,250,200,210,0,322)), P([(60,250),(460,250)])]
G['f'] = [P(join([(180,0)], [(180,540)], arc(320,540,140,140,180,60))), P([(60,460),(340,460)])]
G['g'] = [RING(240,250,200,210), P(join([(440,500)], [(440,-60)], arc(270,-60,170,100,0,-175)))]
G['h'] = [P([(70,0),(70,720)], (0,720)), P(join([(70,320)], arc(250,320,180,140,180,0), [(430,0)]))]
G['i'] = [P([(70,0),(70,500)], L), DOT(70,655)]
G['j'] = [P(join([(250,500)], [(250,-60)], arc(110,-60,140,100,0,-170)), (-200,500)), DOT(250,655)]
G['k'] = [P([(70,0),(70,720)], (0,720)), P([(440,540),(80,190)], L), P([(210,320),(470,-30)], (0,500))]
G['l'] = [P([(70,0),(70,720)], (0,720))]
G['m'] = [P([(70,0),(70,500)], L), P(join([(70,320)], arc(210,320,140,140,180,0), [(350,0)])),
          P(join([(350,320)], arc(490,320,140,140,180,0), [(630,0)]))]
G['n'] = [P([(70,0),(70,500)], L), P(join([(70,320)], arc(250,320,180,140,180,0), [(430,0)]))]
G['o'] = [RING(250,250,210,210)]
G['p'] = [P([(70,500),(70,-200)], (-200,500)), RING(270,250,200,210)]
G['q'] = [P([(440,500),(440,-200)], (-200,500)), RING(240,250,200,210)]
G['r'] = [P([(70,0),(70,500)], L), P(join([(70,330)], arc(230,330,160,130,180,38)))]
G['s'] = [P(join(arc(240,355,190,105,28,270), arc(240,145,200,105,90,-152)))]
G['t'] = [P(join([(180,640)], [(180,170)], arc(300,170,120,130,180,310))), P([(60,460),(340,460)])]
G['u'] = [P([(430,0),(430,500)], L), P(join([(70,500)], [(70,180)], arc(250,180,180,140,180,360)))]
G['v'] = [P([(30,540),(260,-40),(490,540)], L)]
G['w'] = [P([(30,540),(200,-40),(380,400),(560,-40),(730,540)], L)]
G['x'] = [P([(40,540),(480,-40)], L), P([(480,540),(40,-40)], L)]
G['y'] = [P([(30,540),(262,10)], L), P([(492,540),(150,-200)], (-200,500))]
G['z'] = [P([(40,460),(440,460)]), P([(445,540),(35,-40)], L), P([(40,40),(440,40)])]
G['ß'] = [P([(70,0),(70,560)]), P(join([(70,540)], arc(230,540,160,140,180,-90))),
          P(arc(235,220,195,180,90,-150))]

# ---------- Satzzeichen ----------
G[' '] = []
G['.'] = [DOT(60,60,60)]
G[','] = [P([(70,110),(70,20),(20,-130)])]
G['-'] = [P([(40,300),(300,300)])]
G[':'] = [DOT(60,60,60), DOT(60,440,60)]
G['!'] = [P([(60,700),(60,250)]), DOT(60,60,60)]
G['?'] = [P(join(arc(250,500,200,160,160,-60), [(250,300)], [(250,250)])), DOT(250,60,60)]

# ---------- Umlaute (Basis + Rautenpunkte) ----------
def bbox_center_x(name):
    return None
def with_dots(base, ylevel, dx=105):
    geom = unary_union([build(i) for i in G[base]])
    minx, _, maxx, _ = geom.bounds
    cx = (minx + maxx) / 2
    return G[base] + [DOT(cx-dx, ylevel, 52), DOT(cx+dx, ylevel, 52)]
G['Ä'] = with_dots('A', 820)
G['Ö'] = with_dots('O', 820)
G['Ü'] = with_dots('U', 820)
G['ä'] = with_dots('a', 665, 95)
G['ö'] = with_dots('o', 665, 95)
G['ü'] = with_dots('u', 665, 95)

# ---------- Font bauen ----------
ROUND=set('OCGQSocedbpqgsß')
DIAG=set('AVWXYTvwxyÄ')
def sample(item):
    if item[0] == "dot":
        return [("dot", item[1], item[2], item[3] + D*0.9)]
    pts = item[1]
    seg = [math.dist(pts[i], pts[i+1]) for i in range(len(pts)-1)]
    total = sum(seg)
    n = max(1, round(total / HD))
    out = []
    for k in range(n):
        want = (k + 0.5) * total / n
        acc = 0
        for i, sl in enumerate(seg):
            if acc + sl >= want:
                t = (want - acc) / sl if sl else 0
                out.append(("pt", pts[i][0] + (pts[i+1][0]-pts[i][0])*t, pts[i][1] + (pts[i+1][1]-pts[i][1])*t))
                break
            acc += sl
    return out

def hole_shape(x, y, r):
    if HOLE == "diamond":
        r = r * 1.25
        return Polygon([(x, y-r), (x+r, y), (x, y+r), (x-r, y)])
    return Point(x, y).buffer(r, 16)

def punch(geom, items):
    if HOLE == "none": return geom
    safe = geom.buffer(-(HR*1.25 + 7))
    holes, placed = [], []
    for it in items:
        for p in sample(it):
            if p[0] == "dot":
                holes.append(hole_shape(p[1], p[2], p[3]*0.3)); continue
            x, y = p[1], p[2]
            if not safe.contains(Point(x, y)): continue
            if any(math.dist((x, y), q) < HD*0.75 for q in placed): continue
            placed.append((x, y)); holes.append(hole_shape(x, y, HR))
    return geom.difference(unary_union(holes)) if holes else geom

def glyph_for(name):
    items = G[name]
    if not items:
        return None
    geom = unary_union([build(i) for i in items]).buffer(0)
    geom = punch(geom, items)
    minx, _, maxx, _ = geom.bounds
    base = (82 if name.isupper() else 72) + int(D*0.3)
    if name in ROUND: base -= 14
    if name in DIAG: base -= 30
    if name in ('i','j','l','I'): base += 6
    geom = affinity.translate(geom, base - minx, 0)
    return geom, int(round(maxx - minx + 2*base))

def glyph_name(ch):
    return {' ':'space','.':'period',',':'comma','-':'hyphen',':':'colon','!':'exclam','?':'question',
            'ß':'germandbls','Ä':'Adieresis','Ö':'Odieresis','Ü':'Udieresis',
            'ä':'adieresis','ö':'odieresis','ü':'udieresis'}.get(ch, ch)

def to_ttglyph(geom):
    pen = TTGlyphPen(None)
    polys = [geom] if geom.geom_type == 'Polygon' else list(geom.geoms)
    for poly in polys:
        poly = orient(poly.simplify(0.4), sign=-1.0)   # außen im Uhrzeigersinn
        for ring in [poly.exterior] + list(poly.interiors):
            pts = [(round(x), round(y)) for x, y in ring.coords[:-1]]
            dedup = [p for i, p in enumerate(pts) if i == 0 or p != pts[i-1]]
            pen.moveTo(dedup[0])
            for p in dedup[1:]: pen.lineTo(p)
            pen.closePath()
    return pen.glyph()

order = ['.notdef'] + [glyph_name(c) for c in G]
cmap = {ord(c): glyph_name(c) for c in G}
glyphs, metrics = {}, {}
notdef = Polygon([(80,0),(520,0),(520,700),(80,700)]).difference(Polygon([(130,50),(470,50),(470,650),(130,650)]))
glyphs['.notdef'] = to_ttglyph(notdef); metrics['.notdef'] = (600, 80)
for c in G:
    n = glyph_name(c)
    r = glyph_for(c)
    if r is None:
        glyphs[n] = TTGlyphPen(None).glyph(); metrics[n] = (280, 0)
    else:
        geom, adv = r
        glyphs[n] = to_ttglyph(geom); metrics[n] = (adv, int(round(glyph_for(c)[0].bounds[0])))

fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=960+D, descent=-300-D)
fb.setupNameTable({"familyName": FAMILY, "styleName": "Regular",
                   "uniqueFontIdentifier": FAMILY+"-Regular-1.0", "fullName": FAMILY+" Regular",
                   "psName": FAMILY.replace(" ","")+"-Regular", "version": "Version 1.0",
                   "copyright": "Eigenentwurf, 2026"})
fb.setupOS2(sTypoAscender=960+D, sTypoDescender=-300-D, sTypoLineGap=0, usWinAscent=1020+D, usWinDescent=340+D,
            sxHeight=500+D, sCapHeight=700+D, achVendID="OWN ", fsType=0)
fb.setupPost()
fb.setupDummyDSIG = None
out = OUT
fn = FAMILY.replace(' ','')
fb.save(out + "/" + fn + "-Regular.ttf")
from fontTools.ttLib import TTFont
f = TTFont(out + "/" + fn + "-Regular.ttf"); f.flavor = "woff2"; f.save(out + "/" + fn + "-Regular.woff2")
print("ok", len(order), "glyphs")
