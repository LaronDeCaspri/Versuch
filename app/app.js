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
  gem:     '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3h12l4 6-10 12L2 9l4-6zm2 2-2 3h4l-2-3zm8 0h-4l2 3zm-4 2-2 3h4l-2-3zm-6 3 6 8v-8H6zm8 8 6-8h-6v8z"/></svg>',
  crown:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 18h18v2H3zM12 4l3 5 4-3-1 8H6L5 6l4 3 3-5z"/></svg>',
  shield:  '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2 4 5v7c0 5 3.5 9 8 10 4.5-1 8-5 8-10V5l-8-3z"/></svg>',
  shop:    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 4h16l-1 5H5zM4 10h16v10H4zm4 2v6h8v-6z"/></svg>',
  medal:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 2h8l-2 6h-4zm4 7a6 6 0 1 0 0 12 6 6 0 0 0 0-12zm0 3a3 3 0 1 1 0 6 3 3 0 0 1 0-6z"/></svg>',
  trophy2: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 3h10v2h3v4a4 4 0 0 1-4 4h-.5c-.5 2-2 3.5-3.5 4V20h4v2H8v-2h4v-3c-1.5-.5-3-2-3.5-4H8a4 4 0 0 1-4-4V5h3V3zm0 4H6v2a2 2 0 0 0 1 1.7V7zm10 0v3.7A2 2 0 0 0 18 9V7h-1z"/></svg>',
  infinity:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M7 8a4 4 0 1 0 0 8c2 0 3-2 5-4s3-4 5-4a4 4 0 1 1 0 8c-2 0-3-2-5-4s-3-4-5-4z"/></svg>',
  target:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>',
  spark:   '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/></svg>',
  snow:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 2v20M4 6l16 12M4 18L20 6"/></svg>',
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

  // Erweiterte Gamification (Duolingo-äquivalent)
  gems: 50,                          // In-App-Währung
  crowns: {},                        // { lessonId: 0-5 }  – Krönungen pro Lektion
  dailyGoal: 50,                     // XP-Tagesziel
  dailyXp: 0, dailyXpDate: null,     // Tages-Tracking
  weeklyXp: 0, weekStart: null,      // Woche für Liga-Wertung
  achievements: {},                  // { achievementId: unlockedAt-ISO }
  streakFreezes: 1,                  // Verfügbare Streak-Schutz-Snowflakes
  streakFreezeUsedOn: null,          // Datum
  isSuper: false,                    // Premium-Modus (unbegrenzte Herzen, keine Ads)
  mistakes: [],                      // Fehler-Sammlung: [{lessonId, exIdx}]
  league: "bronze",                  // bronze → silver → gold → sapphire → ruby → diamond
  mascotMood: "idle",                // idle | happy | sad | cheer
  mascotOutfit: "default",           // default | labcoat | cape | tie | crown
  ownedOutfits: ["default"],         // gekaufte Outfits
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
    const heartsContent = state.isSuper
      ? `<span class="stat-icon">${ICONS.heart}</span><span class="stat-icon" style="width:14px;height:14px;">${ICONS.infinity}</span>`
      : `<span class="stat-icon">${ICONS.heart}</span><span class="stat-val">${state.hearts}</span>/${state.maxHearts}`;
    topbar.innerHTML = `
      <span class="stat streak" id="stat-streak" title="Streak in Tagen">
        <span class="stat-icon flame">${ICONS.flame}</span><span class="stat-val">${state.streak}</span>
      </span>
      <span class="stat gems" id="stat-gems" title="Gems (Währung)">
        <span class="stat-icon">${ICONS.gem}</span><span class="stat-val">${state.gems}</span>
      </span>
      <span class="stat xp" id="stat-xp" title="Erfahrungspunkte">
        <span class="stat-icon">${ICONS.star}</span><span class="stat-val">${state.xp}</span> XP
      </span>
      <span class="stat hearts ${state.isSuper ? 'super' : ''}" id="stat-hearts" title="Herzen">
        ${heartsContent}
      </span>
      <button class="btn btn-ghost btn-small" onclick="goHome()" title="Startseite">
        <span style="display:inline-flex;width:16px;height:16px;">${ICONS.home}</span>
      </button>
    `;
  } else {
    setStatValue("stat-streak", state.streak);
    setStatValue("stat-gems",   state.gems);
    setStatValue("stat-xp",     state.xp);
    if (!state.isSuper) setStatValue("stat-hearts", state.hearts);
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
// AUDIO – Sound-Effekte via Web Audio API (synthetisiert, kein Asset)
// ==============================================================
let _audioCtx = null;
function getAudioCtx() {
  if (_audioCtx) return _audioCtx;
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!AC) return null;
  _audioCtx = new AC();
  return _audioCtx;
}

// Spielt einen einzelnen Ton. `when` ist eine Verzögerung in Sekunden ab jetzt.
function tone({ freq, duration = 0.2, type = "sine", volume = 0.14, when = 0, attack = 0.008, release = 0.04 }) {
  const ctx = getAudioCtx();
  if (!ctx) return;
  if (ctx.state === "suspended") { try { ctx.resume(); } catch (e) {} }
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.value = freq;
  osc.connect(gain);
  gain.connect(ctx.destination);
  const now = ctx.currentTime + when;
  gain.gain.setValueAtTime(0, now);
  gain.gain.linearRampToValueAtTime(volume, now + attack);
  gain.gain.setValueAtTime(volume, now + duration - release);
  gain.gain.linearRampToValueAtTime(0, now + duration);
  osc.start(now);
  osc.stop(now + duration + 0.02);
}

