# Prüfkatalog Saudi-Arabien (Phase 3)

**Wichtig:** Alle Angaben unten sind **Startpunkte aus dem Gedächtnis**, Label `[Vermutung]`, bis in Phase 1 gegen Primärquellen belegt. Nummern, Fristen, Beträge, Zuständigkeiten vor Verwendung verifizieren. Was hier fehlt, trotzdem prüfen.

Je Punkt: Ergebnis (Verstoß/Lücke/Unklar/Unbedenklich/Nicht anwendbar) + Fundstelle + Label.

## A. Anwendbarkeit & Durchsetzung
- [ ] Zielausrichtung auf KSA belegbar? (Sprache, Währung, Marketing, Kunden, Domain, Hosting)
- [ ] Extraterritoriale Reichweite der einzelnen Gesetze (PDPL gilt nach meiner Erinnerung auch für Verarbeitung von Daten in KSA ansässiger Personen durch Stellen außerhalb) → verifizieren
- [ ] Vertreter-/Registrierungspflichten für ausländische Anbieter (Handelsregister, Datenschutzregister, Steuer)
- [ ] Reale Durchsetzungsmittel: Sperrung durch CST, Behördenverfahren, Strafanzeige, Zivilklage, Zahlungsdienstleister

## B. Datenschutz (PDPL und Verordnungen; SDAIA)
- [ ] Rechtsgrundlage je Verarbeitung (Einwilligung/berechtigtes Interesse/Vertrag/gesetzl. Pflicht), Einwilligung freiwillig, spezifisch, widerrufbar, dokumentiert
- [ ] Datenschutzerklärung: Inhalt vollständig, verständlich, **auf Arabisch verfügbar** (Anforderung verifizieren)
- [ ] Betroffenenrechte: Auskunft, Berichtigung, Löschung, Zugang/Kopie, Widerruf → funktionierender Kontaktweg
- [ ] Datenübermittlung ins Ausland: Voraussetzungen und Ausnahmen prüfen (eigene Verordnung dazu); **externe Ressourcen wie Google Fonts/CDNs/Analytics/Embeds sind Übermittlungen**
- [ ] Besondere Kategorien/sensible Daten, Daten Minderjähriger (hier: Azubis und Eltern!), Altersgrenzen, Elternzustimmung
- [ ] Meldung von Datenpannen an Behörde/Betroffene, Fristen
- [ ] Verzeichnis der Verarbeitungen, Datenschutz-Folgenabschätzung, ggf. DPO/Verantwortlicher, Registrierung auf der Behörden-Plattform
- [ ] Auftragsverarbeiter/Subprozessoren, Verträge
- [ ] Speicherdauer, Löschkonzept, Datenminimierung
- [ ] Direktmarketing/Newsletter: Opt-in, Opt-out, Werbe-Nachrichtenregeln (CST/MoC)
- [ ] Cookies/Tracker/Fingerprinting: Rechtsgrundlage, Banner, Voreinstellungen

## C. E-Commerce & Verbraucherschutz (Ministry of Commerce)
- [ ] Anbieterangaben: Name, Anschrift, Handelsregister/Lizenznummer, Kontakt, ggf. USt-ID/Steuernummer
- [ ] Vollständige Preisangabe (Währung, inkl. Steuer/Gebühren), keine versteckten Kosten
- [ ] Produkt-/Leistungsbeschreibung, Vertragsbedingungen vor Abschluss zugänglich, Sprache (Arabisch?)
- [ ] Widerrufs-/Rückgaberecht, Fristen, Ausnahmen, Rückerstattung (Fristen verifizieren)
- [ ] Bestellbestätigung, Rechnung (E-Rechnung/ZATCA falls relevant)
- [ ] Beschwerdeweg, Streitbeilegung
- [ ] Irreführende/vergleichende Werbung, Gütesiegel, Testimonials, "kostenlos"-Aussagen
- [ ] Verbotene/regulierte Produkte oder Dienste

## D. Steuern & Registrierung (ZATCA, MoC)
- [ ] USt-Pflicht für grenzüberschreitende digitale Leistungen an saudische Kunden, Schwellenwerte (verifizieren)
- [ ] Lizenz-/Registrierungspflicht für Online-Angebot an saudische Kunden

