import { test } from 'node:test';
import assert from 'node:assert/strict';

process.env.DB_FILE = ':memory:';
process.env.DEMO_MODE = '1';
const db = await import('../src/db.js');
const { loese, SolverFehler } = await import('../src/solver.js');

const neu = (mail) => db.getUser(db.createUser(mail, 'x:y', 'ab14'));

test('Gratis: 3 Basis pro Tag, keine Profi', () => {
  let u = neu('a@test.at');
  assert.equal(db.kontingent(u).basisRest, 3);
  assert.equal(db.kontingent(u).profiRest, 0);
  for (let i = 0; i < 3; i++) db.buche(u, 'basis');
  assert.equal(db.kontingent(u).basisRest, 0);
});

test('Profi zieht zuerst Abo, dann Credits', () => {
  const id = db.createUser('b@test.at', 'x:y', 'ab14');
  db.setPlan(id, 'plus', null);
  db.addCredits(id, 2);
  let u = db.getUser(id);
  assert.equal(db.kontingent(u).profiRest, 17);
  for (let i = 0; i < 15; i++) db.buche(db.getUser(id), 'profi');
  assert.equal(db.getUser(id).profi_credits, 2);
  db.buche(db.getUser(id), 'profi');
  assert.equal(db.getUser(id).profi_credits, 1);
  assert.equal(db.kontingent(db.getUser(id)).profiRest, 1);
});

test('Router: ohne Kontingent wird abgelehnt', async () => {
  const input = { bild: 'x'.repeat(200), mediaType: 'image/jpeg' };
  await assert.rejects(loese(input, { wunsch: 'basis', basisErlaubt: false, profiErlaubt: false }), SolverFehler);
  await assert.rejects(loese(input, { wunsch: 'profi', basisErlaubt: true, profiErlaubt: false }), SolverFehler);
  const r = await loese(input, { wunsch: 'basis', basisErlaubt: true, profiErlaubt: false });
  assert.equal(r.tier, 'basis');
  assert.equal(r.loesung.ergebnis, '$x = 5$');
});
