// ==============================================================
// ElectroLingo – Hauptlogik
// ==============================================================

const { LEVELS, LESSONS } = window.APP_DATA;

// -------- SVG-Icons (Inline, damit sie mit currentColor stylebar sind) --------
const ICONS = {
  bolt:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 2 4 14h6l-1.5 8L20 10h-6l1.5-8z"/></svg>',
  flame:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.5 2s2 3.5 2 6.5-1.8 4-3 4-2.5-.9-2.5-2.5c0-1 .5-1.7 1-2.3-2.4 1.5-5 4-5 8A7 7 0 0 0 12 23a7 7 0 0 0 7-7c0-4.5-4.5-9-6.5-14z"/></svg>',
  star:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5 15 9l7 1-5 4.9 1.3 7.1L12 18.6 5.7 22l1.3-7.1L2 10l7-1z"/></svg>',
  heart:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 21s-8-5.4-9.8-11C1 6.5 4 3 8 3c2 0 3.5 1.1 4 2.6C12.5 4.1 14 3 16 3c4 0 7 3.5 5.8 7C20 15.6 12 21 12 21z"/></svg>',
  cap:     '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 1 8l11 5 9-4.1V15h2V8L12 3zM5 12.7v3.2c0 1.7 3.1 3.6 7 3.6s7-1.9 7-3.6v-3.2l-7 3.2z"/></svg>',
  close:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  check:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13l4 4L19 7"/></svg>',
  x:       '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  sprout:  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11 22V10h2v12zM12 10c-3-3-3-6 0-9 3 3 3 6 0 9zM4 14c0-4 3-6 8-5-1 5-4 7-8 5zm16 0c0-4-3-6-8-5 1 5 4 7 8 5z"/></svg>',
  wrench:  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 6.3a5 5 0 0 1-6.5 6.5l-8 8a2 2 0 1 1-2.8-2.8l8-8A5 5 0 0 1 19 3.5l-3 3 1.5 1.5 3-3c.4.7.7 1.5.7 2.3z"/></svg>',
  tools:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 6l4-4 4 4-4 4-4-4zM3 21l7-7 3 3-7 7H3v-3z"/></svg>',
  trophy:  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3h12v3h3v3a4 4 0 0 1-4 4h-.4A6 6 0 0 1 13 16v2h3v3H8v-3h3v-2a6 6 0 0 1-3.6-3H7a4 4 0 0 1-4-4V6h3V3zm0 5H5v1a2 2 0 0 0 1 1.7V8zm12 0v2.7A2 2 0 0 0 19 9V8h-1z"/></svg>',
  home:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 2 12h3v8h5v-6h4v6h5v-8h3z"/></svg>',
  chip:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9 2v2H7a3 3 0 0 0-3 3v2H2v2h2v2H2v2h2v2a3 3 0 0 0 3 3h2v2h2v-2h2v2h2v-2h2a3 3 0 0 0 3-3v-2h2v-2h-2v-2h2V9h-2V7a3 3 0 0 0-3-3h-2V2h-2v2h-2V2H9zm-1 5h8v10H8V7z"/></svg>',
  bolt2:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 3 6 14h4l-1 7 9-11h-5l1-7z"/></svg>',
  plug:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11 3v5H9v3a3 3 0 0 0 2 2.8V22h2v-8.2A3 3 0 0 0 15 11V8h-2V3h-2z"/></svg>',
  gauge:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 18a8 8 0 1 1 16 0"/><path d="m12 12 4-3"/></svg>',
  circuit: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="4" cy="12" r="2"/><circle cx="20" cy="12" r="2"/><path d="M6 12h3l1.5 3 3-6 1.5 3H18"/></svg>',
  speaker: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 10v4h4l5 4V6L7 10H3zm13.5 2a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>',
  speakerWave: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 10v4h4l5 4V6L7 10H3z"/></svg>',
};

const CATEGORY_ICONS = {
  Basics: ICONS.bolt2,
  Components: ICONS.chip,
  Circuits: ICONS.circuit,
  Installation: ICONS.plug,
  Measurement: ICONS.gauge,
};

const LEVEL_ICONS = {
  beginner: ICONS.sprout,
  intermediate: ICONS.wrench,
  advanced: ICONS.tools,
  expert: ICONS.trophy,
};

// -------- State --------
const STORAGE_KEY = "elektro_learn_state_v1";

const defaultState = {
  level: null, xp: 0, hearts: 5, maxHearts: 5,
  streak: 0, lastActive: null,
  completedLessons: {},
  currentLesson: null, currentIndex: 0,
  lessonCorrect: 0, lessonTotal: 0,
};

