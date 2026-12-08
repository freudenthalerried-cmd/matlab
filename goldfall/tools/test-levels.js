// Regressionstest: jede gespeicherte Lösung muss mit allen Timing-Varianten das Ziel erreichen
global.window = {}; eval(require('fs').readFileSync(__dirname + '/../levels.js', 'utf8'));
const { robust } = require('./solve.js');
let bad = 0;
window.LEVELS.forEach((d, i) => { const o = robust(d, d.sol); const ok = Math.min(...o) >= d.goal; if (!ok) bad++; console.log((ok ? 'OK  ' : 'FAIL') + ' Level ' + (i + 1) + ' Ziel ' + d.goal + ' Ergebnisse ' + o.join('/')); });
console.log(bad ? bad + ' Level fehlerhaft' : 'Alle ' + window.LEVELS.length + ' Level lösbar'); process.exit(bad ? 1 : 0);
