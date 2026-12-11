# Landingpage-Prüfung palmandcolor.com (Stand: Abruf der Startseite /ar per HTTP)

Methode: nur HTML-Text der Startseite gelesen, keine Besucherdaten, keine Browser-Tests. Alles unten ist Beobachtung am Quelltext, **keine** Messung von Conversion.

## Beobachtet [Sicher]
- `/` leitet per 307 auf `/ar` weiter (Arabisch ist Standard; `/en` antwortet mit 200).
- Startseite: ca. 734 KB HTML, 137 Bilder im Quelltext.
- Gut: klare Botschaft („اختره. عدّله. حمّله."), Preis sichtbar (SAR 9,31), „Keine versteckten Gebühren", Editor vor dem Kauf kostenlos, Bundles mit Preis, Mockups („nur Beispiel, kein physisches Produkt").
- Nicht gefunden: Kundenbewertungen/Erfahrungsberichte, eingebettetes Video (0 `<video>` im gerenderten DOM).
- **Korrektur:** Meine erste Fassung behauptete, `hreflang` und strukturierte Daten fehlten. Das war falsch (Suche im Roh-HTML war zu eng). Im gerenderten DOM sind vorhanden: 3 `hreflang`-Links, 2 `ld+json`-Skripte, ein `canonical`, `lang`/`dir` korrekt (ar/rtl, en/ltr), genau 1 `<h1>`.

## Empfehlungen nach Priorität [Interpretation]
1. **Video einbinden:** Die Seite sagt „Shaahidha fi 20 Sanija" (20-Sekunden-Demo), aber im HTML ist kein Video. Eines der neuen Videos (promo_ar) dort einsetzen, und das gleiche Video in den Shorts verlinken.
2. **Social Proof:** Echte Bewertungen/Zahlen ergänzen, sobald vorhanden. Nichts erfinden.
3. **Ein Video, ein Ziel:** Von Ramadan-Videos direkt auf die Ramadan-Kategorie (`/ar/designs/occasions`) oder das Einzeldesign verlinken statt auf die Startseite.
4. **Einwand Lizenz:** Auf der Startseite kurz erklären: Privat-Lizenz vs. Business-Lizenz (steht nur im Produkttext).
5. **Technik:** SEO-Grundlagen sind vorhanden (siehe Korrektur). Offen: Ladezeit (siehe unten) und Bilder ohne Alt-Text prüfen.

## Headless-Messung (Playwright/Chromium, aus der Cloud-Umgebung, keine Drosselung)
| Gerät / Seite | FCP | LCP | load-Event | Anfragen | Übertragen* | Horizontales Scrollen |
|---|---|---|---|---|---|---|
| iPhone 13 /ar | 3,0 s | 3,0 s | 8,7 s | 107 | ca. 1,0 MB | nein |
| iPhone 13 /en | 0,9 s | 0,9 s | 3,9 s | 103 | ca. 0,9 MB | nein |
| Desktop /ar | 1,0 s | 4,2 s | 5,0 s | 112 | ca. 1,0 MB | nein |
| Desktop /en | 1,2 s | 5,0 s | 4,7 s | 113 | ca. 0,9 MB | nein |

*Summe der `content-length`-Header, ungenau. Die Werte kommen aus einer Cloud-Umgebung hinter einem Proxy und sind **keine** Nutzerdaten; ein erster Lauf (/ar mobil) ist durch Kaltstart langsamer. Für belastbare Zahlen: PageSpeed Insights (kostenlos) auf deiner URL.

Weitere Befunde:
- Mobil verdeckt beim ersten Besuch ein **Cookie-Dialog** (Privatsphäre) fast den ganzen ersten Bildschirm. Das ist rechtlich üblich, drückt aber die erste Wirkung; Video-Klicks von Mobilgeräten treffen zuerst darauf.
- 78 von 138 Bildern haben leeren oder fehlenden Alt-Text (kann bei Dekobildern gewollt sein; bei Produktbildern für SEO/Barrierefreiheit ergänzen) [Interpretation].
- Seite funktioniert auf 390 px Breite ohne horizontales Scrollen.

## Nicht geprüft
Checkout, Conversion-Rate, Wettbewerber, echte Nutzerzeiten.
