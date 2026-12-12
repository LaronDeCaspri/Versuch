# Palm and Color – Videos

10 fertige Shorts (5 Themen × Englisch/Arabisch) in `videos/`, jeweils mit `.srt`.
Rechtliche Prüfung: **`RIGHTS.md`**. Upload-Hilfe: **`POSTING.md`**.

## Alles kostet 0 €
Lokale Software, keine API, kein Konto: Python/Pillow/NumPy, ffmpeg, Chatterbox (Stimme, MIT), Whisper (Prüfung, MIT).

## Aufbau
| Datei | Zweck |
|---|---|
| `content.py` | Alle Szenen und Sprechertexte (EN/AR). Hier änderst du Inhalte. |
| `engine.py` | Rendert Video, Musik (selbst synthetisiert), Ducking, Untertitel. |
| `tts_job.py` | Erzeugt die Stimme aus den Texten in `content.py` → `voice/*.wav`. |
| `tts_fix.py` | Prüft jede Zeile mit Whisper und erzeugt schlechte neu (Best-of-N). |
| `tts_trim.py` | Schneidet das Rauschen/Kratzen, das Chatterbox nach jedem Satz anhängt, per Whisper-Wortzeiten ab (Originale in `voice_raw/`). |
| `assets/` | Logo, Designs, Bundle-Cover, Schriften (alle von palmandcolor.com). |
| `voice/` | Fertige Sprachdateien + `QA_report.txt`. |
| `legacy/` | Erste Version des Promos (ohne Stimme). |

## Ein Video neu rendern (Stimme schon vorhanden)
```
python3 engine.py render ramadan ar          # → videos/ramadan_ar.mp4 + .srt
python3 engine.py render promo en --stills   # nur Standbilder zum Prüfen
```
Danach Lautstärke anheben (YouTube-Standard −14 LUFS):
```
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 160k out.mp4
```

## „Design der Woche“ wechseln
1. In `content.py` im Block `"weekly"` `design`, `name`, `cat` ändern (Bild nach `assets/` legen) und die Sprechertexte anpassen.
2. Stimme neu erzeugen (einmalig Umgebung nötig):
   ```
   python3.11 -m venv tts && ./tts/bin/pip install chatterbox-tts faster-whisper
   ./tts/bin/python tts_job.py && ./tts/bin/python tts_fix.py && ./tts/bin/python tts_trim.py
   ```
   (lädt die freien Modelle einmalig von Hugging Face, ca. 3 GB)
3. `python3 engine.py render weekly en` und `… ar`.

## Bekannte Grenzen
- Arabische Texte und Aussprache bitte von Muttersprachlern prüfen lassen.
- Die Domain wird auf Arabisch nur ungefähr gesprochen, steht aber als Text im Bild.
- Chatterbox ist seit August 2026 nicht mehr gepflegt (läuft weiter, bekommt aber keine Updates).


## Audio (Stand: Tashkeel + weiche Effekte)
- Arabische Sprache wird aus **vokalisiertem Text** erzeugt (`TASHKEEL` in `content.py`, Funktion `vtext`); Anzeige und SRT bleiben unvokalisiert. Neue arabische Zeilen: erst `TASHKEEL` ergänzen, dann `tts_job.py` → `LANG_ONLY=ar tts_fix.py` → `tts_trim.py`.
- Effekte (selbst synthetisiert, leise): Übergangs-Whoosh, Farbwechsel-Bloop, Download-/Logo-Chime, „NEU"-Pops. Sie liegen nie in den ersten 0,8 s nach einem Satzende. Ohne Effekte rendern: `NOFX=1 python3 engine.py render <video> <en|ar>`.
