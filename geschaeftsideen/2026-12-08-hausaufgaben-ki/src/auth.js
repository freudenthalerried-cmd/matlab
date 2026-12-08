// @ts-check
import { scryptSync, randomBytes, timingSafeEqual, createHmac } from 'node:crypto';
import { getUser } from './db.js';

const SECRET = process.env.SESSION_SECRET || (() => {
  if (process.env.NODE_ENV === 'production') throw new Error('SESSION_SECRET fehlt');
  return 'dev-secret-nicht-in-produktion';
})();

/** @param {string} pw */
export function hashPw(pw) {
  const salt = randomBytes(16).toString('hex');
  return `${salt}:${scryptSync(pw, salt, 64).toString('hex')}`;
}
/** @param {string} pw @param {string} stored */
export function checkPw(pw, stored) {
  const [salt, hash] = stored.split(':');
  const a = Buffer.from(hash, 'hex');
  const b = scryptSync(pw, salt, 64);
  return a.length === b.length && timingSafeEqual(a, b);
}

const sign = (/** @type {string} */ v) => createHmac('sha256', SECRET).update(v).digest('base64url');

/** @param {import('express').Response} res @param {number} uid */
export function setSession(res, uid) {
  const exp = Date.now() + 30 * 864e5;
  const v = `${uid}.${exp}`;
  res.cookie('sid', `${v}.${sign(v)}`, {
    httpOnly: true, sameSite: 'lax', secure: process.env.NODE_ENV === 'production', maxAge: 30 * 864e5, path: '/',
  });
}

/** @param {import('express').Request} req */
function readSession(req) {
  const raw = (req.headers.cookie || '').split(/;\s*/).find((c) => c.startsWith('sid='))?.slice(4);
  if (!raw) return null;
  const [uid, exp, sig] = decodeURIComponent(raw).split('.');
  const v = `${uid}.${exp}`;
  const expected = sign(v);
  if (!sig || sig.length !== expected.length || !timingSafeEqual(Buffer.from(sig), Buffer.from(expected))) return null;
  if (Number(exp) < Date.now()) return null;
  return getUser(Number(uid)) ?? null;
}

/** @type {import('express').RequestHandler} */
export function requireUser(req, res, next) {
  const user = readSession(req);
  if (!user) return res.status(401).json({ fehler: 'Bitte zuerst anmelden.' });
  /** @type {any} */ (req).user = user;
  next();
}

// Einfaches In-Memory-Rate-Limit (pro IP). Für mehrere Server-Instanzen durch Redis ersetzen.
/** @param {number} max @param {number} fensterMs */
export function rateLimit(max, fensterMs) {
  /** @type {Map<string,{n:number,t:number}>} */
  const hits = new Map();
  /** @type {import('express').RequestHandler} */
  return (req, res, next) => {
    const key = req.ip || 'x';
    const now = Date.now();
    const h = hits.get(key);
    if (!h || now - h.t > fensterMs) hits.set(key, { n: 1, t: now });
    else if (++h.n > max) return res.status(429).json({ fehler: 'Zu viele Anfragen, bitte kurz warten.' });
    next();
  };
}
