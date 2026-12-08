// @ts-check
import { DatabaseSync } from 'node:sqlite';
import { mkdirSync } from 'node:fs';
import { dirname } from 'node:path';
import { planOf } from './plans.js';

const file = process.env.DB_FILE || './data/lernblick.db';
if (file !== ':memory:') mkdirSync(dirname(file), { recursive: true });
export const db = new DatabaseSync(file);

db.exec(`
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT UNIQUE NOT NULL,
  pw_hash TEXT NOT NULL,
  plan TEXT NOT NULL DEFAULT 'free',
  profi_credits INTEGER NOT NULL DEFAULT 0,
  stripe_customer TEXT,
  einwilligung TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS usage (
  user_id INTEGER NOT NULL, day TEXT NOT NULL,
  basis INTEGER NOT NULL DEFAULT 0, profi INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (user_id, day)
);
-- Für Margen-Controlling. Bilder werden NICHT gespeichert (Datenschutz-Verkaufsargument).
CREATE TABLE IF NOT EXISTS solves (
  id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  tier TEXT NOT NULL, model TEXT NOT NULL, fach TEXT, stufe TEXT,
  tokens_in INTEGER, tokens_out INTEGER, kosten_usd REAL
);
`);

const today = () => new Date().toISOString().slice(0, 10);
const month = () => today().slice(0, 7);

/** @typedef {{id:number,email:string,pw_hash:string,plan:string,profi_credits:number,stripe_customer:string|null}} User */

/** @param {number} id @returns {User|undefined} */
export const getUser = (id) => /** @type {any} */ (db.prepare('SELECT * FROM users WHERE id=?').get(id));
/** @param {string} email @returns {User|undefined} */
export const getUserByEmail = (email) => /** @type {any} */ (db.prepare('SELECT * FROM users WHERE email=?').get(email));

/** @param {string} email @param {string} pwHash @param {string} einwilligung */
export function createUser(email, pwHash, einwilligung) {
  const r = db.prepare('INSERT INTO users (email, pw_hash, einwilligung) VALUES (?,?,?)').run(email, pwHash, einwilligung);
  return Number(r.lastInsertRowid);
}

/** @param {User} user */
export function kontingent(user) {
  const p = planOf(user.plan);
  const t = /** @type {any} */ (db.prepare('SELECT basis FROM usage WHERE user_id=? AND day=?').get(user.id, today()));
  const m = /** @type {any} */ (db.prepare("SELECT COALESCE(SUM(profi),0) AS profi FROM usage WHERE user_id=? AND day LIKE ?").get(user.id, month() + '%'));
  const basisRest = Math.max(0, p.basisProTag - (t?.basis ?? 0));
  const profiAboRest = Math.max(0, p.profiProMonat - m.profi);
  return { plan: user.plan, planName: p.name, basisRest, profiRest: profiAboRest + user.profi_credits, profiAboRest, credits: user.profi_credits };
}

/** Bucht einen Verbrauch. Profi zieht zuerst aus dem Abo, dann aus Credits.
 * @param {User} user @param {'basis'|'profi'} tier */
export function buche(user, tier) {
  db.prepare('INSERT INTO usage (user_id, day) VALUES (?,?) ON CONFLICT DO NOTHING').run(user.id, today());
  if (tier === 'basis') {
    db.prepare('UPDATE usage SET basis=basis+1 WHERE user_id=? AND day=?').run(user.id, today());
    return;
  }
  if (kontingent(user).profiAboRest > 0) {
    db.prepare('UPDATE usage SET profi=profi+1 WHERE user_id=? AND day=?').run(user.id, today());
  } else {
    db.prepare('UPDATE users SET profi_credits=MAX(0, profi_credits-1) WHERE id=?').run(user.id);
  }
}

/** @param {number} userId @param {{tier:string,model:string,fach?:string,stufe?:string,tokensIn:number,tokensOut:number,kostenUsd:number}} s */
export function logSolve(userId, s) {
  db.prepare('INSERT INTO solves (user_id,tier,model,fach,stufe,tokens_in,tokens_out,kosten_usd) VALUES (?,?,?,?,?,?,?,?)')
    .run(userId, s.tier, s.model, s.fach ?? null, s.stufe ?? null, s.tokensIn, s.tokensOut, s.kostenUsd);
}

/** @param {number} userId @param {string} plan @param {string|null} customer */
export function setPlan(userId, plan, customer) {
  db.prepare('UPDATE users SET plan=?, stripe_customer=COALESCE(?, stripe_customer) WHERE id=?').run(plan, customer, userId);
}
/** @param {string} customer @param {string} plan */
export function setPlanByCustomer(customer, plan) {
  db.prepare('UPDATE users SET plan=? WHERE stripe_customer=?').run(plan, customer);
}
/** @param {number} userId @param {number} n */
export function addCredits(userId, n) {
  db.prepare('UPDATE users SET profi_credits=profi_credits+? WHERE id=?').run(n, userId);
}

/** Kennzahlen für das Chef-Dashboard. */
export function kennzahlen() {
  return {
    nutzer: /** @type {any} */ (db.prepare('SELECT plan, COUNT(*) n FROM users GROUP BY plan').all()),
    loesungen30Tage: /** @type {any} */ (db.prepare("SELECT tier, COUNT(*) n, ROUND(SUM(kosten_usd),4) kosten_usd FROM solves WHERE created_at > datetime('now','-30 days') GROUP BY tier").all()),
    faecher: /** @type {any} */ (db.prepare("SELECT fach, COUNT(*) n FROM solves GROUP BY fach ORDER BY n DESC LIMIT 10").all()),
  };
}
