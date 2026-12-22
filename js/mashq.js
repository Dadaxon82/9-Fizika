/* Mashq sahifasi: yozuvlarni shu qurilmada saqlash, sonli natijani tekshirish, yordam va namuna javob, kichik hisoblagich, rasm ustiga chizish. */
document.addEventListener('DOMContentLoaded', () => (window.F7I ? F7I.ready : Promise.resolve()).then(() => {
  'use strict';
  const M = document.querySelector('main[data-mashq]'); if (!M) return;
  const $$ = (s, r = document) => [...r.querySelectorAll(s)], { check, LS, izla, izYoz } = window.F7, A = s => (window.YAF_ALIF ? YAF_ALIF.A(s) : s);
  const T = M.dataset.mashq;
  // ---------- Yozuvlar ----------
  $$('.mq', M).forEach(q => $$('input:not(.tek input), textarea, select', q).forEach((e, i) => {
    if (e.closest('.tek')) return;
    const k = `mqt:${q.dataset.mq}:${i}`, v = LS.get(k); if (v) e.value = v;
    e.addEventListener('change', () => LS.set(k, e.value));
  }));
  $$('.maqsad input', M).forEach(e => { const k = 'mqb:' + e.name; if (LS.get(k) === e.value) e.checked = true; e.addEventListener('change', () => LS.set(k, e.value)); });
  // ---------- Tekshirish ----------
  // bitta harfli javob kirill klaviaturasida terilsa ham (а, е, к, м) lotincha belgi deb olinadi
  const KIR = { а: 'a', е: 'e', к: 'k', м: 'm', т: 't' }, norm = s => (window.YAF_ALIF ? YAF_ALIF.toOld(String(s)) : String(s)).toLowerCase().replace(/[‘’ʻ'`´]/g, '').replace(/−/g, '-').trim().replace(/^[аекмт]$/, c => KIR[c]);
  const boxes = $$('.tek', M), prog = $$('.mq-prog', M);
  const upd = () => { const n = boxes.filter(b => b.classList.contains('done')).length; prog.forEach(p => { p.textContent = A(`Tekshirilgan natijalar: ${n}/${boxes.length}`); }); LS.set('mqn:' + T, `${n}/${boxes.length}`); };
  // kartadagi hamma natija to‘g‘ri va hamma ochiq javob solishtirilgan bo‘lsa – karta bajarilgan
  const tugadi = c => c && c.classList.toggle('solved', $$('.tek', c).every(x => x.classList.contains('done')) && $$('.namuna', c).filter(x => x.querySelector('[data-self]')).every(x => x.dataset.st === 'ok'));
  boxes.forEach(b => {
    const exp = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(b.dataset.k), c => c.charCodeAt(0)))), ins = $$('input', b), fb = b.querySelector('.fbk'), key = 'mq:' + b.dataset.id;
    if (LS.get(key) === 'ok') b.classList.add('done'); izYoz(b, key);
    ins.forEach((e, i) => { const k = `mqi:${b.dataset.id}:${i}`, v = LS.get(k); if (v) e.value = v; e.addEventListener('change', () => LS.set(k, e.value)); });
    const run = () => {
      const r = exp.map(([v, u, tol], i) => {
        const x = ins[i].value;
        if (typeof v === 'string') { if (!x.trim()) return { ok: false, skip: true, msg: 'Javob kiritilmadi. Bo‘sh javob nol deb hisoblanmaydi.' }; const ok = v.split('|').some(w => norm(w) === norm(x)); return { ok, msg: ok ? 'To‘g‘ri!' : 'Hozircha noto‘g‘ri.' }; }
        return check(x, [v, u], tol ?? .03, false, /Δ|farq/.test(ins[i].getAttribute('aria-label') || ''));
      });
      const ok = r.every(x => x.ok);
      fb.hidden = false; fb.className = 'fbk ' + (ok ? 'ok' : 'no'); fb.innerHTML = r.map((x, i) => (r.length > 1 ? `${i + 1}) ` : '') + A(x.msg)).join('<br>');
      if (!r.some(x => x.skip)) { izla(key, { ok }); izYoz(b, key); }
      if (ok) { b.classList.add('done'); LS.set(key, 'ok'); tugadi(b.closest('.mcard')); } upd();
    };
    b.querySelector('button').addEventListener('click', run);
    ins.forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); run(); } }));
  });
  upd();
  // ---------- Yordam, namuna javob, rejim ----------
  $$('.mq [data-hint]', M).forEach(b => b.addEventListener('click', () => {
    const ol = b.parentNode.nextElementSibling, li = $$('li', ol); ol.hidden = false;
    const h = li.find(x => x.hidden); if (h) h.hidden = false;
    const n = li.filter(x => !x.hidden).length; b.textContent = A(`Yordam (${n}/${li.length})`); yordamYoz(b, { y: n });
  }));
  // yordam va yechim ochilgani shu banddagi natija bilan birga saqlanadi
  function yordamYoz(e, o) { const t = e.closest('.bd, .mq').querySelector('.tek'); if (!t) return; const k = 'mq:' + t.dataset.id; izla(k, o); izYoz(t, k); }
  $$('.mq details.sol:not(.namuna)', M).forEach(d => d.addEventListener('toggle', () => { if (d.open) yordamYoz(d, { e: 1 }); }));
  $$('.namuna', M).forEach(d => {
    const key = 'mqs:' + d.dataset.nj, bs = $$('[data-self]', d), fb = d.querySelector('.fbk'); if (!bs.length) return;
    const st = v => { d.dataset.st = v; bs.forEach(b => b.setAttribute('aria-pressed', b.dataset.self === v)); fb.hidden = false; fb.className = 'fbk ' + (v === 'ok' ? 'ok' : 'info'); fb.textContent = A(v === 'ok' ? 'Belgilandi: javob mos.' : 'Belgilandi: qayta ko‘rib chiqasiz.'); };
    const v = LS.get(key); if (v) st(v);
    bs.forEach(b => b.addEventListener('click', () => { LS.set(key, b.dataset.self); st(b.dataset.self); tugadi(d.closest('.mcard')); }));
  });
  // «Yechish usulini o‘rganaman»: hisob bandlarida bosqichlar darslik9.js da ketma-ket ochiladi, ochiq savollarda namuna javob ochiladi
  $$('.mq', M).forEach(c => { tugadi(c); $$('[data-mode]', c).forEach(b => b.addEventListener('click', () => $$('.namuna', c).forEach(d => { d.open = b.dataset.mode === 'learn'; }))); });
  // ---------- Kichik hisoblagich ----------
  $$('.kalk', M).forEach(f => {
    const ins = $$('input', f), out = f.querySelector('output'), fn = Function(...ins.map(i => i.name), `return (${f.dataset.f});`);
    const son = v => { if (!isFinite(v)) return '—'; const a = Math.abs(v); if (a && (a < 1e-3 || a >= 1e7)) { const [m, e] = v.toExponential(2).split('e'); return m.replace('.', ',') + '·10' + String(+e).replace(/[-\d]/g, c => c === '-' ? '⁻' : '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]); } return String(+v.toPrecision(4)).replace('.', ',').replace('-', '−'); };
    const run = () => { const n = son(fn(...ins.map(i => i.value === '' ? NaN : +i.value))); out.textContent = n === '—' ? n : `${n} ${f.dataset.u}`; };
    ins.forEach(i => i.addEventListener('input', run)); run();
  });
  // ---------- Rasm ustiga chizish ----------
  $$('.mq figure', M).forEach((f, i) => {
    const s = f.querySelector('svg'), rs = f.querySelector('.rs'); if (!s || !s.viewBox.baseVal) return;
    const vb = s.viewBox.baseVal, ns = 'http://www.w3.org/2000/svg', L = document.createElementNS(ns, 'svg'), key = `mqc:${T}:${i}`;
    L.setAttribute('viewBox', `${vb.x} ${vb.y} ${vb.width} ${vb.height}`); L.setAttribute('class', 'qalam'); L.setAttribute('aria-hidden', 'true');
    let P = []; try { P = JSON.parse(LS.get(key) || '[]'); } catch (e) { }
    const w = vb.width / 260, draw = () => { L.innerHTML = P.map(p => `<polyline points="${p.join(' ')}" fill="none" stroke="#dc2626" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`).join(''); };
    rs.appendChild(L); draw();
    const bar = document.createElement('div'); bar.className = 'ans-row qbar';
    bar.innerHTML = ['Chizish', 'Bekor qilish', 'Tozalash'].map((t, j) => `<button type="button" class="secondary"${j ? '' : ' aria-pressed="false"'}>${A(t)}</button>`).join('');
    f.querySelector('.rs').after(bar);
    const [bd, bu, bt] = bar.children; let on = false, cur = null;
    const save = () => { LS.set(key, JSON.stringify(P)); draw(); };
    bd.onclick = () => { on = !on; bd.setAttribute('aria-pressed', on); L.classList.toggle('on', on); };
    bu.onclick = () => { P.pop(); save(); }; bt.onclick = () => { P = []; save(); };
    const pt = e => { const r = L.getBoundingClientRect(); return `${(vb.x + (e.clientX - r.left) / r.width * vb.width).toFixed(1)},${(vb.y + (e.clientY - r.top) / r.height * vb.height).toFixed(1)}`; };
    L.addEventListener('pointerdown', e => { if (!on) return; e.preventDefault(); L.setPointerCapture(e.pointerId); cur = [pt(e)]; P.push(cur); });
    L.addEventListener('pointermove', e => { if (cur) { cur.push(pt(e)); draw(); } });
    ['pointerup', 'pointercancel'].forEach(t => L.addEventListener(t, () => { if (cur) { if (cur.length < 2) cur.push(cur[0]); cur = null; save(); } }));
  });
}));
