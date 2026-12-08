// Löser: probiert alle Pin-Reihenfolgen (DFS), liefert Bestwert, Lösung, Gewinnquote
const E = require('../engine.js');

function solve(desc, opts = {}) {
  const s0 = E.build(desc);
  const paths = []; // {val, seq}
  let best = 0, bestSeq = null, nodes = 0, firstFatal = 0;
  const t0 = Date.now(), maxNodes = opts.maxNodes || 3000;
  function dfs(s, seq, val) {
    const active = s.pins.map((p, i) => p.on ? i : -1).filter(i => i >= 0);
    if (!active.length || nodes > maxNodes) { paths.push({ val, seq }); return; }
    for (const i of active) {
      const s2 = E.clone(s); E.pull(s2, i); nodes++;
      const r = E.settle(s2);
      if (r === 'lose') { if (!seq.length) firstFatal++; paths.push({ val, seq: seq.concat(i), lost: true }); continue; }
      const cg = E.cupGold(s2), v = Math.max(val, cg);
      if (cg > best || (cg === best && bestSeq && seq.length + 1 < bestSeq.length)) { best = cg; bestSeq = seq.concat(i); }
      dfs(s2, seq.concat(i), v);
    }
  }
  E.settle(s0, 120);
  dfs(s0, [], 0);
  return { best, bestSeq, paths, nodes, firstFatal, pins: s0.pins.length, totalGold: s0.totalGold, ms: Date.now() - t0 };
}

function rate(res, goal) {
  const win = res.paths.filter(p => p.val >= goal).length;
  return win / res.paths.length;
}
// Spielt eine Zugfolge mit verschiedenen Wartezeiten nach (Spieler tippen nie exakt gleich schnell)
const VARIANTS = [0, 30, 90, 200, 400];
function robust(desc, seq) {
  return VARIANTS.map(extra => {
    const s = E.build(desc); E.settle(s, 120); let v = 0;
    for (const i of seq) {
      E.pull(s, i);
      let r = E.settle(s);
      for (let f = 0; f < extra && r !== 'lose'; f++) { E.step(s); if (E.lavaInCup(s)) r = 'lose'; }
      if (r === 'lose') break;
      v = Math.max(v, E.cupGold(s));
    }
    return v;
  });
}
// Löst, wählt die robusteste starke Lösung, setzt goal/best/sol – oder null wenn unfair/zu leicht
function finalize(desc, opts = {}) {
  const r = solve(desc, opts);
  if (!r.best) return null;
  const cands = [], seen = new Set();
  for (const p of r.paths.slice().sort((a, b) => b.val - a.val || a.seq.length - b.seq.length)) {
    if (p.val < r.best * 0.7) break;
    const seq = p.lost ? p.seq.slice(0, -1) : p.seq, k = seq.join(',');
    if (seen.has(k) || !seq.length) continue; seen.add(k); cands.push(seq);
    if (cands.length >= 6) break;
  }
  let pick = null;
  for (const seq of cands) {
    const o = robust(desc, seq), mn = Math.min(...o), mx = Math.max(...o);
    if (mn >= mx * 0.8 && (!pick || mn > pick.mn)) pick = { seq, mn, mx };
  }
  if (!pick) return null;
  const d = Object.assign({}, desc);
  d.best = pick.mx; d.goal = Math.max(1, Math.floor(pick.mn * 0.8)); d.sol = pick.seq; d.pins = r.pins;
  d.diff = +(1 - rate(r, d.goal)).toFixed(3);
  d._r = r;
  return d;
}
module.exports = { solve, rate, robust, finalize };

if (require.main === module) {
  const tests = [
    { c: 1, cells: ['g3', '..'], floors: 'pp', gates: '' },
    { c: 2, cells: ['g3', 'l3', '..', '..'], floors: 'pppp', gates: 'ww' },
    { c: 2, cells: ['g3', 'w3', 'l2', '..'], floors: 'pppp', gates: 'wp' },
    { c: 3, cells: ['g3', 'l2', 'w3', 'l2', 'g2', '..'], floors: 'pppppp', gates: 'wwwp' },
  ];
  for (const d of tests) {
    const r = solve(d);
    console.log(JSON.stringify({ best: r.best, of: r.totalGold, seq: r.bestSeq, nodes: r.nodes, ms: r.ms, paths: r.paths.length, winRate60: rate(r, Math.ceil(r.best * 0.8)).toFixed(2), firstFatal: r.firstFatal }));
  }
}
