"""Schneidet den 'Nachlauf' (Rauschen/Kratzen nach dem letzten Wort) jedes Satzes ab.
Chatterbox erzeugt nach dem Satzende weiter Audio, bis es abbricht. Whisper (lokal, MIT) findet das Ende des letzten
echten Wortes; alles danach wird entfernt. Originale bleiben in voice_raw/ erhalten."""
import os, shutil, sys
import numpy as np
import torch, torchaudio as ta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content, tts_job, engine

RAW = os.path.join(HERE, "voice_raw")
OUT = os.path.join(HERE, "voice")
MARGIN_END = 0.16      # Puffer nach dem letzten Wort (Whisper-Zeiten sind leicht zu frueh)
MARGIN_START = 0.06
FADE_OUT = 0.07
GAP = 0.30             # Pause zwischen Saetzen

def segments_by_gaps(x, sr):
    z = np.concatenate([[0], (np.abs(x) < 1e-9).astype(int), [0]]); d = np.diff(z)
    segs = []; pos = 0
    for st, en in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        if en - st >= 0.2 * sr:
            if st > pos: segs.append((pos, st))
            pos = en
    if pos < len(x): segs.append((pos, len(x)))
    return segs

def main():
    from faster_whisper import WhisperModel
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    os.makedirs(RAW, exist_ok=True)
    seen = set(); report = []
    for lang, text in content.all_voice_lines():
        k = tts_job.key(lang, text)
        if k in seen: continue
        seen.add(k)
        src_raw = os.path.join(RAW, k + ".wav")
        if not os.path.exists(src_raw): shutil.copy(os.path.join(OUT, k + ".wav"), src_raw)
        x, sr = engine.read_wav(src_raw)
        segs = segments_by_gaps(x, sr)
        sents = tts_job.split_sentences(text)
        pieces = []; info = []
        for si, (a, b) in enumerate(segs):
            seg = x[a:b].astype(np.float32)
            tmp = os.path.join(HERE, "_seg.wav")
            ta.save(tmp, torch.from_numpy(seg).unsqueeze(0), sr)
            ws, _ = wm.transcribe(tmp, language=lang, beam_size=5, word_timestamps=True)
            words = [w for s in ws for w in s.words]
            n_exp = len(sents[si].split()) if si < len(sents) else len(words)
            if words:
                # Whisper zerlegt Woerter manchmal -> Limit grosszuegig; Halluzinationen im Rauschen stehen nach Pausen.
                kept = []
                for w in words[:n_exp + 2]:
                    if kept and w.start - kept[-1].end > 0.6: break
                    kept.append(w)
                if not kept: kept = words[:1]
                t0 = max(0.0, kept[0].start - MARGIN_START); t1 = kept[-1].end + MARGIN_END
            else:
                t0, t1 = 0.0, min(len(seg) / sr, 1.0)
            i0 = int(t0 * sr); i1 = min(len(seg), int(t1 * sr))
            piece = seg[i0:i1].copy()
            nf = min(len(piece), int(FADE_OUT * sr))
            piece[len(piece) - nf:] *= np.linspace(1, 0, nf)
            nfi = min(len(piece), int(0.01 * sr)); piece[:nfi] *= np.linspace(0, 1, nfi)
            pieces.append(piece)
            info.append((round(len(seg) / sr, 2), round(len(piece) / sr, 2), len(words), n_exp))
        out = []
        for i, p in enumerate(pieces):
            out.append(p)
            if i < len(pieces) - 1: out.append(np.zeros(int(GAP * sr), dtype=np.float32))
        y = np.concatenate(out)
        rms = float(np.sqrt(np.mean(y ** 2)) + 1e-9); y = np.clip(y * (0.09 / rms), -0.98, 0.98)
        ta.save(os.path.join(OUT, k + ".wav"), torch.from_numpy(y).unsqueeze(0), sr)
        report.append((lang, round(len(x) / sr, 2), round(len(y) / sr, 2), info, text[:45]))
        print(f"{lang} {len(x)/sr:5.2f}s -> {len(y)/sr:5.2f}s  segs(roh,neu,woerter,erwartet)={info} | {text[:40]}", flush=True)
    if os.path.exists(os.path.join(HERE, "_seg.wav")): os.remove(os.path.join(HERE, "_seg.wav"))
    print("TRIM FERTIG", flush=True)

if __name__ == "__main__":
    main()
