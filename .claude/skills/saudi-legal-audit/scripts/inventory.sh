#!/usr/bin/env bash
# Inventur einer statischen Website für den Saudi Legal Audit.
# Aufruf: bash inventory.sh [projektverzeichnis]
set -u
ROOT="${1:-.}"
cd "$ROOT" || exit 1
EX=(--exclude-dir=node_modules --exclude-dir=.git --exclude-dir=legal-audit --exclude-dir=.claude)
hr(){ printf '\n== %s ==\n' "$1"; }

hr "Dateien (ohne node_modules/.git)"
find . \( -name node_modules -o -name .git -o -name legal-audit -o -name .claude \) -prune -o -type f -print | sort

hr "Externe Hosts (URLs)"
grep -rhoiE "(https?:)?//[a-z0-9.-]+\.[a-z]{2,}[a-z0-9/._%?=&#:+~-]*" "${EX[@]}" \
  --include=*.html --include=*.css --include=*.js --include=*.json --include=*.svg . 2>/dev/null \
  | grep -vE "w3\.org|^//$" | sort | uniq -c | sort -rn

hr "Externe Host-Namen (zusammengefasst)"
grep -rhoiE "https?://[a-z0-9.-]+" "${EX[@]}" --include=*.html --include=*.css --include=*.js . 2>/dev/null \
  | sed -E 's#https?://##' | sort | uniq -c | sort -rn

hr "Sprache/Richtung"
grep -rniE "<html[^>]*" "${EX[@]}" --include=*.html . | head
grep -rniE 'dir=|hreflang|lang=' "${EX[@]}" --include=*.html . | head

hr "Formulare und Eingabefelder"
grep -rniE "<form|<input|<textarea|<select|mailto:|tel:|action=" "${EX[@]}" --include=*.html . | head -50

hr "Tracking / Cookies / Storage / Consent"
grep -rniE "google-analytics|gtag|googletagmanager|fbq\(|facebook\.net|hotjar|clarity|matomo|plausible|segment|intercom|crisp|hubspot|cookie|localStorage|sessionStorage|document\.cookie|consent" \
  "${EX[@]}" --include=*.html --include=*.js . | grep -v "assets/vendor" | head -40

hr "Rechtsseiten vorhanden?"
for k in impressum datenschutz privacy agb terms widerruf cookie "rechtliche"; do
  printf '%-12s ' "$k"
  (grep -rliE "$k" "${EX[@]}" --include=*.html . 2>/dev/null | head -3 | tr '\n' ' '); echo
done

hr "Preise / Währung / Zahlung"
grep -rniE "€|eur\b|usd|\bsar\b|ريال|preis|price|kostenlos|gratis|zahlung|checkout|stripe|paypal" \
  "${EX[@]}" --include=*.html . | head -30

hr "Werbeaussagen / Superlative / Siegel"
grep -rniE "nr\. ?1|beste|einzig|garantie|zertifiz|siegel|geprüft|testsieger|100 ?%|sicher" \
  "${EX[@]}" --include=*.html . | head -30

hr "Bilder / Medien (Quelle, Lizenz prüfen)"
grep -rhoiE "<(img|video|source|picture)[^>]+" "${EX[@]}" --include=*.html . | head -40

hr "Kommentare und Platzhalter im Quelltext"
grep -rniE "<!--|TODO|FIXME|lorem|placeholder|test@|example\.(com|org)" "${EX[@]}" --include=*.html --include=*.js --include=*.css . | grep -v assets/vendor | head -30

hr "Abhängigkeiten und Lizenzen"
[ -f package.json ] && cat package.json
ls assets/vendor 2>/dev/null
head -5 assets/vendor/*.js 2>/dev/null | head -20
