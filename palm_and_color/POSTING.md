# Posten: Titel, Beschreibung, Kennzeichnung

Alle Videos: Hochformat 1080×1920, 19–35 Sekunden, mit Sprecherstimme, Untertitel-Datei (`.srt`) liegt daneben.
Hochladen als YouTube Short (unter 3 Minuten, Hochformat) – YouTube erkennt das automatisch.

## Vor jedem Upload (Pflicht)
1. **Schalter „Veränderte oder synthetische Inhalte“ auf Ja** (die Stimme ist KI-erzeugt). Kostet nichts, schützt dich.
2. **Arabische Videos von einer Muttersprachlerin / einem Muttersprachler anhören.** Die Domain-Zeile (`Palm and Color dot com`)
   wird auf Arabisch nur ungefähr ausgesprochen. Die Adresse steht deshalb immer als Text im Bild.
3. `.srt` als Untertitel hochladen (YouTube Studio → Untertitel → Datei hochladen). Das hilft Reichweite und Barrierefreiheit.
4. Aussagen prüfen: PNG bis 5000 px, Private/Business-Lizenz, Bundle-Größen (17/30/30/28 Designs) – Stand 2026-12-11.

## Die 10 Videos

| Datei | Titel (Vorschlag) | Länge |
|---|---|---|
| `promo_en.mp4` | Find it. Edit it. Download it. – Editable digital designs | 30 s |
| `promo_ar.mp4` | اعثر عليه. عدّله. حمّله. – تصاميم رقمية قابلة للتعديل | 35 s |
| `ramadan_en.mp4` | Ramadan Kareem cards in 30 seconds – editable Ramadan designs | 31 s |
| `ramadan_ar.mp4` | بطاقات رمضان كريم بسهولة – تصاميم رمضان قابلة للتعديل | 32 s |
| `bundles_en.mp4` | Why pick one design? Pick a whole mood – Mega Collections | 19 s |
| `bundles_ar.mp4` | لماذا تختار تصميمًا واحدًا؟ اختر أجواءً كاملة | 22 s |
| `ideas_en.mp4` | One design, endless ideas – cards, invitations, gift tags | 20 s |
| `ideas_ar.mp4` | تصميم واحد، وأفكار لا تنتهي | 24 s |
| `weekly_en.mp4` | Design of the week: Star-Cut Ramadan Lantern | 20 s |
| `weekly_ar.mp4` | تصميم الأسبوع: فانوس رمضان المنقوش بالنجوم | 21 s |

## Beschreibungs-Vorlage
EN:
```
Editable digital designs: change every colour, add your own text in Arabic or English, download a transparent PNG instantly.
👉 palmandcolor.com
Voice: AI-generated (synthetic).
#digitaldesign #printable #diy
```
AR:
```
تصاميم رقمية قابلة للتعديل: غيّر الألوان، أضف نصّك بالعربية أو الإنجليزية، وحمّل ملف بي إن جي شفاف فورًا.
👉 palmandcolor.com
الصوت: مُولَّد بالذكاء الاصطناعي.
#تصاميم_رقمية #رمضان_كريم
```
Hashtags bitte selbst gegenprüfen, ich habe sie nicht auf Reichweite getestet.

## Rhythmus (meine Empfehlung, nicht belegt)
- Pro Woche 1 Video, abwechselnd Arabisch/Englisch, zuerst `promo`, dann `ideas`, `bundles`.
- Die Ramadan-Videos rechtzeitig vor Ramadan posten. [Wahrscheinlich] beginnt Ramadan 2027 um den 8. Februar
  (hängt von der Mondsichtung ab). Deshalb ab etwa Mitte Januar veröffentlichen.
- `weekly` ist als Serie gedacht: Design wechseln, neu rendern (siehe README).

## Ehrliche Erwartung
Ein gutes Video garantiert keine Reichweite. Die Videos sind sauber produziert und regelkonform, aber ohne Kanal-Reichweite,
passenden Titel und regelmäßiges Posten wird kaum eines „viral“ gehen.


## Startseiten-Video (home_*)
| Datei | Zweck |
|---|---|
| `home_ar_wide.mp4` / `home_en_wide.mp4` | 16:9 mit unscharfem Rand, für Desktop auf der Startseite |
| `home_ar.mp4` / `home_en.mp4` | 9:16, für Mobil-Startseite und Shorts/Reels (44 s EN, 54 s AR) |
| `home_*_poster.jpg`, `home_*.vtt` | Vorschaubild und Untertitel (WebVTT) für den `<video>`-Tag |
Einbau: `website/embed_video.html`. Figur „Palmy" ist selbst gezeichnet (Code in `engine.py`), also ohne fremde Rechte. Keine Stückzahlen, keine Bewertungen; Hinweis „KI-generiert oder KI-gestützt" steht im Schlussbild (wie auf der Seite).
Shorts-Titel-Vorschlag EN: "Meet Palmy – editable designs from Saudi Arabia" · AR: "تعرّف على بالمي – تصاميم قابلة للتعديل من السعودية".

## Startseiten-Erlebnisvideo (`experience_*`, ohne Maskottchen)

Daten stammen von palmandcolor.com (`fetch_site.py`), keine Stückzahlen, keine Bewertungen. Erstellen: `python3 engine_home.py render experience <en|ar> <wide|tall|square>`.

| Datei | Format | Gerät / Einsatz | Dauer |
|---|---|---|---|
| `experience_en_wide.mp4`, `experience_ar_wide.mp4` | 1920×1080 | Desktop (Hero der Startseite), YouTube | EN 56 s / AR 60 s |
| `experience_en_tall.mp4`, `experience_ar_tall.mp4` | 1080×1920 | Smartphone, Reels/Shorts/TikTok | gleich |
| `experience_en_square.mp4`, `experience_ar_square.mp4` | 1080×1080 | Tablet, Feed-Posts | gleich |

Je Datei `.srt`, `.vtt`, `_poster.jpg`. Arabisch: Hocharabisch, Sprachausgabe aus vokalisiertem Text; die AR-Fassung ist um zwei Sätze gekürzt, damit sie in eine Minute passt.
