"""Erzeugt die Sprecherstimme lokal und kostenlos mit Chatterbox (MIT-Lizenz, Resemble AI).
Alle Texte aus content.py -> voice/<hash>.wav. Bereits erzeugte Dateien werden uebersprungen."""
import hashlib, os, re, sys, time
import numpy as np
import torch, torchaudio as ta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content

OUT = os.path.join(HERE, "voice")
os.makedirs(OUT, exist_ok=True)

def key(lang, text):
    return hashlib.sha1(f"{lang}|{text}".encode("utf8")).hexdigest()[:16]

def split_sentences(t):
    parts = re.split(r"(?<=[\.\!\?؟:])\s+", t.strip())
    merged = []
    for p in parts:
        if merged and len(p.split()) < 2:
            merged[-1] += " " + p
        else:
            merged.append(p)
    return merged

def main():
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    torch.set_num_threads(os.cpu_count() or 4)
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    todo = []
    seen = set()
    for lang, text in content.all_voice_lines():
        k = key(lang, text)
        if k in seen:
            continue
        seen.add(k)
        if not os.path.exists(os.path.join(OUT, k + ".wav")):
            todo.append((lang, text, k))
    print(f"{len(todo)} Zeilen zu erzeugen", flush=True)
    for i, (lang, text, k) in enumerate(todo):
        t0 = time.time()
        chunks = []
        for s_i, sent in enumerate(split_sentences(text)):
            torch.manual_seed(1234 + s_i)
            w = m.generate(sent, language_id=lang, exaggeration=0.5, cfg_weight=0.4, temperature=0.7)
            chunks.append(w.squeeze(0).numpy())
            chunks.append(np.zeros(int(0.28 * m.sr), dtype=np.float32))
        wav = np.concatenate(chunks[:-1])
        rms = float(np.sqrt(np.mean(wav ** 2)) + 1e-9)
        wav = wav * (0.09 / rms)
        wav = np.clip(wav, -0.98, 0.98)
        ta.save(os.path.join(OUT, k + ".wav"), torch.from_numpy(wav).unsqueeze(0), m.sr)
        print(f"[{i+1}/{len(todo)}] {lang} {len(wav)/m.sr:.1f}s in {time.time()-t0:.0f}s :: {text[:50]}", flush=True)
    print("FERTIG", flush=True)

if __name__ == "__main__":
    main()
