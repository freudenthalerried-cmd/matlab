// @ts-check
import express from 'express';
import Anthropic from '@anthropic-ai/sdk';
import { hashPw, checkPw, setSession, requireUser, rateLimit } from './src/auth.js';
import { createUser, getUserByEmail, getUser, kontingent, buche, logSolve, setPlan, addCredits, kennzahlen } from './src/db.js';
import { loese, SolverFehler, DEMO } from './src/solver.js';
import { checkout, portal, webhook, stripe } from './src/billing.js';
import { PLANS, CREDIT_PACKS } from './src/plans.js';
import { SCHULSTUFEN } from './src/lehrplan.js';

const app = express();
app.set('trust proxy', 1);
app.disable('x-powered-by');

// Stripe braucht den Roh-Body – vor express.json() registrieren.
app.post('/api/stripe/webhook', express.raw({ type: 'application/json' }), webhook);
app.use(express.json({ limit: '8mb' }));
app.use(express.static('public', { extensions: ['html'] }));

/** @param {any} req */
const userOf = (req) => /** @type {import('./src/db.js').User} */ (req.user);

app.get('/api/config', (_req, res) => res.json({ plans: PLANS, packs: CREDIT_PACKS, stufen: SCHULSTUFEN, demo: DEMO, zahlungAktiv: !!stripe }));

app.post('/api/register', rateLimit(10, 60_000), (req, res) => {
  const { email, passwort, einwilligung } = req.body ?? {};
  const mail = String(email ?? '').trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail)) return res.status(400).json({ fehler: 'Bitte gültige E-Mail angeben.' });
  if (String(passwort ?? '').length < 8) return res.status(400).json({ fehler: 'Passwort: mindestens 8 Zeichen.' });
  // DSGVO Art. 8 / § 4 DSG: unter 14 Jahren nur mit Zustimmung der Eltern.
  if (!['ab14', 'eltern'].includes(einwilligung)) return res.status(400).json({ fehler: 'Bitte Alter bzw. Zustimmung der Eltern bestätigen.' });
  if (getUserByEmail(mail)) return res.status(409).json({ fehler: 'E-Mail ist bereits registriert.' });
  const id = createUser(mail, hashPw(String(passwort)), einwilligung);
  setSession(res, id);
  res.json({ ok: true });
});

app.post('/api/login', rateLimit(10, 60_000), (req, res) => {
  const u = getUserByEmail(String(req.body?.email ?? '').trim().toLowerCase());
  if (!u || !checkPw(String(req.body?.passwort ?? ''), u.pw_hash)) return res.status(401).json({ fehler: 'E-Mail oder Passwort falsch.' });
  setSession(res, u.id);
  res.json({ ok: true });
});

app.post('/api/logout', (_req, res) => { res.clearCookie('sid', { path: '/' }); res.json({ ok: true }); });

app.get('/api/me', requireUser, (req, res) => {
  const u = userOf(req);
  res.json({ email: u.email, ...kontingent(u) });
});

const BILDTYPEN = ['image/jpeg', 'image/png', 'image/webp', 'image/gif'];

app.post('/api/loesen', requireUser, rateLimit(20, 60_000), async (req, res) => {
  const u = userOf(req);
  const { bild, mediaType, hinweis, stufe, tier } = req.body ?? {};
  if (typeof bild !== 'string' || bild.length < 100 || !BILDTYPEN.includes(mediaType)) {
    return res.status(400).json({ fehler: 'Bitte ein Foto (JPG/PNG/WebP) hochladen.' });
  }
  const k = kontingent(u);
  try {
    const r = await loese(
      { bild: bild.replace(/^data:[^,]+,/, ''), mediaType, hinweis: typeof hinweis === 'string' ? hinweis : '', stufe: typeof stufe === 'string' ? stufe : '' },
      { wunsch: tier === 'profi' ? 'profi' : 'basis', basisErlaubt: k.basisRest > 0, profiErlaubt: k.profiRest > 0 },
    );
    buche(u, r.tier);
    logSolve(u.id, { tier: r.tier, model: r.model, fach: r.loesung.fach, stufe: r.loesung.stufe,
      tokensIn: r.usage?.input_tokens ?? 0, tokensOut: r.usage?.output_tokens ?? 0, kostenUsd: r.kostenUsd });
    res.json({ loesung: r.loesung, tier: r.tier, eskaliert: r.eskaliert, profiEmpfohlen: r.profiEmpfohlen, kontingent: kontingent(getUser(u.id) ?? u) });
  } catch (e) {
    if (e instanceof SolverFehler) {
      const code = e.message.startsWith('KONTINGENT') ? 402 : 422;
      const text = e.message === 'KONTINGENT_BASIS' ? 'Tageskontingent aufgebraucht. Mit Plus bekommst du 40 Lösungen pro Tag.'
        : e.message === 'KONTINGENT_PROFI' ? 'Keine Profi-Lösungen mehr. Hol dir Plus oder ein 10er-Paket.' : e.message;
      return res.status(code).json({ fehler: text, upgrade: code === 402 });
    }
    if (e instanceof Anthropic.RateLimitError || e instanceof Anthropic.InternalServerError) {
      return res.status(503).json({ fehler: 'Gerade viel los – bitte in einer Minute nochmal.' });
    }
    if (e instanceof Anthropic.BadRequestError) return res.status(400).json({ fehler: 'Das Bild konnte nicht verarbeitet werden.' });
    console.error('Lösen fehlgeschlagen:', e);
    res.status(500).json({ fehler: 'Unerwarteter Fehler. Bitte nochmal versuchen.' });
  }
});

app.post('/api/checkout', requireUser, async (req, res) => {
  const u = userOf(req);
  const produkt = String(req.body?.produkt ?? '');
  try {
    const url = await checkout(u, produkt);
    if (url) return res.json({ url });
    // Ohne Stripe-Key: im Demo-Modus sofort freischalten, damit der Ablauf testbar ist.
    if (!DEMO) return res.status(503).json({ fehler: 'Zahlung derzeit nicht verfügbar.' });
    if (produkt in CREDIT_PACKS) addCredits(u.id, 10); else setPlan(u.id, produkt, null);
    res.json({ url: '/app.html?bezahlt=1' });
  } catch (e) {
    res.status(400).json({ fehler: e instanceof Error ? e.message : 'Fehler' });
  }
});

app.post('/api/portal', requireUser, async (req, res) => {
  const url = await portal(userOf(req));
  url ? res.json({ url }) : res.status(400).json({ fehler: 'Kein aktives Abo.' });
});

// Chef-Dashboard (Kennzahlen, Kosten/Marge). Schutz über ADMIN_TOKEN.
app.get('/api/admin/kennzahlen', (req, res) => {
  if (!process.env.ADMIN_TOKEN || req.headers.authorization !== `Bearer ${process.env.ADMIN_TOKEN}`) return res.status(403).end();
  res.json(kennzahlen());
});

const port = Number(process.env.PORT || 3000);
app.listen(port, () => console.log(`Lernblick läuft auf http://localhost:${port}${DEMO ? ' (DEMO-Modus, keine KI-Kosten)' : ''}`));
