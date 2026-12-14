# Saudi Legal Audit — palmandcolor.com — Stand 14.12.2026

> Kein Ersatz für einen in KSA zugelassenen Anwalt. Quellenlage: überwiegend Kanzlei-/Pressesekundärquellen, **keine** Primärtexte (Bureau of Experts, Umm Al-Qura, SDAIA) gelesen. Daher sind die meisten Rechtsaussagen `[Wahrscheinlich]`, nicht `[Sicher]`.

## 0. Unbequemste Erkenntnis
1. **Die Rechtsgrundlage Ihres Shops wechselt gerade.** Der Ministerrat hat am 10.11.2026 ein neues Verbraucherschutzgesetz beschlossen, das nach Presseberichten das E-Commerce-Gesetz (2019) ersetzt (Bußgelder bis SAR 8 Mio., bis 2 Jahre Haft). Ihre AGB und Rückgaberegeln berufen sich ausdrücklich auf das alte E-Commerce-Gesetz. `[Wahrscheinlich]`
2. **Sie belegen selbst auf jeder Rechtsseite, dass kein Anwalt geprüft hat** („مسودة عمل … لم تتم مراجعتها من قبل محامٍ سعودي مرخّص“). Im Streitfall ist das ein Beleg für fehlende Sorgfalt. `[Sicher]` (Fakt: Hinweis steht auf Impressum, Datenschutz, AGB, Rückgabe, Cookies, Lizenz)
3. **Ich kann nicht belegen, dass Ihre Freelancer-Lizenz (FL-666518193) einen Online-Shop für den Verkauf digitaler Güter abdeckt.** Das Handelsministerium verlangt nach Pressestand die Registrierung von E-Stores über business.sa und hat Online-Shops gesperrt. `[Vermutung]` — das ist der Punkt mit dem größten Schaden, wenn er falsch ist (Sperrung statt Abmahnung).

**Gesamtrisiko: MITTEL, mit zwei möglichen HOCH-Punkten (F1, F2).** Belegt/Wahrscheinlich/Vermutung: 6 / 8 / 4 (grob).

## 1. Fakten zur Seite (geprüft am 14.12.2026)
- Arabisch-first (`lang=ar dir=rtl`), Weiterleitung `/` → `/ar`, Englisch unter `/en`. Arabisch ist laut AGB maßgeblich.
- Verkauft ausschließlich digitale Designs (PNG/TIFF, SAR 8,70 pro Design, Bundles ab SAR 44) mit persönlicher oder kommerzieller Lizenz. „نبيع فقط للعملاء داخل المملكة“ (nur Kunden in KSA).
- **Betreiberin sitzt in Riad** (Freelancer-Dokument, vollständige Adresse + Telefon öffentlich). KSA-Recht gilt daher als Heimatrecht, nicht als Auslandsrecht.
- Zahlung: Moyasar (KSA). Hosting/DB: Oracle Cloud Riad. Cloudflare (USA), Brevo (FR) für Mail/Chat. DeepL, Google Gemini, OpenRouter laut Datenschutz nur für Shop-Texte/Produktbilder, nie für Kundendaten.
- Positiv: Schriften selbst gehostet, Analytics erst nach Einwilligung, strenge CSP/HSTS, Consent-Protokoll, 72-h-Löschfrist, Notice-and-Takedown (`/report-content`), Preise in SAR, ausdrückliche Zustimmungs-Checkbox zum Verlust des Widerrufsrechts, Beschwerdeweg zum Handelsministerium (1900).
- Nicht gefunden: Handelsregister-/Lizenznummer des Shops, USt-ID (laut AGB nicht registriert), DPO-Angabe, SDAIA-Registrierungsnummer.

