# -*- coding: utf-8 -*-
"""Zieht Daten und Bilder von palmandcolor.com (eigener Shop) fuer das Startseiten-Video.
Aufruf: python3 fetch_site.py  ->  assets/site/*.png|webp + assets/site/site_data.json (EN und AR)."""
import html, json, os, re, subprocess, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "site"); os.makedirs(OUT, exist_ok=True)
BASE = "https://palmandcolor.com"

def get(url):
    r = subprocess.run(["curl", "-sL", "-m", "60", url], capture_output=True)
    return r.stdout

def text_of(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S)
    h = re.sub(r"<[^>]+>", "\n", h)
    return [html.unescape(x.strip()) for x in h.split("\n") if x.strip()]

def save(url, name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        b = get(url)
        if len(b) < 500: print("zu klein", url); return None
        open(p, "wb").write(b)
    return name

def main():
    data = {"designs": [], "bundles": [], "mockups": [], "categories": {}, "text": {}}
    for lang in ("en", "ar"):
        h = get(f"{BASE}/{lang}").decode("utf8", "ignore")
        data["text"][lang + "_home"] = text_of(h)[:400]
        cats = re.findall(r'href="/%s/designs/([a-z0-9-]+)"' % lang, h)
        data["categories"][lang] = sorted(set(cats))
        if lang == "en": home = h
    # Design-Nummern von der Startseite
    nums = sorted(set(re.findall(r'/en/digital/design/(\d+)', home)))
    mocks = re.findall(r'/api/mockup-templates/([0-9a-f-]{36})\?s=thumb', home)
    for n in nums[:14]:
        h = get(f"{BASE}/en/digital/design/{n}").decode("utf8", "ignore")
        ha = get(f"{BASE}/ar/digital/design/{n}").decode("utf8", "ignore")
        t = re.search(r"<title>(.*?)</title>", h, re.S); ta = re.search(r"<title>(.*?)</title>", ha, re.S)
        im = re.findall(r'media/designs/([0-9a-f-]{36})/thumbnail\.webp', h)
        if not im: continue
        fn = save(f"{BASE}/media/designs/{im[0]}/thumbnail.webp", f"design_{n}.webp")
        data["designs"].append({"num": n, "file": fn, "title_en": html.unescape(t.group(1)) if t else "", "title_ar": html.unescape(ta.group(1)) if ta else ""})
    for url in sorted(set(re.findall(r'https://palmandcolor\.com/media/bundles/[0-9a-f-]{36}/cover-\d+\.webp', home))):
        bid = url.split("/")[-2]; fn = save(url, f"bundle_{bid[:8]}.webp"); data["bundles"].append({"file": fn})
    for m in sorted(set(mocks)):
        fn = save(f"{BASE}/api/mockup-templates/{m}?s=thumb", f"mock_{m[:8]}.jpg"); data["mockups"].append({"file": fn})
    for pg in ("about", "license", "faq"):
        data["text"]["en_" + pg] = text_of(get(f"{BASE}/en/{pg}").decode("utf8", "ignore"))[:300]
        data["text"]["ar_" + pg] = text_of(get(f"{BASE}/ar/{pg}").decode("utf8", "ignore"))[:300]
    json.dump(data, open(os.path.join(OUT, "site_data.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("designs", len(data["designs"]), "bundles", len(data["bundles"]), "mockups", len(data["mockups"]))
    for d in data["designs"]: print(d["num"], d["file"], d["title_en"][:60], "|", d["title_ar"][:40])

if __name__ == "__main__":
    main()