// Sanfter „Korrekt"-Chime – aufsteigende Terz in C-Dur
function sfxCorrect() {
  tone({ freq: 659.25, duration: 0.12, type: "triangle", volume: 0.12, when: 0 });     // E5
  tone({ freq: 783.99, duration: 0.14, type: "triangle", volume: 0.14, when: 0.08 });  // G5
  tone({ freq: 1046.5, duration: 0.22, type: "triangle", volume: 0.14, when: 0.18 });  // C6
}
// Kurzes, tiefes „Falsch"-Signal (nicht harsch, nur klar)
function sfxWrong() {
  tone({ freq: 220, duration: 0.18, type: "square", volume: 0.07, when: 0 });
  tone({ freq: 196, duration: 0.24, type: "square", volume: 0.055, when: 0.08 });
}
// Fanfare bei Lektionsabschluss – C-Dur-Arpeggio + Akkord
function sfxComplete() {
  const seq = [523.25, 659.25, 783.99, 1046.5];
  seq.forEach((f, i) => tone({ freq: f, duration: 0.2, type: "triangle", volume: 0.14, when: i * 0.09 }));
  // großer Schlussakkord
  [523.25, 659.25, 783.99].forEach(f =>
    tone({ freq: f, duration: 0.55, type: "triangle", volume: 0.09, when: 0.45 }));
}
// leiser Tap bei Option-Auswahl
function sfxTap() {
  tone({ freq: 660, duration: 0.04, type: "sine", volume: 0.05 });
}
// Match-Pair-Pop (zwei schnelle Pling-Töne)
function sfxMatch() {
  tone({ freq: 880, duration: 0.08, type: "sine", volume: 0.12, when: 0 });
  tone({ freq: 1320, duration: 0.1, type: "sine", volume: 0.12, when: 0.06 });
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
  updateStreakAndHeartsV2();
  rolloverDay();
  if (!state.level) { renderOnboarding(); return; }
  renderHome();
}

function goShop()        { transitionRender(renderShop,        "forward"); }
function goAchievements(){ transitionRender(renderAchievements,"forward"); }
function goLeague()      { transitionRender(renderLeague,      "forward"); }
function goMistakes()    { transitionRender(renderMistakes,    "forward"); }
function goProfile()     { transitionRender(renderProfile,     "forward"); }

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

      const crownLvl = state.crowns[lesson.id] || 0;
      const crownBadge = crownLvl > 0
        ? `<span class="crown-badge lvl-${crownLvl}">${miniIcon(ICONS.crown)}${crownLvl}</span>` : "";
      return `
        <div class="lesson-node-wrapper">
          <div class="lesson-node ${cls}" onclick="${onClick}" role="button" tabindex="0">
            <span aria-hidden="true">${lesson.icon}</span>
            ${ring ? `<span class="progress-ring">${ring}</span>` : ""}
            ${doneCheck}
            ${crownBadge}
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

  const dailyPct = Math.min(100, Math.round((state.dailyXp / state.dailyGoal) * 100));
  const curLeague = LEAGUES.find(l => l.id === state.league) || LEAGUES[0];
  const unlockedAch = Object.keys(state.achievements).length;
  const hasFreeze = state.streakFreezes > 0;

  render(`
    <div class="screen">
      <div class="home-hero">
        <div class="mascot-pod mascot-inline" onclick="goProfile()">${mascotSvg(state.mascotMood, state.mascotOutfit)}</div>
        <div class="home-hero-text">
          <span class="eyebrow">Lernpfad</span>
          <h1 style="margin-top:8px;">Hey, Lern-Hero!</h1>
          <p class="subtitle">Level: <strong>${lvlInfo.name}</strong></p>
        </div>
        <div class="home-hero-actions">
          ${state.isSuper ? `<span class="pill pill-super">${miniIcon(ICONS.infinity)} SUPER</span>` : ""}
          <button class="btn btn-ghost btn-small" onclick="changeLevel()">Level</button>
        </div>
      </div>

      <div class="quick-cards">
        <button class="quick-card daily" onclick="goProfile()">
          <div class="qc-ring">
            <svg viewBox="0 0 100 100">
              <circle cx="50" cy="50" r="42" fill="none" stroke="var(--n-100)" stroke-width="10"/>
              <circle cx="50" cy="50" r="42" fill="none" stroke="var(--accent)" stroke-width="10"
                      stroke-dasharray="${(dailyPct / 100) * 264} 264" stroke-linecap="round"/>
            </svg>
            <div class="qc-ring-label">${state.dailyXp}<span>/${state.dailyGoal}</span></div>
          </div>
          <div class="qc-text">
            <div class="qc-title">Tagesziel</div>
            <div class="qc-sub">${state.dailyXp >= state.dailyGoal ? "✨ Geschafft!" : "XP heute"}</div>
          </div>
        </button>

        <button class="quick-card league" onclick="goLeague()">
          <div class="qc-emoji" style="color:${curLeague.color}">${miniIcon(ICONS.trophy2)}</div>
          <div class="qc-text">
            <div class="qc-title">${curLeague.name}-Liga</div>
            <div class="qc-sub">${state.weeklyXp} XP diese Woche</div>
          </div>
        </button>

        <button class="quick-card shop-card" onclick="goShop()">
          <div class="qc-emoji" style="color:var(--pink-600)">${miniIcon(ICONS.shop)}</div>
          <div class="qc-text">
            <div class="qc-title">Shop</div>
            <div class="qc-sub">${state.gems} 💎</div>
          </div>
        </button>

        <button class="quick-card ach" onclick="goAchievements()">
          <div class="qc-emoji" style="color:var(--amber-600)">${miniIcon(ICONS.medal)}</div>
          <div class="qc-text">
            <div class="qc-title">Erfolge</div>
            <div class="qc-sub">${unlockedAch} / ${ACHIEVEMENTS.length}</div>
          </div>
        </button>

        ${state.mistakes.length > 0 ? `
        <button class="quick-card mistakes" onclick="goMistakes()">
          <div class="qc-emoji" style="color:var(--rose-600)">${miniIcon(ICONS.x)}</div>
          <div class="qc-text">
            <div class="qc-title">Fehler üben</div>
            <div class="qc-sub">${state.mistakes.length} offene</div>
          </div>
        </button>` : ""}

        ${hasFreeze ? `
        <div class="quick-card freeze">
          <div class="qc-emoji" style="color:var(--cyan-500)">${miniIcon(ICONS.snow)}</div>
          <div class="qc-text">
            <div class="qc-title">Streak-Freeze</div>
            <div class="qc-sub">${state.streakFreezes} verfügbar</div>
          </div>
        </div>` : ""}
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
// SCREEN: Shop – Gems ausgeben
// ==============================================================
const SHOP_ITEMS = [
  { id: "freeze",     name: "Streak-Freeze",   desc: "Schützt deine Serie für einen verpassten Tag.", icon: ICONS.snow,     price: 50,  max: 3 },
  { id: "refill",     name: "Herzen auffüllen",desc: "Setzt alle Herzen auf 5/5 zurück.",             icon: ICONS.heart,    price: 80 },
  { id: "super_week", name: "Super – 7 Tage",  desc: "Eine Woche unbegrenzte Herzen, keine Pause.",   icon: ICONS.infinity, price: 300 },
  { id: "double_xp",  name: "Doppel-XP (1h)",  desc: "Alle XP werden für 1 Stunde verdoppelt.",       icon: ICONS.spark,    price: 100 },
];
function renderShop() {
  const items = SHOP_ITEMS.map(it => `
    <div class="shop-item">
      <div class="shop-icon" style="color:var(--primary)">${it.icon.replace('<svg ', '<svg style="width:32px;height:32px;" ')}</div>
      <div class="shop-body">
        <div class="shop-name">${it.name}</div>
        <div class="shop-desc">${it.desc}</div>
      </div>
      <button class="btn btn-primary btn-small" onclick="buyItem('${it.id}')">
        <span style="display:inline-flex;width:14px;height:14px;">${ICONS.gem}</span> ${it.price}
      </button>
    </div>`).join("");

  const outfitItems = Object.entries(MASCOT_OUTFITS).map(([id, o]) => {
    const owned = state.ownedOutfits.includes(id);
    const equipped = state.mascotOutfit === id;
    const btnLabel = equipped ? "Angelegt"
      : owned ? "Anziehen"
      : `${o.price} 💎`;
    const btnAction = equipped ? "" : owned ? `equipOutfit('${id}')` : `buyOutfit('${id}')`;
    const btnCls = equipped ? "btn-ghost" : owned ? "btn-violet" : "btn-primary";
    return `
      <div class="outfit-item">
        <div class="outfit-preview" style="width:80px;height:100px;">${mascotSvg("happy", id)}</div>
        <div class="outfit-name">${o.name}</div>
        <button class="btn ${btnCls} btn-small" ${equipped ? "disabled" : ""} ${btnAction ? `onclick="${btnAction}"` : ""}>
          ${btnLabel}
        </button>
      </div>`;
  }).join("");

  render(`
    <div class="screen">
      <div class="screen-header">
        <button class="close-btn" onclick="goHome()" aria-label="Zurück">${ICONS.close}</button>
        <h1>Shop</h1>
        <span class="pill pill-gems">${miniIcon(ICONS.gem)} ${state.gems}</span>
      </div>
      <h2 style="margin-top:var(--s-6)">Power-Ups</h2>
      <div class="shop-list">${items}</div>
      <h2 style="margin-top:var(--s-8)">Outfits für ElectroSpark</h2>
      <div class="outfit-grid">${outfitItems}</div>
    </div>
  `);
}
function buyItem(id) {
  const it = SHOP_ITEMS.find(x => x.id === id);
  if (!it) return;
  if (!spendGems(it.price)) { toast("Zu wenig Gems 💎", "info"); return; }
  if (id === "freeze") {
    if (it.max && state.streakFreezes >= it.max) { toast("Maximum erreicht", "info"); state.gems += it.price; saveState(); return; }
    state.streakFreezes += 1;
    toast("❄️ Streak-Freeze gekauft", "info");
  } else if (id === "refill") {
    state.hearts = state.maxHearts;
    toast("❤️ Herzen aufgefüllt!", "info");
  } else if (id === "super_week") {
    state.isSuper = true;
    toast("♾️ Super aktiviert", "info");
  } else if (id === "double_xp") {
    toast("⚡ Doppel-XP aktiv (1h)", "info");
  }
  saveState();
  renderShop();
}
function buyOutfit(id) {
  const o = MASCOT_OUTFITS[id];
  if (!o) return;
  if (!spendGems(o.price)) { toast("Zu wenig Gems 💎", "info"); return; }
  state.ownedOutfits.push(id);
  state.mascotOutfit = id;
  saveState();
  toast(`✨ Outfit "${o.name}" angezogen!`, "info");
  renderShop();
}
function equipOutfit(id) {
  if (!state.ownedOutfits.includes(id)) return;
  state.mascotOutfit = id;
  saveState();
  renderShop();
}

