// Goldfall – deterministische Physik-Engine (Browser + Node identisch)
(function (root) {
  'use strict';
  const W = 360, H = 640, R = 7, G = 1500, SUB = 4, DT = 1 / 60, ITER = 2;
  const GOLD = 0, LAVA = 1, WATER = 2, STONE = 3;
  const CUP = { x0: 95, x1: 265, yTop: 545, yBot: 615 };
  const GS = 16, GW = Math.ceil(W / GS) + 4, GH = Math.ceil((H + 120) / GS) + 4;
  const TYPES = { g: GOLD, l: LAVA, w: WATER, s: STONE };

  function seg(x1, y1, x2, y2, ht) {
    const dx = x2 - x1, dy = y2 - y1;
    return [x1, y1, x2, y2, ht, dx, dy, dx * dx + dy * dy || 1];
  }

  // desc: {c, cells:[..2c "g3"|".."], floors:"pp..", gates:"pw.."}
  function build(desc) {
    const C = desc.c, x0 = 30, x1 = 330, cw = (x1 - x0) / C;
    const yT = 100, yM = 215, yB = 352;
    const walls = [], pins = [], balls = [], cells = [];
    walls.push(seg(x0, yT - 30, x0, yB, 3), seg(x1, yT - 30, x1, yB, 3));
    // Trichter + Truhe
    walls.push(seg(8, 440, 92, 540, 3), seg(352, 440, 268, 540, 3));
    walls.push(seg(95, 545, 95, 615, 3), seg(95, 615, 265, 615, 3), seg(265, 615, 265, 545, 3));
    const rowY = [[yT, yM], [yM, yB]];
    for (let r = 0; r < 2; r++) {
      for (let c = 0; c < C; c++) {
        const cx0 = x0 + c * cw, cx1 = cx0 + cw, fy = rowY[r][1];
        cells.push({ x0: cx0, x1: cx1, y0: rowY[r][0], y1: fy });
        const f = desc.floors[r * C + c];
        const handle = c < C / 2 ? -1 : 1;
        if (f === 'p') pins.push({ s: seg(cx0 + 4, fy, cx1 - 4, fy, 4), on: true, dir: [handle, 0], hx: handle < 0 ? cx0 - 14 : cx1 + 14, hy: fy, anim: 0 });
        else if (f === 'w') walls.push(seg(cx0, fy, cx1, fy, 3));
        // Kugeln
        const cell = desc.cells[r * C + c];
        if (cell && cell[0] !== '.') {
          const t = TYPES[cell[0]], rows = +cell[1];
          for (let k = 0; k < rows; k++) {
            const y = fy - 4 - R - 1 - k * 14;
            const off = (k % 2) * 7.5;
            for (let x = cx0 + 3 + R + 2 + off; x <= cx1 - 3 - R - 2; x += 15) balls.push(mk(x, y, t));
          }
        }
      }
      for (let c = 1; c < C; c++) {
        const gx = x0 + c * cw, g = desc.gates[r * (C - 1) + c - 1];
        const y0 = rowY[r][0] - (r === 0 ? 30 : 0), y1 = rowY[r][1];
        if (g === 'p') pins.push({ s: seg(gx, y0 + 4, gx, y1 - 4, 4), on: true, dir: [0, -1], hx: gx, hy: y0 - 12, anim: 0 });
        else walls.push(seg(gx, y0, gx, y1, 3));
      }
    }
    const totalGold = balls.filter(b => b.t === GOLD).length;
    return { desc, walls, pins, balls, cells, totalGold, goal: desc.goal || Math.ceil(totalGold * 0.6), frame: 0, events: [] };
  }

  function mk(x, y, t) { return { x, y, px: x, py: y, t, a: true }; }

  const head = new Int32Array(GW * GH), nxt = new Int32Array(1024);

  function step(s) {
    const h = DT / SUB, g = G * h * h, B = s.balls, n = B.length;
    for (let k = 0; k < SUB; k++) {
      for (let i = 0; i < n; i++) {
        const b = B[i]; if (!b.a) continue;
        let vx = (b.x - b.px) * 0.999, vy = (b.y - b.py) * 0.999;
        const sp = vx * vx + vy * vy, mx = R * 0.8;
        if (sp > mx * mx) { const f = mx / Math.sqrt(sp); vx *= f; vy *= f; }
        b.px = b.x; b.py = b.y; b.x += vx; b.y += vy + g;
      }
      for (let it = 0; it < ITER; it++) { balls(s); segs(s); }
      for (let i = 0; i < n; i++) {
        const b = B[i];
        if (b.a && (b.y > H + 30 || b.x < -30 || b.x > W + 30)) b.a = false;
      }
    }
    s.frame++;
  }

  function balls(s) {
    const B = s.balls, n = B.length, D = 2 * R, D2 = D * D, RX = (D + 1.2) * (D + 1.2);
    head.fill(-1);
    for (let i = 0; i < n; i++) {
      const b = B[i]; if (!b.a) continue;
      const cx = ((b.x / GS) | 0) + 2, cy = ((b.y / GS) | 0) + 4;
      if (cx < 0 || cy < 0 || cx >= GW || cy >= GH) continue;
      const id = cy * GW + cx; nxt[i] = head[id]; head[id] = i;
    }
    for (let i = 0; i < n; i++) {
      const a = B[i]; if (!a.a) continue;
      const cx = ((a.x / GS) | 0) + 2, cy = ((a.y / GS) | 0) + 4;
      for (let oy = -1; oy <= 1; oy++) for (let ox = -1; ox <= 1; ox++) {
        const x = cx + ox, y = cy + oy; if (x < 0 || y < 0 || x >= GW || y >= GH) continue;
        for (let j = head[y * GW + x]; j !== -1; j = nxt[j]) {
          if (j <= i) continue;
          const b = B[j]; let dx = b.x - a.x, dy = b.y - a.y; const d2 = dx * dx + dy * dy;
          if (d2 < RX && a.t !== b.t) react(s, a, b);
          if (d2 >= D2) continue;
          let d = Math.sqrt(d2); if (d < 1e-6) { dx = 0; dy = 1; d = 1; }
          const p = (D - d) * 0.5 / d; dx *= p; dy *= p;
          a.x -= dx; a.y -= dy; b.x += dx; b.y += dy;
        }
      }
    }
  }

  // Wasser löscht Lava; die Abkühlung breitet sich als Welle durch die ganze Lava-Masse aus
  function react(s, a, b) {
    if (a.t === LAVA) { const t = a; a = b; b = t; } // b = Lava falls beteiligt
    if (b.t !== LAVA) return;
    if (a.t === WATER || (a.t === STONE && a.cf !== undefined && a.cf < s.frame && s.frame - a.cf < 40)) {
      b.t = STONE; b.cf = s.frame; s.events.push({ k: 'steam', x: b.x, y: b.y });
    } else if (a.t === GOLD) { a.t = STONE; s.events.push({ k: 'burn', x: a.x, y: a.y }); }
  }

  function segs(s) {
    const B = s.balls, n = B.length, L = s.walls, P = s.pins;
    for (let i = 0; i < n; i++) {
      const b = B[i]; if (!b.a) continue;
      for (let k = 0; k < L.length; k++) push(b, L[k]);
      for (let k = 0; k < P.length; k++) if (P[k].on) push(b, P[k].s);
    }
  }

  function push(b, q) {
    const ax = q[0], ay = q[1], dx = q[5], dy = q[6];
    let t = ((b.x - ax) * dx + (b.y - ay) * dy) / q[7]; t = t < 0 ? 0 : t > 1 ? 1 : t;
    let nx = b.x - (ax + dx * t), ny = b.y - (ay + dy * t);
    const d2 = nx * nx + ny * ny, m = R + q[4]; if (d2 >= m * m) return;
    let d = Math.sqrt(d2); if (d < 1e-6) { nx = 0; ny = -1; d = 1; }
    nx /= d; ny /= d; const pen = m - d;
    b.x += nx * pen; b.y += ny * pen;
    let vx = b.x - b.px, vy = b.y - b.py; const vn = vx * nx + vy * ny;
    if (vn < 0) { vx -= vn * nx * 1.15; vy -= vn * ny * 1.15; }
    const tx = -ny, ty = nx, vt = vx * tx + vy * ty; vx -= tx * vt * 0.03; vy -= ty * vt * 0.03;
    b.px = b.x - vx; b.py = b.y - vy;
  }

  const inCupX = b => b.x > CUP.x0 && b.x < CUP.x1;
  function cupGold(s) { let c = 0; for (const b of s.balls) if (b.a && b.t === GOLD && inCupX(b) && b.y > CUP.yTop - 6) c++; return c; }
  function lavaInCup(s) { for (const b of s.balls) if (b.a && b.t === LAVA && inCupX(b) && b.y > CUP.yTop - 4) return true; return false; }
  function goldAlive(s) { let c = 0; for (const b of s.balls) if (b.a && b.t === GOLD) c++; return c; }
  function maxV(s) { let m = 0; for (const b of s.balls) if (b.a) { const v = Math.abs(b.x - b.px) + Math.abs(b.y - b.py); if (v > m) m = v; } return m * SUB; }
  // Anzahl sich bewegender Kugeln (robuster als Maximum: einzelne zitternde Kugel blockiert nicht)
  function moving(s) { let c = 0; for (const b of s.balls) if (b.a && (Math.abs(b.x - b.px) + Math.abs(b.y - b.py)) * SUB > 0.35) c++; return c; }
  function pull(s, i) { s.pins[i].on = false; }
  function clone(s) {
    return Object.assign({}, s, {
      balls: s.balls.map(b => ({ x: b.x, y: b.y, px: b.px, py: b.py, t: b.t, a: b.a, cf: b.cf })),
      pins: s.pins.map(p => Object.assign({}, p)), events: []
    });
  }
  // simuliert bis Ruhe; 'lose' wenn Lava in Truhe
  function settle(s, maxF) {
    let calm = 0;
    for (let f = 0; f < (maxF || 900); f++) {
      step(s); s.events.length = 0;
      if (lavaInCup(s)) return 'lose';
      if (moving(s) <= 2) { if (++calm > 20) break; } else calm = 0;
    }
    return 'ok';
  }

  const api = { W, H, R, CUP, GOLD, LAVA, WATER, STONE, build, step, cupGold, lavaInCup, goldAlive, maxV, moving, pull, clone, settle };
  if (typeof module !== 'undefined') module.exports = api; else root.Engine = api;
})(this);
