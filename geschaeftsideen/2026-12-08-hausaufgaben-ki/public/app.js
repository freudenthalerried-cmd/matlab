const $ = (id) => document.getElementById(id);
const api = async (url, body) => {
  const r = await fetch(url, { method: body ? 'POST' : 'GET', headers: { 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(data.fehler || 'Fehler'), { data, status: r.status });
  return data;
};
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const tex = (el) => window.renderMathInElement?.(el, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });

let modus = 'lernen', tier = 'basis', bild = null, registrieren = true, cfg = {};
const params = new URLSearchParams(location.search);

async function start() {
  cfg = await api('/api/config');
  $('demoBanner').hidden = !cfg.demo;
  for (const s of cfg.stufen) $('stufe').add(new Option(s.label, s.id));
  try { zeigeQuota(await api('/api/me')); zeigeApp(); } catch { $('authBox').hidden = false; }
}

function zeigeApp() {
  $('authBox').hidden = true; $('appBox').hidden = false; $('nav').hidden = false;
  if (params.get('bezahlt')) meldung('hinweis', '🎉 Danke! Dein Kontingent wurde aufgeladen.');
  const kauf = params.get('kauf'); if (kauf) kaufe(kauf);
}
function zeigeQuota(k) {
  $('quota').textContent = `${k.planName} · ${k.basisRest} Basis heute · ${k.profiRest} Profi`;
}
function meldung(cls, html) { $('out').innerHTML = `<div class="${cls}">${html}</div>`; }

// --- Anmeldung ---
const setTab = (reg) => { registrieren = reg; $('tabReg').classList.toggle('on', reg); $('tabLogin').classList.toggle('on', !reg); $('regExtra').hidden = !reg; $('authBtn').textContent = reg ? 'Kostenlos registrieren' : 'Anmelden'; };
$('tabReg').onclick = () => setTab(true); $('tabLogin').onclick = () => setTab(false);
$('authForm').onsubmit = async (e) => {
  e.preventDefault(); $('authErr').innerHTML = '';
  const f = Object.fromEntries(new FormData(e.target));
  try { await api(registrieren ? '/api/register' : '/api/login', f); zeigeQuota(await api('/api/me')); zeigeApp(); }
  catch (err) { $('authErr').innerHTML = `<div class="err">${esc(err.message)}</div>`; }
};
$('logout').onclick = async (e) => { e.preventDefault(); await api('/api/logout', {}); location.href = '/'; };
$('upgradeLink').onclick = (e) => { e.preventDefault(); upgradeBox(); };

// --- Foto: im Browser verkleinern (spart Upload-Zeit und KI-Kosten) ---
$('file').onchange = async () => {
  const file = $('file').files[0]; if (!file) return;
  const img = await createImageBitmap(file);
  const max = 1600, f = Math.min(1, max / Math.max(img.width, img.height));
  const c = Object.assign(document.createElement('canvas'), { width: Math.round(img.width * f), height: Math.round(img.height * f) });
  c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
  const url = c.toDataURL('image/jpeg', 0.85);
  bild = url.split(',')[1];
  Object.assign($('preview'), { src: url, hidden: false }); $('dropText').hidden = true; $('drop').classList.add('has');
  $('go').disabled = false;
};

const toggle = (a, b, on) => { $(a).classList.toggle('on', on); $(b).classList.toggle('on', !on); };
$('mLernen').onclick = () => { modus = 'lernen'; toggle('mLernen', 'mLoesung', true); };
$('mLoesung').onclick = () => { modus = 'loesung'; toggle('mLernen', 'mLoesung', false); };
$('tBasis').onclick = () => { tier = 'basis'; toggle('tBasis', 'tProfi', true); };
$('tProfi').onclick = () => { tier = 'profi'; toggle('tBasis', 'tProfi', false); };

$('go').onclick = async () => {
  $('go').disabled = true; $('go').innerHTML = '<span class="spinner"></span>Lernblick denkt nach …'; $('out').innerHTML = '';
  try {
    const r = await api('/api/loesen', { bild, mediaType: 'image/jpeg', stufe: $('stufe').value, hinweis: $('hinweis').value, tier });
    zeigeQuota(r.kontingent); render(r);
  } catch (err) {
    meldung('err', esc(err.message));
    if (err.data?.upgrade) upgradeBox(true);
  } finally { $('go').disabled = false; $('go').textContent = 'Aufgabe lösen'; }
};

function render({ loesung: l, tier: t, eskaliert, profiEmpfohlen }) {
  if (!l.erkannt) return meldung('hinweis', esc(l.ergebnis || 'Auf dem Foto wurde keine Aufgabe erkannt.'));
  const lernen = modus === 'lernen';
  const stufe = cfg.stufen.find((s) => s.id === l.stufe)?.label ?? '';
  let h = `<div class="res card" style="margin-top:16px">
    <span class="badge">${esc(l.fach)} · ${esc(l.thema)}</span> <span class="badge">${esc(stufe)}</span> <span class="badge">${t === 'profi' ? 'Profi-KI' : 'Basis-KI'}</span>
    <p><b>Aufgabe:</b> ${esc(l.aufgabe)}</p>`;
  if (eskaliert) h += `<div class="hinweis">Die Aufgabe war anspruchsvoll – die Profi-KI hat übernommen.</div>`;
  if (lernen && l.tipps.length) h += `<h3>💡 Tipps – versuch es zuerst selbst</h3>` + l.tipps.map((x, i) => `<div class="step">${i + 1}. ${esc(x)}</div>`).join('');
  h += `<div id="lsg" class="${lernen ? 'hidden' : ''}"><h3>Lösungsweg</h3>` +
    l.schritte.map((s, i) => `<div class="step"><b>${i + 1}. ${esc(s.titel)}</b><br>${esc(s.erklaerung)}</div>`).join('') +
    `<div class="ergebnis"><b>Ergebnis:</b> ${esc(l.ergebnis)}</div>` +
    (l.probe ? `<p><b>Probe:</b> ${esc(l.probe)}</p>` : '') +
    `<p>📌 <b>Merksatz:</b> ${esc(l.merksatz)}</p></div>`;
  if (lernen) h += `<button class="btn alt" id="zeigLsg">Lösungsweg anzeigen</button>`;
  if (l.sicherheit !== 'hoch') h += `<div class="hinweis">Sicherheit: ${esc(l.sicherheit)}. Bitte das Ergebnis mit der Probe kontrollieren.</div>`;
  if (profiEmpfohlen) h += `<div class="hinweis">Die Basis-KI ist sich hier unsicher. <a href="#" id="profiUpsell">Mit der Profi-KI nochmal lösen →</a></div>`;
  $('out').innerHTML = h + '</div>';
  tex($('out'));
  $('zeigLsg')?.addEventListener('click', (e) => { $('lsg').classList.remove('hidden'); e.target.remove(); });
  $('profiUpsell')?.addEventListener('click', (e) => { e.preventDefault(); $('tProfi').click(); $('go').click(); });
}

function upgradeBox(anhaengen) {
  const p = cfg.plans, k = cfg.packs.credits10;
  const html = `<div class="card" style="margin-top:14px"><h3>Mehr Lösungen</h3><div class="row">
    <button class="btn" data-kauf="plus">Plus · ${p.plus.preis.toFixed(2).replace('.', ',')} €/Monat</button>
    <button class="btn alt" data-kauf="familie">Familie · ${p.familie.preis.toFixed(2).replace('.', ',')} €/Monat</button>
    <button class="btn alt" data-kauf="credits10">${k.name} · ${k.preis.toFixed(2).replace('.', ',')} €</button></div>
    <a href="#" id="portal" class="quota">Abo verwalten / kündigen</a></div>`;
  if (anhaengen) $('out').insertAdjacentHTML('beforeend', html); else $('out').innerHTML = html;
  document.querySelectorAll('[data-kauf]').forEach((b) => (b.onclick = () => kaufe(b.dataset.kauf)));
  $('portal').onclick = async (e) => { e.preventDefault(); try { location.href = (await api('/api/portal', {})).url; } catch (err) { alert(err.message); } };
}

async function kaufe(produkt) {
  try { location.href = (await api('/api/checkout', { produkt })).url; } catch (err) { meldung('err', esc(err.message)); }
}

start();