// ==============================================================
// SCREEN: Achievements
// ==============================================================
function renderAchievements() {
  const items = ACHIEVEMENTS.map(a => {
    const unlocked = !!state.achievements[a.id];
    return `
      <div class="ach-item ${unlocked ? 'unlocked' : 'locked'}">
        <div class="ach-icon">${a.icon.replace('<svg ', '<svg style="width:28px;height:28px;" ')}</div>
        <div class="ach-body">
          <div class="ach-name">${a.name}</div>
          <div class="ach-desc">${a.desc}</div>
        </div>
        ${unlocked ? `<span class="pill pill-ok">✓</span>` : `<span class="pill pill-lock">🔒</span>`}
      </div>`;
  }).join("");
  const unlockedCount = Object.keys(state.achievements).length;
  render(`
    <div class="screen">
      <div class="screen-header">
        <button class="close-btn" onclick="goHome()" aria-label="Zurück">${ICONS.close}</button>
        <h1>Erfolge</h1>
        <span class="pill pill-ok">${unlockedCount} / ${ACHIEVEMENTS.length}</span>
      </div>
      <p class="subtitle" style="margin-top:var(--s-3);">Meilensteine, die du freischaltest. Jedes Achievement bringt 30 💎.</p>
      <div class="ach-list" style="margin-top:var(--s-6);">${items}</div>
    </div>
  `);
}

