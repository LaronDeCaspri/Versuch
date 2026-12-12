# Rechte-Prüfung der Palm-and-Color-Videos

Stand: 2026-12-11. **Das ist eine technische Lizenzprüfung, keine Rechtsberatung.** Alles unten ist aus den
Originalquellen gelesen (Lizenzdateien, Modellkarten, Font-Metadaten) – nicht aus dem Gedächtnis.
Kosten: **0 €**. Es wird kein Bezahldienst, kein API-Schlüssel und kein Konto benutzt.

## Ergebnis auf einen Blick

| Baustein | Quelle | Lizenz / Status | Risiko |
|---|---|---|---|
| Musik und Klänge | selbst erzeugt in `engine.py` (`make_audio`), reine Sinus-Synthese, keine Samples, keine fremden Aufnahmen | gehört dir | sehr gering |
| Sprecherstimme | Chatterbox Multilingual (Resemble AI) | Code **MIT** (LICENSE im Repo gelesen), Modellkarte `license: mit` (gelesen) | gering bis mittel, siehe unten |
| Schriften Anton, Cairo, Pacifico | von palmandcolor.com | **SIL OFL** (in den Font-Dateien selbst vermerkt) | gering |
| Logo, Designs, Bundle-Cover | dein Shop | deine eigenen Inhalte | gering (siehe KI-Hinweis) |
| Video-Code (`engine.py`) | von mir geschrieben | gehört dir | keines |

## Musik
- Alle Töne entstehen als Rechenformeln (Sinus-Wellen, Rauschen) in `make_audio()`. Es wird **keine** Datei und **keine**
  Melodie eines Dritten geladen. Die Akkordfolge (C–Am–F–G bzw. Am–F–C–G) ist eine extrem verbreitete Grundfolge, an der es
  kein Urheberrecht gibt.
- Gilt auch für die zuerst erstellten Videos (Murmel-Short und die erste Version des Promos): gleiche Synthese, nichts Fremdes.
- [Wahrscheinlich] Content-ID-Fehlmeldungen sind bei synthetischen Sinus-Klängen sehr unwahrscheinlich, aber bei YouTube
  nie ganz auszuschließen. Dann Einspruch mit Verweis auf selbst erzeugte Audiodateien einlegen.

## Sprecherstimme (Chatterbox)
Geprüft und verworfen:
- **Piper `ar_JO-kareem`**: Modellkarte verweist nur mit „License: See URL“ auf ein GitHub-Datenset ohne klare Lizenz, und die
  Stimme ist von der englischen Lessac-Stimme abgeleitet (Blizzard-2013-Lizenz). Nicht sauber nutzbar.
- **Habibi-TTS**: Hocharabisch-Modell (MSA) laut README Apache 2.0, aber das Verfahren braucht ein Referenz-Audio. Die
  mitgelieferten Beispiele stammen aus der ElevenLabs-Stimmenbibliothek (Rechte unklar). Saudi- und VAE-Modelle sind
  CC-BY-NC-SA, also **nicht kommerziell**.
- **Kokoro** u. a.: kein Arabisch.

Gewählt: **Chatterbox Multilingual** (Arabisch und Englisch eingebaut), lokal ausgeführt.
- Code: MIT. Gewichte: laut Modellkarte MIT. MIT erlaubt kommerzielle Nutzung, das Ergebnis (Audio) gehört dir.
- Ich verwende **keine Stimme einer realen Person** und kein Referenz-Audio, nur die eingebaute Standardstimme.
- Jede erzeugte Datei trägt laut README ein unhörbares PerTh-Wasserzeichen („Watermarked outputs“). Das ist gewollt und
  nicht entfernbar, schadet aber nicht.
- **Offene Punkte (ehrlich):**
  1. Der Haftungshinweis im Repo sagt, die Daten stammen aus „freely available data on the internet“. Woher genau die
     Trainingsdaten kommen, kann ich nicht prüfen. Die MIT-Lizenz erlaubt die Nutzung trotzdem ausdrücklich.
  2. Das Projekt ist seit August 2026 **eingestellt** (Archiv, keine Updates). Es funktioniert weiter, bekommt aber keine
     Fehlerkorrekturen.
  3. Die Aussprache habe ich nicht mit Muttersprachlern geprüft. **Bitte jedes arabische Video einmal von einer
     arabischen Muttersprachlerin / einem Muttersprachler anhören und die Texte in `content.py` gegenlesen lassen.**
- **YouTube-Kennzeichnung:** YouTube verlangt bei „veränderten oder synthetischen Inhalten“, die realistisch wirken, einen
  Hinweis. Eine synthetische Sprecherstimme fällt wahrscheinlich darunter. Setze beim Hochladen den Schalter
  „Veränderte oder synthetische Inhalte“ auf **Ja**. Das kostet nichts und nimmt dir ein Regelrisiko. [Wahrscheinlich,
  bitte in den aktuellen YouTube-Hilfeseiten gegenprüfen.]

## Schriften
Anton, Cairo und Pacifico tragen in ihren Font-Dateien den Lizenzverweis `scripts.sil.org/OFL` (SIL Open Font License).
OFL erlaubt die Nutzung in Videos und kommerziell. Die Schriftdateien dürfen nicht einzeln verkauft werden.

## Bilder / Logo
- Logo, Designs und Bundle-Cover stammen von deiner Website und sind deine eigenen Inhalte.
- Deine Website bezeichnet die Designs als „AI-generated artwork“. [Vermutung] In vielen Ländern ist unklar, ob rein
  KI-erzeugte Bilder urheberrechtlich geschützt sind. Das schwächt deinen Schutz gegen Nachahmer, verletzt aber nicht
  fremde Rechte durch dieses Video.
- Die Mockups im Video (Karte, Etikett, Smartphone) sind selbst gezeichnete Formen, keine Marken Dritter.

## Inhalte der Videos
- Alle Aussagen stammen von palmandcolor.com (Stand heute): transparente PNGs bis 5000 px, Online-Editor, Arabisch/Englisch,
  Private Licence für Käufer und Geschenke, Business Licence für den Verkauf von Produkten, Mega Collections mit
  17 bis 30 Designs. Preise werden bewusst **nicht** genannt, damit nichts veralten kann.
- Prüfe vor jedem Upload, ob diese Angaben noch stimmen.

## Qualitätsprüfung der Stimme (automatisch, kostenlos)
Jede der 48 Sprachzeilen wurde mit Whisper (MIT, lokal) abgehört. Anfangs hatten 9 Zeilen angehängtes Kauderwelsch oder
falsche Wörter; sie wurden mit anderen Zufallswerten neu erzeugt (`tts_fix.py`, Bericht in `voice/QA_report.txt`).
Ergebnis: Alle inhaltlichen Zeilen bestehen. Übrig bleibt nur die ungefähre arabische Aussprache der Domain.
Das ersetzt **nicht** das Anhören durch eine arabische Muttersprachlerin / einen Muttersprachler.


## Nachtrag: Audio-Bereinigung
Keine Soundeffekte mehr; Musik = leise, selbst synthetisierte Sinus-Pads/Plucks (keine Samples). Sprach-Nachlauf (Rauschen am Satzende) wird mit `tts_trim.py` entfernt.

Effekte (Whoosh, Bloop, Chime) werden im Code aus Rauschen und Sinuswellen erzeugt: keine Samples, keine Fremdrechte. Arabische Stimme: vokalisierter Eingabetext (Tashkeel) für klarere Hocharabisch-Aussprache; die Qualität bleibt von einem Muttersprachler zu prüfen.
