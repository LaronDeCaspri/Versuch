# Landingpage-Prüfung palmandcolor.com (Stand: Abruf der Startseite /ar per HTTP)

Methode: nur HTML-Text der Startseite gelesen, keine Besucherdaten, keine Browser-Tests. Alles unten ist Beobachtung am Quelltext, **keine** Messung von Conversion.

## Beobachtet [Sicher]
- `/` leitet per 307 auf `/ar` weiter (Arabisch ist Standard; `/en` antwortet mit 200).
- Startseite: ca. 734 KB HTML, 137 Bilder im Quelltext.
- Gut: klare Botschaft („اختره. عدّله. حمّله."), Preis sichtbar (SAR 9,31), „Keine versteckten Gebühren", Editor vor dem Kauf kostenlos, Bundles mit Preis, Mockups („nur Beispiel, kein physisches Produkt").
- Nicht gefunden im HTML: Kundenbewertungen/Erfahrungsberichte (arabische Wörter für Bewertung: 0 Treffer), eingebettetes Video (0 `<video>`), Strukturierte Daten (kein `ld+json`), `hreflang`-Tags.

## Empfehlungen nach Priorität [Interpretation]
1. **Video einbinden:** Die Seite sagt „Shaahidha fi 20 Sanija" (20-Sekunden-Demo), aber im HTML ist kein Video. Eines der neuen Videos (promo_ar) dort einsetzen, und das gleiche Video in den Shorts verlinken.
2. **Social Proof:** Echte Bewertungen/Zahlen ergänzen, sobald vorhanden. Nichts erfinden.
3. **Ein Video, ein Ziel:** Von Ramadan-Videos direkt auf die Ramadan-Kategorie (`/ar/designs/occasions`) oder das Einzeldesign verlinken statt auf die Startseite.
4. **Einwand Lizenz:** Auf der Startseite kurz erklären: Privat-Lizenz vs. Business-Lizenz (steht nur im Produkttext).
5. **SEO:** `hreflang` für AR/EN, strukturierte Produktdaten (Preis, Verfügbarkeit); Startseite ist schwer (734 KB), Ladezeit auf Mobil prüfen (PageSpeed, kostenlos).

## Nicht geprüft
Ladezeit, Mobil-Darstellung, Checkout, Conversion-Rate, Wettbewerber.