## E. Inhalte (Anti-Cyber-Crime-Gesetz, Medienrecht, GCAM) — strengster Bereich
- [ ] Texte, Bilder, Videos, Icons, Illustrationen, Beispiel-Personas, Namen
- [ ] Religion (Islam, Symbole, Zitate, Beleidigung/Satire), öffentliche Ordnung, Moral/Sitte, Staat/Herrscherhaus, Behörden
- [ ] Darstellungen von Personen (Kleidung, Nacktheit, Geschlechterrollen), LGBTQ+-Bezüge, Alkohol, Schweinefleisch, Glücksspiel, Drogen, Magie/Okkultes, politisch Sensibles (Karten, Grenzen, Namen von Gebieten)
- [ ] Nutzergenerierte Inhalte: Moderation, Haftung, Melde- und Entfernungsprozess
- [ ] Werbung/Influencer: GCAM-Lizenz-/Kennzeichnungspflichten
- [ ] Bei Feld "Eltern/Azubi/Kinder": Jugendschutz-Aspekte

## F. Sprache & Darstellung
- [ ] Arabische Version vorhanden/erforderlich? Rechtstexte arabisch maßgeblich?
- [ ] RTL-Unterstützung, Datum (Hijri/Gregorianisch), Währung SAR, Zahlformate
- [ ] Übersetzungsqualität juristischer Texte (Fehlübersetzung kann haften)

## G. Geistiges Eigentum (SAIP)
- [ ] Bild-, Font-, Icon-, Code-Lizenzen (Fremdbilder von externem Host!), Quellenangaben
- [ ] Marken (eigene Registrierung in KSA/GCC? Kollisionsrisiko mit lokalen Marken), Domain/Name
- [ ] Software-Lizenzen (GSAP o. ä.) und Bedingungen
- [ ] **KI-Werkzeuge:** AGB/Datenschutz des genutzten KI-Anbieters lesen: Wer hält die Rechte an den Ausgaben? Ist kommerzielle Nutzung/Weiterlizenzierung ausdrücklich erlaubt (Tarif!)? Welches Modell steckt dahinter? Freistellung bei Rechtsverletzungen? Schweigen der AGB = ungeklärt, nicht erlaubt

## H. Sicherheit (NCA, PDPL Sicherheitspflichten)
- [ ] TLS, HSTS, Security-Header, CSP, Sub-Resource-Integrity
- [ ] Abhängigkeiten mit bekannten Schwachstellen (`npm audit`)
- [ ] Zugriffs-/Rechtekonzept bei Login-Bereichen, Protokollierung

## I. Zahlungen & Regulierte Dienste (SAMA, CMA) — falls zutreffend
- [ ] Zahlungsabwicklung, Lizenzpflichten, Kryptowerte, Finanzprodukt-Werbung

## J. Branchenspezifisch
- [ ] Bildung/Ausbildung, Beschäftigung/HR-Daten, Gesundheits-, Lebensmittel-, Kosmetik-, Finanz-, Glücksspiel-Bezug → einschlägige Aufsicht und Lizenzen suchen

## K. Nebenbefunde außerhalb KSA (nur nennen, nicht vertiefen)
- DSGVO/TTDSG, Impressum (DDG), Cookie-Einwilligung, Google-Fonts-Abruf (deutsche Rechtsprechung vorhanden, Aktenzeichen vor Zitat verifizieren)
- Kollision: Anforderung KSA ≠ Anforderung EU → als Zielkonflikt benennen und Entscheidung dem Mandanten vorlegen

## L. Strategische Optionen (immer als Entscheidung, nicht als Trick)
1. Nicht auf KSA zielen + Haftungs-/Zielmarkt-Klarstellung und KSA-Verträge vermeiden
2. Teil-Compliance (nur Pflichtpunkte) für gelegentliche saudische Kunden
3. Voll-Compliance mit lokaler Vertretung, Arabisch, lokaler Anwalt
4. Geo-Blocking für KSA (rechtliche Wirkung prüfen; Geschäftsfolge benennen)
