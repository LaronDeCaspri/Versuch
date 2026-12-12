"""Qualitaetssicherung der Stimme: Whisper (MIT, lokal, kostenlos) hoert jede Zeile ab.
Zeilen mit angehaengtem Kauderwelsch / falschen Woertern werden mit anderen Seeds neu erzeugt (Best-of-N)."""
import difflib, os, re, sys, time, unicodedata
import numpy as np
import torch, torchaudio as ta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content, tts_job

URLS = ["palm and color dot com", "بالم آند كولور دوت كوم"]

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[ً-ٰٟ]", "", s)
    s = re.sub(r"[^\w\s]", " ", s.lower())
    return " ".join(s.split())

def score(lang, want, heard):
    has_url = any(u in want.lower() for u in URLS)
    w = norm(want)
    for u in URLS: w = w.replace(norm(u), "")
    h = norm(heard)
    if has_url:  # Markenname wird von der Erkennung anders geschrieben: nur den Satzanfang vergleichen
        n = max(1, len(w.split())); h = " ".join(h.split()[:n + 2])
    ratio = difflib.SequenceMatcher(None, w.strip(), h.strip()).ratio()
    extra = len(h.split()) - len(w.split())
    return ratio, extra

def is_good(ratio, extra, has_url):
    return ratio >= (0.7 if has_url else 0.8) and extra <= (2 if not has_url else 99)

def listen(wm, path, lang):
    segs, _ = wm.transcribe(path, language=lang, beam_size=5)
    return " ".join(s.text.strip() for s in segs)

def synth(m, lang, text, attempt):
    cfgs = [(0.4, 0.7), (0.3, 0.6), (0.5, 0.8), (0.2, 0.6), (0.4, 0.5), (0.6, 0.7)]
    cfg, temp = cfgs[attempt % len(cfgs)]
    chunks = []
    for s_i, sent in enumerate(tts_job.split_sentences(text)):
        torch.manual_seed(1234 + s_i + attempt * 101)
        w = m.generate(sent, language_id=lang, exaggeration=0.5, cfg_weight=cfg, temperature=temp)
        chunks.append(w.squeeze(0).numpy()); chunks.append(np.zeros(int(0.28 * m.sr), dtype=np.float32))
    wav = np.concatenate(chunks[:-1]); rms = float(np.sqrt(np.mean(wav ** 2)) + 1e-9)
    return np.clip(wav * (0.09 / rms), -0.98, 0.98)

def main(max_attempts=6):
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    torch.set_num_threads(os.cpu_count() or 4)
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    seen = set(); report = []
    only = os.environ.get("ONLY")  # z.B. ONLY=home -> nur die Zeilen dieses Videos pruefen
    lines = [(l, content.vtext(l, sc)) for l in ("en", "ar") for sc in content.VIDEOS[only][l]] if only else content.all_voice_lines()
    lo = os.environ.get("LANG_ONLY")
    if lo: lines = [(l, t) for l, t in lines if l == lo]
    for lang, text in lines:
        k = tts_job.key(lang, text)
        if k in seen: continue
        seen.add(k)
        path = os.path.join(tts_job.OUT, k + ".wav")
        has_url = any(u in text.lower() for u in URLS)
        r, e = score(lang, text, listen(wm, path, lang))
        if is_good(r, e, has_url):
            report.append((lang, text, "ok", round(r, 2), e)); continue
        print(f"NACHBESSERN {lang} r={r:.2f} extra={e:+d} :: {text[:50]}", flush=True)
        best = (r - 0.05 * max(0, e), None, r, e)
        for att in range(1, max_attempts + 1):
            wav = synth(m, lang, text, att)
            tmp = os.path.join(tts_job.OUT, f"_tmp_{k}.wav")
            ta.save(tmp, torch.from_numpy(wav).unsqueeze(0), m.sr)
            r2, e2 = score(lang, text, listen(wm, tmp, lang))
            sc = r2 - 0.05 * max(0, e2)
            print(f"   Versuch {att}: r={r2:.2f} extra={e2:+d}", flush=True)
            if sc > best[0]: best = (sc, tmp + f".{att}", r2, e2); os.replace(tmp, best[1])
            else: os.remove(tmp)
            if is_good(r2, e2, has_url): break
        if best[1]:
            os.replace(best[1], path)
        for f in os.listdir(tts_job.OUT):
            if f.startswith(f"_tmp_{k}"): os.remove(os.path.join(tts_job.OUT, f))
        report.append((lang, text, "neu", round(best[2], 2), best[3]))
    with open(os.path.join(HERE, "voice", "QA_report_%s.txt" % (only or "all")), "w", encoding="utf8") as f:
        for lang, text, st, r, e in report: f.write(f"{st}\t{lang}\tr={r}\textra={e}\t{text}\n")
    print("QA FERTIG", flush=True)

if __name__ == "__main__":
    main()