// ==============================================================
// SCREEN: League
// ==============================================================
function renderLeague() {
  const cur = LEAGUES.find(l => l.id === state.league) || LEAGUES[0];
  const board = myLeagueBoard();
  const rows = board.map((p, i) => {
    const rank = i + 1;
    const medal = rank === 1 ? "🥇" : rank === 2 ? "🥈" : rank === 3 ? "🥉" : `${rank}.`;
    return `
      <div class="lg-row ${p.me ? 'me' : ''}">
        <span class="lg-rank">${medal}</span>
        <span class="lg-name">${p.name}</span>
        <span class="lg-xp">${p.xp} XP</span>
      </div>`;
  }).join("");
  const promoZone = 3;
  render(`
    <div class="screen">
      <div class="screen-header">
        <button class="close-btn" onclick="goHome()" aria-label="Zurück">${ICONS.close}</button>
        <h1>Liga</h1>
        <span class="pill" style="color:${cur.color};background:color-mix(in oklab, ${cur.color} 15%, transparent)">
          ${miniIcon(ICONS.trophy2)} ${cur.name}
        </span>
      </div>
      <p class="subtitle" style="margin-top:var(--s-3);">Top 3 steigen am Wochenende in die nächste Liga auf. Deine Woche: <strong>${state.weeklyXp} XP</strong>.</p>
      <div class="league-board" style="margin-top:var(--s-5);">
        ${rows}
      </div>
      <p class="hint-text" style="margin-top:var(--s-4);">Promo-Zone: Plätze 1–${promoZone} steigen auf.</p>
    </div>
  `);
}

// ==============================================================
// SCREEN: Mistakes-Practice
// ==============================================================
function renderMistakes() {
  if (state.mistakes.length === 0) {
    render(`
      <div class="screen">
        <div class="screen-header">
          <button class="close-btn" onclick="goHome()" aria-label="Zurück">${ICONS.close}</button>
          <h1>Fehler üben</h1>
        </div>
        <div class="empty-state">
          <div class="mascot-pod" style="margin:0 auto;">${mascotSvg("cheer", state.mascotOutfit)}</div>
          <p class="subtitle" style="margin-top:var(--s-4);">Keine Fehler zum Üben – super gemacht!</p>
        </div>
      </div>
    `);
    return;
  }
  // Starte eine Pseudo-Lektion aus den Fehlern
  const items = state.mistakes.slice(0, 10);
  const pseudoExercises = items.map(m => {
    const lesson = LESSONS.find(l => l.id === m.lessonId);
    return lesson ? lesson.exercises[m.exIdx] : null;
  }).filter(Boolean);
  if (pseudoExercises.length === 0) {
    state.mistakes = [];
    saveState();
    renderMistakes();
    return;
  }
  // Ad-hoc-Lektion in LESSONS einfügen (einmalig temporär)
  const tmpId = "__mistakes_" + Date.now();
  LESSONS.push({
    id: tmpId, thema: "Review", titel: "Fehler-Review", icon: "🔄",
    levels: [state.level], exercises: pseudoExercises,
  });
  state.currentLesson = tmpId;
  state.currentIndex = 0;
  state.lessonCorrect = 0;
  state.lessonTotal = pseudoExercises.length;
  // Fehler leeren – die Session ersetzt sie
  state.mistakes = [];
  saveState();
  transitionRender(renderExercise, "forward");
}