## 2. Rechtsstand (Recherche, 14.12.2026)
| Rechtsakt | Stand | Quelle | Label |
|---|---|---|---|
| Datenschutzgesetz (PDPL) + Durchführungsverordnung | Seit 14.09.2024 voll durchsetzbar; SDAIA meldet 48 Durchsetzungsentscheidungen in 2025; Bußgeld bis SAR 5 Mio. (bei Wiederholung verdoppelbar); seit 07.07.2026 Compliance-Verification-Form an registrierte Verantwortliche | [Clyde & Co](https://www.clydeco.com/en/insights/2026/03/enforcement-of-the-saudi-pdp-law), [Securiti](https://securiti.ai/blog/ksa-pdpl-what-organizations-need-to-know/) | `[Wahrscheinlich]` |
| PDPL-Durchführungsverordnung, Änderungsentwurf | Konsultation 06.10.–05.11.2026; Endfassung **nicht verifiziert**; Inkrafttreten wäre 60 Tage nach Veröffentlichung | [Clyde & Co](https://www.clydeco.com/en/insights/2026/10/sdaia-publishes-draft-amendments-to-the-pdpl), [Akin](https://www.akingump.com/en/insights/alerts/saudi-data-and-ai-authority-proposes-amendments-to-implementing-regulations-of-the-pdpl-10-key-proposed-changes) | `[Wahrscheinlich]` Entwurfsstatus |
| E-Commerce-Gesetz (M/126, 2019) + Ausführungsverordnung (Jan 2020) | 7-Tage-Widerruf; Ausnahmen u. a. nach Spezifikation angefertigte Waren | [MISA-Übersetzung](https://misa.gov.sa/app/uploads/2025/07/E-Commerce-Law.pdf), [Latham](https://www.lw.com/admin/upload/SiteAttachments/Alert%202712%20v8.pdf) | `[Wahrscheinlich]` |
| **Neues Verbraucherschutzgesetz** | Ministerrat 10.11.2026; ersetzt Anti-Commercial-Fraud-, E-Commerce- und Commercial-Data-Gesetz; in Kraft 180 Tage nach Gazette-Veröffentlichung (Veröffentlichungsdatum laut CMS 27.11.2026, nicht gegengeprüft); digitale Inhalte vom Widerruf nur ausgenommen bei ausdrücklicher Zustimmung + Hinweis auf Rechtsverlust | [CMS](https://cms.law/en/sau/legal-updates/saudi-arabia-s-long-awaited-consumer-protection-law-has-arrived), [Saudi Gazette](https://saudigazette.com.sa/article/666175/saudi-arabia/maximum-2-year-jail-and-sr8-million-fine-for-consumer-protection-law-violations) | `[Wahrscheinlich]`, Details `[Vermutung]` |
| Urheberrecht | Neues Gesetz, veröffentlicht 13.02.2026, in Kraft 12.08.2026, ersetzt 2003er-Gesetz; Durchführungsverordnung in Kraft seit 12.08.2026; **Eigentum an KI-Werken nicht geregelt**; SAIP-Leitlinie (Juni 2025, unverbindlich): vollständig KI-erzeugte Werke ohne menschlichen Beitrag nicht schutzfähig | [Latham](https://www.lw.com/en/insights/2026/09/saudi-arabia-new-copyright-regulations-what-ai-companies-should-know), [Gowling](https://gowlingwlg.com/insights-resources/articles/2026/saudi-arabia-copyright-law-implementing-regulations), [SABA](https://sabaip.com/saudi-arabia-guidelines-on-copyright-principles-for-ai-related-works/) | `[Wahrscheinlich]` |
| E-Store-Registrierung | Handelsministerium wies 2023 Registrierung über business.sa statt Maroof an; Sekundärquellen widersprechen sich; 2025: Prüfung von E-Shops (u. a. Datenschutzerklärung, Steuernummer/Lizenzen auf Startseite) | [Saudi Gazette](https://saudigazette.com.sa/article/631184/SAUDI-ARABIA/E-stores-must-be-registered-via-nbspBusiness-platform-instead-of-Maroof), [MoC](https://mc.gov.sa/en/mediacenter/News/Pages/09-09-25-01.aspx) | `[Wahrscheinlich]`, Freelancer-Fall `[Vermutung]` |
| USt | Pflichtregistrierung ab SAR 375.000 Jahresumsatz; Schwelle 187.500 für freiwillige Registrierung bzw. E-Rechnung (Quellen widersprechen sich) | [ZATCA FAQ](https://zatca.gov.sa:443/en/HelpCenter/FAQs/Pages/FAQ_024.aspx), [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/07/saudi-arabia-e-invoicing-mandatory-for-taxpayers-with-revenue-above-sar-187500.html) | `[Wahrscheinlich]` |
| Rechtsprechung | **Keine** belastbare, öffentlich auffindbare Rechtsprechung zu Online-Shops/Daten gefunden. Durchsetzung läuft über Behördenentscheidungen (SDAIA-Ausschüsse, Handelsministerium inkl. Shop-Sperrung). Keine Urteile erfunden. | — | `[Sicher]` (Lücke) |

## 3. Befunde (nach Schwere)

**F1 — HOCH — Shop-Registrierung/Lizenz unklar.** Fundstelle: `/ar/impressum` (nur Freelancer-Nr., keine Händler-/Lizenznummer). Grundlage: E-Commerce-Registrierungspflicht (Handelsministerium). Folge: Sperrung, Bußgeld, Verlust des Zahlungsdienstleisters. Fix: schriftlich beim Handelsministerium/Saudi Business Center klären lassen, ob Freelancer-Dokument genügt oder CR + E-Store-Eintrag nötig ist; Nummer auf der Seite anzeigen. Restrisiko: bleibt, bis die Behörde bestätigt. `[Vermutung]`

**F2 — HOCH — Gesetzesgrundlage wechselt.** Fundstelle: AGB §9, Rückgabeseite („نظام التجارة الإلكترونية“). Folge: ab Inkrafttreten (Schätzung: Mai/Juni 2027, abhängig von Gazette-Datum) falsche Rechtsverweise, evtl. strengere Pflichten (Aufzeichnung, Werberegeln). Fix: nach Prüfung des Gesetzestextes AGB, Rückgabe, Zustimmungs-Checkbox neu formulieren; Kalendertermin setzen. `[Wahrscheinlich]`

**F3 — MITTEL/HOCH — KI-generierte Designs verkauft als lizenzierbare Werke.** Fundstelle: AGB §7/§10, `/ar/license`. Risiko: (a) Rechte an rein KI-erzeugten Bildern ggf. nicht schutzfähig, Sie drohen mit „Ansprüchen und Rechtsschritten“ bei unlizenzierter Nutzung (Irreführungsrisiko); (b) KI-Ausgaben können Rechte Dritter verletzen (Marken, bekannte Figuren, Stile) — das Gesetz seit 12.08.2026 ist neu, Praxis fehlt. Positiv: Ihre Texte räumen die Schutzlücke ehrlich ein. Fix: Drohformulierungen entschärfen; je Design Herkunft/menschlichen Anteil dokumentieren; Prüfprozess auf Rechte Dritter (Reverse-Image-Suche) einführen; Warnhinweis „KI-generiert“ sichtbar pro Design. `[Wahrscheinlich]`

**F4 — MITTEL — Datenschutz-Registrierung und Auslandstransfer.** Fundstelle: `/ar/privacy`. Prüfen: SDAIA-Registrierung als Verantwortliche (SDAIA sendet seit 07/2026 Verifikationsformulare), DPO-Pflicht (Entwurf verschiebt Regeln in die Verordnung), Rechtsgrundlage je Auslandsübermittlung (Cloudflare USA, Brevo FR). Behauptung „keine Kundendaten an Gemini/DeepL/OpenRouter“ muss technisch belegbar sein, sonst falsche Erklärung. Folge: Bußgeld bis SAR 5 Mio. (Obergrenze, kein Normalfall für Kleinstbetriebe `[Vermutung]`). `[Wahrscheinlich]`

**F5 — MITTEL — Entwurfshinweis auf allen Rechtsseiten.** Fix: Anwalt prüfen lassen, dann Hinweis entfernen. Bis dahin Risiko offen sichtbar. `[Sicher]` (Fakt), Bewertung `[Wahrscheinlich]`

**F6 — MITTEL — Anreiz für Bewertungen.** Fundstelle: `/ar/privacy` („als Dank gratis zufälliges Design“). Bewertung gegen Geschenk kann irreführend sein, wenn der Anreiz nicht offengelegt wird. Fix: Anreiz bei jeder Bewertung kennzeichnen oder streichen; Werberegeln des neuen Gesetzes prüfen. `[Vermutung]`

**F7 — MITTEL — Private Daten der Betreiberin öffentlich.** Fundstelle: Footer/Impressum/AGB: Klarname, vollständige Hausadresse, Telefon. Anbieterkennzeichnung ist wahrscheinlich Pflicht, aber nicht zwingend die Privatadresse. Fix: Prüfen, ob Geschäftsadresse/Postfach/National-Address-Geschäftsanschrift zulässig ist. `[Vermutung]`

**F8 — MITTEL/NIEDRIG — Widersprüche in der Datenschutzerklärung.** Aufbewahrung: Rechnungen „mindestens 6 Jahre“ vs. „10 Jahre“; E-Mails „bis 24 Monate“ vs. Geschäftskorrespondenz „10 Jahre“. Meta-Abschnitt verweist auf DSGVO Art. 26 und Meta Ireland für „Besucher in Europa“, obwohl nur KSA-Kunden beliefert werden (Vorlagenrest). Widersprüche untergraben Transparenzpflichten. Fix: vereinheitlichen. `[Sicher]` (Fakt)

**F9 — NIEDRIG — Umsatzsteuer.** AGB: „nicht USt-registriert“. Gilt nur unter SAR 375.000/Jahr. Fix: Umsatz laufend überwachen; bei Überschreitung registrieren, Preise inkl. 15 % neu ausweisen, E-Rechnung prüfen (Schwelle/Wave unklar). `[Wahrscheinlich]`

**F10 — NIEDRIG — Inhalte.** Katalog (Heimat, Familie, Spiele, Humor, Feiertage) unproblematisch; Ihre AGB schließen Staatswappen, Flagge, religiöse Texte aus. Offen: „Palme“-Motive (3 Designs) dürfen nicht mit gekreuzten Schwertern das Staatswappen nachbilden; „Halbmond und Sterne“ (11 Designs), „Arabische Kalligrafie“ auf religiöse Schriftzüge prüfen. Bilder habe ich **nicht** angesehen. `[Vermutung]`

**F11 — NIEDRIG — Nutzerinhalte.** Kunden geben eigenen Text/Bilder (Hintergrundentfernung, Foto-Upload) ein. Texte/Fotos können Verleumdung, Fremdrechte oder biometrische Daten enthalten. Positiv: Verbotsliste in AGB, Löschfristen. Fix: automatischen Textfilter und Hinweis „keine Gesichter Dritter“ erwägen. `[Vermutung]`

## 4. Nicht geprüft
- Primärtexte (Bureau of Experts, Umm Al-Qura, SDAIA, ZATCA): nicht gelesen. Gesetzesnummern/Fristen unverifiziert.
- Laufzeitverhalten (echte Cookies, Netzwerkaufrufe, Checkout mit Zustimmungs-Checkbox, Login-Bereich): nur statisches HTML und Header geprüft.
- Designbilder, Blog, Status-/FAQ-Seiten, E-Mail-Vorlagen, englische Rechtstexte.
- Ob Ihre Zahlungsabwicklung (Moyasar-Vertrag) Vorgaben an Ihre Shop-Registrierung stellt.

## 5. Fragen an Sie
1. Welches Dokument genau erlaubt den Shop-Betrieb (Freelancer-Dokument, CR, E-Store-Eintrag)? Wer hat bestätigt, dass es reicht?
2. Wie hoch ist der Jahresumsatz bisher?
3. Wie werden die Designs erzeugt (Modell, Prompts, menschliche Nacharbeit)? Gibt es Prüfungen gegen Rechte Dritter?
4. Sind Sie bei SDAIA als Verantwortliche registriert?

## 6. Maßnahmenplan
1. Diese Woche: F1 klären (Anruf Handelsministerium 1900 / business.sa), Anwalt für Rechtstexte beauftragen (F2, F4, F5).
2. 30 Tage: F3 (Wortlaut, Herkunftsdokumentation), F6, F8, F7.
3. Vor Inkrafttreten des neuen Gesetzes: AGB/Rückgabe umstellen; Gazette-Datum prüfen.
4. Laufend: Umsatz (F9), Konsultationsergebnis PDPL-Verordnung, SAIP-Guidance zu KI.

## 7. Restrisiko — ehrlich
Auch nach allen Fixes bleibt: Auslegung durch Behörden und Gerichte ist nicht vorhersagbar; neue Gesetze (Verbraucherschutz, Urheberrecht, PDPL-Änderungen) sind jung und ohne Praxis; eine KI-Bildplattform bewegt sich in einem ungeklärten Rechtsfeld. Nur ein in KSA zugelassener Anwalt kann: (a) die Registrierungsfrage F1 verbindlich beantworten, (b) die Rechtstexte freigeben, (c) die Übergangsfristen des neuen Verbraucherschutzgesetzes bewerten. **„100 % abmahnsicher“ ist nicht erreichbar. Realistisch erreichbar ist: dokumentierte, anwaltlich geprüfte Sorgfalt.**
