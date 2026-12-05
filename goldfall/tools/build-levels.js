// Fügt Tutorial-Level + generierte Level zusammen, sortiert nach Schwierigkeit -> levels.js
const fs = require('fs'), path = require('path');
const { finalize, robust } = require('./solve.js');
const tut = [
  { c: 1, cells: ['g3', '..'], floors: 'pp', gates: '' },
  { c: 2, cells: ['g3', 'l3', '..', '..'], floors: 'pppp', gates: 'ww' },
  { c: 2, cells: ['g3', 'w3', 'l2', '..'], floors: 'pppp', gates: 'wp' },
];
for (let k = 0; k < tut.length; k++) {
  const f = finalize(tut[k]); if (!f) throw new Error('Tutorial unfair/unlösbar: ' + JSON.stringify(tut[k]));
  delete f._r; f.diff = 0; tut[k] = f;
}
const dir = path.join(__dirname, 'out'), seen = new Set(), gen = [];
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.json'))) {
  for (const d of JSON.parse(fs.readFileSync(path.join(dir, f)))) {
    const k = JSON.stringify([d.c, d.cells, d.floors, d.gates]);
    if (seen.has(k)) continue; seen.add(k);
    if (!d.robust) { const o = robust(d, d.sol), mn = Math.min(...o), mx = Math.max(...o); if (mn < mx * 0.8) { console.log('verworfen (timing-empfindlich):', o.join('/')); continue; } d.best = mx; d.goal = Math.max(1, Math.floor(mn * 0.8)); d.robust = 1; }
    gen.push(d);
  }
}
const score = d => d.pins * 0.6 + d.diff * 4 + d.sol.length * 0.7 + (d.cells.join('').includes('w') ? 0.5 : 0);
gen.sort((a, b) => score(a) - score(b));
const all = tut.concat(gen);
fs.writeFileSync(path.join(__dirname, '..', 'levels.js'), '// automatisch erzeugt (tools/build-levels.js) – jedes Level vom Löser geprüft\nwindow.LEVELS=' + JSON.stringify(all) + ';\n');
console.log('Level gesamt:', all.length);