// ==============================================================
// SCREEN: Profile / Settings
// ==============================================================
function renderProfile() {
  const lvlInfo = LEVELS[state.level];
  render(`
    <div class="screen">
      <div class="screen-header">
        <button class="close-btn" onclick="goHome()" aria-label="Zurück">${ICONS.close}</button>
        <h1>Profil</h1>
      </div>

      <div class="profile-hero">
        <div class="mascot-pod mascot-lg">${mascotSvg("happy", state.mascotOutfit)}</div>
        <div class="profile-name">Du</div>
        <div class="profile-level">Level ${level()} · ${lvlInfo.name}</div>
      </div>

      <div class="profile-stats">
        <div class="pstat"><div class="pstat-val">${state.xp}</div><div class="pstat-lbl">XP gesamt</div></div>
        <div class="pstat"><div class="pstat-val">${state.streak}</div><div class="pstat-lbl">Serie (Tage)</div></div>
        <div class="pstat"><div class="pstat-val">${Object.keys(state.completedLessons).length}</div><div class="pstat-lbl">Lektionen</div></div>
        <div class="pstat"><div class="pstat-val">${Object.values(state.crowns).reduce((a,b)=>a+b,0)}</div><div class="pstat-lbl">Kronen</div></div>
      </div>

      <h2 style="margin-top:var(--s-8)">Super-Mitgliedschaft</h2>
      <div class="super-card ${state.isSuper ? 'active' : ''}">
        <div class="super-info">
          <div class="super-title">${state.isSuper ? "✨ Super aktiv" : "Super Duolingo-Erlebnis"}</div>
          <div class="super-sub">${state.isSuper ? "Unbegrenzte Herzen, keine Pausen." : "Unbegrenzte Herzen · Keine Wartezeiten · Keine Ads"}</div>
        </div>
        <button class="btn ${state.isSuper ? 'btn-ghost' : 'btn-violet'}" onclick="toggleSuper()">
          ${state.isSuper ? "Deaktivieren" : "Aktivieren"}
        </button>
      </div>

      <h2 style="margin-top:var(--s-6)">Einstellungen</h2>
      <div class="settings-list">
        <div class="setting-row">
          <span>Tagesziel (XP)</span>
          <select class="text-input" style="width:auto;padding:8px 12px;font-size:14px;" onchange="setDailyGoal(this.value)">
            ${[20,30,50,80,120].map(n => `<option value="${n}" ${n===state.dailyGoal?'selected':''}>${n} XP</option>`).join("")}
          </select>
        </div>
      </div>
    </div>
  `);
}
function toggleSuper() {
  state.isSuper = !state.isSuper;
  if (state.isSuper) state.hearts = state.maxHearts;
  saveState();
  renderProfile();
}
function setDailyGoal(n) {
  state.dailyGoal = parseInt(n, 10) || 50;
  saveState();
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
    case "listen":    body = renderListen(ex); break;
    case "build":     body = renderBuild(ex); break;
    case "pairs":     body = renderPairs(ex); break;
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
  // „Listen"-Aufgabe: Audio direkt beim Erscheinen abspielen
  if (ex.type === "listen") {
    setTimeout(() => speak(ex.speakText || ex.correctText || ""), 420);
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

// ---- LISTEN: Audio spielt, Nutzer wählt was er gehört hat ----
function renderListen(ex) {
  selectedIndex = null;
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
        <div class="exercise-instruction">Hör zu</div>
        <div class="exercise-question" style="margin-top:6px;">Was hast du gehört?</div>
      </div>
      <div class="listen-stage">
        <button type="button" class="listen-player" data-say="${escAttr(ex.speakText)}"
                onclick="speakFromBtn(this)" aria-label="Abspielen">
          ${ICONS.speaker}
        </button>
      </div>
      <div class="options-list">${opts}</div>
    </div>
  `;
}

// ---- BUILD: Satz aus Wort-Bank zusammenklicken (iconic Duolingo) ----
let buildOrder = []; // Reihenfolge der getippten Wort-Indexes (aus der Bank)
function renderBuild(ex) {
  buildOrder = [];
  // Shuffle: Bank zeigt alle Wörter in zufälliger Reihenfolge.
  // IDs sind stabil (0..n-1), damit wir sauber zurücktracken können.
  const words = ex.words.map((w, idx) => ({ text: w, id: idx }));
  const shuffled = words.slice().sort(() => Math.random() - 0.5);
  const bankHtml = shuffled.map(w =>
    `<button type="button" class="word-chip" data-id="${w.id}" onclick="pickWord(${w.id})">${w.text}</button>`
  ).join("");
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Tippe die Übersetzung</div>
        <div class="exercise-question" style="margin-top:6px;">${escAttr(ex.german)}</div>
      </div>
      <div class="build-answer" id="buildAnswer" aria-label="Deine Antwort">
        <span class="build-placeholder">Tippe die Wörter in der richtigen Reihenfolge…</span>
      </div>
      <div class="build-bank" id="buildBank">${bankHtml}</div>
    </div>
  `;
}

function pickWord(id) {
  // Wort aus Bank in Antwort verschieben
  const bank = document.getElementById("buildBank");
  const answer = document.getElementById("buildAnswer");
  if (!bank || !answer) return;
  const chip = bank.querySelector(`.word-chip[data-id="${id}"]`);
  if (!chip) return;
  // Platzhalter entfernen
  const placeholder = answer.querySelector(".build-placeholder");
  if (placeholder) placeholder.remove();
  // Chip in Antwort klonen und in Bank ausblenden (nicht entfernen, damit Zurücktracken)
  chip.classList.add("picked");
  const clone = document.createElement("button");
  clone.type = "button";
  clone.className = "word-chip in-answer";
  clone.setAttribute("data-id", String(id));
  clone.textContent = chip.textContent;
  clone.onclick = () => unpickWord(id);
  answer.appendChild(clone);
  buildOrder.push(id);
  sfxTap();
  updateBuildCheckBtn();
}
function unpickWord(id) {
  const bank = document.getElementById("buildBank");
  const answer = document.getElementById("buildAnswer");
  if (!bank || !answer) return;
  // aus Antwort entfernen
  const inAnswer = answer.querySelector(`.word-chip.in-answer[data-id="${id}"]`);
  if (inAnswer) inAnswer.remove();
  // aus Bank wieder sichtbar machen
  const chip = bank.querySelector(`.word-chip[data-id="${id}"]`);
  if (chip) chip.classList.remove("picked");
  buildOrder = buildOrder.filter(x => x !== id);
  if (!buildOrder.length) {
    answer.innerHTML = `<span class="build-placeholder">Tippe die Wörter in der richtigen Reihenfolge…</span>`;
  }
  sfxTap();
  updateBuildCheckBtn();
}
function updateBuildCheckBtn() {
  const btn = document.getElementById("checkBtn");
  if (btn) btn.disabled = buildOrder.length === 0;
}

// ---- PAIRS: Karten-Pärchen aufdecken ----
let pairsState = null; // { pairs, cards, first, locked, matched }
function renderPairs(ex) {
  // Flache Liste aus beiden Seiten, geshuffled, mit Pair-ID
  const flat = [];
  ex.pairs.forEach((p, i) => {
    flat.push({ side: "de", text: p[0], pair: i });
    flat.push({ side: "en", text: p[1], pair: i });
  });
  const cards = flat.slice().sort(() => Math.random() - 0.5);
  pairsState = { ex, cards, first: null, locked: false, matched: 0 };
  const cardsHtml = cards.map((c, idx) => `
    <div class="pair-card ${c.side}" role="button" tabindex="0" data-idx="${idx}" data-pair="${c.pair}"
         onclick="tapPair(${idx})"
         onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();tapPair(${idx});}">
      <span class="pair-label">${c.side === "de" ? "DE" : "EN"}</span>
      <span class="pair-text">${escAttr(c.text)}</span>
      ${c.side === "en" ? speakerBtn(c.text, "sm") : ""}
    </div>`).join("");
  return `
    <div class="exercise-card">
      <div>
        <div class="exercise-instruction">Finde die Pärchen</div>
        <div class="exercise-question" style="margin-top:6px;">Deutsch ↔ Englisch</div>
      </div>
      <div class="pairs-grid">${cardsHtml}</div>
    </div>
  `;
}

function tapPair(idx) {
  if (!pairsState || pairsState.locked) return;
  const card = document.querySelector(`.pair-card[data-idx="${idx}"]`);
  if (!card || card.classList.contains("matched") || card.classList.contains("selected")) return;
  card.classList.add("selected");
  sfxTap();
  // Englisches Wort beim Tippen aussprechen
  const data = pairsState.cards[idx];
  if (data.side === "en") speak(data.text);

  if (pairsState.first === null) {
    pairsState.first = idx;
  } else {
    const a = pairsState.first, b = idx;
    const pa = pairsState.cards[a].pair;
    const pb = pairsState.cards[b].pair;
    pairsState.first = null;
    if (pa === pb) {
      // Match!
      setTimeout(() => {
        document.querySelectorAll(`.pair-card[data-pair="${pa}"]`).forEach(el => {
          el.classList.remove("selected");
          el.classList.add("matched");
        });
        sfxMatch();
        pairsState.matched += 1;
        if (pairsState.matched === pairsState.ex.pairs.length) {
          // Alle Pärchen gefunden – als „korrekt" werten, Weiter freischalten
          setTimeout(() => autoFinishPairs(), 500);
        }
      }, 320);
    } else {
      // kein Match
      pairsState.locked = true;
      setTimeout(() => {
        document.querySelectorAll(`.pair-card[data-idx="${a}"], .pair-card[data-idx="${b}"]`).forEach(el => {
          el.classList.remove("selected");
          el.classList.add("miss");
        });
        setTimeout(() => {
          document.querySelectorAll(`.pair-card.miss`).forEach(el => el.classList.remove("miss"));
          pairsState.locked = false;
        }, 500);
      }, 320);
    }
  }
}

function autoFinishPairs() {
  // Als automatisch bestanden markieren und direkt feedback zeigen.
  selectedIndex = 0; // placeholder
  selectedValue = "pairs-complete";
  const btn = document.getElementById("checkBtn");
  if (btn) btn.disabled = false;
  // Als „korrekt" durch checkAnswer durchlaufen lassen:
  checkAnswer();
}

// ---- Interaktion ----
function selectOption(i) {
  selectedIndex = i;
  document.querySelectorAll(".option").forEach(el => el.classList.remove("selected"));
  document.querySelector(`.option[data-idx="${i}"]`).classList.add("selected");
  document.getElementById("checkBtn").disabled = false;
  sfxTap();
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

  if (ex.type === "mc" || ex.type === "match" || ex.type === "listen") {
    correct = selectedIndex === ex.correct;
    correctText = ex.options[ex.correct];
    document.querySelectorAll(".option").forEach((el, i) => {
      el.classList.remove("selected");
      if (i === ex.correct)              { el.classList.add("correct"); spawnCheckBurst(el); }
      else if (i === selectedIndex && !correct) el.classList.add("wrong");
      el.style.pointerEvents = "none";
    });
    if (!correct) shakeExerciseCard();
  } else if (ex.type === "build") {
    // Reihenfolge-Vergleich: aktueller Pfad vs. erwartete Reihenfolge der Wort-Indexes
    const expected = ex.correct; // Array von Wort-IDs in korrekter Reihenfolge
    correct = buildOrder.length === expected.length &&
              buildOrder.every((id, i) => id === expected[i]);
    correctText = ex.correct.map(id => ex.words[id]).join(" ");
    // Antwort-Chips einfärben
    const answerEl = document.getElementById("buildAnswer");
    if (answerEl) {
      answerEl.classList.add(correct ? "answer-correct" : "answer-wrong");
    }
    if (!correct) shakeExerciseCard();
  } else if (ex.type === "pairs") {
    correct = true;
    correctText = "Alle Pärchen gefunden!";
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
  } else if (ex.type === "listen") {
    speakableAnswer = ex.speakText || ex.options[ex.correct];
  } else if (ex.type === "cloze") {
    speakableAnswer = ex.text.replace("___", ex.answer);
  } else if (ex.type === "build") {
    speakableAnswer = ex.correct.map(id => ex.words[id]).join(" ");
  }

  showFeedback(correct, correctText, speakableAnswer);
  updateAfterAnswer(correct);

  // Sound-Effekt + Konfetti
  if (correct) {
    sfxCorrect();
    launchConfetti("small");
  } else {
    sfxWrong();
  }

  // Lösung automatisch vorsprechen, sobald Feedback sichtbar ist
  if (speakableAnswer) {
    setTimeout(() => speak(speakableAnswer), 480);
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
    state.gems += 2;
    state.lessonCorrect += 1;
    bumpDailyXp(10);
    markActiveToday();
    setMascotMood("happy");
  } else {
    // Super-User verlieren keine Herzen
    if (!state.isSuper) {
      state.hearts = Math.max(0, state.hearts - 1);
      const heartsEl = document.getElementById("stat-hearts");
      if (heartsEl) {
        heartsEl.classList.remove("lose");
        void heartsEl.offsetWidth;
        heartsEl.classList.add("lose");
      }
    }
    // Falsche Antwort in Fehler-Sammlung aufnehmen (max 50 jüngste)
    const lesson = LESSONS.find(l => l.id === state.currentLesson);
    if (lesson) {
      state.mistakes = [{ lessonId: lesson.id, exIdx: state.currentIndex }, ...state.mistakes].slice(0, 50);
    }
    setMascotMood("sad");
  }
  saveState();
  renderTopbar();
  checkAchievements();
}

function setMascotMood(mood) {
  state.mascotMood = mood;
  const m = document.querySelector(".mascot-inline");
  if (m) m.innerHTML = mascotSvg(mood, state.mascotOutfit);
  if (mood !== "idle") {
    setTimeout(() => {
      state.mascotMood = "idle";
      const m2 = document.querySelector(".mascot-inline");
      if (m2) m2.innerHTML = mascotSvg("idle", state.mascotOutfit);
    }, 2400);
  }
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
    const wasNew = !state.completedLessons[lesson.id];
    state.completedLessons[lesson.id] = true;
    state.xp += 20;
    state.gems += 10;
    if (wasNew || state.crowns[lesson.id] < 5) bumpCrown(lesson.id);
    bumpDailyXp(20);
    checkAchievements();
    saveState();
    renderTopbar();
    launchConfetti("big");
    sfxComplete();
    setMascotMood("cheer");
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
// MASCOT – ElectroSpark Character (eigenständig gezeichnet, nicht Duo)
// ==============================================================
const MASCOT_OUTFITS = {
  default:  { name: "Standard",       price: 0,   mod: "" },
  labcoat:  { name: "Labor-Kittel",   price: 150, mod: "labcoat" },
  cape:     { name: "Super-Umhang",   price: 250, mod: "cape" },
  tie:      { name: "Business-Tie",   price: 120, mod: "tie" },
  crown:    { name: "Krone",          price: 400, mod: "crown" },
};

// Baut den Mascot als Inline-SVG mit variabler Mimik und Outfit.
function mascotSvg(mood = "idle", outfit = "default") {
  const eyes = {
    idle:  `<circle cx="42" cy="48" r="6" fill="#fff"/><circle cx="42" cy="49" r="3" fill="#1a1024"/>
            <circle cx="60" cy="43" r="6" fill="#fff"/><circle cx="60" cy="44" r="3" fill="#1a1024"/>`,
    happy: `<path d="M38 46 Q42 42 46 46" stroke="#1a1024" stroke-width="2.5" fill="none" stroke-linecap="round"/>
            <path d="M56 41 Q60 37 64 41" stroke="#1a1024" stroke-width="2.5" fill="none" stroke-linecap="round"/>`,
    sad:   `<circle cx="42" cy="50" r="4" fill="#fff"/><circle cx="42" cy="52" r="2" fill="#1a1024"/>
            <circle cx="60" cy="45" r="4" fill="#fff"/><circle cx="60" cy="47" r="2" fill="#1a1024"/>
            <path d="M38 42 L46 46 M56 37 L64 41" stroke="#1a1024" stroke-width="2" fill="none" stroke-linecap="round"/>`,
    cheer: `<path d="M38 46 Q42 40 46 46" stroke="#1a1024" stroke-width="3" fill="none" stroke-linecap="round"/>
            <path d="M56 41 Q60 35 64 41" stroke="#1a1024" stroke-width="3" fill="none" stroke-linecap="round"/>`,
  }[mood] || "";
  const mouth = {
    idle:  `<path d="M44 60 Q50 63 56 59" stroke="#1a1024" stroke-width="2.5" fill="none" stroke-linecap="round"/>`,
    happy: `<path d="M42 59 Q50 68 58 57" stroke="#1a1024" stroke-width="3" fill="#ff99aa" stroke-linecap="round"/>`,
    sad:   `<path d="M44 65 Q50 59 56 64" stroke="#1a1024" stroke-width="2.5" fill="none" stroke-linecap="round"/>`,
    cheer: `<path d="M40 58 Q50 72 60 55 Q55 65 45 65 Z" stroke="#1a1024" stroke-width="2.5" fill="#ff5c7a"/>`,
  }[mood] || "";
  const blush = (mood === "happy" || mood === "cheer")
    ? `<ellipse cx="34" cy="60" rx="4" ry="3" fill="#ff8ea8" opacity="0.65"/>
       <ellipse cx="66" cy="54" rx="4" ry="3" fill="#ff8ea8" opacity="0.65"/>` : "";

  // Outfits (zusätzliche Elemente)
  const outfits = {
    default: "",
    labcoat: `<path d="M22 100 L35 85 L65 80 L78 95 L75 115 L25 115 Z" fill="#fff" stroke="#1a1024" stroke-width="2"/>
              <circle cx="40" cy="95" r="2.5" fill="#1a1024"/><circle cx="40" cy="105" r="2.5" fill="#1a1024"/>`,
    cape:    `<path d="M20 70 Q10 100 15 125 L30 115 L38 90 Z" fill="#f43f5e" stroke="#a8143a" stroke-width="2" stroke-linejoin="round"/>`,
    tie:     `<path d="M50 75 L54 80 L50 110 L46 80 Z" fill="#7040ff" stroke="#2b1272" stroke-width="2"/>`,
    crown:   `<path d="M32 10 L42 22 L50 8 L58 22 L68 10 L66 28 L34 28 Z" fill="#f7c245" stroke="#8c6208" stroke-width="2" stroke-linejoin="round"/>
              <circle cx="42" cy="15" r="2" fill="#f43f5e"/><circle cx="50" cy="11" r="2" fill="#12b7d1"/><circle cx="58" cy="15" r="2" fill="#12b7d1"/>`,
  };

  return `<svg viewBox="0 0 100 130" class="mascot-svg mood-${mood}" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <linearGradient id="boltGrad" x1="0" x2="1" y1="0" y2="1">
        <stop offset="0%" stop-color="#b39dff"/>
        <stop offset="100%" stop-color="#7040ff"/>
      </linearGradient>
    </defs>
    <!-- Körper/Blitz-Form -->
    <path d="M60 15 Q65 10 60 8 L45 10 Q35 12 30 25 L22 55 Q20 62 28 62 L40 62 Q42 62 41 66 L32 100 Q30 108 38 104 L68 85 Q78 78 72 72 L58 72 Q56 72 57 68 L68 32 Q72 22 62 18 Z"
          fill="url(#boltGrad)" stroke="#5d2ce6" stroke-width="2.5" stroke-linejoin="round"/>
    ${outfits[outfit] || ""}
    ${blush}
    ${eyes}
    ${mouth}
  </svg>`;
}

// ==============================================================
// GEMS, CROWNS, DAILY GOAL, ACHIEVEMENTS, STREAK FREEZE
// ==============================================================

// Tages-Tracking: Setzt dailyXp zurück, wenn ein neuer Tag beginnt.
function rolloverDay() {
  const today = new Date().toISOString().slice(0, 10);
  if (state.dailyXpDate !== today) {
    state.dailyXp = 0;
    state.dailyXpDate = today;
    saveState();
  }
  // Woche: Reset montags
  const monday = (() => {
    const d = new Date();
    const day = d.getDay() || 7;
    d.setDate(d.getDate() - (day - 1));
    return d.toISOString().slice(0, 10);
  })();
  if (state.weekStart !== monday) {
    state.weekStart = monday;
    state.weeklyXp = 0;
    saveState();
  }
}

// Streak-Freeze automatisch verbrauchen, wenn ein Tag ohne Aktivität liegt.
function tryUseStreakFreeze() {
  if (state.streakFreezes <= 0) return false;
  const today = new Date().toISOString().slice(0, 10);
  if (state.streakFreezeUsedOn === today) return false;
  state.streakFreezes -= 1;
  state.streakFreezeUsedOn = today;
  state.lastActive = today; // Streak rettet sich
  saveState();
  toast("❄️ Streak-Freeze verbraucht – deine Serie bleibt erhalten!", "info");
  return true;
}

// Alte updateStreakAndHearts erweitern (Freeze einbauen)
function updateStreakAndHeartsV2() {
  const today = new Date().toISOString().slice(0, 10);
  if (state.lastActive === today) return;
  const yesterday = new Date(Date.now() - 86400000).toISOString().slice(0, 10);
  if (state.lastActive && state.lastActive !== yesterday) {
    // Serie wäre verloren – Freeze versuchen
    if (!tryUseStreakFreeze()) state.streak = 0;
  }
  if (!state.isSuper) state.hearts = state.maxHearts;
  else state.hearts = state.maxHearts; // Super hat immer volle Herzen (wird eh ignoriert)
  rolloverDay();
  saveState();
}

// Gems verdienen / ausgeben
function addGems(n, reason = "") {
  state.gems += n;
  saveState();
  if (n > 0) toast(`+${n} 💎  ${reason}`, "gems");
}
function spendGems(n) {
  if (state.gems < n) return false;
  state.gems -= n;
  saveState();
  return true;
}

// Tagesziel-Fortschritt + Belohnung
function bumpDailyXp(amount) {
  rolloverDay();
  const before = state.dailyXp;
  state.dailyXp += amount;
  if (before < state.dailyGoal && state.dailyXp >= state.dailyGoal) {
    addGems(20, "Tagesziel erreicht!");
    launchConfetti("burst");
    unlockAchievement("daily_goal");
  }
  state.weeklyXp += amount;
  saveState();
}

// Krönung pro Lektion hochsetzen
function bumpCrown(lessonId) {
  state.crowns[lessonId] = Math.min(5, (state.crowns[lessonId] || 0) + 1);
  saveState();
  if (state.crowns[lessonId] === 5) {
    unlockAchievement("gold_crown_" + lessonId);
    toast("👑 Gold-Krone erreicht!", "crown");
  }
}

// ==============================================================
// ACHIEVEMENTS – Meilensteine
// ==============================================================
const ACHIEVEMENTS = [
  { id: "first_lesson",  name: "Erster Schritt",       desc: "Schließe deine erste Lektion ab",   icon: ICONS.spark,   check: s => Object.keys(s.completedLessons).length >= 1 },
  { id: "streak_3",      name: "Dreier-Serie",         desc: "3 Tage in Folge gelernt",            icon: ICONS.flame,   check: s => s.streak >= 3 },
  { id: "streak_7",      name: "Eine Woche",           desc: "7 Tage in Folge gelernt",            icon: ICONS.flame,   check: s => s.streak >= 7 },
  { id: "streak_30",     name: "Ein Monat",            desc: "30 Tage in Folge gelernt",           icon: ICONS.flame,   check: s => s.streak >= 30 },
  { id: "xp_100",        name: "100 XP",               desc: "Verdiene insgesamt 100 XP",          icon: ICONS.star,    check: s => s.xp >= 100 },
  { id: "xp_500",        name: "500 XP",               desc: "Verdiene insgesamt 500 XP",          icon: ICONS.star,    check: s => s.xp >= 500 },
  { id: "xp_1000",       name: "1000 XP",              desc: "Verdiene insgesamt 1000 XP",         icon: ICONS.trophy,  check: s => s.xp >= 1000 },
  { id: "daily_goal",    name: "Tagesziel",            desc: "Erreiche dein Tagesziel",            icon: ICONS.target,  check: s => s.achievements["daily_goal"] },
  { id: "first_crown",   name: "Erste Krone",          desc: "Erreiche Level 1 in einer Lektion",  icon: ICONS.crown,   check: s => Object.values(s.crowns).some(c => c >= 1) },
  { id: "all_basics",    name: "Grundlagen-Master",    desc: "Alle Basics-Lektionen abgeschlossen",icon: ICONS.medal,   check: s => ["basics_1","basics_2"].every(id => s.completedLessons[id]) },
  { id: "polyglot",      name: "100 Vokabeln",         desc: "100 richtige Antworten gegeben",     icon: ICONS.cap,     check: s => (s.xp / 10) >= 100 },
];

function checkAchievements() {
  ACHIEVEMENTS.forEach(a => {
    if (!state.achievements[a.id] && a.check(state)) unlockAchievement(a.id);
  });
}
function unlockAchievement(id) {
  if (state.achievements[id]) return;
  const a = ACHIEVEMENTS.find(x => x.id === id);
  state.achievements[id] = new Date().toISOString();
  saveState();
  if (a) {
    toast(`🏆 Achievement: ${a.name}`, "ach");
    addGems(30, "Achievement-Bonus");
  }
}

// ==============================================================
// LIGEN – wöchentlicher Wettbewerb mit simulierten Gegnern
// ==============================================================
const LEAGUES = [
  { id: "bronze",   name: "Bronze",    color: "#b86a3b", next: "silver"   },
  { id: "silver",   name: "Silber",    color: "#9aa7bc", next: "gold"     },
  { id: "gold",     name: "Gold",      color: "#f7c245", next: "sapphire" },
  { id: "sapphire", name: "Saphir",    color: "#12b7d1", next: "ruby"     },
  { id: "ruby",     name: "Rubin",     color: "#f5395c", next: "diamond"  },
  { id: "diamond",  name: "Diamant",   color: "#a274ff", next: null       },
];
// Erzeugt 9 deterministische Mitspieler pro Woche, damit die Liste konstant bleibt.
function generateLeagueRivals() {
  const seed = (state.weekStart || "2026-01-01").split("-").join("");
  const names = ["Alex", "Lara", "Finn", "Mia", "Jonas", "Lea", "Noah", "Emma", "Luis", "Zoe", "Paul", "Nina"];
  let r = parseInt(seed, 10) || 1;
  const rnd = () => (r = (r * 9301 + 49297) % 233280) / 233280;
  return Array.from({ length: 9 }, (_, i) => ({
    name: names[Math.floor(rnd() * names.length)] + " " + Math.floor(rnd() * 99),
    xp: Math.floor(30 + rnd() * 400),
  }));
}
function myLeagueBoard() {
  const rivals = generateLeagueRivals();
  const me = { name: "Du", xp: state.weeklyXp, me: true };
  return [...rivals, me].sort((a, b) => b.xp - a.xp);
}

// ==============================================================
// TOAST – kleine Benachrichtigung oben rechts
// ==============================================================
let toastTimer = null;
function toast(text, kind = "info") {
  let el = document.getElementById("toast");
  if (!el) {
    el = document.createElement("div");
    el.id = "toast";
    el.className = "toast";
    document.body.appendChild(el);
  }
  el.className = "toast show kind-" + kind;
  el.textContent = text;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 2800);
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
  speakFromBtn, flipFlashcard, pickWord, unpickWord, tapPair,
  goShop, goAchievements, goLeague, goMistakes, goProfile,
  buyItem, buyOutfit, equipOutfit, toggleSuper, setDailyGoal,
});

updateStreakAndHearts();
goHome();
