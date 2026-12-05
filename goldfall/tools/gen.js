// Level-Generator: Zufallslayouts -> Löser -> nur lösbare, nicht-triviale Level behalten
// node tools/gen.js <seed> <anzahl> <out.json>
const { finalize } = require('./solve.js');
const fs = require('fs');
let seed = +process.argv[2] || 1;
const want = +process.argv[3] || 10, out = process.argv[4] || 'levels.part.json';
const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const pick = (a) => a[(rnd() * a.length) | 0];

function randDesc() {
  const c = rnd() < 0.45 ? 2 : 3, n = 2 * c;
  const cells = [];
  for (let i = 0; i < n; i++) {
    const t = pick(['g', 'g', 'g', 'l', 'l', 'w', 'w', '.', '.']);
    cells.push(t === '.' ? '..' : t + (2 + ((rnd() * (c === 2 ? 2 : 3)) | 0)));
  }
  let floors = '', gates = '';
  for (let i = 0; i < n; i++) floors += (i >= c && rnd() < 0.2) ? 'w' : 'p';
  for (let i = 0; i < 2 * (c - 1); i++) gates += rnd() < 0.35 ? 'p' : 'w';
  return { c, cells, floors, gates };
}

function ok(d) {
  const s = d.cells.join('');
  if (!s.includes('g') || !(s.includes('l'))) return false;
  const pins = (d.floors + d.gates).split('').filter(x => x === 'p').length;
  if (pins < 3 || pins > 6) return false;
  // Kammer mit Wandboden ohne Tor = toter Behälter, nur ok wenn leer
  return true;
}

const res = [];
let tries = 0;
while (res.length < want && tries < want * 60) {
  tries++;
  const d = randDesc(); if (!ok(d)) continue;
  const f = finalize(d, { maxNodes: 2500 });
  if (!f) continue;
  const r = f._r; delete f._r;
  if (f.best < 8 || f.best < r.totalGold * 0.45 || f.sol.length < 2) continue;
  if (f.diff < 0.5 || f.diff === 1) continue;
  Object.assign(d, f); d.robust = 1;
  res.push(d);
  console.log(res.length, JSON.stringify(d), r.ms + 'ms');
  fs.writeFileSync(out, JSON.stringify(res));
}
