/* Fizika 9 — 3D sahnalar (dvigatel: js/lab3d.js, 7-Fizika loyihasidan).
   Molekulalar soni, o'lchami va tezligi shartli; bosim, hajm va temperatura esa holat tenglamasidan aniq hisoblanadi. */
(() => {
  'use strict';
  const L3 = window.L3, S = L3.S, A = L3.A, fmt = L3.fmt;
  const K = 1.38e-23, NA = 6.022e23, R = 8.31;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const dark = () => document.documentElement.dataset.theme !== 'light';
  const show = (o, v) => { if (o) o.visible = !!v; };
  const glass = (op = .16) => L3.M(0x9fd0ff, { transparent: true, opacity: op, roughness: .1, depthWrite: false });
  const SUP = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const sci = (x, dp = 2) => { if (!x) return '0'; const e = Math.floor(Math.log10(Math.abs(x)) + 1e-9); return `${fmt(x / 10 ** e, dp)}·10${String(e).split('').map(c => SUP[c]).join('')}`; };
  const col = T => new THREE.Color().setHSL(.6 - .6 * clamp((T - 100) / 700, 0, 1), .85, .55); // sovuq — ko'k, issiq — qizil
  const gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());
  const vm = (T, M) => Math.sqrt(3 * R * T / M);

  // ---- Qutidagi molekulalar: box = [x0,x1,y0,y1,z0,z1]; tezlik birligi — model birligi/s ----
  function Gas(v, n, r, color = 0x38bdf8) {
    const g = { n, r, x: new Float32Array(n * 3), u: new Float32Array(n * 3), hits: 0, m: null };
    for (let i = 0; i < n * 3; i++) { g.x[i] = Math.random(); g.u[i] = gauss() / Math.sqrt(3); }
    if (v.scene) { g.m = new THREE.InstancedMesh(new THREE.SphereGeometry(r, 12, 8), L3.M(color, { roughness: .35 }), n); g.m.frustumCulled = false; v.root.add(g.m); }
    g.init = b => { for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) g.x[i * 3 + k] = b[2 * k] + r + (b[2 * k + 1] - b[2 * k] - 2 * r) * Math.random(); };
    g.step = (h, s, b) => {
      for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) {
        const j = i * 3 + k, lo = b[2 * k] + r, hi = b[2 * k + 1] - r; g.x[j] += g.u[j] * s * h;
        if (g.x[j] < lo) { g.x[j] = lo; g.u[j] = Math.abs(g.u[j]); g.hits++; } else if (g.x[j] > hi) { g.x[j] = hi; g.u[j] = -Math.abs(g.u[j]); g.hits++; }
      }
    };
    const mt = new THREE.Matrix4();
    g.draw = (c, k = n) => { if (!g.m) return; for (let i = 0; i < n; i++) { mt.makeTranslation(g.x[i * 3], i < k ? g.x[i * 3 + 1] : -99, g.x[i * 3 + 2]); g.m.setMatrixAt(i, mt); } g.m.instanceMatrix.needsUpdate = true; if (c) g.m.material.color.copy(c); };
    return g;
  }
  const edges = (v, w, h, d, y) => { const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(w, h, d)), new THREE.LineBasicMaterial({ color: 0x64a6e8 })); e.position.y = y; v.root.add(e); return e; };
  const curve = (c, X, Y, f, a, b, color, w = 2, dash) => { c.save(); c.strokeStyle = color; c.lineWidth = w; if (dash) c.setLineDash(dash); c.beginPath(); for (let i = 0; i <= 80; i++) { const x = a + (b - a) * i / 80; i ? c.lineTo(X(x), Y(f(x))) : c.moveTo(X(x), Y(f(x))); } c.stroke(); c.restore(); };
  const dot = (c, x, y) => { c.fillStyle = '#f43f5e'; c.beginPath(); c.arc(x, y, 6, 0, 7); c.fill(); };

  // =============== 1. Broun harakati ===============
  S.broun = {
    title: 'Broun harakati', auto: true, dyn: true, live: ['T', 'iz'],
    tags: ['Molekulalar shartli kattalashtirilgan', 'Harakat sekinlashtirilgan'],
    ctl: { T: { l: 'Temperatura', min: 100, max: 700, st: 10, u: 'K', dp: 0 }, D: { l: 'Zarra diametri', min: .5, max: 3, st: .1, u: 'µm', dp: 1 }, iz: { l: 'Trayektoriya', opts: ['yashirin', 'ko‘rinsin'] } },
    def: { T: 300, D: 1, iz: 1 },
    cam: { t: [0, .95, 0], r: 4, th: .5, ph: 1.2 },
    build(v) {
      const g = v.o; edges(v, 1.8, 1.8, 1.8, .95);
      g.p = L3.sph(1, 0xfacc15, { roughness: .6 }); v.root.add(g.p);
      g.N = 900; g.arr = new Float32Array(g.N * 3); g.geo = new THREE.BufferGeometry(); g.geo.setAttribute('position', new THREE.BufferAttribute(g.arr, 3));
      g.tr = new THREE.Line(g.geo, new THREE.LineBasicMaterial({ color: 0xf43f5e })); g.tr.frustumCulled = false; v.root.add(g.tr);
    },
    reset(v) {
      const g = v.o; g.gas = g.gas || Gas(v, 260, .025); g.b = [-.9, .9, .05, 1.85, -.9, .9]; g.gas.init(g.b);
      g.x = [0, .95, 0]; g.u = [0, 0, 0]; g.k = 0; g.path = 0; g.hit = 0; g.r = .1 + .08 * v.p.D; g.last = null;
    },
    step(v, h) {
      const g = v.o, G = g.gas, s = 1.6 * Math.sqrt(v.p.T / 300), mb = 40 * v.p.D ** 3, rr = g.r + G.r;
      G.step(h, s, g.b);
      for (let i = 0; i < G.n; i++) { // elastik to'qnashuv: molekula (massa 1) — zarra (massa mb)
        const j = i * 3, dx = G.x[j] - g.x[0], dy = G.x[j + 1] - g.x[1], dz = G.x[j + 2] - g.x[2], d2 = dx * dx + dy * dy + dz * dz;
        if (d2 > rr * rr || d2 === 0) continue;
        const d = Math.sqrt(d2), n = [dx / d, dy / d, dz / d], w = (G.u[j] * s - g.u[0]) * n[0] + (G.u[j + 1] * s - g.u[1]) * n[1] + (G.u[j + 2] * s - g.u[2]) * n[2];
        for (let k = 0; k < 3; k++) G.x[j + k] = g.x[k] + n[k] * rr;
        if (w >= 0) continue; g.hit++;
        const sp = Math.hypot(G.u[j], G.u[j + 1], G.u[j + 2]);
        for (let k = 0; k < 3; k++) { G.u[j + k] -= 2 * w * n[k] * mb / (mb + 1) / s; g.u[k] += 2 * w * n[k] / (mb + 1); }
        const q = sp / (Math.hypot(G.u[j], G.u[j + 1], G.u[j + 2]) || 1); for (let k = 0; k < 3; k++) G.u[j + k] *= q; // termostat
      }
      for (let k = 0; k < 3; k++) { g.u[k] *= 1 - .25 * h; g.x[k] += g.u[k] * h; const lo = g.b[2 * k] + g.r, hi = g.b[2 * k + 1] - g.r; if (g.x[k] < lo) { g.x[k] = lo; g.u[k] = Math.abs(g.u[k]); } if (g.x[k] > hi) { g.x[k] = hi; g.u[k] = -Math.abs(g.u[k]); } }
      if (!g.last || v.t - g.last > .12) { g.last = v.t; if (g.k < g.N) { g.arr && g.arr.set(g.x, g.k * 3); if (g.k) g.path += Math.hypot(g.x[0] - g.px[0], g.x[1] - g.px[1], g.x[2] - g.px[2]); g.px = g.x.slice(); g.k++; } }
    },
    draw(v) { const g = v.o; g.p.scale.setScalar(g.r); g.p.position.set(...g.x); g.gas.draw(col(v.p.T)); g.geo.setDrawRange(0, g.k); g.geo.attributes.position.needsUpdate = true; show(g.tr, v.p.iz); v.label('b', 'Broun zarrasi', [g.x[0], g.x[1] + g.r, g.x[2]]); },
    read: v => [['t', 'Model vaqti', v.t, 's', 1], ['h', 'Zarraga urilishlar', v.o.hit, 'ta', 0], ['s', 'Siniq chiziq uzunligi', v.o.path, 'shartli birlik', 2], ['f', 'Zarraning o‘rtacha tezligi', v.t ? v.o.path / v.t : 0, 'birlik/s', 3]],
  };

  // =============== 2. Moy plyonkasi va no'xat modeli ===============
  S.plyonka = {
    title: 'Monomolekulyar qatlam: d = V/S',
    tags: v => v.p.rej ? ['No‘xatlar bir qatlam'] : ['Dog‘ masshtabi 1:1 emas', 'Qalinlik shartli kattalashtirilgan'],
    ctl: { rej: { l: 'Model', opts: ['Moy tomchisi suv ustida', 'No‘xat donalari'] }, V: { l: 'Moy hajmi', min: .1, max: 1, st: .05, u: 'mm³', dp: 2, k: p => !p.rej }, d: { l: 'Molekula o‘lchami', min: .5, max: 3, st: .1, u: 'nm', dp: 1, k: p => !p.rej }, a: { l: 'To‘rtburchak bo‘yi', min: 8, max: 20, st: 1, u: 'cm', dp: 0, k: p => p.rej }, b: { l: 'To‘rtburchak eni', min: 5, max: 12, st: 1, u: 'cm', dp: 0, k: p => p.rej } },
    def: { rej: 0, V: 1, d: 1.7, a: 12, b: 8, Vn: 60, ochiq: 1 },
    cam: { t: [0, .3, 0], r: 3.4, th: .4, ph: .85 },
    build(v) {
      const g = v.o; g.A = new THREE.Group(); g.B = new THREE.Group(); v.root.add(g.A, g.B);
      const t = L3.box(2.6, .16, 1.9, 0x475569); t.position.y = .08; g.A.add(t); const w = L3.box(2.5, .04, 1.8, 0x3b82f6, { roughness: .15 }); w.position.y = .17; g.A.add(w);
      g.film = L3.cyl(1, 1, .02, 0xfacc15, { transparent: true, opacity: .8, roughness: .2 }, 64); g.film.position.y = .2; g.A.add(g.film);
      g.mol = new THREE.InstancedMesh(new THREE.SphereGeometry(.05, 12, 8), L3.M(0xfacc15), 14); g.A.add(g.mol); const m = new THREE.Matrix4(); for (let i = 0; i < 14; i++) { m.makeTranslation(-.65 + i * .1, .9, 1); g.mol.setMatrixAt(i, m); }
      const s = L3.box(1.44, .02, .1, 0x3b82f6); s.position.set(0, .84, 1); g.A.add(s);
      const pp = L3.box(2.6, .02, 1.7, 0xffffff); pp.position.y = .02; g.B.add(pp);
      g.pea = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 14, 10), L3.M(0x9ccc65), 900); g.B.add(g.pea);
      g.fr = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1, .001, 1)), new THREE.LineBasicMaterial({ color: 0xe11d48 })); g.fr.position.y = .035; g.B.add(g.fr);
    },
    nx: p => p.a * p.b * p.dn, // cm³: to'kma hajm = S·d
    draw(v) {
      const g = v.o, p = v.p; show(g.A, !p.rej); show(g.B, p.rej);
      if (!p.rej) { const Sm = p.V * 1e-9 / (p.d * 1e-9), r = Math.min(.88, Math.sqrt(Sm / Math.PI) * 1.4 * .88 / .95); g.film.scale.set(r, 1, r); v.label('s', p.ochiq ? `S = ${fmt(Sm, 2)} m²` : 'moy dog‘i', [.35, .24, -.55]); v.label('q', 'qatlam kesimi: bir molekula', [-.35, 1.12, 1]); }
      else {
        v.label('s', null); v.label('q', null); const k = .12, d = v.p.dn || .6, nx = Math.floor(p.a / d), nz = Math.floor(p.b / d), m = new THREE.Matrix4(); let i = 0;
        for (let x = 0; x < nx; x++) for (let z = 0; z < nz && i < 900; z++, i++) { m.makeScale(d * k / 2, d * k / 2, d * k / 2); m.setPosition((-p.a / 2 + (x + .5) * p.a / nx) * k, .03 + d * k / 2, (-p.b / 2 + (z + .5) * p.b / nz) * k); g.pea.setMatrixAt(i, m); }
        g.pea.count = i; g.pea.instanceMatrix.needsUpdate = true; g.fr.scale.set(p.a * k, 1, p.b * k);
      }
    },
    meas: v => { const p = v.p; return { a: p.a, b: p.b, Vn: p.a * p.b * (p.dn || .6) }; },
    read(v) {
      const p = v.p; if (p.rej) { const Vn = p.a * p.b * (p.dn || .6); return [['a', 'Bo‘yi a (chizg‘ich)', p.a, 'cm', 1], ['b', 'Eni b (chizg‘ich)', p.b, 'cm', 1], ['Vn', 'No‘xat hajmi V (menzurka)', Vn, 'cm³', 1]].concat(p.ochiq ? [['d', 'd = V/S', Vn / p.a / p.b, 'cm', 2]] : []); }
      const Sm = p.V / p.d; return [['V', 'Moy hajmi', p.V, 'mm³', 2], ['S', 'Dog‘ yuzi S', Sm, 'm²', 2]].concat(p.ochiq ? [['d', 'd = V/S', sci(p.d * 1e-9, 1), 'm']] : []);
    },
  };

  // =============== 3. Modda miqdori ===============
  const MOD = [['suv H₂O', 18, 1000, 0x3b82f6], ['uglerod (grafit) C', 12, 2250, 0x374151], ['alyuminiy Al', 27, 2700, 0xb8c2cc], ['temir Fe', 56, 7800, 0x6b7280], ['mis Cu', 64, 8900, 0xc46b3c], ['osh tuzi NaCl', 58.5, 2160, 0xf1f5f9]];
  S.mol = {
    title: 'Modda miqdori: 1 mol qancha?', tags: ['Kublar bir xil masshtabda', '1 ta katak — 1 mol'],
    ctl: { mod: { l: 'Modda', opts: MOD.map(m => m[0]) }, m: { l: 'Massa', min: 6, max: 300, st: 1, u: 'g', dp: 0 } },
    def: { mod: 0, m: 54 }, cam: { t: [0, .4, 0], r: 3.2, th: .45, ph: 1.05 },
    build(v) {
      const g = v.o, d = L3.box(2.8, .1, 1.4, L3.M(0xffffff, { map: L3.wood('#9a6a3c', 3) })); d.position.y = .05; v.root.add(d);
      g.c = L3.box(1, 1, 1, 0xffffff); v.root.add(g.c); g.u = []; for (let i = 0; i < 26; i++) { const b = L3.box(.13, .13, .13, 0xffffff); g.u.push(b); v.root.add(b); }
    },
    draw(v) {
      const g = v.o, q = MOD[v.p.mod], V = v.p.m / q[2] * 1e3, a = Math.cbrt(V) * .12, nu = v.p.m / q[1];
      g.c.material.color.setHex(q[3]); g.c.scale.setScalar(a); g.c.position.set(-.75, .1 + a / 2, 0); v.label('c', `${q[0]}: ${fmt(v.p.m, 0)} g, ${fmt(V, 1)} cm³`, [-.75, .14 + a, 0]);
      g.u.forEach((b, i) => { const f = clamp(nu - i, 0, 1); show(b, f > .01); b.material.color.setHex(q[3]); b.scale.set(1, f || .01, 1); b.position.set(.2 + (i % 5) * .19, .1 + .065 * f + Math.floor(i / 10) * .2, (Math.floor(i / 5) % 2) * .2 - .1); }); v.label('n', `ν = ${fmt(nu, 2)} mol`, [.6, .75, 0]);
    },
    read(v) { const q = MOD[v.p.mod], nu = v.p.m / q[1]; return [['M', 'Molyar massa M', q[1], 'g/mol', 1], ['nu', 'ν = m/M', nu, 'mol', 2], ['N', 'N = νN_A', sci(nu * NA), 'ta'], ['m0', 'm₀ = M/N_A', sci(q[1] / 1000 / NA), 'kg'], ['V', 'V = m/ρ', v.p.m / q[2] * 1e3, 'cm³', 1]]; },
  };

  // =============== 4. Porshen ostidagi gaz ===============
  const st = p => { // holat tenglamasi: rejimga qarab bog'liq parametr topiladi
    const n = p.nu; if (p.rej === 2) return { T: p.T, p: p.P * 1e3, V: n * R * p.T / (p.P * 1e3) * 1e3 };
    return { T: p.T, V: p.V, p: n * R * p.T / (p.V * 1e-3) };
  };
  const RJ = ['Erkin', 'T = const', 'p = const', 'V = const'];
  const manometr = (c, W, H, kPa) => {
    c.fillStyle = dark() ? '#0f1b30' : '#f8fafc'; c.fillRect(0, 0, W, H); const ink = dark() ? '#e5edf7' : '#0f172a', max = kPa <= 200 ? 200 : kPa <= 500 ? 500 : 1000, x0 = 36, len = W - 72;
    L3.scale(c, x0, 80, len, 0, max, max / 50, max / 5, x => fmt(x, 0), false, ink);
    const x = x0 + clamp(kPa / max, 0, 1) * len; c.strokeStyle = '#f43f5e'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, 40); c.lineTo(x, 100); c.stroke();
    c.fillStyle = ink; c.font = '15px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A(`Manometr, kPa (bo‘lim qiymati ${fmt(max / 50, 0)} kPa)`), 12, H - 16);
  };
  S.gaz = {
    title: 'Porshen ostidagi ideal gaz', auto: true, dyn: true, live: ['V', 'T', 'nu', 'P', 'rej', 'ochiq'],
    tags: v => [RJ[v.p.rej], 'Molekulalar soni shartli'],
    ctl: { rej: { l: 'Jarayon', opts: RJ }, V: { l: 'Hajm', min: 2, max: 10, st: .1, u: 'l', dp: 1, k: p => p.rej !== 2 }, T: { l: 'Temperatura', min: 100, max: 600, st: 5, u: 'K', dp: 0 }, nu: { l: 'Modda miqdori', min: .05, max: .4, st: .05, u: 'mol', dp: 2 }, P: { l: 'Bosim', min: 50, max: 200, st: 5, u: 'kPa', dp: 0, k: p => p.rej === 2 } },
    def: { rej: 0, V: 5, T: 300, nu: .2, P: 100, ochiq: 1 },
    cam: { t: [0, .95, 0], r: 4.4, th: .45, ph: 1.25 },
    build(v) {
      const g = v.o, c = L3.box(1, 2.1, 1, glass(.12)); c.position.y = 1.15; c.castShadow = c.receiveShadow = false; v.root.add(c); edges(v, 1, 2.1, 1, 1.15);
      const b = L3.box(1.2, .1, 1.2, 0x475569); b.position.y = .05; v.root.add(b); g.hot = b;
      g.pis = L3.box(.98, .08, .98, 0x94a3b8, { metalness: .7, roughness: .3 }); g.pis.castShadow = false; g.rod = L3.cyl(.05, .05, 1, 0xcbd5e1, { metalness: .8, roughness: .3 }); g.rod.castShadow = false; v.root.add(g.pis, g.rod);
      g.w = L3.box(.5, .16, .5, 0x7c5a3a); v.root.add(g.w);
    },
    box: V => [-.49, .49, .1, .1 + V * .19, -.49, .49],
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 160, .028); const V = st(v.p).V; g.gas.init(S.gaz.box(clamp(V, 1, 10.5))); g.gas.hits = 0; g.rate = 0; g.t0 = 0; },
    step(v, h) { const g = v.o, s = st(v.p), b = S.gaz.box(clamp(s.V, 1, 10.5)); g.gas.step(h, 1.5 * Math.sqrt(s.T / 300), b); if (v.t - g.t0 >= 1) { g.rate = g.gas.hits / (v.t - g.t0); g.gas.hits = 0; g.t0 = v.t; } },
    draw(v) {
      const g = v.o, s = st(v.p), y = .1 + clamp(s.V, 1, 10.5) * .19; g.pis.position.y = y + .04; g.rod.position.y = y + .55; g.w.position.y = y + .16; show(g.w, v.p.rej === 2);
      g.gas.draw(col(s.T), Math.round(160 * v.p.nu / .4)); g.hot.material.color.copy(col(s.T)); for (let i = 0; i < 160; i++) if (g.gas.x[i * 3 + 1] > y) g.gas.x[i * 3 + 1] = .1 + Math.random() * (y - .15);
      v.label('p', v.p.ochiq ? `p = ${fmt(s.p / 1e3, 0)} kPa` : 'gaz', [.75, y * .6, 0]); v.label('V', `V = ${fmt(s.V, 1)} l`, [-.8, y, 0]);
    },
    meas: v => { const s = st(v.p); return { p: s.p / 1e3, V: s.V, T: s.T }; },
    read(v) {
      const s = st(v.p), r = [['V', 'Hajm V', s.V, 'l', 2], ['T', 'Temperatura T', s.T, 'K', 0]]; if (!v.p.ochiq) return r;
      return r.concat([['p', 'Bosim p', s.p / 1e3, 'kPa', 1], ['n', 'Konsentratsiya n', sci(v.p.nu * NA / (s.V * 1e-3)), 'm⁻³'], ['x', ['pV/T', 'pV', 'V/T', 'p/T'][v.p.rej], [s.p * s.V * 1e-3 / s.T, s.p * s.V * 1e-3, s.V / s.T, s.p / s.T][v.p.rej], ['J/K', 'J', 'l/K', 'Pa/K'][v.p.rej], [3, 1, 4, 1][v.p.rej]], ['u', 'Devorga urilish (modelda)', v.o.rate, 'ta/s', 0]]);
    },
    gx: () => 0, gy: () => [],
    graph: {
      get xl() { return S.gaz._xl || 'V, l'; }, title: 'gaz jarayoni', y: [''],
      xmax: v => { S.gaz._xl = v.p.rej < 2 ? 'V, l' : 'T, K'; return v.p.rej < 2 ? 10 : 600; },
      ymax: v => v.p.rej === 2 ? v.p.nu * R * 600 / v.p.P : v.p.rej === 3 ? v.p.nu * R * 600 / v.p.V : Math.min(v.p.nu * R * 600 / 2, 1.3 * v.p.nu * R * v.p.T / 2),
      extra(v, c, X, Y) {
        const p = v.p, s = st(p); c.fillStyle = '#0891b2'; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A(p.rej === 2 ? 'V, l — izobara' : p.rej === 3 ? 'p, kPa — izoxora' : 'p, kPa — izoterma'), 62, 15);
        if (p.rej < 2) { const f = T => V => p.nu * R * T / V; curve(c, X, Y, f(p.T), 2, 10, '#0891b2', 2.6); if (p.T > 220) curve(c, X, Y, f(p.T - 100), 2, 10, '#94a3b8', 1.4, [5, 4]); if (p.ochiq) dot(c, X(s.V), Y(s.p / 1e3)); return; }
        const f = p.rej === 2 ? T => p.nu * R * T / p.P : T => p.nu * R * T / p.V;
        curve(c, X, Y, f, 0, 100, '#0891b2', 2, [5, 4]); curve(c, X, Y, f, 100, 600, '#0891b2', 2.6); if (p.ochiq) dot(c, X(p.T), Y(f(p.T)));
      },
    },
    inset(v, c, W, H) { manometr(c, W, H, st(v.p).p / 1e3); }, insetLabel: 'Manometr shkalasi',
  };

  // =============== 5. Selsiy va Kelvin shkalalari ===============
  S.termo = {
    title: 'Selsiy va Kelvin: ikki shkala', auto: true, dyn: true, live: ['t'], tags: ['T = t + 273', 'Molekulalar tezligi √T ga mos'],
    ctl: { t: { l: 'Temperatura t', min: -273, max: 400, st: 1, u: '°C', dp: 0 } }, def: { t: 27 },
    cam: { t: [.1, 1, 0], r: 4.3, th: .15, ph: 1.35 },
    build(v) {
      const g = v.o; g.tb = L3.cyl(.07, .07, 1.7, glass(.3)); g.tb.position.set(-.8, 1.15, 0); v.root.add(g.tb); const b = L3.sph(.14, 0xdc2626); b.position.set(-.8, .24, 0); v.root.add(b);
      g.m = L3.cyl(.045, .045, 1, 0xdc2626); v.root.add(g.m); edges(v, 1.1, 1.5, 1.1, .85).position.x = .75;
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.8), new THREE.MeshBasicMaterial({ transparent: true, map: L3.canvasTex(550, 900, (c, W, H) => {
        const y = T => H - 50 - T / 673 * (H - 100); c.clearRect(0, 0, W, H); c.fillStyle = '#f8fafc'; c.fillRect(0, 0, W, H); c.fillStyle = c.strokeStyle = '#0f172a'; c.font = 'bold 34px Inter, sans-serif'; c.lineWidth = 3;
        [0, 100, 200, 273, 373, 473, 573, 673].forEach(T => { c.beginPath(); c.moveTo(190, y(T)); c.lineTo(230, y(T)); c.moveTo(320, y(T)); c.lineTo(360, y(T)); c.stroke(); c.textAlign = 'right'; c.fillText(T + ' K', 180, y(T) + 12); c.textAlign = 'left'; c.fillText((T - 273 + ' °C').replace('-', '−'), 370, y(T) + 12); });
      }) })); pl.position.set(-.8, 1.15, -.1); v.root.add(pl);
    },
    b: [.2, 1.3, .1, 1.6, -.55, .55],
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 110, .035); g.gas.init(S.termo.b); },
    step(v, h) { v.o.gas.step(h, 1.5 * Math.sqrt((v.p.t + 273) / 300), S.termo.b); },
    draw(v) { const g = v.o, T = v.p.t + 273, h = .1 + T / 673 * 1.6; g.m.scale.set(1, h - .0, 1); g.m.position.set(-.8, .25 + h / 2, 0); g.gas.draw(col(T)); v.label('t', `${fmt(v.p.t, 0)} °C = ${fmt(T, 0)} K`, [-.8, .42 + h, .1]); },
    read(v) { const T = v.p.t + 273; return [['t', 'Selsiy t', v.p.t, '°C', 0], ['T', 'Kelvin T = t + 273', T, 'K', 0], ['E', 'Ēₖ = 3/2·kT', T ? sci(1.5 * K * T) : '0', 'J']]; },
    status: v => v.p.t <= -273 ? 'Absolyut nol: issiqlik harakati to‘xtaydi. Bundan past temperatura bo‘lishi mumkin emas.' : '',
  };

  // =============== 6. Molekulalar tezligi, Maksvell taqsimoti ===============
  const GZ = [['vodorod H₂', .002, 0xf87171], ['geliy He', .004, 0xfbbf24], ['azot N₂', .028, 0x60a5fa], ['kislorod O₂', .032, 0x818cf8], ['karbonat angidrid CO₂', .044, 0xa3a3a3]];
  const mx = (u, T, M) => { const a = M / (2 * R * T); return 4 * Math.PI * (a / Math.PI) ** 1.5 * u * u * Math.exp(-a * u * u); };
  S.tezlik = {
    title: 'Molekulalar tezligi va Maksvell taqsimoti', auto: true, dyn: true, live: ['T', 'gz'], tags: ['Tezliklar nisbati to‘g‘ri', 'Harakat sekinlashtirilgan'],
    ctl: { gz: { l: 'Gaz', opts: GZ.map(g => g[0]) }, T: { l: 'Temperatura', min: 100, max: 1000, st: 10, u: 'K', dp: 0 } }, def: { gz: 3, T: 300 },
    cam: { t: [0, .85, 0], r: 3.8, th: .5, ph: 1.2 },
    build(v) { edges(v, 1.7, 1.6, 1.4, .85); }, b: [-.85, .85, .05, 1.65, -.7, .7],
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 140, .035); g.gas.init(S.tezlik.b); },
    step(v, h) { v.o.gas.step(h, vm(v.p.T, GZ[v.p.gz][1]) / 400, S.tezlik.b); },
    draw(v) { v.o.gas.draw(new THREE.Color(GZ[v.p.gz][2])); },
    read(v) { const M = GZ[v.p.gz][1], T = v.p.T; return [['M', 'Molyar massa', M * 1e3, 'g/mol', 0], ['m', 'Eng ehtimolli tezlik', Math.sqrt(2 * R * T / M), 'm/s', 0], ['k', 'O‘rtacha kvadratik v̄', vm(T, M), 'm/s', 0], ['E', 'Ēₖ = 3/2·kT', sci(1.5 * K * T), 'J']]; },
    gx: () => 0, gy: () => [],
    graph: { xl: 'v, m/s', title: 'tezliklar taqsimoti', y: [''], xmax: v => Math.ceil(2.6 * vm(v.p.T, GZ[v.p.gz][1]) / 400) * 400, ymax: v => { const M = GZ[v.p.gz][1]; return 1e3 * 1.3 * mx(Math.sqrt(2 * R * Math.min(v.p.T, 300) / M), Math.min(v.p.T, 300), M); },
      extra(v, c, X, Y) { const M = GZ[v.p.gz][1], T = v.p.T, xm = this.xmax(v), f = t => u => 1e3 * mx(u, t, M); if (T !== 300) curve(c, X, Y, f(300), 0, xm, '#94a3b8', 1.5, [5, 4]); curve(c, X, Y, f(T), 0, xm, '#e11d48', 2.8); const vk = vm(T, M); c.strokeStyle = '#0891b2'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(X(vk), Y(0)); c.lineTo(X(vk), Y(f(T)(vk))); c.stroke(); c.fillStyle = '#0891b2'; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A('v̄ (o‘rtacha kvadratik); uzuq chiziq — 300 K'), 62, 15); } },
  };

  // =============== 7. Shtern tajribasi ===============
  const SR = .16, Sr = .012, MAg = .108;
  S.shtern = {
    title: 'Shtern tajribasi', dyn: true, auto: true, live: ['T', 'w'], tags: ['Silindrlar kesimi (yuqoridan)', 'Aylanish juda sekinlashtirilgan'],
    ctl: { w: { l: 'Burchak tezlik ω', min: 0, max: 400, st: 10, u: 'rad/s', dp: 0 }, T: { l: 'Sim temperaturasi', min: 1200, max: 1900, st: 50, u: 'K', dp: 0 } }, def: { w: 280, T: 1500 },
    cam: { t: [0, .3, 0], r: 3.6, th: 0, ph: .55 },
    build(v) {
      const g = v.o; g.rot = new THREE.Group(); v.root.add(g.rot); g.rot.position.y = .1;
      const o = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, .5, 64, 1, true), L3.M(0x93c5fd, { transparent: true, opacity: .3, side: THREE.DoubleSide, depthWrite: false })); o.position.y = .25; g.rot.add(o);
      const inr = new THREE.Mesh(new THREE.CylinderGeometry(.16, .16, .5, 40, 1, true, .12, 2 * Math.PI - .24), L3.M(0x64748b, { side: THREE.DoubleSide })); inr.position.y = .25; g.rot.add(inr); // tirqish +z yo'nalishida
      const wire = L3.cyl(.025, .025, .6, 0xf97316, { emissive: 0xf97316, emissiveIntensity: .8 }); wire.position.y = .3; g.rot.add(wire);
      g.at = new THREE.InstancedMesh(new THREE.SphereGeometry(.018, 8, 6), L3.M(0xe2e8f0, { metalness: .4 }), 90); g.at.frustumCulled = false; v.root.add(g.at); g.dep = new THREE.Group(); g.rot.add(g.dep);
      g.bars = []; for (let i = 0; i < 60; i++) { const b = L3.box(1, .4, .035, 0xcbd5e1, { metalness: .6, roughness: .3 }); g.dep.add(b); g.bars.push(b); }
    },
    s: (p, u) => p.w * SR * (SR - Sr) / u,
    reset(v) { const g = v.o; g.a = 0; g.f = Array.from({ length: 90 }, () => ({ r: Math.random(), u: 0, a: 0 })); },
    step(v, h) { const g = v.o, vs = vm(v.p.T, MAg), W = v.p.w / 1000; g.a += W * h * 1.9; g.f.forEach(q => { if (!q.u || q.r > 1) { q.r = 0; q.u = vs * clamp(1 + .28 * gauss(), .45, 1.7); q.a = g.a; } q.r += q.u / vs * h * .9; }); },
    draw(v) {
      const g = v.o, p = v.p, vs = vm(p.T, MAg), m = new THREE.Matrix4(); g.rot.rotation.y = g.a;
      g.f.forEach((q, i) => { const r = .16 + q.r * 1.02; m.makeTranslation(r * Math.sin(q.a), .35 + (i % 5) * .03, r * Math.cos(q.a)); g.at.setMatrixAt(i, m); }); g.at.instanceMatrix.needsUpdate = true;
      const sc = u => S.shtern.s(p, u) / SR; // siljish burchagi, rad (haqiqiy), ×6 ko'rsatiladi
      const dens = []; let mxv = 0; for (let i = 0; i < 60; i++) { const th = i / 59 * .3, u = th > 0 ? p.w * (SR - Sr) / th : 1e9; const d = p.w < 5 ? (i < 2 ? 1 : 0) : (th > 0 ? mx(u, p.T, MAg) * u * u / (p.w || 1) : 0); dens.push(d); mxv = Math.max(mxv, d); }
      g.bars.forEach((b, i) => { const th = -(i / 59 * .3) * 6, h = dens[i] / (mxv || 1); show(b, h > .03); b.scale.set(.036, 1, Math.max(.1, h * 3)); const r = 1.18 - .0175 * h * 3; b.position.set(r * Math.sin(th), .25, r * Math.cos(th)); b.rotation.y = th; });
      const t0 = g.a, tc = g.a - sc(vs) * 6; v.label('b', 'b (tirqish ro‘parasi)', [.98 * Math.sin(t0), .5, .98 * Math.cos(t0)], 'sm'); v.label('c', p.w >= 5 ? 'kumush qatlami' : null, [1.05 * Math.sin(tc), .05, 1.05 * Math.cos(tc)], 'sm');
    },
    read(v) { const u = vm(v.p.T, MAg), s = S.shtern.s(v.p, u); return [['w', 'ω', v.p.w, 'rad/s', 0], ['l', 'R − r', (SR - Sr) * 100, 'cm', 1], ['s', 'Siljish s = ωR(R − r)/v', s * 100, 'cm', 2], ['v', 'v = √(3RT/M)', u, 'm/s', 0]]; },
    status: 0,
  };
  delete S.shtern.status;

  // =============== 8. Sinf xonasidagi havo ===============
  S.xona = {
    title: 'Sinf xonasidagi havo', tags: ['Havo molyar massasi 29 g/mol'],
    ctl: { a: { l: 'Bo‘yi', min: 5, max: 10, st: .5, u: 'm', dp: 1 }, b: { l: 'Eni', min: 4, max: 8, st: .5, u: 'm', dp: 1 }, c: { l: 'Balandligi', min: 2.5, max: 4, st: .1, u: 'm', dp: 1 }, t: { l: 'Temperatura', min: 10, max: 35, st: 1, u: '°C', dp: 0 }, P: { l: 'Bosim', min: 90, max: 104, st: .5, u: 'kPa', dp: 1 } },
    def: { a: 8, b: 6, c: 3, t: 20, P: 100, ochiq: 1 }, cam: { t: [0, .5, 0], r: 4.2, th: .6, ph: 1.05 },
    build(v) {
      const g = v.o; g.r = L3.box(1, 1, 1, glass(.18)); g.r.castShadow = false; g.e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1, 1, 1)), new THREE.LineBasicMaterial({ color: 0x2563eb })); v.root.add(g.r, g.e);
      const w = L3.M(0xffffff, { map: L3.wood('#b8864e') }); for (let i = 0; i < 6; i++) { const t = L3.box(.3, .02, .14, w); t.position.set(-.45 + (i % 3) * .45, .18, -.2 + Math.floor(i / 3) * .4); v.root.add(t); [-.12, .12].forEach(x => { const l = L3.box(.02, .17, .12, 0x64748b); l.position.set(t.position.x + x, .085, t.position.z); v.root.add(l); }); }
    },
    draw(v) { const g = v.o, p = v.p, k = .25; [g.r, g.e].forEach(o => { o.scale.set(p.a * k, p.c * k, p.b * k); o.position.y = p.c * k / 2; }); v.label('a', `a = ${fmt(p.a, 1)} m`, [0, 0, p.b * k / 2]); v.label('b', `b = ${fmt(p.b, 1)} m`, [p.a * k / 2, 0, 0]); v.label('c', `c = ${fmt(p.c, 1)} m`, [-p.a * k / 2, p.c * k / 2, p.b * k / 2]); },
    meas: v => { const p = v.p; return { a: p.a, b: p.b, c: p.c, t: p.t, P: p.P }; },
    read(v) { const p = v.p, r = [['t', 'Termometr', p.t, '°C', 0], ['P', 'Barometr', p.P, 'kPa', 1]]; if (!p.ochiq) return r; const T = p.t + 273, V = p.a * p.b * p.c, rho = p.P * 1e3 * .029 / R / T; return r.concat([['V', 'Hajm', V, 'm³', 1], ['rho', 'ρ = pM/(RT)', rho, 'kg/m³', 2], ['m', 'Havo massasi', rho * V, 'kg', 0], ['n', 'n = p/(kT)', sci(p.P * 1e3 / K / T), 'm⁻³']]); },
  };

  // ====================== II BOB ======================
  const pill = (c, x, y, w, h, color) => { c.fillStyle = color; c.fillRect(Math.min(x, x + w), y, Math.abs(w), h); };
  const ink = () => dark() ? '#e5edf7' : '#0f172a';
  const bars = (c, W, H, rows, max) => { // ishorali gorizontal ustunlar: [nom, qiymat, birlik, rang]
    c.fillStyle = dark() ? '#0f1b30' : '#f8fafc'; c.fillRect(0, 0, W, H); const neg = rows.some(r => r[1] < -1e-9), x0 = neg ? W * .5 : 90, k = (W - x0 - 110) / max, dy = (H - 16) / rows.length;
    rows.forEach((r, i) => { const y = 8 + i * dy; pill(c, x0, y + dy * .2, clamp(r[1] * k, -(x0 - 90), W - x0 - 100), dy * .55, r[3]); c.fillStyle = ink(); c.font = 'bold 16px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A(r[0]), 8, y + dy * .6); c.textAlign = 'right'; c.fillText(`${fmt(r[1], r[4] ?? 0)} ${r[2]}`.replace('-', '−'), W - 8, y + dy * .6); });
    c.strokeStyle = ink(); c.lineWidth = 1.5; c.beginPath(); c.moveTo(x0, 6); c.lineTo(x0, H - 6); c.stroke();
  };
  const area = (c, X, Y, f, a, b, color) => { c.save(); c.globalAlpha = .3; c.fillStyle = color; c.beginPath(); c.moveTo(X(a), Y(0)); for (let i = 0; i <= 60; i++) { const x = a + (b - a) * i / 60; c.lineTo(X(x), Y(f(x))); } c.lineTo(X(b), Y(0)); c.closePath(); c.fill(); c.restore(); };
  const flame = v => { const g = new THREE.Group(); [[.13, .42, 0xf97316, .75], [.07, .26, 0xfde047, .9]].forEach(([r, h, c, o]) => { const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, 24), L3.M(c, { transparent: true, opacity: o, emissive: c, emissiveIntensity: .7 })); m.position.y = h / 2; g.add(m); }); v.root.add(g); return g; };
  const thermo = (v, x, y, z) => { const g = new THREE.Group(), t = L3.cyl(.035, .035, 1, glass(.35)); t.position.y = .5; const b = L3.sph(.055, 0xdc2626), m = L3.cyl(.02, .02, 1, 0xdc2626); g.add(t, b, m); g.position.set(x, y, z); g.set = T => { const h = .06 + clamp(T, 0, 110) / 110 * .88; m.scale.y = h; m.position.y = h / 2; }; v.root.add(g); return g; };
  const wcol = t => new THREE.Color().setHSL(.6 - .6 * clamp(t / 100, 0, 1), .8, .6);
  const beaker = (v, x, r, h, y = .05) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 48, 1, true), L3.M(0x9fd0ff, { transparent: true, opacity: .25, side: THREE.DoubleSide, depthWrite: false })); c.position.set(x, y + h / 2, 0); const w = L3.cyl(r * .97, r * .97, 1, 0x60a5fa, { transparent: true, opacity: .55, roughness: .2, depthWrite: false }, 48); w.castShadow = false; w.position.x = x; v.root.add(c, w); return { c, w, fill: (k, t) => { const H = Math.max(.01, k * h); w.scale.y = H; w.position.y = y + H / 2; w.material.color.copy(wcol(t)); } }; };
  const CS = 4200;

  // =============== 9. Ideal gazning ichki energiyasi ===============
  const BA = [['geliy He', 4, 0xfbbf24], ['neon Ne', 20, 0xfb7185], ['argon Ar', 40, 0xa78bfa]];
  S.ichki = {
    title: 'Bir atomli gazning ichki energiyasi', auto: true, dyn: true, live: ['T', 'm', 'gz'], tags: ['V = 10 l', 'Atomlar soni shartli'],
    ctl: { gz: { l: 'Gaz', opts: BA.map(g => g[0]) }, m: { l: 'Massa', min: 1, max: 40, st: 1, u: 'g', dp: 0 }, T: { l: 'Temperatura', min: 100, max: 600, st: 10, u: 'K', dp: 0 } }, def: { gz: 0, m: 4, T: 300 },
    cam: { t: [0, .85, 0], r: 3.8, th: .5, ph: 1.2 }, build(v) { edges(v, 1.7, 1.6, 1.4, .85); }, b: [-.85, .85, .05, 1.65, -.7, .7],
    nu: p => p.m / BA[p.gz][1],
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 240, .032); g.gas.init(S.ichki.b); },
    step(v, h) { v.o.gas.step(h, Math.sqrt(v.p.T / 300 * 20 / BA[v.p.gz][1]) * 1.1, S.ichki.b); },
    draw(v) { v.o.gas.draw(new THREE.Color(BA[v.p.gz][2]), clamp(Math.round(S.ichki.nu(v.p) * 24), 3, 240)); },
    read(v) { const n = S.ichki.nu(v.p), T = v.p.T, U = 1.5 * n * R * T; return [['n', 'ν = m/M', n, 'mol', 2], ['E', 'Bitta atom: Ēₖ = 3/2·kT', sci(1.5 * K * T), 'J'], ['U', 'U = 3/2·νRT', U / 1e3, 'kJ', 2], ['p', 'Bosim p', n * R * T / .01 / 1e3, 'kPa', 0], ['x', '3/2·pV', U / 1e3, 'kJ', 2]]; },
    gx: () => 0, gy: () => [],
    graph: { xl: 'T, K', title: 'ichki energiyaning temperaturaga bog‘liqligi', y: [''], xmax: () => 600, ymax: v => 1.5 * Math.max(1, S.ichki.nu(v.p)) * R * .6 * 1.1,
      extra(v, c, X, Y) { const f = T => 1.5 * S.ichki.nu(v.p) * R * T / 1e3; curve(c, X, Y, f, 0, 100, '#0891b2', 2, [5, 4]); curve(c, X, Y, f, 100, 600, '#0891b2', 2.6); dot(c, X(v.p.T), Y(f(v.p.T))); c.fillStyle = '#0891b2'; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText('U, kJ', 62, 15); } },
  };

  // =============== 10. Gaz ishi: p–V grafigi ostidagi yuza ===============
  const S0 = .01; // porshen yuzi, m²
  S.ish = {
    title: 'Gaz bajargan ish', auto: true, dyn: true, live: ['P', 'V1', 'V2', 'rej', 'ochiq'], tags: v => [v.p.rej ? 'T = const' : 'p = const', 'Porshen yuzi 100 cm²'],
    ctl: { rej: { l: 'Jarayon', opts: ['izobarik', 'izotermik'] }, P: { l: 'Boshlang‘ich bosim', min: 50, max: 200, st: 5, u: 'kPa', dp: 0 }, V1: { l: 'Boshlang‘ich hajm V₁', min: 1, max: 9, st: .5, u: 'l', dp: 1 }, V2: { l: 'Oxirgi hajm V₂', min: 1, max: 9, st: .5, u: 'l', dp: 1 } },
    def: { rej: 0, P: 100, V1: 2, V2: 6 }, cam: { t: [0, .95, 0], r: 4.4, th: .45, ph: 1.25 },
    p2: p => p.rej ? p.P * p.V1 / p.V2 : p.P, A: p => p.rej ? p.P * p.V1 * Math.log(p.V2 / p.V1) : p.P * (p.V2 - p.V1),
    build(v) {
      const g = v.o, c = L3.box(1, 2.1, 1, glass(.12)); c.position.y = 1.1; c.castShadow = c.receiveShadow = false; v.root.add(c); edges(v, 1, 2.1, 1, 1.1);
      g.pis = L3.box(.98, .08, .98, 0x94a3b8, { metalness: .7, roughness: .3 }); g.pis.castShadow = false; g.gh = L3.box(.98, .02, .98, 0xf59e0b, { transparent: true, opacity: .35, depthWrite: false }); g.gh.castShadow = g.gh.receiveShadow = false; g.ar = L3.arrow(0xe11d48); v.root.add(g.pis, g.gh, g.ar);
    },
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 110, .028); g.V = v.p.V1; g.gas.init(S.gaz.box(v.p.V1)); },
    step(v, h) { const g = v.o; g.f = Math.min(1, v.t / 3); g.V = v.p.V1 + (v.p.V2 - v.p.V1) * g.f; g.gas.step(h, 1.5, S.gaz.box(g.V)); },
    draw(v) { const g = v.o, V = v.p.V1 + (v.p.V2 - v.p.V1) * Math.min(1, v.t / 3), y = .1 + V * .19, y1 = .1 + v.p.V1 * .19; g.pis.position.y = y + .04; g.gh.position.y = y1; for (let i = 0; i < 110; i++) if (g.gas.x[i * 3 + 1] > y) g.gas.x[i * 3 + 1] = .1 + Math.random() * (y - .12); g.gas.draw(col(v.p.rej ? 300 : 300 * V / v.p.V1)); L3.setArrow(g.ar, [0, y + .08, 0], [0, 1, 0], .15 + .35 * (v.p.rej ? v.p.P * v.p.V1 / V : v.p.P) / 200); v.label('F', 'F = pS', [.12, y + .34, 0]); v.label('h', `V = ${fmt(V, 1)} l`, [-.8, y, 0]); v.label('b', 'V₁', [.68, y1, 0]); },
    meas: v => ({ P: v.p.P, V1: v.p.V1, V2: v.p.V2, A: S.ish.A(v.p) }),
    read(v) { const p = v.p, r = [['F', 'F = p₁S', p.P * 1e3 * S0, 'N', 0], ['dV', 'ΔV = V₂ − V₁', p.V2 - p.V1, 'l', 1], ['dh', 'Δh = ΔV/S', (p.V2 - p.V1) * 1e-3 / S0 * 100, 'cm', 0]]; return r.concat([['p2', 'Oxirgi bosim', S.ish.p2(p), 'kPa', 0], ['A', 'Gaz ishi A', S.ish.A(p), 'J', 0]]); },
    gx: () => 0, gy: () => [],
    graph: { xl: 'V, l', title: 'bosimning hajmga bog‘liqligi, ish — bo‘yalgan yuza', y: [''], xmax: () => 10, ymax: v => v.p.rej ? Math.min(400, 1.15 * v.p.P * Math.max(1, v.p.V1 / v.p.V2)) : 1.3 * v.p.P,
      extra(v, c, X, Y) { const p = v.p, f = p.rej ? V => p.P * p.V1 / V : () => p.P, a = Math.min(p.V1, p.V2), b = Math.max(p.V1, p.V2), V = p.V1 + (p.V2 - p.V1) * Math.min(1, v.t / 3); area(c, X, Y, f, p.V1, V, p.V2 >= p.V1 ? '#16a34a' : '#e11d48'); curve(c, X, Y, f, a, b, '#0891b2', 2.6); dot(c, X(V), Y(f(V))); c.fillStyle = '#0891b2'; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A('p, kPa; bo‘yalgan yuza = ish'), 62, 15); } },
  };

  // =============== 11. Isitish: Q = cmΔt ===============
  const MD = [['suv', 4200, 1], ['kerosin', 2140, 1], ['alyuminiy', 890, 0, 0xcbd5e1], ['po‘lat', 460, 0, 0x64748b], ['mis', 390, 0, 0xc2703d], ['qo‘rg‘oshin', 130, 0, 0x475569]];
  S.isitish = {
    title: 'Isitgich ustidagi jism', auto: true, dyn: true, tags: ['Issiqlik isrofi yo‘q', 'Boshlang‘ich t = 20 °C'],
    ctl: { md: { l: 'Modda', opts: MD.map(m => m[0]) }, m: { l: 'Massa', min: .1, max: 2, st: .1, u: 'kg', dp: 1 }, N: { l: 'Isitgich quvvati', min: 200, max: 2000, st: 100, u: 'W', dp: 0 } }, def: { md: 0, m: .5, N: 1000 },
    cam: { t: [0, .7, 0], r: 3.6, th: .4, ph: 1.2 },
    t: v => Math.min(100, 20 + v.p.N * v.t * 4 / (MD[v.p.md][1] * v.p.m)),
    build(v) { const g = v.o, b = L3.cyl(.62, .68, .12, 0x334155); b.position.y = .06; g.pl = L3.cyl(.5, .5, .03, 0xef4444, { emissive: 0xef4444, emissiveIntensity: .6 }); g.pl.position.y = .135; v.root.add(b, g.pl); g.bk = beaker(v, 0, .42, .9, .15); g.cub = L3.box(1, 1, 1, 0xcbd5e1, { metalness: .6, roughness: .35 }); v.root.add(g.cub); g.th = thermo(v, .62, .3, 0); },
    reset() { }, step(v) { if (S.isitish.t(v) >= 100) v.done = true; },
    draw(v) { const g = v.o, q = MD[v.p.md], t = S.isitish.t(v); show(g.bk.c, q[2]); show(g.bk.w, q[2]); show(g.cub, !q[2]); if (q[2]) g.bk.fill(.12 + .4 * v.p.m, t); else { const a = .32 * Math.cbrt(v.p.m) + .12; g.cub.scale.setScalar(a); g.cub.position.y = .15 + a / 2; g.cub.material.color.setHex(q[3]); } g.th.set(t); v.label('t', `t = ${fmt(t, 0)} °C`, [.62, 1.4, 0]); },
    read(v) { const t = S.isitish.t(v), q = MD[v.p.md]; return [['tm', 'Vaqt', Math.min(v.t * 4, 80 * q[1] * v.p.m / v.p.N), 's', 0], ['t', 'Temperatura t', t, '°C', 1], ['c', 'Solishtirma issiqlik sig‘imi c', q[1], 'J/(kg·K)', 0], ['Q', 'Q = cm(t − 20)', q[1] * v.p.m * (t - 20) / 1e3, 'kJ', 1]]; },
    gx: v => v.t * 4, gy: v => [S.isitish.t(v)], graph: { xl: 'vaqt, s', title: 'temperaturaning vaqtga bog‘liqligi', y: ['t, °C'], xmax: v => Math.min(200, 80 * MD[v.p.md][1] * v.p.m / v.p.N), ymax: () => 100, dt: .3 },
    status: v => S.isitish.t(v) >= 100 ? 'Temperatura 100 °C ga yetdi, tajriba to‘xtatildi.' : '',
  };

  // =============== 12. Kalorimetr ===============
  const KM = [['alyuminiy', 890, 0xcbd5e1, 2700], ['po‘lat', 460, 0x64748b, 7800], ['mis', 390, 0xc2703d, 8900], ['qo‘rg‘oshin', 130, 0x475569, 11300]], MK = .1, CK = 890;
  const kte = p => { const C = p.ms / 1e3 * CS + MK * CK, D = p.mj / 1e3 * KM[p.md][1]; return (C * p.ts + D * p.tj) / (C + D); };
  S.kalor = {
    title: 'Kalorimetr: issiq jism sovuq suvda', auto: true, dyn: true, tags: ['Kalorimetr: alyuminiy, 100 g', 'Jarayon tezlashtirilgan'],
    ctl: { md: { l: 'Jism', opts: KM.map(m => m[0]) }, mj: { l: 'Jism massasi', min: 50, max: 500, st: 10, u: 'g', dp: 0 }, tj: { l: 'Jism temperaturasi', min: 30, max: 100, st: 5, u: '°C', dp: 0 }, ms: { l: 'Suv massasi', min: 100, max: 500, st: 10, u: 'g', dp: 0 }, ts: { l: 'Suv temperaturasi', min: 5, max: 30, st: 1, u: '°C', dp: 0 } },
    def: { md: 2, mj: 200, tj: 100, ms: 200, ts: 20, ochiq: 1 }, cam: { t: [0, .7, 0], r: 3.8, th: .4, ph: 1.15 },
    T(v) { const p = v.p, e = kte(p), x = Math.max(0, v.t - 1), k = Math.exp(-x / 1.6); return [e + (p.tj - e) * k, e + (p.ts - e) * k, e]; },
    build(v) { const g = v.o; const o = new THREE.Mesh(new THREE.CylinderGeometry(.72, .72, 1, 48, 1, true), L3.M(0x1e40af, { transparent: true, opacity: .22, side: THREE.DoubleSide, depthWrite: false })); o.position.y = .55; v.root.add(o); g.bk = beaker(v, 0, .55, .85, .12); g.j = L3.cyl(.5, .5, 1, 0xc2703d, { metalness: .6, roughness: .35 }); g.st = L3.cyl(.008, .008, 1, 0x64748b); v.root.add(g.j, g.st); g.th = thermo(v, .36, .3, 0); },
    reset() { }, step(v) { if (v.t > 12) v.done = true; },
    draw(v) { const g = v.o, p = v.p, T = S.kalor.T(v), a = 1.1 * Math.cbrt(p.mj / KM[p.md][3]), dr = clamp(v.t, 0, 1), y = .14 + a / 2 + (1 - dr) * 1.1; g.bk.fill(.2 + p.ms / 500 * .6, T[1]); g.j.scale.set(a, a, a); g.j.position.set(-.12, y, 0); g.j.material.color.setHex(KM[p.md][2]); g.st.scale.y = 1.9 - y; g.st.position.set(-.12, y + (1.9 - y) / 2, 0); g.th.set(T[1]); v.label('j', dr < 1 ? `jism: ${fmt(p.tj, 0)} °C` : null, [-.12, y + a / 2 + .15, 0]); v.label('t', `suv: ${fmt(T[1], 1)} °C`, [.75, 1.35, 0]); },
    meas: v => ({ mj: v.p.mj, ms: v.p.ms, ts: v.p.ts, ta: kte(v.p) }),
    read(v) { const p = v.p, T = S.kalor.T(v), r = [['mj', 'Jism massasi (tarozi)', p.mj, 'g', 0], ['ms', 'Suv massasi', p.ms, 'g', 0], ['t', 'Termometr (suv)', T[1], '°C', 1]]; if (!p.ochiq) return r; const c = KM[p.md][1]; return r.concat([['Tj', 'Jism temperaturasi', T[0], '°C', 1], ['Q', 'Jism bergan issiqlik', p.mj / 1e3 * c * (p.tj - T[0]) / 1e3, 'kJ', 2], ['Q1', 'Suv olgan issiqlik', p.ms / 1e3 * CS * (T[1] - p.ts) / 1e3, 'kJ', 2], ['Q2', 'Kalorimetr olgan issiqlik', MK * CK * (T[1] - p.ts) / 1e3, 'kJ', 2]]); },
    gx: v => v.t, gy: v => { const T = S.kalor.T(v); return [v.p.ochiq ? T[0] : T[1], T[1]]; }, graph: { xl: 'model vaqti, s', title: 'jism va suv temperaturasi', y: ['jism, °C', 'suv, °C'], xmax: () => 12, ymax: () => 100, dt: .1 },
    status: v => v.t > 9 ? 'Issiqlik muvozanati qaror topdi.' : v.t === 0 ? '«Boshlash» tugmasini bosing: jism suvga tushadi.' : '',
  };

  // =============== 13. Issiq va sovuq suv ===============
  const ate = p => (p.m1 * p.t1 + p.m2 * p.t2) / (p.m1 + p.m2);
  S.aralash = {
    title: 'Issiq va sovuq suv', auto: true, dyn: true, tags: v => [v.p.rej ? 'Sovuq suv polietilen paketda' : 'Suvlar aralashtiriladi', 'Atrofga issiqlik berilmaydi'],
    ctl: { rej: { l: 'Usul', opts: ['aralashtirish', 'paket orqali'] }, m1: { l: 'Issiq suv massasi', min: 100, max: 800, st: 50, u: 'g', dp: 0 }, t1: { l: 'Issiq suv', min: 40, max: 95, st: 1, u: '°C', dp: 0 }, m2: { l: 'Sovuq suv massasi', min: 100, max: 800, st: 50, u: 'g', dp: 0 }, t2: { l: 'Sovuq suv', min: 5, max: 35, st: 1, u: '°C', dp: 0 } },
    def: { rej: 0, m1: 300, t1: 80, m2: 300, t2: 20, ochiq: 1 }, cam: { t: [0, .75, 0], r: 4, th: .3, ph: 1.15 },
    T(v) { const p = v.p, e = ate(p), x = Math.max(0, v.t - 1.5), k = Math.exp(-x / (p.rej ? 3 : .6)); return [e + (p.t1 - e) * k, e + (p.t2 - e) * k, e]; },
    tm: v => Math.max(0, v.t - 1.5) * (v.p.rej ? 1 : .2),
    build(v) { const g = v.o; g.A = beaker(v, 0, .6, 1.3, .05); g.B = beaker(v, 0, .36, .95, .05); g.bag = L3.cyl(.3, .24, 1, 0x60a5fa, { transparent: true, opacity: .75 }); g.bag.castShadow = false; v.root.add(g.bag); g.th = thermo(v, -.42, .35, .1); g.t2 = thermo(v, 0, .45, 0); },
    reset() { }, step(v) { if (v.t > 14) v.done = true; },
    draw(v) {
      const g = v.o, p = v.p, T = S.aralash.T(v), q = clamp(v.t / 1.5, 0, 1), k = m => m / 1600 * .85;
      if (p.rej) { show(g.B.c, 0); show(g.B.w, 0); show(g.bag, 1); show(g.t2, 1); const h = .25 + p.m2 / 800 * .5, y = .1 + h / 2 + (1 - q) * 1.2; g.A.fill(.18 + k(p.m1) + q * k(p.m2), T[0]); g.bag.scale.y = h; g.bag.position.y = y; g.bag.material.color.copy(wcol(T[1])); g.t2.position.y = y; g.t2.set(T[1]); v.label('b', `paket: ${fmt(T[1], 0)} °C`, [.75, y + .2, 0]); }
      else { show(g.t2, 0); show(g.bag, 0); show(g.B.c, q < 1); show(g.B.w, q < 1); const x = 1.35; g.B.c.position.x = g.B.w.position.x = x; g.B.fill((.12 + p.m2 / 800 * .75) * (1 - q) + .01, p.t2); g.A.fill(.12 + k(p.m1) + q * k(p.m2), q < 1 ? p.t1 : T[0]); v.label('b', q < 1 ? `sovuq: ${fmt(p.t2, 0)} °C` : null, [x, 1.15, 0]); }
      const Ts = p.rej ? T[0] : q < 1 ? p.t1 : (p.m1 * T[0] + p.m2 * T[1]) / (p.m1 + p.m2); g.th.set(Ts); v.label('a', `${p.rej || q < 1 ? 'issiq' : 'aralashma'}: ${fmt(Ts, 0)} °C`, [-.8, 1.3, 0]);
    },
    meas: v => ({ t1: v.p.t1, t2: v.p.t2, m1: v.p.m1, m2: v.p.m2, t: ate(v.p) }),
    read(v) { const p = v.p, T = S.aralash.T(v), r = [['m1', 'Issiq suv m₁', p.m1, 'g', 0], ['m2', 'Sovuq suv m₂', p.m2, 'g', 0]]; if (p.rej) r.push(['tm', 'Vaqt', S.aralash.tm(v), 'min', 1]); r.push(['T1', 'Issiq suv temperaturasi', T[0], '°C', 1], ['T2', 'Sovuq suv temperaturasi', T[1], '°C', 1]); return p.ochiq ? r.concat([['Q1', 'Issiq suv berdi', p.m1 / 1e3 * CS * (p.t1 - T[0]) / 1e3, 'kJ', 1], ['Q2', 'Sovuq suv oldi', p.m2 / 1e3 * CS * (T[1] - p.t2) / 1e3, 'kJ', 1]]) : r; },
    gx: v => S.aralash.tm(v), gy: v => S.aralash.T(v).slice(0, 2), graph: { xl: 'vaqt, min', title: 'issiq va sovuq suv temperaturasi', y: ['issiq, °C', 'sovuq, °C'], xmax: v => v.p.rej ? 12.5 : 2.5, ymax: () => 100, dt: .02 },
    status: v => v.t > (v.p.rej ? 13 : 6) ? 'Issiqlik muvozanati qaror topdi.' : v.t === 0 ? 'Tajribani boshlash uchun ▶ tugmasini bosing.' : '',
  };

  // =============== 14. Yoqilg'i ===============
  const YQ = [['benzin', 46], ['kerosin', 42], ['toshko‘mir', 29], ['quruq o‘tin', 10], ['tabiiy gaz', 44], ['spirt', 29]];
  S.yonish = {
    title: 'Yoqilg‘i yonganda suvning isishi', auto: true, dyn: true, tags: ['Yonish tezlashtirilgan', 'Suv 20 °C dan isiydi'], live: ['eta'],
    ctl: { yo: { l: 'Yoqilg‘i', opts: YQ.map(y => y[0]) }, m: { l: 'Yoqilg‘i massasi', min: 1, max: 40, st: 1, u: 'g', dp: 0 }, mw: { l: 'Suv massasi', min: .5, max: 5, st: .5, u: 'kg', dp: 1 }, eta: { l: 'Suvga yetgan ulush', min: 10, max: 100, st: 5, u: '%', dp: 0 } }, def: { yo: 5, m: 10, mw: 2, eta: 40 },
    cam: { t: [0, .75, 0], r: 3.9, th: .4, ph: 1.2 }, f: v => Math.min(1, v.t / 6), t(v, f) { return 20 + (f ?? S.yonish.f(v)) * YQ[v.p.yo][1] * 1e3 * v.p.m * v.p.eta / 100 / (CS * v.p.mw); },
    build(v) { const g = v.o; [[-.45, -.35], [.45, -.35], [-.45, .35], [.45, .35]].forEach(([x, z]) => { const l = L3.cyl(.025, .025, .72, 0x475569); l.position.set(x, .36, z); v.root.add(l); }); const t = L3.box(1.1, .03, .9, 0x64748b); t.position.y = .73; v.root.add(t); g.cup = L3.cyl(.24, .2, .12, 0x334155); g.cup.position.y = .06; g.fu = L3.cyl(.2, .2, 1, 0xf59e0b); v.root.add(g.cup, g.fu); g.fl = flame(v); g.fl.position.y = .16; g.bk = beaker(v, 0, .46, .85, .75); g.th = thermo(v, .25, .95, 0); },
    reset() { }, step(v) { if (v.t > 7) v.done = true; },
    draw(v) { const g = v.o, f = S.yonish.f(v), t = Math.min(100, S.yonish.t(v)); g.fu.scale.y = .01 + .05 * (1 - f); g.fu.position.y = .12 + g.fu.scale.y / 2; const on = v.t > 0 && f < 1; show(g.fl, on); g.fl.scale.set(1, .9 + .12 * Math.sin(v.t * 19) + .08 * Math.sin(v.t * 31), 1); g.bk.fill(.1 + .16 * v.p.mw, t); g.th.set(t); v.label('t', `suv: ${fmt(t, 0)} °C`, [.75, 1.5, 0]); v.label('m', `${YQ[v.p.yo][0]}: ${fmt(v.p.m * (1 - f), 1)} g`, [-.7, .3, 0]); },
    read(v) { const p = v.p, q = YQ[p.yo][1], f = S.yonish.f(v), T = S.yonish.t(v); return [['q', 'Solishtirma yonish issiqligi q', q, 'MJ/kg', 0], ['Q', 'Ajralgan issiqlik Q = qm', q * p.m * f, 'kJ', 0], ['Qf', 'Suvga yetgani', q * p.m * f * p.eta / 100, 'kJ', 0], ['t', 'Suv temperaturasi', Math.min(100, T), '°C', 1]]; },
    inset(v, c, W, H) { c.fillStyle = dark() ? '#0f1b30' : '#f8fafc'; c.fillRect(0, 0, W, H); const w = W / 6; YQ.forEach(([n, q], i) => { const h = q / 46 * (H - 70); pill(c, i * w + 16, H - 34 - h, w - 32, h, i === v.p.yo ? '#f97316' : '#94a3b8'); c.fillStyle = ink(); c.textAlign = 'center'; c.font = '12px Inter, sans-serif'; c.fillText(A(n), (i + .5) * w, H - 14); c.fillText(q, (i + .5) * w, H - 40 - h); }); c.textAlign = 'left'; c.fillText('q, MJ/kg', 8, 14); }, insetLabel: 'Yoqilg‘ilarning solishtirma yonish issiqligi ustunlari',
    status: v => S.yonish.t(v) >= 100 ? 'Suv qaynadi: ortiqcha issiqlik endi bug‘ hosil qilishga ketadi.' : '',
  };

  // =============== 15. Termodinamikaning birinchi qonuni ===============
  const NU = .2, T1 = 300, P1 = 100, V1 = NU * R * T1 / P1; // boshlang'ich holat: l, kPa
  const tdA = p => p.rej === 0 ? .4 * p.Q : p.rej === 1 ? 0 : p.rej === 2 ? p.Q : p.Ag, tdQ = p => p.rej === 3 ? 0 : p.Q;
  const td = (p, f = 1) => { const Q = tdQ(p) * f, W = tdA(p) * f, dU = Q - W, T = T1 + dU / (1.5 * NU * R); const V = p.rej === 0 ? V1 * T / T1 : p.rej === 1 ? V1 : p.rej === 2 ? V1 * Math.exp(W / (NU * R * T1)) : V1 * (T1 / T) ** 1.5; return { Q, A: W, dU, T, V, p: NU * R * T / V }; };
  const JR = ['Izobarik (p = const)', 'Izoxorik (V = const)', 'Izotermik (T = const)', 'Adiabatik (Q = 0)'];
  S.termod = {
    title: 'Termodinamikaning birinchi qonuni', auto: true, dyn: true, live: ['Q', 'Ag'], tags: v => [JR[v.p.rej], 'Bir atomli gaz, 0,2 mol'],
    ctl: { rej: { l: 'Jarayon', opts: JR }, Q: { l: 'Gazga berilgan issiqlik Q', min: -300, max: 350, st: 10, u: 'J', dp: 0, k: p => p.rej !== 3 }, Ag: { l: 'Gaz bajargan ish A', min: -400, max: 250, st: 10, u: 'J', dp: 0, k: p => p.rej === 3 } }, def: { rej: 0, Q: 300, Ag: 200 },
    cam: { t: [0, .95, 0], r: 4.4, th: .45, ph: 1.25 }, f: v => Math.min(1, v.t / 4),
    build(v) { const g = v.o, c = L3.box(1, 2.1, 1, glass(.12)); c.position.y = 1.3; c.castShadow = c.receiveShadow = false; v.root.add(c); edges(v, 1, 2.1, 1, 1.3); g.hot = L3.box(1.1, .06, 1.1, 0x475569); g.hot.position.y = .22; v.root.add(g.hot); g.pis = L3.box(.98, .08, .98, 0x94a3b8, { metalness: .7, roughness: .3 }); g.pis.castShadow = false; v.root.add(g.pis); g.fl = flame(v); g.fl.scale.set(1.3, .5, 1.3); g.ice = L3.box(.5, .16, .5, 0xbfdbfe, { transparent: true, opacity: .8 }); g.ice.position.y = .09; v.root.add(g.ice); g.iz = L3.box(1.14, 2.14, 1.14, 0xfbbf24, { transparent: true, opacity: .13, depthWrite: false }); g.iz.castShadow = g.iz.receiveShadow = false; g.iz.position.y = 1.3; v.root.add(g.iz); },
    box: V => [-.49, .49, .25, .25 + V * .19, -.49, .49],
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 90, .03); g.gas.init(S.termod.box(V1)); },
    step(v, h) { const s = td(v.p, S.termod.f(v)); v.o.gas.step(h, 1.5 * Math.sqrt(s.T / 300), S.termod.box(s.V)); },
    draw(v) { const g = v.o, s = td(v.p, S.termod.f(v)), y = .25 + s.V * .19; g.pis.position.y = y + .04; for (let i = 0; i < 90; i++) if (g.gas.x[i * 3 + 1] > y) g.gas.x[i * 3 + 1] = .27 + Math.random() * (y - .3); g.gas.draw(col(s.T)); const run = S.termod.f(v) < 1; show(g.fl, tdQ(v.p) > 0 && run); show(g.ice, tdQ(v.p) < 0); show(g.iz, v.p.rej === 3); v.label('T', `T = ${fmt(s.T, 0)} K`, [.8, y * .6 + .1, 0]); v.label('V', `V = ${fmt(s.V, 1)} l`, [-.8, y, 0]); },
    read(v) { const s = td(v.p, S.termod.f(v)); return [['Q', 'Q', s.Q, 'J', 0], ['dU', 'ΔU = 3/2·νRΔT', s.dU, 'J', 0], ['A', 'Gaz ishi A', s.A, 'J', 0], ['p', 'Bosim p', s.p, 'kPa', 0], ['V', 'Hajm V', s.V, 'l', 2], ['T', 'Temperatura T', s.T, 'K', 0]]; },
    gx: () => 0, gy: () => [],
    graph: { xl: 'V, l', title: 'bosimning hajmga bog‘liqligi', y: [''], xmax: () => 11, ymax: () => 300, extra(v, c, X, Y) { const p = v.p, F = S.termod.f(v); c.fillStyle = '#0891b2'; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A('p, kPa; uzuq chiziq — 300 K izotermasi'), 62, 15); curve(c, X, Y, V => NU * R * 300 / V, 1.7, 11, '#94a3b8', 1.4, [5, 4]); const P = []; for (let i = 0; i <= 40; i++) { const s = td(p, F * i / 40); P.push([X(s.V), Y(s.p)]); } c.save(); c.globalAlpha = .28; c.fillStyle = tdA(p) >= 0 ? '#16a34a' : '#e11d48'; c.beginPath(); c.moveTo(P[0][0], Y(0)); P.forEach(q => c.lineTo(...q)); c.lineTo(P[40][0], Y(0)); c.closePath(); c.fill(); c.restore(); c.strokeStyle = '#0891b2'; c.lineWidth = 2.6; c.beginPath(); P.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.stroke(); dot(c, ...P[40]); } },
    inset(v, c, W, H) { const s = td(v.p, S.termod.f(v)); bars(c, W, H, [['Q', s.Q, 'J', '#f97316'], ['ΔU', s.dU, 'J', '#0ea5e9'], ['A', s.A, 'J', '#16a34a']], 400); }, insetLabel: 'Q, ΔU va A energiya ustunlari',
  };

  // =============== 16. Gazning bo'shliqqa kengayishi ===============
  S.qaytmas = {
    title: 'Jo‘mrak ochilganda', auto: true, dyn: true, live: ['ko'], tags: ['Molekulalar soni shartli', 'Tasodifiy harakat'],
    ctl: { N: { l: 'Molekulalar soni', min: 4, max: 200, st: 2, u: 'ta', dp: 0 }, ko: { l: 'Jo‘mrak', opts: ['yopiq', 'ochiq'] } }, def: { N: 100, ko: 1 }, cam: { t: [0, .6, 0], r: 4, th: .25, ph: 1.2 },
    build(v) { const g = v.o; [-.8, .8].forEach(x => { const e = edges(v, 1.2, 1.1, .9, .6); e.position.x = x; const b = L3.box(1.2, 1.1, .9, glass(.08)); b.castShadow = b.receiveShadow = false; b.position.set(x, .6, 0); v.root.add(b); }); const n = L3.box(.4, .44, .44, glass(.2)); n.castShadow = false; n.position.y = .6; v.root.add(n); g.k = L3.box(.05, .5, .5, 0xe11d48); v.root.add(g.k); },
    reset(v) { const g = v.o; g.x = []; for (let i = 0; i < v.p.N; i++) g.x.push([-1.35 + Math.random() * 1.1, .1 + Math.random(), -.4 + Math.random() * .8, gauss(), gauss(), gauss()]); if (v.scene && !g.im) { g.im = new THREE.InstancedMesh(new THREE.SphereGeometry(.032, 10, 8), L3.M(0x38bdf8), 200); g.im.frustumCulled = false; v.root.add(g.im); } },
    step(v, h) { // ikki idish va qisqa nay (|x| < 0,2): nayda |y−0,6| va |z| < 0,22
      const op = v.p.ko, r = .03; v.o.x.forEach(q => { const px = q[0]; for (let k = 0; k < 3; k++) q[k] += q[k + 3] * 2 * h; const tube = Math.abs(px) < .2; if (tube && Math.abs(q[0]) < .2) { if (Math.abs(q[1] - .6) > .19) { q[1] = .6 + Math.sign(q[1] - .6) * .19; q[4] *= -1; } if (Math.abs(q[2]) > .19) { q[2] = Math.sign(q[2]) * .19; q[5] *= -1; } } else { if (q[1] < .05 + r) { q[1] = .05 + r; q[4] = Math.abs(q[4]); } if (q[1] > 1.15 - r) { q[1] = 1.15 - r; q[4] = -Math.abs(q[4]); } if (Math.abs(q[2]) > .45 - r) { q[2] = Math.sign(q[2]) * (.45 - r); q[5] = -Math.sign(q[2]) * Math.abs(q[5]); } }
        if (Math.abs(q[0]) > 1.4 - r) { q[0] = Math.sign(q[0]) * (1.4 - r); q[3] = -Math.sign(q[0]) * Math.abs(q[3]); }
        if (!tube && Math.abs(q[0]) < .2 && (Math.abs(q[1] - .6) > .2 || Math.abs(q[2]) > .2)) { q[0] = Math.sign(px) * .2; q[3] = Math.sign(px) * Math.abs(q[3]); }
        if (!op && px * q[0] <= 0) { q[0] = px; q[3] *= -1; } });
    },
    L: v => v.o.x ? v.o.x.filter(q => q[0] < 0).length : 0,
    draw(v) { const g = v.o; g.k.position.y = v.p.ko ? 1.25 : .6; const m = new THREE.Matrix4(); for (let i = 0; i < 200; i++) { const q = g.x[i]; q ? m.makeTranslation(q[0], q[1], q[2]) : m.makeTranslation(0, -99, 0); g.im.setMatrixAt(i, m); } g.im.instanceMatrix.needsUpdate = true; const l = S.qaytmas.L(v); v.label('l', `${l} ta`, [-.8, 1.3, 0]); v.label('r', `${v.p.N - l} ta`, [.8, 1.3, 0]); v.label('k', v.p.ko ? 'jo‘mrak ochiq' : 'jo‘mrak yopiq', [0, .2, .3], 'sm'); },
    read(v) { const l = S.qaytmas.L(v), N = v.p.N; return [['t', 'Model vaqti', v.t, 's', 0], ['l', 'Chap idishda', l, 'ta', 0], ['r', 'O‘ng idishda', N - l, 'ta', 0], ['p', 'Hammasi chapda bo‘lish ehtimoli (1/2)ᴺ', N <= 20 ? fmt(100 / 2 ** N, N > 10 ? 4 : 2) + ' %' : sci(2 ** -N, 1), '']]; },
    gx: v => v.t, gy: v => [100 * S.qaytmas.L(v) / v.p.N], graph: { xl: 'model vaqti, s', title: 'chap idishdagi molekulalar ulushi', y: ['chap idishda, %'], xmax: () => 20, ymax: () => 100, dt: .2 },
  };

  // =============== 17. Mayatnik: qaytar va qaytmas ===============
  S.mayat = {
    title: 'Mayatnik: energiya qayerga ketadi?', auto: true, dyn: true, live: ['k'], tags: v => [v.p.k ? 'Ishqalanish bor' : 'Ishqalanish yo‘q (ideal holat)', 'm = 1 kg, l = 1 m'],
    ctl: { k: { l: 'Ishqalanish', min: 0, max: 10, st: 1, u: '', dp: 0 }, a0: { l: 'Boshlang‘ich burchak', min: 10, max: 60, st: 5, u: '°', dp: 0 } }, def: { k: 2, a0: 45 }, cam: { t: [0, .85, 0], r: 3.8, th: .2, ph: 1.3 },
    build(v) { const g = v.o, a = L3.cyl(.03, .03, 1.6, 0x475569); a.position.set(0, .8, -.35); const b = L3.box(.06, .06, .42, 0x475569); b.position.set(0, 1.6, -.16); v.root.add(a, b); g.r = new THREE.Group(); g.r.position.y = 1.57; const s = L3.cyl(.008, .008, 1.1, 0x64748b); s.position.y = -.55; const m = L3.sph(.14, 0xf59e0b, { metalness: .3 }); m.position.y = -1.15; g.r.add(s, m); v.root.add(g.r); },
    reset(v) { const g = v.o; g.a = v.p.a0 * Math.PI / 180; g.w = 0; g.U = 0; },
    step(v, h) { const g = v.o, c = v.p.k * .06; g.w += -9.81 * Math.sin(g.a) * h - c * g.w * h; g.a += g.w * h; }, // yarim oshkor Eyler: energiya siljimaydi
    E: v => 9.81 * (1 - Math.cos(v.o.a)) + .5 * v.o.w ** 2, E0: v => 9.81 * (1 - Math.cos(v.p.a0 * Math.PI / 180)),
    draw(v) { v.o.r.rotation.z = v.o.a; const u = S.mayat.E0(v); v.label('a', `${fmt(Math.abs(v.o.a) * 180 / Math.PI, 0)}°`, [.35, 1.5, 0]); return u; },
    read(v) { const E = Math.min(S.mayat.E(v), S.mayat.E0(v)), e0 = S.mayat.E0(v); return [['t', 'Vaqt', v.t, 's', 0], ['E', 'Mexanik energiya', v.p.k ? E : e0, 'J', 2], ['U', 'Ichki energiyaga o‘tgani', v.p.k ? e0 - E : 0, 'J', 2]]; },
    gx: v => v.t, gy: v => { const e0 = S.mayat.E0(v), E = v.p.k ? Math.min(S.mayat.E(v), e0) : e0; return [E, e0 - E]; }, graph: { xl: 't, s', title: 'mexanik va ichki energiya', y: ['mexanik, J', 'ichki, J'], xmax: () => 20, ymax: v => S.mayat.E0(v) * 1.05, dt: .1 },
  };

  // ====================== III–VI boblar ======================
  const rad = Math.PI / 180, UP = () => new THREE.Vector3(0, 1, 0);
  // Ikki nuqta orasidagi sterjen: yorug'lik nuri, ip, quvur
  const seg = (v, color, r = .012, o = {}) => {
    const m = L3.cyl(1, 1, 1, color, Object.assign({ emissive: color, emissiveIntensity: .55 }, o), 10); m.castShadow = false; v.root.add(m);
    return { m, set(a, b, k = 1) { if (!a) { m.visible = false; return; } const A1 = new THREE.Vector3(...a), d = new THREE.Vector3(...b).sub(A1), L = d.length(); m.visible = L > 1e-4; if (!m.visible) return; m.position.copy(A1).addScaledVector(d, .5); m.scale.set(r * k, L, r * k); m.quaternion.setFromUnitVectors(UP(), d.normalize()); } };
  };
  const RED = 0xef4444, BLU = 0x3b82f6, GRN = 0x16a34a, ORN = 0xf59e0b;
  const mesh = (v, m, x, y, z = 0) => { m.position.set(x, y, z); v.root.add(m); return m; };
  const none = { gx: () => 0, gy: () => [] };
  const cap = (c, s, color = '#0891b2') => { c.fillStyle = color; c.font = '13px Inter, sans-serif'; c.textAlign = 'left'; c.fillText(A(s), 62, 15); };

  // =============== 18. To'rt taktli dvigatel ===============
  const TK = [['So‘rish', 'ochiq', 'yopiq', 0x60a5fa], ['Siqish', 'yopiq', 'yopiq', 0xa78bfa], ['Ish yo‘li', 'yopiq', 'yopiq', 0xf97316], ['Chiqarish', 'yopiq', 'ochiq', 0x94a3b8]];
  S.dvig = {
    title: 'To‘rt taktli dvigatel silindri', auto: true, dyn: true, live: ['n'], tags: v => [v.p.tur ? 'Dizel' : 'Benzinli', 'Harakat juda sekinlashtirilgan'],
    ctl: { tur: { l: 'Dvigatel', opts: ['benzinli', 'dizel'] }, n: { l: 'Valning aylanishi', min: 600, max: 6000, st: 100, u: 'marta/min', dp: 0 } }, def: { tur: 0, n: 3000 }, cam: { t: [0, 1.45, 0], r: 5.2, th: .35, ph: 1.35 },
    fi: v => (v.t * 1.5) % (4 * Math.PI), tk: v => Math.min(3, Math.floor(S.dvig.fi(v) / Math.PI)), py(f) { const r = .3, l = .72; return .45 + r * Math.cos(f) + Math.sqrt(l * l - (r * Math.sin(f)) ** 2); },
    build(v) {
      const g = v.o, c = L3.cyl(.46, .46, 1.25, glass(.18)); c.castShadow = false; mesh(v, c, 0, 1.6); g.gas = L3.cyl(.44, .44, 1, 0x60a5fa, { transparent: true, opacity: .55, depthWrite: false }); g.gas.castShadow = false; v.root.add(g.gas);
      g.p = mesh(v, L3.cyl(.44, .44, .16, 0x94a3b8, { metalness: .7, roughness: .3 }), 0, 1); g.rod = seg(v, 0x64748b, .045, { emissiveIntensity: 0 }); g.arm = seg(v, 0x334155, .06, { emissiveIntensity: 0 }); g.w = mesh(v, L3.cyl(.42, .42, .08, 0x475569), 0, .45, -.2); g.w.rotation.x = Math.PI / 2; g.pin = L3.sph(.07, ORN); v.root.add(g.pin);
      g.va = [-.22, .22].map((x, i) => { const q = new THREE.Group(), a = L3.cyl(.1, .1, .03, i ? 0x64748b : 0x2563eb), s = L3.cyl(.02, .02, .35, 0x64748b); s.position.y = .18; q.add(a, s); q.position.set(x, 2.2, 0); v.root.add(q); return q; }); g.sp = L3.sph(.09, 0xfde047, { emissive: 0xfde047, emissiveIntensity: 1 }); mesh(v, g.sp, 0, 2.12);
    },
    reset() { }, step(v) { if (v.t > 60) v.done = true; },
    draw(v) { const g = v.o, f = S.dvig.fi(v), k = S.dvig.tk(v), y = S.dvig.py(f), h = 2.2 - y - .08; g.p.position.y = y; g.gas.scale.y = h; g.gas.position.y = 2.2 - h / 2; g.gas.material.color.setHex(TK[k][3]); const a = [.3 * Math.sin(f), .45 + .3 * Math.cos(f), 0]; g.rod.set(a, [0, y, 0]); g.arm.set([0, .45, 0], a); g.pin.position.set(...a); g.w.rotation.y = f; g.va[0].position.y = k === 0 ? 2.08 : 2.2; g.va[1].position.y = k === 3 ? 2.08 : 2.2; show(g.sp, Math.abs(f - 2 * Math.PI - .15) < .35); g.sp.material.color.setHex(v.p.tur ? 0xfb923c : 0xfde047); v.label('t', `${k + 1}-takt: ${TK[k][0].toLowerCase()}`, [.95, 1.7, 0]); v.label('a', 'kirish', [-.42, 2.62, 0], 'sm'); v.label('b', 'chiqish', [.42, 2.62, 0], 'sm'); v.label('s', g.sp.visible ? (v.p.tur ? 'yoqilg‘i purkaldi' : 'uchqun') : null, [0, 2.85, 0]); },
    read(v) { const k = S.dvig.tk(v); return [['k', 'Takt', TK[k][0], ''], ['v1', 'Kirish klapani', TK[k][1], ''], ['v2', 'Chiqish klapani', TK[k][2], ''], ['p', 'Silindrga kiradi', v.p.tur ? 'faqat havo' : 'havo va benzin bug‘i', ''], ['f', 'Aylanishlar soni', v.p.n / 60, '1/s', 1], ['i', 'Bitta silindrda ish yo‘li', v.p.n / 120, 'marta/s', 1]]; },
    status: v => S.dvig.tk(v) === 2 ? 'Faqat shu taktda gaz foydali ish bajaradi, qolgan uchtasida val inersiya bilan aylanadi.' : '',
  };

  // =============== 19. Isitkich – dvigatel – sovitkich ===============
  const kr = p => { const a = p.t1 + 273, b = p.t2 + 273, m = Math.max(0, 1 - b / a), e = m * p.u / 100; return { a, b, m, e, A: p.Q * e, Q2: p.Q * (1 - e) }; };
  S.karno = {
    title: 'Isitkich, ishchi jism va sovitkich', auto: true, dyn: true, live: ['t1', 't2', 'Q', 'u'], tags: v => [v.p.u >= 100 ? 'Ideal (Karno) dvigatel' : 'Real dvigatel', 'Quvur kengligi issiqlikka mos'],
    ctl: { t1: { l: 'Isitkich temperaturasi', min: 100, max: 1500, st: 1, u: '°C', dp: 0 }, t2: { l: 'Sovitkich temperaturasi', min: -20, max: 95, st: 1, u: '°C', dp: 0 }, Q: { l: 'Isitkichdan olingan Q₁', min: 1, max: 10, st: .5, u: 'kJ', dp: 1 }, u: { l: 'Ideal FIK ning ulushi', min: 20, max: 100, st: 5, u: '%', dp: 0 } }, def: { t1: 477, t2: 27, Q: 5, u: 100 }, cam: { t: [0, 1.05, 0], r: 4.2, th: .3, ph: 1.35 },
    build(v) { const g = v.o; g.h = mesh(v, L3.box(1.5, .4, .7, 0xef4444, { emissive: 0xef4444, emissiveIntensity: .3 }), 0, 1.95); mesh(v, L3.box(1.5, .35, .7, 0x3b82f6), 0, .18); g.w = L3.wheel(.32, .18); mesh(v, g.w, 0, 1.05); g.q1 = seg(v, 0xf97316, 1, { transparent: true, opacity: .75 }); g.q2 = seg(v, 0x60a5fa, 1, { transparent: true, opacity: .75 }); g.a = seg(v, 0x16a34a, 1, { transparent: true, opacity: .8 }); g.d = [0, 1, 2, 3].map(() => { const m = L3.sph(.05, 0xffffff, { emissive: 0xffffff, emissiveIntensity: .5 }); v.root.add(m); return m; }); },
    reset() { }, step() { },
    draw(v) { const g = v.o, k = kr(v.p), w = q => .02 + q / 10 * .22; g.h.material.color.copy(col(k.a)); g.q1.set([0, 1.75, 0], [0, 1.37, 0], w(v.p.Q)); g.q2.set([0, .73, 0], [0, .36, 0], w(k.Q2)); g.a.set(k.A > 0 ? [.32, 1.05, 0] : null, [1.3, 1.05, 0], w(k.A)); g.w.rotation.z = -v.t * 1.5 * (k.e > 0); g.d.forEach((m, i) => { const u = (v.t * .5 + i / 4) % 1, z = .3; i % 2 ? m.position.set(0, 1.75 - .38 * u, z) : m.position.set(0, .73 - .37 * u, z); }); v.label('h', `isitkich: ${fmt(k.a, 0)} K`, [-.95, 2.1, .3]); v.label('c', `sovitkich: ${fmt(k.b, 0)} K`, [-.95, .3, .3]); v.label('a', `A = ${fmt(k.A, 2)} kJ`, [1.15, 1.45, 0]); v.label('1', `Q₁ = ${fmt(v.p.Q, 1)} kJ`, [.62, 1.65, 0]); v.label('2', `Q₂ = ${fmt(k.Q2, 2)} kJ`, [.62, .62, 0]); },
    read(v) { const k = kr(v.p); return [['m', 'Eng katta FIK (T₁ − T₂)/T₁', k.m * 100, '%', 1], ['e', 'Shu dvigatelning FIK i', k.e * 100, '%', 1], ['A', 'Foydali ish A', k.A, 'kJ', 2], ['Q2', 'Sovitkichga berilgan Q₂', k.Q2, 'kJ', 2]]; },
    ...none, graph: { xl: 'isitkich temperaturasi T₁, K', title: 'eng katta FIK ning T₁ ga bog‘liqligi', y: [''], xmax: () => 1800, ymax: () => 100, extra(v, c, X, Y) { const k = kr(v.p); cap(c, 'FIK, %; yuqori chiziq – ideal, pastkisi – shu dvigatel'); curve(c, X, Y, T => 100 * (1 - k.b / T), k.b, 1800, '#94a3b8', 1.6, [5, 4]); curve(c, X, Y, T => v.p.u * (1 - k.b / T), k.b, 1800, '#0891b2', 2.6); dot(c, X(k.a), Y(k.e * 100)); } },
  };

  // =============== 20. Avtomobil: quvvat, yoqilg'i, CO₂ ===============
  const YK = [['benzin', 46e6, 700, 3.1], ['dizel yoqilg‘isi', 42e6, 840, 3.2]];
  const av = p => { const y = YK[p.yo], t = p.s / p.v * 3600, W = p.P * 1e3 * t, m = W / (p.eta / 100) / y[1]; return { t, W, m, V: m / y[2] * 1e3, co: m * y[3] }; };
  S.avto = {
    title: 'Avtomobil: quvvat, yoqilg‘i sarfi va CO₂', auto: true, dyn: true, tags: v => [YK[v.p.yo][0], 'Tezlik o‘zgarmas'],
    ctl: { yo: { l: 'Yoqilg‘i', opts: YK.map(y => y[0]) }, v: { l: 'Tezlik', min: 30, max: 130, st: 1, u: 'km/h', dp: 0 }, P: { l: 'Foydali quvvat', min: 5, max: 80, st: 1, u: 'kW', dp: 0 }, eta: { l: 'FIK', min: 15, max: 50, st: 1, u: '%', dp: 0 }, s: { l: 'Yo‘l', min: 1, max: 200, st: 1, u: 'km', dp: 0 } }, def: { yo: 0, v: 90, P: 24, eta: 30, s: 100 }, cam: { t: [0, .75, 0], r: 4.6, th: .35, ph: 1.2 }, f: v => Math.min(1, v.t / 6),
    build(v) { const g = v.o, r = L3.box(3.6, .02, 1, 0x475569); r.position.y = .01; v.root.add(r); g.c = new THREE.Group(); const a = L3.box(.8, .18, .4, 0x2563eb), b = L3.box(.42, .16, .36, 0x93c5fd); a.position.y = .22; b.position.set(-.03, .38, 0); g.c.add(a, b); g.wh = [[-.26, .2], [.26, .2], [-.26, -.2], [.26, -.2]].map(([x, z]) => { const w = L3.wheel(.11, .07); w.position.set(x, .13, z); g.c.add(w); return w; }); v.root.add(g.c); g.can = L3.box(.36, 1, .3, 0xdc2626, { transparent: true, opacity: .85 }); g.co = L3.sph(1, 0x94a3b8, { transparent: true, opacity: .55, depthWrite: false }); v.root.add(g.can, g.co); },
    reset() { }, step(v) { if (v.t > 6.2) v.done = true; },
    draw(v) { const g = v.o, q = av(v.p), f = S.avto.f(v); g.c.position.x = -1.3 + 2.6 * f; g.wh.forEach(w => { w.rotation.z = -f * 24; }); const h = clamp(q.V * (1 - f) / 25, .01, 1.4); g.can.scale.y = h; g.can.position.set(-1.35, .03 + h / 2, -.8); const V = q.co * f / 44 * 24, R1 = Math.max(.02, Math.cbrt(V * 3 / 4 / Math.PI) * .32); g.co.scale.setScalar(R1); g.co.position.set(.9, .1 + R1, -1 - R1 * .4); v.label('y', `yoqilg‘i: ${fmt(q.V * (1 - f), 1)} l`, [-1.35, h + .28, -.8]); v.label('c', f > .02 ? `CO₂: ${fmt(q.co * f, 1)} kg` : null, [.9, .3 + 2 * R1, -1]); },
    read(v) { const q = av(v.p), f = S.avto.f(v); return [['s', 'Bosilgan yo‘l', v.p.s * f, 'km', 1], ['t', 'Vaqt', q.t * f / 60, 'min', 1], ['W', 'Foydali ish A = Pt', q.W * f / 1e6, 'MJ', 1], ['m', 'Yongan yoqilg‘i m = Pt/(ηq)', q.m * f, 'kg', 2], ['V', 'Hajmi', q.V * f, 'l', 2], ['co', 'Havoga chiqqan CO₂', q.co * f, 'kg', 1]]; },
    gx: v => v.p.s * S.avto.f(v), gy: v => { const q = av(v.p), f = S.avto.f(v); return [q.m * f, q.co * f]; }, graph: { xl: 'yo‘l, km', title: 'yoqilg‘i va CO₂ massasi', y: ['yoqilg‘i, kg', 'CO₂, kg'], xmax: v => v.p.s, ymax: v => av(v.p).co * 1.05, dt: .01 },
  };

  // =============== 21. Sirt taranglik: qo'zg'aluvchan sim ===============
  const SY = [['suv', .073], ['sovunli suv', .04], ['kerosin', .024], ['o‘simlik yog‘i', .033]];
  S.sirt = {
    title: 'Suyuqlik pardasi va qo‘zg‘aluvchan sim', auto: true, dyn: true, tags: ['Pardaning ikki sirti bor: F = 2σl', 'g = 9,8 m/s²'],
    ctl: { sy: { l: 'Suyuqlik', opts: SY.map(s => s[0]) }, l: { l: 'Sim uzunligi', min: 2, max: 10, st: .5, u: 'cm', dp: 1 }, m: { l: 'Osilgan yuk (sim bilan)', min: .05, max: 1.5, st: .05, u: 'g', dp: 2 } }, def: { sy: 1, l: 5, m: .3 }, cam: { t: [0, 1, 0], r: 3.6, th: .25, ph: 1.4 },
    F: p => 2 * SY[p.sy][1] * p.l * 10, G: p => p.m * 9.8, // mN
    build(v) { const g = v.o; g.f = ['l', 'r', 't'].map(() => seg(v, 0x64748b, .025, { emissiveIntensity: 0 })); g.bar = seg(v, 0xdc2626, .03, { emissiveIntensity: .1 }); g.film = L3.box(1, 1, .01, 0x67e8f9, { transparent: true, opacity: .4, depthWrite: false }); g.film.castShadow = false; v.root.add(g.film); g.w = L3.cyl(.12, .14, .2, 0x334155, { metalness: .5 }); g.ip = seg(v, 0x64748b, .008); v.root.add(g.w); g.u = L3.arrow(GRN); g.d = L3.arrow(RED); v.root.add(g.u, g.d); },
    reset(v) { v.o.y = 1.25; }, step(v, h) { const g = v.o, d = S.sirt.F(v.p) - S.sirt.G(v.p); g.y += clamp(d / 6, -1, 1) * .5 * h; if (g.y > 1.72) { g.y = 1.72; v.done = true; } if (g.y < .62) { g.y = .62; g.uz = true; v.done = true; } },
    draw(v) { const g = v.o, w = .2 + v.p.l * .11, x = w / 2, y = g.y, br = y <= .621; g.f[0].set([-x, .5, 0], [-x, 1.85, 0]); g.f[1].set([x, .5, 0], [x, 1.85, 0]); g.f[2].set([-x, 1.85, 0], [x, 1.85, 0]); g.bar.set([-x, y, 0], [x, y, 0]); show(g.film, !br); g.film.scale.set(w, 1.85 - y, 1); g.film.position.y = (1.85 + y) / 2; const k = .6 + .5 * Math.cbrt(v.p.m); g.w.scale.setScalar(k); g.w.position.y = y - .34; g.ip.set([0, y, 0], [0, y - .28, 0]); L3.setArrow(g.u, [.1, y, .06], [0, 1, 0], br ? .01 : .06 * S.sirt.F(v.p)); L3.setArrow(g.d, [.22, y, .06], [0, -1, 0], .06 * S.sirt.G(v.p)); v.label('F', br ? 'parda uzildi' : 'F = 2σl', [-.3, y + .2, .06]); v.label('G', 'mg', [.42, y - .2, .06]); },
    read(v) { const p = v.p, F = S.sirt.F(p), G = S.sirt.G(p); return [['s', 'σ', SY[p.sy][1] * 1e3, 'mN/m', 0], ['F', 'Tortish kuchi F = 2σl', F, 'mN', 2], ['G', 'Yuk og‘irligi mg', G, 'mN', 2], ['m', 'Ushlab tura oladigan yuk', F / 9.8, 'g', 2]]; },
    ...none, graph: { xl: 'sim uzunligi l, cm', title: 'sirt taranglik kuchi', y: [''], xmax: () => 10, ymax: () => 15, extra(v, c, X, Y) { cap(c, 'F, mN; uzuq chiziq – yuk og‘irligi'); curve(c, X, Y, l => 20 * SY[v.p.sy][1] * l, 0, 10, '#0891b2', 2.6); curve(c, X, Y, () => S.sirt.G(v.p), 0, 10, '#e11d48', 1.6, [5, 4]); dot(c, X(v.p.l), Y(S.sirt.F(v.p))); } },
    status: v => { const d = S.sirt.F(v.p) - S.sirt.G(v.p); return Math.abs(d) < .02 ? 'Kuchlar teng: sim muvozanatda.' : d > 0 ? 'Sirt taranglik kuchi katta: parda yig‘ilib, simni ko‘taradi.' : 'Yuk og‘irroq: sim pastga tushib, parda uziladi.'; },
  };

  // =============== 22. Kapillyarlar ===============
  const KP = [['suv', .073, 1000, 0x3b82f6], ['kerosin', .024, 800, 0xfbbf24], ['simob', -.36, 13600, 0x94a3b8]], GG = [['Yer', 9.8], ['Oy', 1.63]];
  const kh = (p, r) => 2 * KP[p.sy][1] / (KP[p.sy][2] * GG[p.g][1] * r * 1e-3) * 1e3; // mm; simob: σcosθ
  S.kapil = {
    title: 'Ingichka naychalarda suyuqlik sathi', tags: v => [`${GG[v.p.g][0]}: g = ${fmt(GG[v.p.g][1], 1)} m/s²`, 'Naycha eni kattalashtirilgan'],
    ctl: { sy: { l: 'Suyuqlik', opts: KP.map(k => k[0]) }, r: { l: 'Eng ingichka naycha radiusi r', min: .2, max: 1, st: .05, u: 'mm', dp: 2 }, g: { l: 'Qayerda', opts: GG.map(q => q[0]) } }, def: { sy: 0, r: .5, g: 0 }, cam: { t: [0, 1.1, 0], r: 4.3, th: .25, ph: 1.35 },
    build(v) { const g = v.o, tr = L3.box(2.6, .6, .8, glass(.16)); tr.castShadow = false; mesh(v, tr, 0, .32); g.w = L3.box(2.56, .5, .76, 0x3b82f6, { transparent: true, opacity: .5, depthWrite: false }); g.w.castShadow = false; mesh(v, g.w, 0, .27); g.t = [-.8, 0, .8].map(x => { const a = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 2, 32, 1, true), L3.M(0x9fd0ff, { transparent: true, opacity: .3, side: THREE.DoubleSide, depthWrite: false })); mesh(v, a, x, 1.15); const w = L3.cyl(1, 1, 1, 0x3b82f6, { transparent: true, opacity: .85 }); mesh(v, w, x, 1); return { a, w, x }; }); },
    draw(v) { const g = v.o, p = v.p, c = KP[p.sy][3]; g.w.material.color.setHex(c); g.t.forEach((t, i) => { const r = p.r * [1, 2, 4][i], R1 = Math.min(.3, .05 + r * .06), h = kh(p, r), top = clamp(.52 + h / 50, .2, 2.12); t.a.scale.set(R1, 1, R1); t.w.scale.set(R1 * .94, top - .16, R1 * .94); t.w.position.y = .16 + (top - .16) / 2; t.w.material.color.setHex(c); v.label('h' + i, `${fmt(h, 1)} mm`, [t.x + .02, Math.max(top, .55) + .22, .1]); v.label('r' + i, `r = ${fmt(r, 1)} mm`, [t.x, .12, .5], 'sm'); }); },
    read(v) { const p = v.p, k = KP[p.sy]; return [['s', p.sy === 2 ? 'σ (ho‘llamaydi)' : 'σ', p.sy === 2 ? 470 : k[1] * 1e3, 'mN/m', 0], ['ro', 'Zichlik ρ', k[2], 'kg/m³', 0], ...[1, 2, 4].map((q, i) => ['h' + i, `h, r = ${fmt(p.r * q, 2)} mm`, kh(p, p.r * q), 'mm', 1])]; },
    ...none, graph: { xl: 'radius r, mm', title: 'ko‘tarilish balandligi', y: [''], xmax: () => 4, ymax: v => Math.max(1, kh(v.p, .2)), ymin: v => Math.min(0, kh(v.p, .2)), extra(v, c, X, Y) { cap(c, 'h, mm'); curve(c, X, Y, r => kh(v.p, r), .2, 4, '#0891b2', 2.6); [1, 2, 4].forEach(q => dot(c, X(v.p.r * q), Y(kh(v.p, v.p.r * q)))); } },
    status: v => v.p.sy === 2 ? 'Simob shishani ho‘llamaydi: ingichka naychada sathi pasayadi.' : '',
  };

  // =============== 23. Kristall va amorf jism ===============
  const krT = p => p.rej ? 2.2 * p.q : p.q < 40 ? 3 * p.q : p.q < 65 ? 120 : 120 + 2.6 * (p.q - 65), krF = p => p.rej ? clamp((p.q - 20) / 70, 0, 1) : clamp((p.q - 40) / 25, 0, 1);
  S.kristall = {
    title: 'Kristall va amorf jismni isitish', auto: true, dyn: true, live: ['q'], tags: ['Zarralar shartli kattalashtirilgan', 'Shartli modda: erish nuqtasi 120 °C'],
    ctl: { rej: { l: 'Tuzilish', opts: ['kristall', 'amorf'] }, q: { l: 'Berilgan issiqlik', min: 0, max: 100, st: 1, u: '%', dp: 0 } }, def: { rej: 0, q: 10 }, cam: { t: [0, .8, 0], r: 3.4, th: .5, ph: 1.15 },
    build(v) { const g = v.o; g.s = []; for (let i = 0; i < 6; i++) for (let j = 0; j < 5; j++) for (let k = 0; k < 4; k++) g.s.push([(i - 2.5) * .24, .3 + j * .24, (k - 1.5) * .24, ...[0, 0, 0, 0, 0, 0].map(() => Math.random() * 2 - 1)]); g.im = new THREE.InstancedMesh(new THREE.SphereGeometry(.085, 14, 10), L3.M(0x38bdf8, { roughness: .3 }), g.s.length); g.im.frustumCulled = false; v.root.add(g.im); },
    reset() { }, step() { },
    draw(v) { const g = v.o, p = v.p, f = krF(p), T = krT(p), a = .008 + T * .00012, m = new THREE.Matrix4(); g.s.forEach((s, i) => { const o = p.rej ? .06 + .1 * f : .14 * f, w = v.t * 9, d = f * .25 * v.t; m.makeTranslation(s[0] + s[3] * o + a * Math.sin(w * (1 + .2 * s[6]) + i) + f * .1 * Math.sin(d * 3 + i), Math.max(.1, (s[1] - .3) * (1 - .25 * f) + .3 + s[4] * o + a * Math.sin(w * 1.1 + 2 * i) - .15 * f), s[2] + s[5] * o + a * Math.cos(w + 3 * i) + f * .1 * Math.cos(d * 2 + 2 * i)); g.im.setMatrixAt(i, m); }); g.im.instanceMatrix.needsUpdate = true; g.im.material.color.copy(col(200 + T * 1.8)); v.label('T', `t = ${fmt(T, 0)} °C`, [.95, 1.5, 0]); },
    read(v) { const f = krF(v.p); return [['t', 'Temperatura', krT(v.p), '°C', 0], ['f', v.p.rej ? 'Yumshash darajasi' : 'Erigan qismi', f * 100, '%', 0], ['h', 'Holati', f === 0 ? 'qattiq' : f === 1 ? 'suyuq' : v.p.rej ? 'yumshoq, qovushqoq' : 'qattiq va suyuq birga', '']]; },
    ...none, graph: { xl: 'berilgan issiqlik, %', title: 'isitish grafigi', y: [''], xmax: () => 100, ymax: () => 230, extra(v, c, X, Y) { cap(c, 't, °C; uzuq chiziq – boshqa tuzilishli jism'); [0, 1].forEach(r => curve(c, X, Y, q => krT({ rej: r, q }), 0, 100, r === v.p.rej ? '#0891b2' : '#94a3b8', r === v.p.rej ? 2.6 : 1.4, r === v.p.rej ? null : [5, 4])); dot(c, X(v.p.q), Y(krT(v.p))); } },
    status: v => { const f = krF(v.p); return f > 0 && f < 1 ? (v.p.rej ? 'Amorf jism asta-sekin yumshaydi: aniq erish temperaturasi yo‘q.' : 'Issiqlik berilmoqda, lekin temperatura o‘zgarmayapti: energiya panjarani buzishga ketadi.') : ''; },
  };

  // =============== 24. Guk qonuni ===============
  const EM = [['po‘lat', 190, 0x64748b], ['mis', 110, 0xc2703d], ['alyuminiy', 70, 0xcbd5e1]];
  const gk = p => { const s = p.F / p.S, e = s / (EM[p.md][1] * 1e3); return { s, e, d: e * p.l * 1e3 }; }; // MPa, –, mm
  S.guk = {
    title: 'Simning cho‘zilishi', tags: ['Uzayish 100 marta kattalashtirilgan', 'Elastik deformatsiya'],
    ctl: { md: { l: 'Material', opts: EM.map(e => e[0]) }, F: { l: 'Cho‘zuvchi kuch', min: 0, max: 1000, st: 10, u: 'N', dp: 0 }, S: { l: 'Ko‘ndalang kesim', min: 1, max: 20, st: .5, u: 'mm²', dp: 1 }, l: { l: 'Boshlang‘ich uzunlik', min: 1, max: 4, st: .1, u: 'm', dp: 1 } }, def: { md: 0, F: 500, S: 10, l: 4 }, cam: { t: [0, 1.15, 0], r: 4.2, th: .3, ph: 1.4 },
    build(v) { const g = v.o; mesh(v, L3.box(1.8, .1, .5, 0x475569), 0, 2.45); g.a = seg(v, 0x64748b, 1, { emissiveIntensity: .05 }); g.b = seg(v, 0x64748b, 1, { emissiveIntensity: .05 }); g.w = L3.box(.3, .26, .3, 0x334155); v.root.add(g.w); g.d = L3.arrow(RED); v.root.add(g.d); g.ln = seg(v, 0x94a3b8, .006); },
    draw(v) { const g = v.o, p = v.p, k = gk(p), L0 = .3 * p.l, r = .012 + .004 * Math.sqrt(p.S), y0 = 2.4, y = y0 - L0, y1 = Math.max(.45, y - k.d * .1 * .3); [g.a, g.b].forEach(s => s.m.material.color.setHex(EM[p.md][2])); g.a.set([-.5, y0, 0], [-.5, y, 0], r); g.b.set([.3, y0, 0], [.3, y1, 0], r); g.ln.set([-.6, y, 0], [.75, y, 0]); const q = .5 + .7 * Math.cbrt(p.F / 1000); g.w.scale.setScalar(q); g.w.position.set(.3, y1 - .13 * q, 0); L3.setArrow(g.d, [.3, y1 - .26 * q, 0], [0, -1, 0], p.F ? .05 + p.F / 2500 : .001); v.label('a', 'yuksiz sim', [-.75, 2.1, 0]); v.label('d', `Δl = ${fmt(k.d, 2)} mm`, [.95, (y + y1) / 2 + .1, 0]); v.label('F', `F = ${fmt(p.F, 0)} N`, [.85, y1 - .2, 0]); },
    read(v) { const k = gk(v.p); return [['s', 'Kuchlanish σ = F/S', k.s, 'MPa', 1], ['e', 'Nisbiy uzayish ε = Δl/l₀', k.e * 100, '%', 4], ['E', 'Yung moduli E', EM[v.p.md][1], 'GPa', 0], ['d', 'Uzayish Δl', k.d, 'mm', 2]]; },
    ...none, graph: { xl: 'nisbiy uzayish ε, 10⁻³', title: 'kuchlanish va nisbiy uzayish', y: [''], xmax: () => 2, ymax: () => 200, extra(v, c, X, Y) { cap(c, 'σ, MPa; qalin chiziq – tanlangan material'); EM.forEach((e, i) => curve(c, X, Y, x => e[1] * x, 0, Math.min(2, 200 / e[1]), i === v.p.md ? '#0891b2' : '#94a3b8', i === v.p.md ? 2.8 : 1.3, i === v.p.md ? null : [5, 4])); const k = gk(v.p); if (k.s <= 200 && k.e <= .002) dot(c, X(k.e * 1e3), Y(k.s)); } },
    status: v => gk(v.p).s > [170, 100, 50][v.p.md] ? 'Kuchlanish katta: real sim qoldiq cho‘zilishi yoki uzilishi mumkin, Guk qonuni bu yerda ishonchsiz.' : '',
  };

  // =============== 25. Muz – suv – bug' ===============
  const ag = (p, Q) => { // Q — J; qaytaradi: t, erigan ulush, bug'langan ulush, bosqich
    const m = p.m; let q = Q; const a = -2100 * m * p.t0; if (q < a) return { t: p.t0 + q / (2100 * m), e: 0, b: 0, k: 0 }; q -= a; const l = 334e3 * m; if (q < l) return { t: 0, e: q / l, b: 0, k: 1 }; q -= l; const w = 42e4 * m; if (q < w) return { t: q / (4200 * m), e: 1, b: 0, k: 2 }; q -= w; return { t: 100, e: 1, b: Math.min(1, q / (23e5 * m)), k: 3 };
  };
  const agM = p => p.m * (-2100 * p.t0 + 334e3 + 42e4 + 23e5), AK = ['muz isiydi', 'muz eriydi', 'suv isiydi', 'suv qaynaydi'];
  S.agregat = {
    title: 'Muzdan bug‘gacha', auto: true, dyn: true, tags: ['Bosim 100 kPa', 'Issiqlik isrofi yo‘q', 'Vaqt tezlashtirilgan'],
    ctl: { m: { l: 'Muz massasi', min: .1, max: 2, st: .1, u: 'kg', dp: 1 }, N: { l: 'Isitgich quvvati', min: 500, max: 3000, st: 100, u: 'W', dp: 0 }, t0: { l: 'Muzning boshlang‘ich temperaturasi', min: -40, max: 0, st: 1, u: '°C', dp: 0 } }, def: { m: 1, N: 2000, t0: -20 }, cam: { t: [0, .85, 0], r: 3.8, th: .4, ph: 1.2 },
    k: p => agM(p) / p.N / 24, Q: v => Math.min(agM(v.p), v.p.N * v.t * S.agregat.k(v.p)),
    build(v) { const g = v.o; mesh(v, L3.cyl(.62, .68, .12, 0x334155), 0, .06); const pl = L3.cyl(.5, .5, .03, 0xef4444, { emissive: 0xef4444, emissiveIntensity: .6 }); mesh(v, pl, 0, .135); g.bk = beaker(v, 0, .48, 1, .15); g.ice = L3.box(1, 1, 1, 0xe0f2fe, { transparent: true, opacity: .88 }); v.root.add(g.ice); g.th = thermo(v, .3, .35, 0); g.st = [...Array(26)].map((_, i) => { const m = L3.sph(.05 + (i % 3) * .02, 0xe2e8f0, { transparent: true, opacity: .45, depthWrite: false }); m.castShadow = false; v.root.add(m); return m; }); },
    reset() { }, step(v) { if (v.t > 24) v.done = true; },
    draw(v) { const g = v.o, p = v.p, s = ag(p, S.agregat.Q(v)), lv = m => m / 2 * .75; g.bk.fill(.01 + lv(p.m * s.e * (1 - s.b)), s.t); show(g.bk.w, s.e > 0 && s.b < 1); const a = .62 * Math.cbrt(p.m * (1 - s.e) / 2); show(g.ice, s.e < 1); g.ice.scale.setScalar(Math.max(.01, a)); g.ice.position.set(-.06, .17 + a / 2 + Math.max(0, lv(p.m * s.e) - a * .9), 0); g.th.set(Math.max(0, s.t)); g.st.forEach((m, i) => { show(m, s.k === 3 && s.b < 1); const u = (v.t * .5 + i / 26) % 1; m.position.set(.35 * Math.sin(i * 2.4) * (1 + u), .3 + lv(p.m * (1 - s.b)) + u * 1.3, .3 * Math.cos(i * 1.7)); }); v.label('t', `t = ${fmt(s.t, 0)} °C`, [.95, 1.35, 0]); v.label('k', s.b >= 1 ? 'hammasi bug‘ga aylandi' : AK[s.k], [-.95, 1.35, 0]); },
    read(v) { const Q = S.agregat.Q(v), s = ag(v.p, Q); return [['Q', 'Berilgan issiqlik Q', Q / 1e3, 'kJ', 0], ['tm', 'Real vaqt', Q / v.p.N / 60, 'min', 1], ['t', 'Temperatura', s.t, '°C', 1], ['mz', 'Muz', v.p.m * (1 - s.e), 'kg', 2], ['sv', 'Suv', v.p.m * s.e * (1 - s.b), 'kg', 2], ['bg', 'Bug‘', v.p.m * s.b, 'kg', 2]]; },
    gx: v => S.agregat.Q(v) / 1e3, gy: v => [ag(v.p, S.agregat.Q(v)).t], graph: { xl: 'Q, kJ', title: 'isitish grafigi', y: ['t, °C'], xmax: v => agM(v.p) / 1e3, ymax: () => 110, ymin: v => v.p.t0, dt: .1 },
    status: v => { const s = ag(v.p, S.agregat.Q(v)); return s.k === 1 ? 'Erish: temperatura 0 °C da turibdi, issiqlik panjarani buzishga ketmoqda.' : s.k === 3 ? 'Qaynash: temperatura 100 °C da turibdi. Bu bosqich eng ko‘p energiya oladi.' : ''; },
  };

  // =============== 26. Havo namligi ===============
  const pt = t => 611.2 * Math.exp(17.62 * t / (243.12 + t)), ro0 = t => 2.166 * pt(t) / (t + 273.15); // Pa; g/m³ (Magnus formulasi)
  const tr = r => { let a = -30, b = 60; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; ro0(m) > r ? b = m : a = m; } return a; };
  S.namlik = {
    title: 'Havodagi bug‘ va shudring nuqtasi', auto: true, dyn: true, live: ['t', 'ro', 'tb'], tags: ['Nuqtalar – bug‘ molekulalari (shartli)', 'Banka sovuq suv bilan to‘la'],
    ctl: { t: { l: 'Havo temperaturasi', min: 5, max: 35, st: 1, u: '°C', dp: 0 }, ro: { l: 'Absolyut namlik ρ', min: 2, max: 30, st: .1, u: 'g/m³', dp: 1 }, tb: { l: 'Banka temperaturasi', min: 0, max: 30, st: 1, u: '°C', dp: 0 } }, def: { t: 20, ro: 8.3, tb: 12 }, cam: { t: [0, .75, 0], r: 3.9, th: .35, ph: 1.2 },
    ish: p => Math.min(p.ro, ro0(p.t)),
    build(v) { const g = v.o, b = L3.box(2.4, 1.5, 1.2, glass(.07)); b.castShadow = b.receiveShadow = false; mesh(v, b, 0, .78); edges(v, 2.4, 1.5, 1.2, .78); g.can = mesh(v, L3.cyl(.2, .2, .55, 0xcbd5e1, { metalness: .8, roughness: .25 }), .65, .32); g.dr = [...Array(50)].map((_, i) => { const m = L3.sph(.016 + (i % 4) * .005, 0x38bdf8, { transparent: true, opacity: .85, roughness: .1 }), a = i * 2.4; m.position.set(.65 + .205 * Math.sin(a), .08 + (i * .37 % 1) * .48, .205 * Math.cos(a)); m.castShadow = false; v.root.add(m); return m; }); g.fog = L3.box(2.38, 1.48, 1.18, 0xe2e8f0, { transparent: true, opacity: .4, depthWrite: false }); g.fog.castShadow = false; mesh(v, g.fog, 0, .78); },
    reset(v) { const g = v.o; g.gas = g.gas || Gas(v, 150, .018, 0x38bdf8); g.gas.init(S.namlik.bx); }, bx: [-1.18, .5, .05, 1.5, -.58, .58], step(v, h) { v.o.gas.step(h, .7, S.namlik.bx); },
    draw(v) { const g = v.o, p = v.p, r = S.namlik.ish(p), td = tr(r), n = p.tb < td ? Math.min(50, Math.round((td - p.tb) * 5) + 4) : 0; g.gas.draw(null, Math.round(r / 30 * 150)); g.dr.forEach((m, i) => show(m, i < n)); show(g.fog, p.ro > ro0(p.t) + .05); g.fog.material.opacity = clamp((p.ro - ro0(p.t)) / 30, .06, .45); v.label('t', `havo: ${fmt(p.t, 0)} °C`, [-.7, 1.75, 0]); v.label('b', `banka: ${fmt(p.tb, 0)} °C`, [.65, .95, 0]); },
    read(v) { const p = v.p, r = S.namlik.ish(p); return [['r0', 'To‘yingan bug‘ zichligi ρ₀', ro0(p.t), 'g/m³', 1], ['r', 'Havodagi bug‘ ρ', r, 'g/m³', 1], ['f', 'Nisbiy namlik φ', 100 * r / ro0(p.t), '%', 0], ['td', 'Shudring nuqtasi', tr(r), '°C', 1]]; },
    ...none, graph: { xl: 't, °C', title: 'to‘yingan bug‘ zichligi', y: [''], xmax: () => 35, ymax: () => 40, extra(v, c, X, Y) { const r = S.namlik.ish(v.p), td = tr(r); cap(c, 'ρ, g/m³; egri chiziq – to‘yingan bug‘'); curve(c, X, Y, ro0, 0, 35, '#0891b2', 2.6); if (td > 0) { curve(c, X, Y, () => r, td, v.p.t, '#e11d48', 1.6, [5, 4]); dot(c, X(td), Y(r)); } dot(c, X(v.p.t), Y(r)); } },
    status: v => v.p.ro > ro0(v.p.t) + .05 ? 'Bug‘ to‘yindi: ortiqchasi mayda tomchilarga – tumanga aylanadi.' : v.p.tb < tr(v.p.ro) ? 'Banka shudring nuqtasidan sovuq: sirtida tomchilar paydo bo‘ldi.' : 'Banka quruq: uning temperaturasi shudring nuqtasidan yuqori.',
  };

  // =============== 27. Fizo tajribasi ===============
  const C0 = 299792458, fz = p => { const tau = 2 * p.l * 1e3 / C0, s = (p.N * p.nu * tau) % 1; return { tau, s, I: Math.abs(1 - 2 * s), n1: C0 / (4 * p.N * p.l * 1e3) }; };
  S.fizo = {
    title: 'Fizo tajribasi: tishli g‘ildirak', auto: true, dyn: true, live: ['nu', 'l', 'N'], tags: ['Masshtab shartli', 'Rasmda tishlar kam ko‘rsatilgan'],
    ctl: { nu: { l: 'G‘ildirak aylanishi', min: 0, max: 40, st: .1, u: '1/s', dp: 1 }, l: { l: 'Ko‘zgugacha masofa', min: 4, max: 15, st: .001, u: 'km', dp: 3 }, N: { l: 'Tishlar soni', min: 300, max: 1000, st: 10, u: 'ta', dp: 0 } }, def: { nu: 5, l: 8.633, N: 720 }, cam: { t: [0, .85, 0], r: 4.3, th: .45, ph: 1.25 },
    build(v) { const g = v.o; g.w = new THREE.Group(); const d = L3.cyl(.52, .52, .05, 0x94a3b8, { metalness: .6 }); d.rotation.z = Math.PI / 2; g.w.add(d); for (let i = 0; i < 16; i++) { const b = L3.box(.05, .14, .11, 0x94a3b8, { metalness: .6 }), a = i * Math.PI / 8; b.position.set(0, .57 * Math.cos(a), .57 * Math.sin(a)); b.rotation.x = a; g.w.add(b); } g.w.position.set(-.55, .7, 0); v.root.add(g.w); mesh(v, L3.box(.05, .7, .7, 0xbfdbfe, { metalness: .9, roughness: .1 }), 1.7, 1.28); mesh(v, L3.box(.26, .2, .2, 0xf59e0b), -1.75, 1.28); g.b1 = seg(v, 0xfacc15, .016); g.b2 = seg(v, 0xfde68a, .016, { transparent: true }); g.eye = mesh(v, L3.sph(.12, 0xfde68a, { emissive: 0xfde047, emissiveIntensity: 1 }), -1.5, 1.05, .35); },
    reset() { }, step() { },
    draw(v) { const g = v.o, q = fz(v.p); g.w.rotation.x = v.t * v.p.nu * .12; g.b1.set([-1.6, 1.28, 0], [1.67, 1.28, 0]); g.b2.set([1.67, 1.26, .05], [-1.4, 1.1, .3]); g.b2.m.material.opacity = .08 + .92 * q.I; g.eye.material.emissiveIntensity = q.I; g.eye.material.color.setHSL(.13, .9, .1 + .6 * q.I); v.label('m', 'ko‘zgu', [1.7, 1.85, 0]); v.label('s', 'chiroq', [-1.75, 1.55, 0]); v.label('e', `ko‘rinayotgan yorug‘lik: ${fmt(100 * q.I, 0)} %`, [-1.35, .85, .5]); v.label('l', `l = ${fmt(v.p.l, 2)} km`, [.7, 1.5, 0]); },
    read(v) { const q = fz(v.p); return [['t', 'Nur borib qaytadigan vaqt', q.tau * 1e6, 'µs', 1], ['s', 'Shu vaqtda g‘ildirak burilishi', q.s, 'qadam', 2], ['I', 'Yorqinlik', q.I * 100, '%', 0], ['c', 'c = 4Nlν (birinchi qorong‘ilikda)', sci(4 * v.p.N * v.p.l * 1e3 * v.p.nu, 2), 'm/s']]; },
    ...none, graph: { xl: 'aylanish chastotasi, 1/s', title: 'yorqinlik', y: [''], xmax: () => 40, ymax: () => 100, extra(v, c, X, Y) { cap(c, 'yorqinlik, %'); curve(c, X, Y, n => 100 * fz({ ...v.p, nu: n }).I, 0, 40, '#0891b2', 2.4); dot(c, X(v.p.nu), Y(100 * fz(v.p).I)); } },
    status: v => { const q = fz(v.p); return q.I < .04 ? 'Yorug‘lik ko‘rinmayapti: qaytgan nur tirqishga emas, tishga tushdi.' : ''; },
  };

  // =============== 28. Yassi ko'zgu ===============
  S.kozgu = {
    title: 'Yassi ko‘zgu', tags: v => [v.p.rej ? 'Tasvir mavhum' : 'Burchaklar perpendikulyardan o‘lchanadi'],
    ctl: { rej: { l: 'Ko‘rinish', opts: ['nurning qaytishi', 'tasvir yasash'] }, al: { l: 'Tushish burchagi α', min: 0, max: 85, st: 1, u: '°', dp: 0, k: p => !p.rej }, a: { l: 'Buyumdan ko‘zgugacha', min: 20, max: 150, st: 5, u: 'cm', dp: 0, k: p => p.rej } }, def: { rej: 0, al: 40, a: 60 }, cam: { t: [0, .85, 0], r: 4, th: .15, ph: 1.4 },
    build(v) { const g = v.o; g.A = new THREE.Group(); g.B = new THREE.Group(); v.root.add(g.A, g.B); const m = L3.box(2.6, .05, .8, 0xbfdbfe, { metalness: .9, roughness: .08 }); m.position.y = .1; g.A.add(m); const k = L3.box(.04, 1.5, .9, 0xbfdbfe, { metalness: .8, roughness: .1, transparent: true, opacity: .55 }); k.position.set(0, .8, 0); g.B.add(k); g.i = seg(v, RED, .016); g.o = seg(v, BLU, .016); g.n = seg(v, 0x94a3b8, .007); g.x = [0, 1, 2, 3].map(i => seg(v, i < 2 ? RED : BLU, .01)); g.y = [0, 1].map(() => seg(v, 0x94a3b8, .007)); g.b = [1, .4].map(o => { const q = new THREE.Group(), s = L3.cyl(.04, .04, .5, 0x16a34a, { transparent: true, opacity: o }), c = L3.cyl(0, .1, .2, 0xf59e0b, { transparent: true, opacity: o }); s.position.y = .3; c.position.y = .65; q.add(s, c); g.B.add(q); return q; }); g.e = L3.sph(.06, 0x1f2937); g.B.add(g.e); },
    draw(v) {
      const g = v.o, p = v.p; show(g.A, !p.rej); show(g.B, p.rej); ['F', 'n', 'a', 'g', 'b', 't', 'e'].forEach(k => v.label(k, null)); [g.i, g.o, g.n, ...g.x, ...g.y].forEach(s => s.set(null));
      if (!p.rej) { const s = Math.sin(p.al * rad), c = Math.cos(p.al * rad), L = 1.4, y = .13; g.i.set([-L * s, y + L * c, 0], [0, y, 0]); g.o.set([0, y, 0], [L * s, y + L * c, 0]); g.n.set([0, y, 0], [0, 1.6, 0]); const h = p.al / 2 * rad; v.label('a', `α = ${fmt(p.al, 0)}°`, [-.75 * Math.sin(h) - .18, y + .75 * Math.cos(h), 0]); v.label('g', `γ = ${fmt(p.al, 0)}°`, [.75 * Math.sin(h) + .18, y + .75 * Math.cos(h), 0]); return; }
      const d = p.a / 100, E = [-.9, .45, .35]; g.b[0].position.set(-d, .1, 0); g.b[1].position.set(d, .1, 0); g.e.position.set(...E);
      [[.85, 0], [.12, 1]].forEach(([y, j]) => { const u = d / (d - E[0]), P = [0, y + (E[1] - y) * u, E[2] * u]; g.x[j].set([-d, y, 0], P); g.x[2 + j].set(P, E); g.y[j].set([d, y, 0], P); });
      v.label('b', `buyum: ${fmt(p.a, 0)} cm`, [-d, 1.15, 0]); v.label('t', `tasvir: ${fmt(p.a, 0)} cm`, [d, 1.15, 0]); v.label('e', 'ko‘z', [E[0], .38, E[2]]);
    },
    read(v) { const p = v.p; return p.rej ? [['a', 'Buyumdan ko‘zgugacha', p.a, 'cm', 0], ['b', 'Ko‘zgudan tasvirgacha', p.a, 'cm', 0], ['c', 'Buyum bilan tasvir orasi', 2 * p.a, 'cm', 0], ['K', 'Kattalashtirish', 1, '', 0]] : [['a', 'Tushish burchagi α', p.al, '°', 0], ['g', 'Qaytish burchagi γ', p.al, '°', 0], ['s', 'Ikki nur orasidagi burchak', 2 * p.al, '°', 0], ['k', 'Nur va ko‘zgu orasidagi burchak', 90 - p.al, '°', 0]]; },
  };

  // =============== 29. Sinish va to'la ichki qaytish ===============
  const MU = [['havo', 1, 0xe0f2fe], ['suv', 1.33, 0x60a5fa], ['shisha', 1.5, 0x5eead4], ['olmos', 2.42, 0xc4b5fd]];
  const sn = p => { const a = MU[p.m1][1], b = MU[p.m2][1], s = a / b * Math.sin(p.al * rad); return { a, b, s, tir: s > 1, be: s > 1 ? null : Math.asin(s) / rad, a0: a > b ? Math.asin(b / a) / rad : null }; };
  S.sinish = {
    title: 'Ikki muhit chegarasida nur', tags: ['Burchaklar perpendikulyardan o‘lchanadi', 'Qaytgan nur ravshanligi shartli'],
    ctl: { m1: { l: 'Birinchi muhit (nur keladi)', opts: MU.map(m => m[0]) }, m2: { l: 'Ikkinchi muhit', opts: MU.map(m => m[0]) }, al: { l: 'Tushish burchagi α', min: 0, max: 89, st: 1, u: '°', dp: 0 } }, def: { m1: 0, m2: 2, al: 60 }, cam: { t: [0, 1, 0], r: 4.1, th: .12, ph: 1.45 },
    build(v) { const g = v.o; g.u = L3.box(2.8, .95, .6, 0xe0f2fe, { transparent: true, opacity: .25, depthWrite: false }); g.d = L3.box(2.8, .95, .6, 0x60a5fa, { transparent: true, opacity: .4, depthWrite: false }); g.u.castShadow = g.d.castShadow = false; mesh(v, g.u, 0, 1.475); mesh(v, g.d, 0, .525); g.i = seg(v, RED, .017); g.r = seg(v, RED, .017); g.q = seg(v, BLU, .012, { transparent: true }); g.n = seg(v, 0x475569, .006); g.n.set([0, .08, .02], [0, 1.92, .02]); g.o = seg(v, 0x94a3b8, .006); },
    draw(v) { const g = v.o, p = v.p, k = sn(p), y = 1, end = (a, up) => { const s = Math.sin(a * rad), c = Math.cos(a * rad), L = Math.min(1.36 / Math.max(s, 1e-6), .92 / Math.max(c, 1e-6)); return [L * s, y + up * L * c, .02]; }; g.u.material.color.setHex(MU[p.m1][2]); g.d.material.color.setHex(MU[p.m2][2]); const e = end(p.al, 1); g.i.set([-e[0], e[1], .02], [0, y, .02]); g.q.set([0, y, .02], e, k.tir ? 1.5 : 1); g.q.m.material.opacity = k.tir ? 1 : .4; k.tir ? g.r.set(null) : g.r.set([0, y, .02], end(k.be, -1)); g.o.set([0, y, .01], end(p.al, -1)); v.label('a', `α = ${fmt(p.al, 0)}°`, [-.5 * Math.sin(p.al * rad / 2) - .2, y + .62, .1]); v.label('b', k.tir ? 'to‘la qaytdi' : `β = ${fmt(k.be, 0)}°`, [k.tir ? .5 : .5 * Math.sin(k.be * rad / 2) + .25, k.tir ? y + .62 : y - .55, .1]); v.label('1', MU[p.m1][0], [-1.15, 1.25, .3]); v.label('2', MU[p.m2][0], [-1.15, .3, .3]); },
    read(v) { const k = sn(v.p); return [['n1', 'n₁', k.a, '', 2], ['n2', 'n₂', k.b, '', 2], ['b', 'Sinish burchagi β', k.tir ? 'yo‘q' : k.be, k.tir ? '' : '°', 1], ['v1', 'Tezlik, birinchi muhitda', sci(3e8 / k.a, 2), 'm/s'], ['v2', 'Tezlik, ikkinchi muhitda', sci(3e8 / k.b, 2), 'm/s'], ['a0', 'Chegaraviy burchak α₀', k.a0 == null ? 'yo‘q (n₁ ≤ n₂)' : k.a0, k.a0 == null ? '' : '°', 1]]; },
    ...none, graph: { xl: 'tushish burchagi α, °', title: 'sinish burchagi', y: [''], xmax: () => 90, ymax: () => 90, extra(v, c, X, Y) { const k = sn(v.p), m = k.a0 ?? 90; cap(c, 'β, °; uzuq chiziq – sinmasa, β = α'); curve(c, X, Y, a => a, 0, 90, '#94a3b8', 1.3, [5, 4]); curve(c, X, Y, a => Math.asin(Math.min(1, k.a / k.b * Math.sin(a * rad))) / rad, 0, m, '#0891b2', 2.6); if (!k.tir) dot(c, X(v.p.al), Y(k.be)); } },
    status: v => sn(v.p).tir ? 'Tushish burchagi chegaraviydan katta: nur ikkinchi muhitga o‘tmaydi, to‘la ichki qaytish.' : '',
  };

  // =============== 30. Linzada tasvir ===============
  const lz = p => { const F = p.tur ? -p.F : p.F, f = Math.abs(p.d - F) < 1e-6 ? Infinity : p.d * F / (p.d - F); return { F, f, K: Math.abs(f / p.d), D: 100 / F }; };
  S.linza = {
    title: 'Linzada tasvir yasash', tags: ['Balandlik uzunlikka nisbatan 4 marta kattalashtirilgan', 'Yupqa linza'],
    ctl: { tur: { l: 'Linza', opts: ['yig‘uvchi', 'sochuvchi'] }, F: { l: 'Fokus masofasi (moduli)', min: 5, max: 25, st: .5, u: 'cm', dp: 1 }, d: { l: 'Buyumgacha masofa d', min: 3, max: 60, st: .5, u: 'cm', dp: 1 }, h: { l: 'Buyum balandligi h', min: 1, max: 4, st: .5, u: 'cm', dp: 1 } }, def: { tur: 0, F: 10, d: 15, h: 2 }, cam: { t: [0, 1.1, 0], r: 4.6, th: .1, ph: 1.45 },
    build(v) { const g = v.o; g.ax = seg(v, 0x64748b, .006); g.ax.set([-1.9, 1.1, 0], [1.9, 1.1, 0]); g.L = L3.sph(1, 0x7dd3fc, { transparent: true, opacity: .5, depthWrite: false }); g.L.scale.set(.09, .8, .8); mesh(v, g.L, 0, 1.1); g.M = new THREE.Mesh(new THREE.LatheGeometry([[0, -.03], [.4, -.05], [.8, -.12], [.8, .12], [.4, .05], [0, .03]].map(q => new THREE.Vector2(...q)), 40), L3.M(0x7dd3fc, { transparent: true, opacity: .5, side: THREE.DoubleSide, depthWrite: false })); g.M.rotation.z = Math.PI / 2; mesh(v, g.M, 0, 1.1); g.ob = L3.arrow(GRN); g.im = L3.arrow(ORN); v.root.add(g.ob, g.im); g.r = [RED, BLU].map(c => [seg(v, c, .013), seg(v, c, .013), seg(v, c, .006, { transparent: true, opacity: .5 })]); g.f = [-2, -1, 1, 2].map(k => { const m = L3.sph(.028, 0xe11d48); v.root.add(m); return [k, m]; }); },
    draw(v) {
      const g = v.o, p = v.p, k = lz(p), X = x => x / 32, Y = y => 1.1 + y / 8, W = 60; show(g.L, !p.tur); show(g.M, p.tur); g.f.forEach(([n, m]) => { const x = n * p.F; show(m, Math.abs(x) <= W); m.position.set(X(x), 1.1, 0); v.label('F' + n, Math.abs(x) <= W ? (Math.abs(n) === 2 ? '2F' : 'F') : null, [X(x), .92, 0], 'sm'); });
      L3.setArrow(g.ob, [X(-p.d), 1.1, 0], [0, 1, 0], p.h / 8); const real = k.f > 0 && isFinite(k.f), H1 = -p.h * k.f / p.d;
      [[p.h, isFinite(k.F) ? -p.h / k.F : 0], [0, -p.h / p.d]].forEach(([y0, s], i) => { const q = g.r[i]; q[0].set([X(-p.d), Y(p.h), 0], [0, Y(y0), 0]); const xe = Math.min(W, real ? Math.min(W, k.f * 1.15) : W, Math.abs(s) > 1e-9 ? 7.5 / Math.abs(s) + 6 : W); q[1].set([0, Y(y0), 0], [X(xe), Y(y0 + s * xe), 0]); const xb = !real && isFinite(k.f) ? Math.max(-W, k.f) : 0; xb ? q[2].set([0, Y(y0), 0], [X(xb), Y(y0 + s * xb), 0]) : q[2].set(null); });
      const vis = isFinite(k.f) && Math.abs(k.f) <= W && Math.abs(H1) <= 8.5; show(g.im, vis); if (vis) L3.setArrow(g.im, [X(k.f), 1.1, 0], [0, Math.sign(H1), 0], Math.abs(H1) / 8); v.label('o', 'buyum', [X(-p.d), Y(p.h) + .15, 0]); v.label('i', vis ? (real ? 'haqiqiy tasvir' : 'mavhum tasvir') : null, [X(k.f), H1 > 0 ? Y(H1) + .16 : Y(H1) - .05, 0]);
    },
    tur: v => { const k = lz(v.p); return !isFinite(k.f) ? 'tasvir hosil bo‘lmaydi' : `${k.f > 0 ? 'haqiqiy, teskari' : 'mavhum, to‘g‘ri'}, ${Math.abs(k.K - 1) < .005 ? 'teng' : k.K > 1 ? 'kattalashgan' : 'kichraygan'}`; },
    meas: v => ({ d: v.p.d, f: lz(v.p).f }),
    read(v) { const k = lz(v.p); return [['D', 'Optik kuch D', k.D, 'dptr', 1], ['f', 'Tasvirgacha masofa f', isFinite(k.f) ? k.f : 'cheksiz', isFinite(k.f) ? 'cm' : '', 1], ['K', 'Kattalashtirish K', isFinite(k.K) ? k.K : 'cheksiz', '', 2], ['H', 'Tasvir balandligi', isFinite(k.K) ? k.K * v.p.h : 'cheksiz', isFinite(k.K) ? 'cm' : '', 1], ['t', 'Tasvir', S.linza.tur(v), '']]; },
    status: v => { const k = lz(v.p); return !isFinite(k.f) ? 'Buyum fokusda: linzadan chiqqan nurlar parallel, tasvir hosil bo‘lmaydi.' : k.f > 60 || k.K * v.p.h > 8.5 ? 'Tasvir chizmaga sig‘madi: uning joyi va o‘lchamini jadvaldan o‘qing.' : ''; },
  };

  // =============== 31. Ko'z va ko'zoynak ===============
  S.koz = {
    title: 'Ko‘z va ko‘zoynak', tags: ['Uzoqdagi buyumdan parallel nurlar keladi', 'Ko‘z bo‘shashgan (akkomodatsiyasiz)'],
    ctl: { R: { l: 'Ko‘zga kerakli tuzatish', min: -6, max: 4, st: .5, u: 'dptr', dp: 1 }, G: { l: 'Taqilgan ko‘zoynak', min: -6, max: 4, st: .5, u: 'dptr', dp: 1 } }, def: { R: -4, G: 0 }, cam: { t: [0, 1, 0], r: 4, th: .15, ph: 1.42 },
    build(v) { const g = v.o, e = L3.sph(.68, 0xfef9c3, { transparent: true, opacity: .22, depthWrite: false }); e.castShadow = false; mesh(v, e, .75, 1); const l = L3.sph(1, 0x7dd3fc, { transparent: true, opacity: .7 }); l.scale.set(.1, .27, .27); mesh(v, l, .2, 1); const r = new THREE.Mesh(new THREE.SphereGeometry(.67, 32, 16, 0, 2 * Math.PI, 0, .62), L3.M(0xef4444, { side: THREE.DoubleSide, transparent: true, opacity: .55 })); r.rotation.z = -Math.PI / 2; mesh(v, r, .75, 1); g.P = L3.sph(1, 0xa7f3d0, { transparent: true, opacity: .6, depthWrite: false }); mesh(v, g.P, -.55, 1); g.M = new THREE.Mesh(new THREE.LatheGeometry([[0, -.02], [.3, -.07], [.3, .07], [0, .02]].map(q => new THREE.Vector2(...q)), 32), L3.M(0xa7f3d0, { transparent: true, opacity: .6, side: THREE.DoubleSide })); g.M.rotation.z = Math.PI / 2; mesh(v, g.M, -.55, 1); g.r = [-.16, -.08, .08, .16].map(y => [y, seg(v, RED, .009), seg(v, RED, .009), seg(v, RED, .009)]); g.s = L3.sph(1, 0xf59e0b, { emissive: 0xf59e0b, emissiveIntensity: .8 }); g.s.castShadow = false; v.root.add(g.s); },
    q: p => p.G - p.R, // > 0: nurlar to'r pardadan oldinda yig'iladi
    draw(v) { const g = v.o, p = v.p, q = S.koz.q(p), xr = 1.42, xf = .2 + (xr - .2) / (1 + .09 * q), b = Math.abs(q) * .022; show(g.P, p.G > 0); show(g.M, p.G < 0); g.P.scale.set(.03 + .012 * p.G, .3, .3); g.M.scale.set(1, .5 + Math.abs(p.G) * .12, 1); g.r.forEach(([y, a, m, c]) => { const y1 = y * (1 - .06 * p.G); a.set([-1.8, 1 + y, 0], [-.55, 1 + y, 0]); m.set([-.55, 1 + y, 0], [.2, 1 + y1, 0]); c.set([.2, 1 + y1, 0], [xr, 1 + y1 * (1 - (xr - .2) / (xf - .2)), 0]); }); g.s.scale.set(.012, .02 + b, .02 + b); g.s.position.set(xr, 1, 0); v.label('r', 'to‘r parda', [1.62, 1.5, 0]); v.label('l', 'gavhar', [.2, 1.5, 0]); v.label('g', p.G ? `ko‘zoynak: ${p.G > 0 ? '+' : ''}${fmt(p.G, 1)} dptr` : 'ko‘zoynaksiz', [-.75, 1.5, 0]); v.label('s', Math.abs(q) < .3 ? 'aniq tasvir' : 'dog‘: xira tasvir', [1.75, .75, 0]); },
    read(v) { const p = v.p, q = S.koz.q(p); return [['n', 'Ko‘z', p.R < 0 ? 'yaqindan ko‘rar' : p.R > 0 ? 'uzoqdan ko‘rar' : 'me’yorda', ''], ['f', 'Nurlar yig‘iladi', Math.abs(q) < .3 ? 'to‘r pardada' : q > 0 ? 'to‘r pardadan oldin' : 'to‘r parda ortida', ''], ['a', 'Ko‘zoynaksiz o‘qish masofasi', p.R < 4 ? 100 / (4 - p.R) : 'juda uzoq', p.R < 4 ? 'cm' : '', 1]]; },
    status: v => Math.abs(S.koz.q(v.p)) < .3 ? 'Tasvir to‘r pardaga aniq tushdi.' : 'Ko‘zoynakni o‘zgartirib, dog‘ni nuqtaga aylantiring.',
  };

  // =============== 32. Signal: ta'sir qanday tez yetadi? ===============
  const NS = [['Oy', 3.84e8, 0xcbd5e1, .16], ['Quyosh', 1.496e11, 0xfacc15, .34], ['Mars', 2.25e11, 0xea580c, .18], ['Yupiter', 6.287e11, 0xd6a77a, .28]];
  const vq = s => s < 90 ? `${fmt(s, 1)} s` : s < 5400 ? `${fmt(s / 60, 1)} min` : `${fmt(s / 3600, 1)} soat`;
  S.signal = {
    title: 'Signal yetib borguncha', auto: true, dyn: true, tags: ['Masofalar bir masshtabda emas', 'Vaqt tezlashtirilgan'],
    ctl: { n: { l: 'Manzil', opts: NS.map(q => q[0]) }, rej: { l: 'Manzara', opts: ['elektromagnit: tezlik c', 'mexanik: bir onda'] } }, def: { n: 1, rej: 0 }, cam: { t: [0, .9, 0], r: 4.2, th: .1, ph: 1.4 }, f: v => v.p.rej ? (v.t > 0 ? 1 : 0) : Math.min(1, v.t / 5),
    build(v) { const g = v.o; mesh(v, L3.sph(.2, 0x2563eb), -1.5, .9); g.b = L3.sph(1, 0xfacc15, { emissive: 0x7c2d12, emissiveIntensity: .25 }); mesh(v, g.b, 1.4, .9); g.w = seg(v, 0x64748b, .005); g.w.set([-1.3, .9, 0], [1.1, .9, 0]); g.s = L3.sph(.06, 0x22d3ee, { emissive: 0x22d3ee, emissiveIntensity: 1 }); v.root.add(g.s); g.h = seg(v, 0x22d3ee, .014); },
    reset() { }, step(v) { if (S.signal.f(v) >= 1) v.done = true; },
    draw(v) { const g = v.o, q = NS[v.p.n], f = S.signal.f(v), x = -1.28 + (2.68 - q[3] - .02) * f; g.b.scale.setScalar(q[3]); g.b.material.color.setHex(q[2]); g.s.position.set(x, .9, 0); g.h.set([-1.28, .9, 0], [x, .9, 0]); v.label('y', 'Yer', [-1.5, 1.3, 0]); v.label('b', q[0], [1.4, 1.05 + q[3], 0]); v.label('t', f >= 1 ? 'signal yetib bordi' : v.t ? vq(q[1] / 3e8 * f) : null, [x, 1.2, 0]); },
    read(v) { const q = NS[v.p.n], f = S.signal.f(v), T = q[1] / 3e8; return [['s', 'Masofa', sci(q[1], 2), 'm'], ['x', 'Signal bosgan yo‘l', sci(q[1] * f, 2), 'm'], ['t', 'O‘tgan vaqt', v.p.rej ? '0 s' : vq(T * f), ''], ['T', 'Yetib borish vaqti', v.p.rej ? 0 : T, 's', T < 10 ? 2 : 0], ['T2', 'Javob kelguncha', v.p.rej ? 0 : 2 * T, 's', T < 10 ? 2 : 0]]; },
    status: v => v.p.rej ? 'Mexanik manzarada ta’sir bir onda uzatiladi deb olingan. Tajriba buni tasdiqlamadi.' : '',
  };

  // =============== 33. Quyosh paneli ===============
  const HV = [['ochiq osmon', 1000], ['yengil bulut', 500], ['qalin bulut', 150]], qp = p => HV[p.hv][1] * p.S * Math.max(0, Math.cos((p.al - p.og) * rad)) * (p.al < 90) * p.eta / 100;
  S.quyosh = {
    title: 'Quyosh paneli', tags: ['Har bir lampa 100 W', 'Nur quvvati taxminiy'],
    ctl: { hv: { l: 'Ob-havo', opts: HV.map(h => h[0]) }, S: { l: 'Panel yuzi', min: 1, max: 10, st: .5, u: 'm²', dp: 1 }, eta: { l: 'Panel FIK i', min: 10, max: 30, st: 1, u: '%', dp: 0 }, al: { l: 'Quyoshning tik yo‘nalishdan og‘ishi', min: 0, max: 85, st: 5, u: '°', dp: 0 }, og: { l: 'Panel og‘ishi', min: 0, max: 80, st: 5, u: '°', dp: 0 } }, def: { hv: 0, S: 4, eta: 20, al: 40, og: 0 }, cam: { t: [0, .95, 0], r: 4.6, th: .15, ph: 1.35 },
    build(v) { const g = v.o; g.p = new THREE.Group(); g.b = L3.box(1, .04, .8, 0x1e3a8a, { metalness: .5, roughness: .25 }); g.p.add(g.b); g.p.position.set(-.5, .75, 0); v.root.add(g.p); mesh(v, L3.cyl(.03, .03, .72, 0x475569), -.5, .36); g.s = L3.sph(.17, 0xfacc15, { emissive: 0xfacc15, emissiveIntensity: 1 }); v.root.add(g.s); g.r = [-.3, 0, .3].map(d => [d, seg(v, 0xfbbf24, .01)]); g.l = [...Array(12)].map((_, i) => mesh(v, L3.sph(.075, 0xfde047, { emissive: 0xfde047, emissiveIntensity: 1 }), .75 + (i % 4) * .24, .3 + Math.floor(i / 4) * .26)); mesh(v, L3.box(1.05, .9, .05, 0x475569), 1.11, .55, -.12); },
    draw(v) { const g = v.o, p = v.p, a = p.al * rad, s = Math.sin(a), c = Math.cos(a), P = qp(p); g.p.rotation.z = -p.og * rad; g.b.scale.x = .35 + .09 * p.S; g.s.position.set(-.5 + 1.35 * s, .75 + 1.35 * c, 0); g.r.forEach(([d, q]) => { const o = p.og * rad, x = -.5 + d * Math.cos(o), y = .77 - d * Math.sin(o); q.set([x + 1.1 * s, y + 1.1 * c, 0], [x, y, 0]); q.m.material.emissiveIntensity = .2 + HV[p.hv][1] / 1400; }); const n = P / 100; g.l.forEach((m, i) => { const k = clamp(n - i, 0, 1); m.material.emissiveIntensity = k; m.material.color.setHSL(.14, .9, .15 + .5 * k); }); v.label('P', `P = ${fmt(P, 0)} W`, [1.1, 1.25, 0]); v.label('b', `${fmt(p.S, 1)} m²`, [-.95, .6, .4]); },
    read(v) { const p = v.p, P = qp(p); return [['I', '1 m² ga tik tushadigan quvvat', HV[p.hv][1], 'W', 0], ['b', 'Nur va panelga perpendikulyar orasi', Math.abs(p.al - p.og), '°', 0], ['P', 'Elektr quvvati', P, 'W', 0], ['E', '5 soatda beradigan energiya', P * 5 / 1e3, 'kW·h', 2]]; },
    ...none, graph: { xl: 'panel og‘ishi, °', title: 'quvvatning panel og‘ishiga bog‘liqligi', y: [''], xmax: () => 80, ymax: v => HV[v.p.hv][1] * v.p.S * v.p.eta / 100 * 1.1, extra(v, c, X, Y) { cap(c, 'P, W'); curve(c, X, Y, o => qp({ ...v.p, og: o }), 0, 80, '#0891b2', 2.6); dot(c, X(v.p.og), Y(qp(v.p))); } },
  };
})();
