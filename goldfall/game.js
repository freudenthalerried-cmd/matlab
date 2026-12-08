// Goldfall – Spiel-Client
(function () {
  'use strict';
  const E = window.Engine, LV = window.LEVELS, $ = id => document.getElementById(id);
  const FREE = 60, PRICE = '3,99 €';

  // ---------- Texte ----------
  const TXT = {
    de: { tag: 'Zieh die Pins. Rette das Gold. Kein Fake – genau dieses Spiel.', play: 'Spielen', levels: 'Level', plus: 'Plus', settings: 'Einstellungen', back: 'Zurück',
      promise: 'Keine Zwangswerbung · Keine Energie/Leben · Offline spielbar · Kein Konto', win: 'Geschafft!', next: 'Weiter', replay: 'Nochmal für 3 ★', retry: 'Nochmal',
      hint: '💡 Tipp', skip: 'Überspringen', lose_lava: 'Lava in der Truhe!', lose_gold: 'Zu viel Gold verloren', lose_stuck: 'Keine Pins mehr',
      loseTxt: 'Kein Problem – sofort neu starten, ohne Wartezeit und ohne Werbung.', finish: 'Fertig ✓', level: 'Level',
      plusTxt: 'Einmal zahlen, für immer behalten: alle Level-Pakete, unbegrenzte Tipps, Gold-Skins. Kein Abo. Das Spiel bleibt auch ohne Plus komplett werbefrei.',
      buy: 'Plus freischalten – ' + PRICE, owned: 'Plus aktiv – danke! ❤', adHint: '+2 Tipps (freiwilliges Video)', restore: 'Käufe wiederherstellen',
      fair: 'Videos nur, wenn DU sie willst. Niemals zwischen Leveln.', sound: 'Sound', vibe: 'Vibration', cb: 'Farbenblind-Modus (Symbole)', reset: 'Fortschritt zurücksetzen',
      privacy: 'Kein Tracking, keine Datenweitergabe. Fortschritt bleibt auf deinem Gerät.', noHint: 'Keine Tipps mehr – hol dir welche im Plus-Menü.', hintRestart: 'Tipp gilt ab Neustart – Level wird neu gestartet.',
      locked: 'Dieses Level gehört zu Plus.', skipped: 'Übersprungen – du kannst jederzeit zurückkommen.', resetQ: 'Zum Löschen innerhalb von 3 s nochmal tippen.', demo: 'Demo: Im App Store läuft hier der echte Kauf.',
      winTxt: (c, b) => c + ' von ' + b + ' möglichen Goldkugeln', allDone: 'Alle Level geschafft! Neue Pakete kommen per Update.', tut1: 'Tippe auf einen Pin, um ihn herauszuziehen.', tut2: 'Lava verbrennt Gold. Und Lava in der Truhe = verloren.', tut3: 'Wasser löscht Lava – die ganze Masse wird zu Stein.' },
    en: { tag: 'Pull the pins. Save the gold. No fake ads – this is the real game.', play: 'Play', levels: 'Levels', plus: 'Plus', settings: 'Settings', back: 'Back',
      promise: 'No forced ads · No energy/lives · Plays offline · No account', win: 'Solved!', next: 'Next', replay: 'Replay for 3 ★', retry: 'Retry',
      hint: '💡 Hint', skip: 'Skip', lose_lava: 'Lava in the chest!', lose_gold: 'Too much gold lost', lose_stuck: 'No pins left',
      loseTxt: 'No problem – restart instantly, no waiting, no ads.', finish: 'Done ✓', level: 'Level',
      plusTxt: 'Pay once, keep forever: all level packs, unlimited hints, gold skins. No subscription. The game stays ad-free without Plus too.',
      buy: 'Unlock Plus – ' + PRICE, owned: 'Plus active – thank you! ❤', adHint: '+2 hints (optional video)', restore: 'Restore purchases',
      fair: 'Videos only when YOU want them. Never between levels.', sound: 'Sound', vibe: 'Vibration', cb: 'Colorblind mode (symbols)', reset: 'Reset progress',
      privacy: 'No tracking, no data sharing. Progress stays on your device.', noHint: 'Out of hints – get more in the Plus menu.', hintRestart: 'Hint applies from the start – restarting level.',
      locked: 'This level is part of Plus.', skipped: 'Skipped – come back any time.', resetQ: 'Tap again within 3 s to delete.', demo: 'Demo: the real purchase runs here in the App Store.',
      winTxt: (c, b) => c + ' of ' + b + ' possible gold balls', allDone: 'All levels solved! New packs arrive with updates.', tut1: 'Tap a pin to pull it out.', tut2: 'Lava burns gold. Lava in the chest = fail.', tut3: 'Water cools lava – the whole mass turns to stone.' }
  };

  // ---------- Speicher ----------
  const KEY = 'goldfall_v1';
  const S = Object.assign({ cur: 0, unlocked: 0, stars: {}, hints: 3, plus: false, sound: true, vibe: true, cb: false, en: !/^de/i.test(navigator.language || 'de'), fails: {} }, (() => { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } })());
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } };
  const T = k => TXT[S.en ? 'en' : 'de'][k];
  function applyText() {
    document.documentElement.lang = S.en ? 'en' : 'de';
    document.querySelectorAll('[data-t]').forEach(el => { el.textContent = T(el.dataset.t); });
    $('bBuy').textContent = S.plus ? T('owned') : T('buy');
    $('finish').textContent = T('finish');
  }

  // ---------- Audio (synthetisch, keine Dateien) ----------
  let AC = null;
  function tone(f, d, type, vol, slide) {
    if (!S.sound) return;
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)();
      const o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime;
      o.type = type || 'sine'; o.frequency.setValueAtTime(f, t); if (slide) o.frequency.exponentialRampToValueAtTime(slide, t + d);
      g.gain.setValueAtTime(vol || 0.15, t); g.gain.exponentialRampToValueAtTime(0.001, t + d);
      o.connect(g).connect(AC.destination); o.start(t); o.stop(t + d);
    } catch (e) { }
  }
  const sfx = {
    pin: () => { tone(900, 0.12, 'triangle', 0.12, 300); },
    coin: () => tone(1400 + Math.random() * 600, 0.08, 'sine', 0.05),
    steam: () => tone(200, 0.25, 'sawtooth', 0.03, 80),
    win: () => [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => tone(f, 0.25, 'triangle', 0.12), i * 110)),
    lose: () => tone(220, 0.5, 'sawtooth', 0.08, 90)
  };
  const vibe = ms => { if (S.vibe && navigator.vibrate) navigator.vibrate(ms); };

  // ---------- Canvas ----------
  const cv = $('cv'), ctx = cv.getContext('2d');
  let scale = 1, dpr = 1, offX = 0, offY = 0;
  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 3);
    const w = innerWidth, h = innerHeight;
    scale = Math.min(w / E.W, h / E.H);
    cv.style.width = E.W * scale + 'px'; cv.style.height = E.H * scale + 'px';
    cv.width = Math.round(E.W * scale * dpr); cv.height = Math.round(E.H * scale * dpr);
    const r = cv.getBoundingClientRect(); offX = r.left; offY = r.top;
    makeSprites(); wake();
  }

  // Kugel-Sprites vorrendern (Akku sparen)
  const COLS = [['#fffbe0', '#ffd02a', '#a86d00'], ['#fff3b0', '#ff5a1f', '#8a1000'], ['#d8f3ff', '#3a9bff', '#1440a0'], ['#e4e4e4', '#8a8a8a', '#4a4a4a']];
  let spr = [];
  function makeSprites() {
    spr = COLS.map((c, t) => {
      const pad = t === 1 ? 6 : 1, sz = Math.ceil((E.R + pad) * 2 * scale * dpr), o = document.createElement('canvas');
      o.width = o.height = sz; const g = o.getContext('2d'), m = sz / 2, r = E.R * scale * dpr;
      if (t === 1) { const gl = g.createRadialGradient(m, m, r * 0.6, m, m, m); gl.addColorStop(0, 'rgba(255,90,20,.55)'); gl.addColorStop(1, 'rgba(255,90,20,0)'); g.fillStyle = gl; g.fillRect(0, 0, sz, sz); }
      const gr = g.createRadialGradient(m - r * 0.35, m - r * 0.4, r * 0.1, m, m, r);
      gr.addColorStop(0, c[0]); gr.addColorStop(0.55, c[1]); gr.addColorStop(1, c[2]);
      g.fillStyle = gr; g.beginPath(); g.arc(m, m, r * 0.97, 0, 7); g.fill();
      if (S.cb) { // Symbole für Farbenblinde
        g.strokeStyle = 'rgba(0,0,0,.65)'; g.fillStyle = 'rgba(0,0,0,.65)'; g.lineWidth = r * 0.22; g.beginPath();
        if (t === 0) { g.arc(m, m, r * 0.32, 0, 7); g.fill(); }
        if (t === 1) { g.moveTo(m - r * .45, m - r * .45); g.lineTo(m + r * .45, m + r * .45); g.moveTo(m + r * .45, m - r * .45); g.lineTo(m - r * .45, m + r * .45); g.stroke(); }
        if (t === 2) { g.strokeStyle = 'rgba(255,255,255,.9)'; g.arc(m, m, r * 0.42, 0, 7); g.stroke(); }
        if (t === 3) { g.moveTo(m - r * .5, m); g.lineTo(m + r * .5, m); g.stroke(); }
      }
      return o;
    });
  }

  // ---------- Spielzustand ----------
  let s = null, lvIdx = 0, pulled = [], hintPin = -1, calm = 0, done = false, lastPull = 0, parts = [], lastCup = 0, running = false, acc = 0, lastT = 0, tut = '';
  const W = () => (s.desc.best || s.totalGold);

  function load(i) {
    lvIdx = Math.max(0, Math.min(i, LV.length - 1)); S.cur = lvIdx; save();
    s = E.build(LV[lvIdx]); E.settle(s, 120); s.events.length = 0;
    pulled = []; hintPin = -1; calm = 0; done = false; parts = []; lastCup = 0; lastPull = performance.now();
    $('lvl').textContent = T('level') + ' ' + (lvIdx + 1);
    $('barU').style.left = (100 * s.goal / W()) + '%';
    $('finish').style.display = 'none';
    tut = lvIdx === 0 ? T('tut1') : lvIdx === 1 ? T('tut2') : lvIdx === 2 ? T('tut3') : '';
    hud(); show(null); wake();
  }

  function hud() {
    const c = E.cupGold(s);
    $('cnt').textContent = c + ' / ' + s.goal;
    $('barI').style.width = Math.min(100, 100 * c / W()) + '%';
    $('hintN').textContent = S.plus ? '∞' : S.hints;
  }

  function pullPin(i) {
    if (done || !s.pins[i].on) return;
    E.pull(s, i); s.pins[i].t0 = performance.now(); pulled.push(i);
    if (hintPin === i) hintPin = -1; calm = 0; lastPull = performance.now(); tut = '';
    $('finish').style.display = 'none';
    sfx.pin(); vibe(12); wake();
  }

  function check() {
    if (done) return;
    if (E.lavaInCup(s)) return end(false, 'lose_lava');
    if (E.moving(s) <= 2) calm++; else calm = 0;
    const settled = calm > 25 || performance.now() - lastPull > 7000;
    if (!settled) return;
    const cg = E.cupGold(s), alive = E.goldAlive(s), act = s.pins.some(p => p.on);
    if (cg >= s.goal && (alive - cg === 0 || !act || cg >= W() * 0.95)) return end(true);
    if (cg >= s.goal) { $('finish').style.display = 'block'; return; }
    if (alive < s.goal) return end(false, 'lose_gold');
    if (!act) return end(false, 'lose_stuck');
  }

  function end(win, why) {
    done = true; $('finish').style.display = 'none';
    setTimeout(() => {
      if (win) {
        const c = E.cupGold(s), b = W(), st = c >= b * 0.95 ? 3 : c >= (s.goal + b) / 2 ? 2 : 1;
        const first = S.stars[lvIdx] === undefined;
        S.stars[lvIdx] = Math.max(S.stars[lvIdx] || 0, st);
        S.unlocked = Math.max(S.unlocked, lvIdx + 1);
        if (first && (lvIdx + 1) % 5 === 0) S.hints++;
        delete S.fails[lvIdx]; save();
        $('winStars').innerHTML = [1, 2, 3].map(k => '<span class="' + (k <= st ? '' : 'off') + '">★</span>').join('');
        $('winTxt').textContent = T('winTxt')(c, b) + (lvIdx + 1 >= LV.length ? ' – ' + T('allDone') : '');
        $('bReplay').style.display = st < 3 ? '' : 'none';
        sfx.win(); vibe([20, 40, 20]); show('sWin');
      } else {
        S.fails[lvIdx] = (S.fails[lvIdx] || 0) + 1; save();
        $('loseH').textContent = T(why); $('loseTxt').textContent = T('loseTxt');
        $('bSkip').style.display = S.fails[lvIdx] >= 2 && lvIdx + 1 < LV.length ? '' : 'none';
        sfx.lose(); vibe(60); show('sLose');
      }
    }, win ? 500 : 700);
  }

  function useHint() {
    if (!S.plus && S.hints <= 0) { toast(T('noHint')); show('sShop'); return; }
    const sol = s.desc.sol || [];
    const ok = pulled.every((p, k) => sol[k] === p);
    if (!S.plus) S.hints--; save();
    if (!ok || pulled.length >= sol.length) { toast(T('hintRestart')); load(lvIdx); }
    hintPin = sol[pulled.length]; hud(); wake();
  }

  // ---------- Partikel ----------
  function events() {
    let steam = 0;
    for (const e of s.events) {
      if (parts.length > 260) break;
      if (e.k === 'steam') { steam++; for (let k = 0; k < 2; k++) parts.push({ x: e.x, y: e.y, vx: (Math.random() - .5) * 30, vy: -30 - Math.random() * 40, l: 1, c: '230,240,255', r: 4 + Math.random() * 4 }); }
      else { parts.push({ x: e.x, y: e.y, vx: (Math.random() - .5) * 20, vy: -40, l: 1, c: '60,40,40', r: 5 }); parts.push({ x: e.x, y: e.y, vx: (Math.random() - .5) * 60, vy: -60, l: .6, c: '255,160,40', r: 2 }); }
    }
    if (steam) sfx.steam();
    s.events.length = 0;
    const c = E.cupGold(s);
    if (c > lastCup) { for (let k = 0; k < Math.min(4, c - lastCup); k++) { parts.push({ x: 110 + Math.random() * 140, y: 548, vx: (Math.random() - .5) * 40, vy: -50 - Math.random() * 50, l: .8, c: '255,230,120', r: 2 }); } sfx.coin(); }
    if (c !== lastCup) { lastCup = c; hud(); }
  }

  // ---------- Zeichnen ----------
  function render(now) {
    ctx.setTransform(scale * dpr, 0, 0, scale * dpr, 0, 0);
    ctx.clearRect(0, 0, E.W, E.H);
    // Kammern
    for (const c of s.cells) { ctx.fillStyle = 'rgba(255,255,255,.035)'; ctx.fillRect(c.x0, c.y0, c.x1 - c.x0, c.y1 - c.y0); }
    // Truhe (Rückwand + Deckel)
    ctx.fillStyle = '#3b2210'; ctx.beginPath(); ctx.moveTo(92, 548); ctx.lineTo(268, 548); ctx.lineTo(282, 495); ctx.lineTo(78, 495); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = '#e0a400'; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#4a2a12'; ctx.fillRect(95, 545, 170, 72);
    ctx.fillStyle = 'rgba(0,0,0,.25)'; for (let y = 560; y < 615; y += 14) ctx.fillRect(95, y, 170, 2);
    // Wände
    ctx.lineCap = 'round';
    for (const w of s.walls) { line(w, 7, 'rgba(150,170,255,.35)'); line(w, 3, 'rgba(220,230,255,.55)'); }
    // Truhen-Kanten
    ctx.strokeStyle = '#e0a400'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(95, 545); ctx.lineTo(95, 617); ctx.lineTo(265, 617); ctx.lineTo(265, 545); ctx.stroke();
    // Kugeln
    const k = 1 / (scale * dpr);
    for (const b of s.balls) {
      if (!b.a) continue; const im = spr[b.t], sz = im.width * k;
      ctx.drawImage(im, b.x - sz / 2, b.y - sz / 2, sz, sz);
    }
    // Pins
    for (let i = 0; i < s.pins.length; i++) {
      const p = s.pins[i]; let off = 0;
      if (!p.on) { off = Math.min(1, (now - (p.t0 || 0)) / 350); if (off >= 1) continue; off = off * off * 420; }
      const q = p.s, dx = p.dir[0] * off, dy = p.dir[1] * off;
      const horiz = p.dir[1] === 0, fx = horiz ? (p.dir[0] < 0 ? q[2] : q[0]) : q[0], fy = horiz ? q[1] : q[3];
      const glow = i === hintPin ? 0.5 + 0.5 * Math.sin(now / 150) : 0;
      if (glow) { ctx.strokeStyle = 'rgba(255,230,90,' + (0.35 + glow * 0.5) + ')'; ctx.lineWidth = 16; seg2(fx + dx, fy + dy, p.hx + dx, p.hy + dy); }
      ctx.strokeStyle = '#6d7488'; ctx.lineWidth = 9; seg2(fx + dx, fy + dy, p.hx + dx, p.hy + dy);
      ctx.strokeStyle = '#dfe5f2'; ctx.lineWidth = 4; seg2(fx + dx, fy + dy, p.hx + dx, p.hy + dy);
      ctx.beginPath(); ctx.arc(p.hx + dx, p.hy + dy, 9, 0, 7); ctx.lineWidth = 5; ctx.strokeStyle = glow ? '#ffd75e' : '#c9d0e0'; ctx.stroke();
    }
    // Partikel
    for (const q of parts) { ctx.fillStyle = 'rgba(' + q.c + ',' + Math.max(0, q.l * 0.8) + ')'; ctx.beginPath(); ctx.arc(q.x, q.y, q.r, 0, 7); ctx.fill(); }
    if (tut) { ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.font = '600 14px system-ui'; ctx.textAlign = 'center'; wrapText(tut, 180, 425, 300, 18); }
  }
  function line(w, lw, c) { ctx.strokeStyle = c; ctx.lineWidth = lw; seg2(w[0], w[1], w[2], w[3]); }
  function seg2(a, b, c, d) { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); }
  function wrapText(t, x, y, mw, lh) { const ws = t.split(' '); let l = ''; for (const w of ws) { if (ctx.measureText(l + w).width > mw) { ctx.fillText(l, x, y); l = ''; y += lh; } l += w + ' '; } ctx.fillText(l, x, y); }

  // ---------- Loop (schläft, wenn nichts passiert -> Akku) ----------
  function wake() { if (!running && s) { running = true; lastT = performance.now(); requestAnimationFrame(loop); } }
  function loop(now) {
    const dt = Math.min(0.1, (now - lastT) / 1000); lastT = now; acc += dt;
    let n = 0;
    while (acc >= 1 / 60 && n < 6) { E.step(s); events(); check(); acc -= 1 / 60; n++; }
    for (const q of parts) { q.x += q.vx * dt; q.y += q.vy * dt; q.l -= dt * 1.2; }
    parts = parts.filter(q => q.l > 0);
    render(now);
    const anim = s.pins.some(p => !p.on && now - (p.t0 || 0) < 400);
    const busy = !(calm > 25) || parts.length || anim || hintPin >= 0 || tut;
    if (busy && document.visibilityState !== 'hidden') requestAnimationFrame(loop); else running = false;
  }

  // ---------- Eingabe ----------
  cv.addEventListener('pointerdown', ev => {
    if (!s || done) return;
    const r = cv.getBoundingClientRect(), x = (ev.clientX - r.left) / scale, y = (ev.clientY - r.top) / scale;
    let bi = -1, bd = 24;
    s.pins.forEach((p, i) => {
      if (!p.on) return; const q = p.s;
      const t = Math.max(0, Math.min(1, ((x - q[0]) * q[5] + (y - q[1]) * q[6]) / q[7]));
      let d = Math.hypot(x - (q[0] + q[5] * t), y - (q[1] + q[6] * t));
      d = Math.min(d, Math.hypot(x - p.hx, y - p.hy) - 6);
      if (d < bd) { bd = d; bi = i; }
    });
    if (bi >= 0) pullPin(bi);
  });

  // ---------- Screens ----------
  function show(id) { document.querySelectorAll('.screen').forEach(e => e.classList.toggle('on', e.id === id)); }
  let tt; function toast(m) { const t = $('toast'); t.textContent = m; t.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('on'), 2600); }
  function grid() {
    const g = $('grid'); g.innerHTML = '';
    LV.forEach((_, i) => {
      const b = document.createElement('button'), st = S.stars[i], lock = (i > S.unlocked) || (i >= FREE && !S.plus);
      b.className = 'lv' + (lock ? ' lock' : '') + (i === S.cur ? ' cur' : '');
      b.innerHTML = (lock && i >= FREE && !S.plus ? '🔒' : (i + 1)) + '<small>' + (st ? '★'.repeat(st) : '') + '</small>';
      b.onclick = () => { if (i >= FREE && !S.plus) { toast(T('locked')); show('sShop'); return; } if (i > S.unlocked) return; load(i); };
      g.appendChild(b);
    });
    show('sLevels');
  }
  function go(i) { if (i >= FREE && !S.plus) { toast(T('locked')); show('sShop'); return; } load(i); }

  $('bPlay').onclick = () => go(Math.min(S.unlocked, LV.length - 1));
  $('bLevels').onclick = grid;
  $('bShop').onclick = () => show('sShop');
  $('bSet').onclick = () => show('sSet');
  $('bMenu').onclick = () => show('sTitle');
  $('bRestart').onclick = () => load(lvIdx);
  $('bHint').onclick = useHint;
  $('bLoseHint').onclick = () => { load(lvIdx); useHint(); };
  $('bRetry').onclick = () => load(lvIdx);
  $('bNext').onclick = () => go(lvIdx + 1 < LV.length ? lvIdx + 1 : lvIdx);
  $('bReplay').onclick = () => load(lvIdx);
  $('bSkip').onclick = () => { S.unlocked = Math.max(S.unlocked, lvIdx + 1); save(); toast(T('skipped')); go(lvIdx + 1); };
  $('finish').onclick = () => end(true);
  document.querySelectorAll('[data-back]').forEach(b => b.onclick = () => show(s && !done ? null : 'sTitle'));
  // Monetarisierung: im Web nur Demo – in der App via StoreKit/RevenueCat bzw. AdMob Rewarded (siehe README)
  $('bBuy').onclick = () => { if (S.plus) return; window.GF_STORE ? window.GF_STORE.buy().then(ok => { if (ok) { S.plus = true; save(); applyText(); hud(); } }) : (toast(T('demo')), S.plus = true, save(), applyText(), hud()); };
  $('bRestore').onclick = () => { window.GF_STORE ? window.GF_STORE.restore().then(ok => { if (ok) { S.plus = true; save(); applyText(); } }) : toast(T('demo')); };
  $('bAdHint').onclick = () => { const give = () => { S.hints += 2; save(); hud(); toast('+2 💡'); }; window.GF_ADS ? window.GF_ADS.rewarded().then(ok => ok && give()) : (toast(T('demo')), give()); };
  const opt = (id, k, f) => { const el = $(id); el.checked = S[k]; el.onchange = () => { S[k] = el.checked; save(); f && f(); }; };
  opt('oSound', 'sound'); opt('oVibe', 'vibe'); opt('oCb', 'cb', makeSprites); opt('oEn', 'en', () => { applyText(); if (s) load(lvIdx), show('sSet'); });
  let resetArm = 0;
  $('bReset').onclick = () => { if (Date.now() - resetArm < 3000) { try { localStorage.removeItem(KEY); } catch (e) { } location.reload(); } else { resetArm = Date.now(); toast(T('resetQ')); } };
  document.addEventListener('visibilitychange', wake);
  addEventListener('resize', resize);

  applyText(); resize(); load(Math.min(S.cur, LV.length - 1)); show('sTitle');
})();