let state = loadState();

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return { ...defaultState, ...JSON.parse(raw) };
  } catch (e) {}
  return { ...defaultState };
}
function saveState() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
}

// -------- Streak / Herzen-Regeneration --------
function updateStreakAndHearts() {
  const today = new Date().toISOString().slice(0, 10);
  if (state.lastActive !== today) {
    const yesterday = new Date(Date.now() - 86400000).toISOString().slice(0, 10);
    if (state.lastActive && state.lastActive !== yesterday) state.streak = 0;
    state.hearts = state.maxHearts;
    saveState();
  }
}
function markActiveToday() {
  const today = new Date().toISOString().slice(0, 10);
  if (state.lastActive !== today) {
    state.streak += 1;
    state.lastActive = today;
  }
  saveState();
}

// -------- Rendering-Helfer --------
const app    = document.getElementById("app");
const topbar = document.getElementById("topbar-stats");
const brand  = document.getElementById("brand-bolt");
if (brand) brand.innerHTML = ICONS.bolt;

function level()     { return Math.floor(state.xp / 100) + 1; }
function xpInLevel() { return state.xp % 100; }

function renderTopbar() {
  if (!state.level) { topbar.innerHTML = ""; return; }
  if (!document.getElementById("stat-xp")) {
    topbar.innerHTML = `
      <span class="stat level" id="stat-level" title="Level">
        <span class="stat-icon">${ICONS.cap}</span>Lvl <span class="stat-val">${level()}</span>
      </span>
      <span class="stat streak" id="stat-streak" title="Streak in Tagen">
        <span class="stat-icon flame">${ICONS.flame}</span><span class="stat-val">${state.streak}</span>
      </span>
      <span class="stat xp" id="stat-xp" title="Erfahrungspunkte">
        <span class="stat-icon">${ICONS.star}</span><span class="stat-val">${state.xp}</span> XP
      </span>
      <span class="stat hearts" id="stat-hearts" title="Verbleibende Herzen">
        <span class="stat-icon">${ICONS.heart}</span><span class="stat-val">${state.hearts}</span>/${state.maxHearts}
      </span>
      <button class="btn btn-ghost btn-small" onclick="goHome()">
        <span style="display:inline-flex;width:16px;height:16px;">${ICONS.home}</span> Menü
      </button>
    `;
  } else {
    setStatValue("stat-level",  level());
    setStatValue("stat-streak", state.streak);
    setStatValue("stat-xp",     state.xp);
    setStatValue("stat-hearts", state.hearts);
  }
}
function setStatValue(id, newVal) {
  const stat = document.getElementById(id);
  if (!stat) return;
  const valEl = stat.querySelector(".stat-val");
  if (!valEl) return;
  const old = parseInt(valEl.textContent, 10);
  if (old === newVal) return;
  if (id === "stat-xp" && newVal > old) animateNumber(valEl, old, newVal, 550);
  else valEl.textContent = newVal;
  stat.classList.remove("bump");
  void stat.offsetWidth;
  stat.classList.add("bump");
}
function animateNumber(el, from, to, ms) {
  const start = performance.now();
  const diff = to - from;
  function tick(now) {
    const t = Math.min(1, (now - start) / ms);
    const eased = 1 - Math.pow(1 - t, 3);
    el.textContent = Math.round(from + diff * eased);
    if (t < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

function render(html) {
  app.innerHTML = html;
  renderTopbar();
}

// ==============================================================
// SPEECH – Web Speech API für englische Aussprache
// Nutzt die lokal installierten OS-Stimmen, kein Netzwerk nötig.
// ==============================================================
const SPEECH_OK = typeof window !== "undefined" && "speechSynthesis" in window;
let _voicesReady = false;
if (SPEECH_OK) {
  // Einige Browser laden Stimmen asynchron.
  const markReady = () => { _voicesReady = true; };
  if (speechSynthesis.getVoices().length) markReady();
  speechSynthesis.addEventListener("voiceschanged", markReady);
}

function pickEnglishVoice() {
  if (!SPEECH_OK) return null;
  const voices = speechSynthesis.getVoices();
  if (!voices.length) return null;
  // Bevorzugt: lokale US- oder GB-Stimme, dann irgendeine Englisch-Stimme
  return voices.find(v => v.lang === "en-US" && v.localService)
      || voices.find(v => v.lang === "en-GB" && v.localService)
      || voices.find(v => v.lang === "en-US")
      || voices.find(v => v.lang === "en-GB")
      || voices.find(v => v.lang && v.lang.toLowerCase().startsWith("en"))
      || null;
}

function speak(text, opts = {}) {
  if (!SPEECH_OK || !text) return;
  const doIt = () => {
    try { speechSynthesis.cancel(); } catch (e) {}
    const utter = new SpeechSynthesisUtterance(String(text));
    utter.lang  = opts.lang  || "en-US";
    utter.rate  = opts.rate  ?? 0.92;
    utter.pitch = opts.pitch ?? 1.0;
    const voice = pickEnglishVoice();
    if (voice) utter.voice = voice;
    const btn = opts.btn;
    if (btn) {
      btn.classList.add("playing");
      const stop = () => btn.classList.remove("playing");
      utter.onend = stop;
      utter.onerror = stop;
    }
    try { speechSynthesis.speak(utter); } catch (e) {}
  };
  if (_voicesReady || speechSynthesis.getVoices().length) {
    doIt();
  } else {
    // Stimmen noch nicht geladen – kurz warten
    const once = () => { doIt(); };
    speechSynthesis.addEventListener("voiceschanged", once, { once: true });
    setTimeout(once, 400);
  }
}

// Extrahiert aus einem Flashcard-Back-Text das sprechbare englische Wort.
// Beispiele:
//   "voltage  🔊  /ˈvəʊl.tɪdʒ/\nBeispiel: ..."  →  "voltage"
//   "volt – die Einheit ..."                      →  "volt"
//   "LED (light-emitting diode)  🔊  /.../"       →  "LED, light-emitting diode"
function extractSpokenEnglish(text) {
  let s = String(text || "");
  if (s.includes("🔊")) s = s.split("🔊")[0];
  s = s.split(/\s[–—-]\s/)[0];
  s = s.split("\n")[0];
  s = s.replace(/\/[^\/]+\//g, "");           // IPA entfernen
  s = s.replace(/\(([^)]+)\)/g, ", $1");      // Klammern als Appositionen
  return s.trim();
}

// HTML-sicher attribut-escapen, damit onclick-Strings nicht zerbrechen.
function escAttr(s) {
  return String(s).replace(/[&<>"'`]/g, c => ({
    "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;","`":"&#96;"
  }[c]));
}

// Ruft speak() mit dem data-say-Text eines Elements auf.
function speakFromBtn(btn) {
  const text = btn.getAttribute("data-say") || "";
  speak(text, { btn });
}

// Rendert einen Speaker-Button in drei Größen: lg | md | sm
function speakerBtn(text, variant = "md") {
  const safe = escAttr(text);
  const icon = variant === "lg" ? ICONS.speaker : ICONS.speakerWave;
  return `<button type="button" class="speaker-btn speaker-${variant}"
    data-say="${safe}" aria-label="Aussprechen: ${safe}"
    onclick="event.stopPropagation(); speakFromBtn(this);">${icon}</button>`;
}

// Entscheidet, ob die Optionen einer MC/Match-Aufgabe englisch sind.
function optionsAreEnglish(ex) {
  if (ex.type === "match") return true;
  if (ex.type !== "mc") return false;
  const q = String(ex.question || "").toLowerCase();
  if (q.includes("auf englisch")) return true;
  if (q.includes("bedeutet")) return false;       // Optionen sind deutsche Erklärung
  if (q.includes("auf deutsch")) return false;
  // Englischsprachige Frage → Optionen sind englisch
  if (/^(which|in a|what|how|the\s)/.test(q)) return true;
  return false;
}

// -------- Konfetti + Animations-Helfer --------
const CONFETTI_COLORS = ["#7040ff", "#12b7d1", "#ec4899", "#ff7a2b", "#f7c245", "#12bfa0", "#b39dff"];

function launchConfetti(intensity = "burst") {
  const counts = { small: 24, burst: 55, big: 140 };
  const count = counts[intensity] ?? 55;
  const layer = document.createElement("div");
  layer.className = "confetti-layer";
  const shapes = ["", "round", "strip", "square", "star"];
  for (let i = 0; i < count; i++) {
    const p = document.createElement("div");
    const shape = shapes[Math.floor(Math.random() * shapes.length)];
    p.className = "confetti-piece" + (shape ? " " + shape : "");
    p.style.left = (Math.random() * 100) + "vw";
    const color = CONFETTI_COLORS[Math.floor(Math.random() * CONFETTI_COLORS.length)];
    p.style.background = color;
    p.style.setProperty("--dx", ((Math.random() - 0.5) * 320) + "px");
    p.style.setProperty("--rot", ((Math.random() * 4 + 2) * 360 * (Math.random() < 0.5 ? -1 : 1)) + "deg");
    const dur = 1.7 + Math.random() * 2.2;
    p.style.animationDuration = dur + "s";
    p.style.animationDelay = (Math.random() * 0.35) + "s";
    layer.appendChild(p);
  }
  document.body.appendChild(layer);
  setTimeout(() => layer.remove(), 5200);
}

function transitionRender(fn, direction = "forward") {
  const existing = document.querySelector("#app .screen");
  if (!existing) { fn(); return; }
  const outClass = direction === "forward" ? "slide-out" : "slide-out-back";
  const inClass  = direction === "forward" ? "slide-in"  : "slide-in-back";
  existing.classList.add(outClass);
  setTimeout(() => {
    fn();
    const fresh = document.querySelector("#app .screen");
    if (fresh) fresh.classList.add(inClass);
  }, 240);
}

function spawnCheckBurst(optionEl) {
  if (!optionEl) return;
  const burst = document.createElement("span");
  burst.className = "check-burst";
  burst.innerHTML = ICONS.check;
  const svg = burst.querySelector("svg");
  if (svg) { svg.style.width = "16px"; svg.style.height = "16px"; }
  optionEl.appendChild(burst);
  setTimeout(() => burst.remove(), 950);
}

// SVG-Kreis für Fortschritts-Ring rund um Lektions-Node.
function progressRing(pct) {
  const R = 44;
  const C = 2 * Math.PI * R;
  const dash = C * (pct / 100);
  return `<svg viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="${R}" fill="none" stroke="currentColor" stroke-opacity="0.12" stroke-width="6"/>
    <circle cx="50" cy="50" r="${R}" fill="none" stroke="currentColor" stroke-width="6"
            stroke-dasharray="${dash} ${C - dash}" stroke-linecap="round"/>
  </svg>`;
}

function miniIcon(svg) {
  return svg.replace('<svg ', '<svg style="width:16px;height:16px;" ');
}

// ==============================================================
// SCREEN: Onboarding
// ==============================================================
function renderOnboarding() {
  const cards = Object.entries(LEVELS).map(([key, l], i) => `
    <div class="level-card"
         style="--tint:${l.color};--tint-grad:${levelGradient(key)}"
         onclick="chooseLevel('${key}')">
      <span class="lvl-badge">Stufe ${i + 1}</span>
      <div class="lvl-mascot">${LEVEL_ICONS[key] || ICONS.bolt}</div>
      <div class="name">${l.name}</div>
      <div class="desc">${levelDesc(key)}</div>
    </div>
  `).join("");

  render(`
    <div class="screen">
      <div class="hero">
        <div class="mascot">${ICONS.bolt}</div>
        <span class="eyebrow">Vocabulary Trainer</span>
        <h1 style="margin-top:14px;">Sprich Elektro-Englisch<br>wie ein Profi.</h1>
        <p class="subtitle" style="margin-top:12px;">
          Über 130 Vokabeln, Schaltzeichen und Beispielsätze aus der Elektrotechnik –
          spielerisch mit Karten, Quiz und Rechenaufgaben.
        </p>
      </div>
      <div class="level-grid">${cards}</div>
    </div>
  `);
}

function levelGradient(key) {
  return {
    beginner:     "var(--grad-basics)",
    intermediate: "var(--grad-components)",
    advanced:     "var(--grad-circuits)",
    expert:       "var(--grad-installation)",
  }[key] || "var(--grad-basics)";
}
function levelDesc(key) {
  return {
    beginner:     "Grundwortschatz zum Einstieg",
    intermediate: "Bauteile & einfache Sätze",
    advanced:     "Installation, AC/DC & Fehler",
    expert:       "Prüfungsvokabular & Fachjargon",
  }[key] || "";
}

function chooseLevel(key) {
  state.level = key;
  saveState();
  transitionRender(goHome, "forward");
}

// ==============================================================
// SCREEN: Home / Lernpfad
// ==============================================================
function goHome() {
  updateStreakAndHearts();
  if (!state.level) { renderOnboarding(); return; }
  renderHome();
}

function renderHome() {
  const availableLessons = LESSONS.filter(l => l.levels.includes(state.level));
  const themen = ["Basics", "Components", "Circuits", "Installation", "Measurement"];

  const sections = themen.map(thema => {
    const lessons = availableLessons.filter(l => l.thema === thema);
    if (lessons.length === 0) return "";

    let previousDone = true;
    let attnGiven = false;
    const doneCount = lessons.filter(l => state.completedLessons[l.id]).length;

    const nodes = lessons.map((lesson, idx) => {
      const done = !!state.completedLessons[lesson.id];
      const unlocked = previousDone || done;
      let cls = done ? "done" : (unlocked ? "" : "locked");
      if (!done && unlocked && !attnGiven) { cls += " pulse-attn"; attnGiven = true; }
      const onClick = unlocked ? `startLesson('${lesson.id}')` : "showLockedInfo()";
      const ring = done ? progressRing(100) : (cls.includes("pulse-attn") ? progressRing(0) : "");
      previousDone = done;

      const doneCheck = done ? `<span class="done-check">${miniIcon(ICONS.check)}</span>` : "";
      const connector = idx < lessons.length - 1
        ? `<div class="path-connector" aria-hidden="true"></div>` : "";

      return `
        <div class="lesson-node-wrapper">
          <div class="lesson-node ${cls}" onclick="${onClick}" role="button" tabindex="0">
            <span aria-hidden="true">${lesson.icon}</span>
            ${ring ? `<span class="progress-ring">${ring}</span>` : ""}
            ${doneCheck}
          </div>
          <div class="lesson-title">${lesson.titel}</div>
          ${connector}
        </div>
      `;
    }).join("");

    return `
      <section class="thema-section" data-thema="${thema}">
        <div class="thema-header">
          <div class="th-icon">${CATEGORY_ICONS[thema] || ""}</div>
          <div class="th-title">${thema}</div>
          <div class="th-count">${doneCount} / ${lessons.length}</div>
        </div>
        <div class="lesson-path">${nodes}</div>
      </section>
    `;
  }).join("");

  const lvlInfo = LEVELS[state.level];
  const pct = xpInLevel();

  render(`
    <div class="screen">
      <div class="home-header">
        <div>
          <span class="eyebrow">Lernpfad</span>
          <h1 style="margin-top:8px;">Willkommen zurück</h1>
          <p class="subtitle">Level: <strong>${lvlInfo.name}</strong></p>
        </div>
        <button class="btn btn-ghost btn-small" onclick="changeLevel()">Level ändern</button>
      </div>

      <div class="level-progress-card">
        <div class="ring">
          <svg viewBox="0 0 100 100">
            <circle cx="50" cy="50" r="42" fill="none" stroke="var(--n-100)" stroke-width="8"/>
            <circle cx="50" cy="50" r="42" fill="none" stroke="url(#lpGrad)" stroke-width="8"
                    stroke-dasharray="${(pct / 100) * 264} 264" stroke-linecap="round"/>
            <defs>
              <linearGradient id="lpGrad" x1="0" x2="1" y1="0" y2="1">
                <stop offset="0%"  stop-color="#a274ff"/>
                <stop offset="100%" stop-color="#7040ff"/>
              </linearGradient>
            </defs>
          </svg>
          <div class="ring-label">${level()}</div>
        </div>
        <div class="lp-text">
          <div class="lp-title">Level ${level()}</div>
          <div class="lp-meta">Noch ${100 - pct} XP bis Level ${level() + 1}</div>
          <div class="lp-bar"><div class="lp-fill" style="width:${pct}%"></div></div>
        </div>
      </div>

      ${sections}
    </div>
  `);
}

function changeLevel() {
  if (confirm("Level wechseln? Dein Fortschritt bleibt erhalten.")) {
    state.level = null;
    saveState();
    renderOnboarding();
  }
}
function showLockedInfo() {
  alert("Diese Lektion ist noch gesperrt. Schließe zuerst die vorherige Lektion ab!");
}

// ==============================================================
// SCREEN: Lektion / Übungen
// ==============================================================
function startLesson(id) {
  if (state.hearts <= 0) {
    showModal("💔", "Keine Herzen mehr", "Deine Herzen füllen sich morgen wieder auf.", "OK", () => hideModal());
    return;
  }
  const lesson = LESSONS.find(l => l.id === id);
  if (!lesson) return;
  state.currentLesson = id;
  state.currentIndex = 0;
  state.lessonCorrect = 0;
  state.lessonTotal = lesson.exercises.length;
  saveState();
  transitionRender(renderExercise, "forward");
}

function renderExercise() {
  const lesson = LESSONS.find(l => l.id === state.currentLesson);
  if (!lesson) { goHome(); return; }
  if (state.currentIndex >= lesson.exercises.length) { finishLesson(); return; }

  const ex = lesson.exercises[state.currentIndex];
  const progressPct = ((state.currentIndex) / lesson.exercises.length) * 100;

  let body = "";
  switch (ex.type) {
    case "mc":        body = renderMC(ex); break;
    case "match":     body = renderMatch(ex); break;
    case "flashcard": body = renderFlashcard(ex); break;
    case "cloze":     body = renderCloze(ex); break;
    case "calc":      body = renderCalc(ex); break;
  }

  render(`
    <div class="screen lesson-screen">
      <div class="lesson-header">
        <button class="close-btn" onclick="quitLesson()" title="Lektion verlassen" aria-label="Schließen">${ICONS.close}</button>
        <div class="progress-bar" title="${state.currentIndex} von ${lesson.exercises.length}">
          <div class="progress-fill" style="width:${progressPct}%"></div>
        </div>
        <span class="hearts-counter">${miniIcon(ICONS.heart)}${state.hearts}</span>
      </div>
      ${body}
      <div class="footer-dock">
        <div class="feedback" id="feedback"></div>
        <div class="footer-actions">
          <span class="footer-info">${state.currentIndex + 1} / ${lesson.exercises.length}</span>
          <button class="btn btn-primary" id="checkBtn" onclick="checkAnswer()" disabled>Prüfen</button>
        </div>
      </div>
    </div>
  `);

  if (ex.type === "flashcard") {
    const btn = document.getElementById("checkBtn");
    btn.disabled = false;
    btn.textContent = "Weiter";
    btn.className = "btn btn-violet";
    btn.onclick = () => nextExercise(true);
  }
}

// ---- Übungstyp-Renderer ----
let selectedIndex = null;
let selectedValue = null;

function renderMC(ex) {
  selectedIndex = null;
  const englishOpts = optionsAreEnglish(ex);
  const opts = ex.options.map((o, i) => `
    <div class="option" role="button" tabindex="0" data-idx="${i}"
         onclick="selectOption(${i})"
         onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selectOption(${i});}">
      <span class="option-text">${o}</span>
      ${englishOpts ? speakerBtn(o, "sm") : ""}
    </div>`).join("");
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Wähle die richtige Antwort</div>
        <div class="exercise-question" style="margin-top:6px;">${ex.question}</div>
      </div>
      <div class="options-list">${opts}</div>
    </div>
  `;
}

function renderMatch(ex) {
  selectedIndex = null;
  // Match-Optionen sind immer englische Bauteil-Namen
  const opts = ex.options.map((o, i) => `
    <div class="option" role="button" tabindex="0" data-idx="${i}"
         onclick="selectOption(${i})"
         onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();selectOption(${i});}">
      <span class="option-text">${o}</span>
      ${speakerBtn(o, "sm")}
    </div>`).join("");
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Symbol zuordnen</div>
        <div class="exercise-question" style="margin-top:6px;">${ex.instruction}</div>
      </div>
      <div class="symbol-box">${ex.symbol}</div>
      <div class="options-list">${opts}</div>
    </div>
  `;
}

function renderFlashcard(ex) {
  const spokenEn = extractSpokenEnglish(ex.back);
  return `
    <div class="exercise-card" style="background:transparent;border:0;box-shadow:none;padding:0;">
      <div class="exercise-instruction" style="text-align:center;">Karteikarte</div>
      <div class="flashcard" id="fc" data-en="${escAttr(spokenEn)}" onclick="flipFlashcard(event)">
        <div class="flashcard-inner">
          <div class="flashcard-face flashcard-front">
            <div class="front-label">Deutsch</div>
            <div class="front-text">${ex.front}</div>
            <div class="flip-hint">tippen zum Umdrehen</div>
          </div>
          <div class="flashcard-face flashcard-back">
            <div class="front-label" style="color:var(--accent-strong)">English</div>
            <div class="back-text">${ex.back}</div>
            <div class="flashcard-speaker">
              ${speakerBtn(spokenEn, "lg")}
              <span class="speaker-label">Aussprechen</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  `;
}

function flipFlashcard(ev) {
  if (ev && ev.target && ev.target.closest && ev.target.closest(".speaker-btn")) return;
  const fc = document.getElementById("fc");
  if (!fc) return;
  const wasFlipped = fc.classList.contains("flipped");
  fc.classList.toggle("flipped");
  if (!wasFlipped) {
    // Beim Aufdecken der englischen Seite: automatisch vorsprechen
    const text = fc.getAttribute("data-en");
    if (text) setTimeout(() => speak(text), 380);
  } else {
    try { speechSynthesis.cancel(); } catch (e) {}
  }
}

function renderCloze(ex) {
  selectedValue = null;
  const spokenPreview = ex.text.replace("___", "blank");
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Lücke füllen</div>
        <div class="exercise-question" style="margin-top:6px;">Vervollständige den Satz</div>
      </div>
      <div class="cloze-sentence">
        <p style="font-size:20px;line-height:1.5;color:var(--text);flex:1;">
          ${ex.text.replace("___", "<strong style=\"color:var(--primary);border-bottom:2px dashed var(--primary);padding-bottom:2px;\">_____</strong>")}
        </p>
        ${speakerBtn(spokenPreview, "md")}
      </div>
      <input class="text-input" type="text" id="clozeInput" placeholder="Antwort eingeben"
             oninput="onTextInput(this)" onkeydown="if(event.key==='Enter')checkAnswer()" autocomplete="off" spellcheck="false" autofocus>
    </div>
  `;
}

function renderCalc(ex) {
  selectedValue = null;
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Rechenaufgabe</div>
        <div class="exercise-question" style="margin-top:6px;">${ex.question}</div>
      </div>
      <input class="text-input" type="text" inputmode="decimal" id="calcInput"
             placeholder="Zahl (z.B. 12 oder 1,5)"
             oninput="onTextInput(this)" onkeydown="if(event.key==='Enter')checkAnswer()" autocomplete="off" autofocus>
      ${ex.hint ? `<p class="hint-text">Tipp: ${ex.hint}${ex.unit ? " (Einheit: " + ex.unit + ")" : ""}</p>` : ""}
    </div>
  `;
}

// ---- Interaktion ----
function selectOption(i) {
  selectedIndex = i;
  document.querySelectorAll(".option").forEach(el => el.classList.remove("selected"));
  document.querySelector(`.option[data-idx="${i}"]`).classList.add("selected");
  document.getElementById("checkBtn").disabled = false;
}
function onTextInput(el) {
  selectedValue = el.value.trim();
  document.getElementById("checkBtn").disabled = selectedValue.length === 0;
}

function checkAnswer() {
  const lesson = LESSONS.find(l => l.id === state.currentLesson);
  const ex = lesson.exercises[state.currentIndex];
  let correct = false;
  let correctText = "";

  if (ex.type === "mc" || ex.type === "match") {
    correct = selectedIndex === ex.correct;
    correctText = ex.options[ex.correct];
    document.querySelectorAll(".option").forEach((el, i) => {
      el.classList.remove("selected");
      if (i === ex.correct)              { el.classList.add("correct"); spawnCheckBurst(el); }
      else if (i === selectedIndex && !correct) el.classList.add("wrong");
      el.style.pointerEvents = "none";
    });
    if (!correct) shakeExerciseCard();
  } else if (ex.type === "cloze") {
    const answers = [ex.answer, ...(ex.altAnswers || [])].map(normalize);
    correct = answers.includes(normalize(selectedValue));
    correctText = ex.answer;
    const input = document.getElementById("clozeInput");
    if (input) input.disabled = true;
    if (!correct) shakeExerciseCard();
  } else if (ex.type === "calc") {
    const num = parseFloat(String(selectedValue).replace(",", "."));
    const tol = ex.tolerance ?? 0.01;
    correct = !isNaN(num) && Math.abs(num - ex.answer) <= tol;
    correctText = `${ex.answer}${ex.unit ? " " + ex.unit : ""}`;
    const input = document.getElementById("calcInput");
    if (input) input.disabled = true;
    if (!correct) shakeExerciseCard();
  }

  // Sprechbaren Text ermitteln (für Auto-Aussprache + Replay-Button)
  let speakableAnswer = "";
  if ((ex.type === "mc" || ex.type === "match") && optionsAreEnglish(ex)) {
    speakableAnswer = ex.options[ex.correct];
  } else if (ex.type === "cloze") {
    speakableAnswer = ex.text.replace("___", ex.answer);
  }

  showFeedback(correct, correctText, speakableAnswer);
  updateAfterAnswer(correct);
  if (correct) launchConfetti("small");

  // Lösung automatisch vorsprechen, sobald Feedback sichtbar ist
  if (speakableAnswer) {
    setTimeout(() => speak(speakableAnswer), 420);
  }
}

function shakeExerciseCard() {
  const card = document.querySelector(".exercise-card");
  if (!card) return;
  card.style.animation = "none";
  void card.offsetWidth;
  card.style.animation = "optionWrong 0.5s cubic-bezier(0.36, 0.07, 0.19, 0.97)";
}

function normalize(s) {
  return String(s ?? "").trim().toLowerCase().replace(/\s+/g, " ");
}

function showFeedback(correct, correctText, speakableAnswer = "") {
  const fb = document.getElementById("feedback");
  const iconSpan = `<span style="display:inline-flex;width:22px;height:22px;">${correct ? ICONS.check : ICONS.x}</span>`;
  const replay = speakableAnswer
    ? `<div class="feedback-replay">
         ${speakerBtn(speakableAnswer, "md")}
         <span>Nochmal anhören</span>
       </div>` : "";
  fb.className = "feedback show " + (correct ? "correct" : "wrong");
  fb.innerHTML = correct
    ? `<div class="feedback-title">${iconSpan} Richtig! <span style="color:var(--amber-600)">+10 XP</span></div>
       <div class="feedback-detail">Weiter so – volle Kraft voraus!</div>
       ${replay}`
    : `<div class="feedback-title">${iconSpan} Nicht ganz.</div>
       <div class="feedback-detail">Richtige Antwort: <strong>${correctText}</strong></div>
       ${replay}`;
  const btn = document.getElementById("checkBtn");
  btn.textContent = "Weiter";
  btn.className = "btn " + (correct ? "btn-primary" : "btn-danger");
  btn.disabled = false;
  btn.onclick = () => nextExercise(correct);
}

function updateAfterAnswer(correct) {
  if (correct) {
    state.xp += 10;
    state.lessonCorrect += 1;
    markActiveToday();
  } else {
    state.hearts = Math.max(0, state.hearts - 1);
    const heartsEl = document.getElementById("stat-hearts");
    if (heartsEl) {
      heartsEl.classList.remove("lose");
      void heartsEl.offsetWidth;
      heartsEl.classList.add("lose");
    }
  }
  saveState();
  renderTopbar();
}

function nextExercise(wasCorrect) {
  if (state.hearts <= 0) {
    showModal("💔", "Alle Herzen weg!", "Deine Herzen füllen sich morgen wieder auf.", "Zurück zum Menü",
      () => { hideModal(); transitionRender(goHome, "back"); });
    return;
  }
  state.currentIndex += 1;
  saveState();
  transitionRender(renderExercise, "forward");
}

function quitLesson() {
  if (confirm("Lektion wirklich verlassen? Dein Fortschritt in dieser Lektion geht verloren.")) {
    state.currentLesson = null;
    saveState();
    transitionRender(goHome, "back");
  }
}

function finishLesson() {
  const lesson = LESSONS.find(l => l.id === state.currentLesson);
  const pct = Math.round((state.lessonCorrect / state.lessonTotal) * 100);
  const passed = pct >= 60;

  if (passed) {
    state.completedLessons[lesson.id] = true;
    state.xp += 20;
    saveState();
    renderTopbar();
    launchConfetti("big");
    const xpEarned = state.lessonCorrect * 10 + 20;
    showModal(
      "🎉",
      "Lektion geschafft!",
      `Du hast <strong>${state.lessonCorrect} von ${state.lessonTotal}</strong> Aufgaben gemeistert.`,
      "Weiter",
      () => { hideModal(); transitionRender(goHome, "back"); },
      `<div class="modal-stats">
        <div class="modal-stat xp">     <div class="ms-label">XP</div>     <div class="ms-value">+${xpEarned}</div></div>
        <div class="modal-stat score">  <div class="ms-label">Score</div>  <div class="ms-value">${pct}%</div></div>
        <div class="modal-stat streak"> <div class="ms-label">Streak</div> <div class="ms-value">${state.streak}🔥</div></div>
       </div>`
    );
  } else {
    showModal(
      "🌱",
      "Fast geschafft!",
      `Du hast ${pct}% richtig. Ab 60% ist die Lektion bestanden – probier's noch einmal.`,
      "Nochmal versuchen",
      () => { hideModal(); startLesson(lesson.id); }
    );
  }
}

// ==============================================================
// Modal
// ==============================================================
function showModal(emoji, title, text, btnText, cb, extra = "") {
  const bd = document.getElementById("modal");
  bd.innerHTML = `
    <div class="modal">
      <span class="modal-emoji">${emoji}</span>
      <h2>${title}</h2>
      ${extra}
      <p>${text}</p>
      <button class="btn btn-primary" id="modalBtn" style="min-width:200px;">${btnText}</button>
    </div>
  `;
  bd.classList.add("show");
  document.getElementById("modalBtn").onclick = cb;
}
function hideModal() { document.getElementById("modal").classList.remove("show"); }

// ==============================================================
// Exports & Start
// ==============================================================
Object.assign(window, {
  chooseLevel, startLesson, checkAnswer, selectOption,
  onTextInput, quitLesson, goHome, changeLevel, showLockedInfo,
  speakFromBtn, flipFlashcard,
});

updateStreakAndHearts();
goHome();
