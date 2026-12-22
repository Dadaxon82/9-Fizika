/* Fizika 9 — reja bandlari (7 qadam), javob tekshiruvi (birliklar bilan), masalalar filtri, laboratoriya rejimlari, natijalar.
   Hamma natija faqat shu brauzerdagi localStorage da (kalitlar "f9:" bilan boshlanadi); shaxsiy ma'lumot yig'ilmaydi. */
(() => {
  'use strict';
  const A = s => (window.YAF_ALIF ? window.YAF_ALIF.A(s) : String(s));
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  // Brauzer xotirasi yopiq bo‘lsa (maxfiy oyna, taqiq) – yozuvlar shu sahifa ochiq turguncha xotirada qoladi va ogohlantiriladi
  const MEM = {}; let ogoh = false;
  const LS = {
    get(k) { if (k in MEM) return MEM[k]; try { return localStorage.getItem('f9:' + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('f9:' + k, v); delete MEM[k]; } catch (e) { MEM[k] = String(v); if (!ogoh) { ogoh = true; if (window.F7V) F7V.player.msg(A('Brauzer yozuvlarni saqlashga ruxsat bermadi. Sahifani yopsangiz, javoblar o‘chadi: kerak bo‘lsa, chop eting yoki CSV yuklab oling.')); } } },
    del(k) { delete MEM[k]; try { localStorage.removeItem('f9:' + k); } catch (e) { } },
    keys() { let a = []; try { a = Object.keys(localStorage).filter(k => k.startsWith('f9:')).map(k => k.slice(3)); } catch (e) { } return [...new Set([...a, ...Object.keys(MEM)])]; },
    json(k, d) { try { return JSON.parse(LS.get(k)) ?? d; } catch (e) { return d; } },
  };
  /* Har bir tekshiriladigan band uchun urinishlar tarixi: u:<kalit> = {n: urinishlar, b: birinchi urinish to‘g‘rimi, y: ochilgan ishoralar, e: yechim javobdan oldin ochilgan, t: to‘g‘ri topilgan} */
  const izla = (k, o) => {
    if (!k) return; const u = LS.json('u:' + k, {});
    if ('ok' in o) { if (!u.t) { u.n = (u.n || 0) + 1; if (u.n === 1) u.b = o.ok ? 1 : 0; if (o.ok) u.t = 1; } }
    else if (!u.t) { if (o.y) u.y = Math.max(u.y || 0, o.y); if (o.e) u.e = 1; }
    LS.set('u:' + k, JSON.stringify(u)); return u;
  };
  const mustaqil = u => !!(u && u.t && !u.y && !u.e);
  const izMatn = u => !u || !(u.n || u.y || u.e) ? '' : [u.n ? `urinishlar: ${u.n}` : '', u.n ? (u.b ? 'birinchi urinish to‘g‘ri' : 'birinchi urinish noto‘g‘ri') : '', u.y ? `yordam: ${u.y}` : '', u.e ? 'yechim javobdan oldin ochilgan' : '', mustaqil(u) ? 'mustaqil bajarildi' : ''].filter(Boolean).map(A).join(' · ');
  const izYoz = (el, k) => { let e = el.querySelector(':scope > .iz'); const m = izMatn(LS.json('u:' + k, null)); if (!m) return; if (!e) { e = document.createElement('p'); e.className = 'iz muted'; el.appendChild(e); } e.textContent = m; };
  const fmt = (v, dp = 3) => { if (!isFinite(v)) return '—'; const a = Math.abs(v); let s = a !== 0 && (a >= 1e6 || a < 1e-3) ? v.toExponential(3).replace(/e\+?(-?\d+)/, ' · 10<sup>$1</sup>') : String(+v.toPrecision(4)); return s.replace('.', ','); };
  const say = (el, cls, html) => { el.hidden = false; el.classList.add('fbk'); el.classList.remove('ok', 'no', 'info'); el.classList.add(cls); el.innerHTML = A(html); if (window.F7I) F7I.math(el); };

  // ================= Birliklar =================
  // o'lchamlik: [m, kg, s, A]; maxsus: 'pct', 'deg'
  const BASE = {
    m: [1, [1, 0, 0, 0, 0, 0]], cm: [.01, [1, 0, 0, 0, 0, 0]], mm: [1e-3, [1, 0, 0, 0, 0, 0]], km: [1e3, [1, 0, 0, 0, 0, 0]], dm: [.1, [1, 0, 0, 0, 0, 0]], 'µm': [1e-6, [1, 0, 0, 0, 0, 0]], um: [1e-6, [1, 0, 0, 0, 0, 0]], mkm: [1e-6, [1, 0, 0, 0, 0, 0]],
    s: [1, [0, 0, 1, 0, 0, 0]], ms: [1e-3, [0, 0, 1, 0, 0, 0]], min: [60, [0, 0, 1, 0, 0, 0]], h: [3600, [0, 0, 1, 0, 0, 0]], sutka: [86400, [0, 0, 1, 0, 0, 0]], yil: [3.156e7, [0, 0, 1, 0, 0, 0]],
    kg: [1, [0, 1, 0, 0, 0, 0]], g: [1e-3, [0, 1, 0, 0, 0, 0]], mg: [1e-6, [0, 1, 0, 0, 0, 0]], t: [1e3, [0, 1, 0, 0, 0, 0]],
    l: [1e-3, [3, 0, 0, 0, 0, 0]], ml: [1e-6, [3, 0, 0, 0, 0, 0]],
    N: [1, [1, 1, -2, 0, 0, 0]], kN: [1e3, [1, 1, -2, 0, 0, 0]], MN: [1e6, [1, 1, -2, 0, 0, 0]],
    J: [1, [2, 1, -2, 0, 0, 0]], kJ: [1e3, [2, 1, -2, 0, 0, 0]], MJ: [1e6, [2, 1, -2, 0, 0, 0]], GJ: [1e9, [2, 1, -2, 0, 0, 0]],
    cal: [4.19, [2, 1, -2, 0, 0, 0]], kal: [4.19, [2, 1, -2, 0, 0, 0]], kkal: [4190, [2, 1, -2, 0, 0, 0]],
    W: [1, [2, 1, -3, 0, 0, 0]], kW: [1e3, [2, 1, -3, 0, 0, 0]], kWh: [3.6e6, [2, 1, -2, 0, 0, 0]], MW: [1e6, [2, 1, -3, 0, 0, 0]], GW: [1e9, [2, 1, -3, 0, 0, 0]],
    Pa: [1, [-1, 1, -2, 0, 0, 0]], kPa: [1e3, [-1, 1, -2, 0, 0, 0]], MPa: [1e6, [-1, 1, -2, 0, 0, 0]],
    'µs': [1e-6, [0, 0, 1, 0, 0, 0]], 'μs': [1e-6, [0, 0, 1, 0, 0, 0]], ns: [1e-9, [0, 0, 1, 0, 0, 0]], nm: [1e-9, [1, 0, 0, 0, 0, 0]], dptr: [1, [-1, 0, 0, 0, 0, 0]], mN: [1e-3, [1, 1, -2, 0, 0, 0]], GPa: [1e9, [-1, 1, -2, 0, 0, 0]], u: [1.66e-27, [0, 1, 0, 0, 0, 0]], K: [1, [0, 0, 0, 0, 1, 0]], mol: [1, [0, 0, 0, 0, 0, 1]],
    A: [1, [0, 0, 0, 1, 0, 0]], mA: [1e-3, [0, 0, 0, 1, 0, 0]],
  };
  const ALIAS = { 'soat': 'h', 'sek': 's', 'sekund': 's', 'minut': 'min', 'daqiqa': 'min', 'litr': 'l', 'L': 'l', 'tonna': 't', 'gramm': 'g', 'metr': 'm', 'kilogramm': 'kg', 'nyuton': 'N', 'joul': 'J', 'vatt': 'W', 'paskal': 'Pa', 'kun': 'sutka', 'mkm': 'µm', 'kmh': 'km/h', 'kph': 'km/h' };
  const DIMNAME = [
    ['', 'o‘lchamsiz son'], ['1,0,0,0,0,0', 'uzunlik (m, cm, km…)'], ['2,0,0,0,0,0', 'yuza (m², cm²…)'], ['3,0,0,0,0,0', 'hajm (m³, cm³, l…)'], ['0,0,1,0,0,0', 'vaqt (s, min, h)'], ['0,1,0,0,0,0', 'massa (kg, g)'],
    ['1,0,-1,0,0,0', 'tezlik (m/s, km/h)'], ['1,0,-2,0,0,0', 'tezlanish (m/s²) yoki N/kg'], ['1,1,-2,0,0,0', 'kuch (N)'], ['-3,1,0,0,0,0', 'zichlik (kg/m³, g/cm³)'], ['1,1,-1,0,0,0', 'impuls (kg·m/s yoki N·s)'],
    ['2,1,-2,0,0,0', 'energiya/ish (J) yoki kuch momenti (N·m)'], ['0,1,-2,0,0,0', 'bikrlik (N/m)'], ['-1,1,-2,0,0,0', 'bosim (Pa, kPa)'], ['2,1,-3,0,0,0', 'quvvat (W, kW)'], ['0,0,0,1,0,0', 'tok kuchi (A, mA)'], ['0,0,0,0,1,0', 'absolyut temperatura (K)'], ['0,0,0,0,0,1', 'modda miqdori (mol)'], ['0,1,0,0,0,-1', 'molyar massa (g/mol, kg/mol)'], ['-3,0,0,0,0,0', 'konsentratsiya (1/m³)'], ['2,1,-2,0,-1,-1', 'universal gaz doimiysi (J/(mol·K))'], ['2,1,-2,0,-1,0', 'energiya / temperatura (J/K)'], ['2,0,-2,0,-1,0', 'solishtirma issiqlik sig‘imi (J/(kg·K))'], ['2,0,-2,0,0,0', 'solishtirma issiqlik (J/kg)'], ['C', 'Selsiy temperaturasi (°C)'], ['pct', 'foiz (%)'], ['deg', 'burchak (°)']];
  const dimName = d => (DIMNAME.find(x => x[0] === (Array.isArray(d) ? (d.every(v => !v) ? '' : d.join(',')) : d)) || [0, 'boshqa kattalik'])[1];
  function tok(t) {
    t = t.trim(); if (!t) return null;
    let p = 1; const m = t.match(/^(.*?)(\^?\s*-?\d|[²³])$/);
    if (m && m[1]) { p = m[2] === '²' ? 2 : m[2] === '³' ? 3 : +m[2].replace(/[\^\s]/g, ''); t = m[1]; }
    t = ALIAS[t] || ALIAS[t.toLowerCase()] || t;
    const b = BASE[t] || BASE[t.toLowerCase()] || (t === 'pa' ? BASE.Pa : null);
    if (!b) return null;
    return [Math.pow(b[0], p), b[1].map(x => x * p)];
  }
  // Ruscha yozilgan birliklar (см, мл, м³, кг …) lotinchaga o'tkaziladi
  const CYR = { 'мм': 'mm', 'см': 'cm', 'дм': 'dm', 'м': 'm', 'км': 'km', 'мкм': 'µm', 'л': 'l', 'мл': 'ml', 'г': 'g', 'кг': 'kg', 'мг': 'mg', 'т': 't', 'с': 's', 'мс': 'ms', 'мкс': 'µs', 'нс': 'ns', 'мин': 'min', 'ч': 'h',
    'Н': 'N', 'кН': 'kN', 'Дж': 'J', 'кДж': 'kJ', 'МДж': 'MJ', 'Вт': 'W', 'кВт': 'kW', 'МВт': 'MW', 'Па': 'Pa', 'кПа': 'kPa', 'МПа': 'MPa', 'А': 'A', 'мА': 'mA', 'сут': 'sutka', 'год': 'yil', 'К': 'K', 'моль': 'mol', 'дптр': 'dptr', 'раз': 'marta', 'шт': 'ta' };
  const latin = u => u.replace(/[\u0400-\u04FF]+/g, w => CYR[w] || CYR[w.toLowerCase()] || w);
  function parseUnit(u) {
    u = latin((u || '').trim()).replace(/\s+/g, ' ').replace(/[·*•⋅]/g, '·').replace(/\s*\/\s*/g, '/').replace(/km\s*\/\s*soat/i, 'km/h').replace(/[()]/g, '').replace(/⁻/g, '-').replace(/[⁰¹⁴⁵⁶⁷⁸⁹]/g, c => '⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c));
    if (u === '' || u === 'marta' || u === 'ta' || u === 'dona') return { f: 1, d: [0, 0, 0, 0, 0, 0] };
    if (u === '°C' || u === '℃' || u === 'C' || u === 'S' || u === '°S') return { f: 1, d: 'C' };
    if (u === '%' || u === 'foiz') return { f: 1, d: 'pct' };
    if (u === '°' || u === 'gradus' || u === 'deg') return { f: 1, d: 'deg' };
    if (ALIAS[u]) u = ALIAS[u];
    const [num, ...dens] = u.split('/');
    let f = 1, d = [0, 0, 0, 0, 0, 0];
    const mul = (part, sgn) => { for (const t of part.split(/[· ]/).filter(Boolean)) { if (/^(1|marta|ta|dona)$/.test(t)) continue; const r = tok(t); if (!r) return false; f *= Math.pow(r[0], sgn); d = d.map((x, i) => x + sgn * r[1][i]); } return true; };
    if (!mul(num, 1)) return null;
    for (const dn of dens) if (!mul(dn, -1)) return null;
    return { f, d };
  }
  const HARORAT = d => d === 'C' || (Array.isArray(d) && d.join() === '0,0,0,0,1,0');
  const sameDim = (a, b) => (typeof a === 'string' || typeof b === 'string') ? a === b : a.every((x, i) => Math.abs(x - b[i]) < 1e-9);
  function parseAnswer(s) {
    s = String(s).trim().replace(/[−–]/g, '-').replace(/10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/, (m, e) => '10^' + [...e].map(c => c === '⁻' ? '-' : '⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c)).join('')).replace(/ /g, ' ');
    if (!s) return { empty: true };
    if (/^10\s*\^/.test(s)) s = '1*' + s;
    const m = s.match(/^([-+]?\s*\d+(?: \d{3}(?!\d))*(?:[.,]\d+)?|[-+]?\s*[.,]\d+)(?:\s*[eE]\s*([-+]?\d+)|\s*[×x·*]\s*10\s*\^?\s*([-+]?\d+))?\s*(.*)$/);
    if (!m) return { bad: true };
    let v = parseFloat(m[1].replace(/\s/g, '').replace(',', '.'));
    const e = m[2] || m[3]; if (e) v *= Math.pow(10, +e);
    return { v, u: m[4].trim() };
  }
  // Javobni tekshirish: exp = [son, birlik], tol — nisbiy
  // strict — savol javobni aniq birlikda so‘raydi («g/cm³ da ifodalang»): boshqa birlikdagi teng qiymat qabul qilinmaydi
  // farq – temperaturalar farqi so‘ralgan: 1 °C farq = 1 K farq; aks holda T = t + 273,15
  function check(input, exp, tol, strict, farq) {
    const r = parseAnswer(input);
    if (r.empty) return { ok: false, skip: true, msg: 'Javob kiritilmadi. Bo‘sh javob nol deb hisoblanmaydi.' };
    if (r.bad) return { ok: false, skip: true, msg: 'Sonni tanib bo‘lmadi. Masalan: <code>12,5 m/s</code> yoki <code>4,2*10^3 J</code>.' };
    const [ev, eu] = exp, U = parseUnit(eu);
    let gu = r.u ? parseUnit(r.u) : null;
    // tol = 0 — aniq javobli savol: faqat aniq son (suzuvchi nuqta xatosi hisobga olinadi)
    const close = (a, b) => Math.abs(a - b) <= (b === 0 ? 1e-9 : Math.abs(b) * (tol || 1e-9));
    if (!r.u && eu && eu !== '%') {
      if (close(r.v, ev)) return { ok: false, msg: `Birlik yetishmayapti: son to‘g‘ri. Javobni birligi bilan yozing, masalan <b>${eu}</b>.`, near: true };
      return { ok: false, msg: `Birlik yetishmayapti: bu yerda ${dimName(U.d)} kerak. Hisobni ham qayta tekshiring.` };
    }
    if (r.u && !gu) return { ok: false, skip: true, msg: `«${r.u}» birligini tanimadim. Masalan: m, cm, km, s, min, h, m/s, km/h, m/s², kg, g, K, °C, mol, g/mol, 1/m³, N, J, kJ, W, Pa, kPa, g/cm³, kg/m³, N/m, %.` };
    if (!gu) gu = U;
    if ((gu.d === 'C') !== (U.d === 'C') && HARORAT(gu.d) && HARORAT(U.d)) { // °C ↔ K
      const siljish = farq ? 0 : gu.d === 'C' ? 273.15 : -273.15, x = r.v * gu.f + siljish;
      if (close(x, ev) || (!farq && Math.abs(x - ev) <= .16)) return strict ? { ok: false, msg: `Bu qiymat to‘g‘ri, lekin javob so‘ralgan birlikda emas: uni <b>${eu}</b> da yozing.`, near: true } : { ok: true, msg: `To‘g‘ri! (${fmt(r.v)} ${r.u} = ${fmt(x)} ${eu})` };
      if (!farq && close(r.v, ev)) return { ok: false, msg: 'Son boshqa shkala uchun: T = t + 273 bog‘lanishini ishlating.' };
      return { ok: false, msg: 'Hozircha noto‘g‘ri. Selsiy va kelvin shkalalari orasidagi o‘tkazishni ham tekshiring.' };
    }
    if (!sameDim(gu.d, U.d)) return { ok: false, msg: `«${r.u}» — ${dimName(gu.d)} birligi. Bu yerda ${dimName(U.d)} kerak. Qaysi kattalikni topayotganingizni tekshiring.` };
    const inExp = r.v * gu.f / U.f;
    if (close(inExp, ev)) {
      if (strict && r.u && Math.abs(gu.f / U.f - 1) > 1e-9) return { ok: false, msg: `Bu qiymat to‘g‘ri, lekin javob so‘ralgan birlikda emas: uni <b>${eu}</b> da yozing.`, near: true };
      const conv = r.u && r.u.replace(/\s/g, '') !== eu.replace(/\s/g, '') ? ` (${fmt(r.v)} ${r.u} = ${fmt(inExp)} ${eu})` : '';
      return { ok: true, msg: `To‘g‘ri!${conv}` };
    }
    if (close(-inExp, ev) && ev !== 0) return { ok: false, msg: 'Son qiymati to‘g‘ri, lekin ishorasi (yo‘nalishi) noto‘g‘ri. Manfiy ishora nimani bildirishini o‘ylang.' };
    const k = Math.log10(Math.abs(inExp / ev));
    const o = Array.isArray(U.d) ? U.d.join() : '';
    if (isFinite(k) && Math.abs(k - Math.round(k)) < .01 && Math.round(k) !== 0 && Math.abs(k) < 13) {
      if (o === '3,0,0,0,0,0') return { ok: false, msg: 'Hajmni o‘tkazishda koeffitsiyentni kubga oshiring: 1 m³ = 1000 l = 10⁶ cm³, 1 cm³ = 1 ml.' };
      if (o === '2,0,0,0,0,0') return { ok: false, msg: 'Yuzani o‘tkazishda koeffitsiyentni kvadratga oshiring: 1 m² = 10⁴ cm² = 10⁶ mm².' };
      if (o === '-3,1,0,0,0,0') return { ok: false, msg: 'Zichlik birligini tekshiring: 1 g/cm³ = 1000 kg/m³.' };
    }
    if (isFinite(k) && Math.abs(k - Math.round(k)) < .01 && Math.round(k) !== 0) return { ok: false, msg: `Javob ${fmt(Math.pow(10, Math.abs(Math.round(k))))} marta ${k > 0 ? 'katta' : 'kichik'} chiqdi — birliklarni o‘tkazishni (masalan, cm → m, g → kg, min → s) tekshiring.` };
    if (!tol && Math.abs(inExp - ev) <= Math.abs(ev) * .03) return { ok: false, msg: 'Bu savolda aniq javob kerak (birlik o‘tkazish yoki sanoq): taxminiy son qabul qilinmaydi.' };
    return { ok: false, msg: 'Hozircha noto‘g‘ri. Hisobni qayta tekshiring yoki «Yordam» tugmasidan foydalaning.' };
  }
  window.F7 = { check, parseUnit, parseAnswer, LS, izla, izYoz };

  // ================= Topshiriq bandlari (masala va «Yangi vaziyat») =================
  function initSub(sub, key) {
    const exp = JSON.parse(sub.dataset.ans), tol = sub.dataset.tol === '0' ? 0 : (+sub.dataset.tol || .02);
    const ins = $$('input[type=text]', sub), fb = $('.fbk', sub);
    const st = key && LS.get(key);
    if (st === 'ok') { sub.classList.add('done'); }
    if (key) izYoz(sub, key);
    $('[data-check-ans]', sub)?.addEventListener('click', () => {
      const res = exp.map((e, i) => check(ins[i]?.value ?? '', e, tol, sub.dataset.strict === '1', sub.dataset.dt === '1'));
      const ok = res.every(r => r.ok);
      say(fb, ok ? 'ok' : 'no', res.map((r, i) => (exp.length > 1 ? `${i + 1}) ` : '') + r.msg).join('<br>'));
      if (key && !res.some(r => r.skip)) { izla(key, { ok }); if (ok) LS.set(key, 'ok'); else if (LS.get(key) !== 'ok') LS.set(key, 'no'); izYoz(sub, key); }
      if (ok) { sub.classList.add('done'); const c = sub.closest('.mcard'); if (c && $$('.sub[data-ans]', c).every(s => s.classList.contains('done'))) c.classList.add('solved'); }
      if (!ok) { sub._wrong = (sub._wrong || 0) + 1; if (sub._wrong === 2) { const hb = $('[data-hint]', sub); if (hb) hb.classList.add('primary'); } }
    });
    ins.forEach(i => i.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); $('[data-check-ans]', sub)?.click(); } }));
    $('[data-hint]', sub)?.addEventListener('click', e => {
      const ol = $('.hints', sub); ol.hidden = false; const hid = $$('li[hidden]', ol);
      if (hid.length) hid[0].hidden = false;
      const n = $$('li', ol).length - $$('li[hidden]', ol).length; e.currentTarget.textContent = A(`Yordam (${n}/${$$('li', ol).length})`);
      if (!$$('li[hidden]', ol).length) { const d = $('details.sol', sub); if (d) d.classList.add('ready'); }
      if (key) { izla(key, { y: n }); izYoz(sub, key); }
    });
    if (key) $('details.sol', sub)?.addEventListener('toggle', e => { if (e.target.open) { izla(key, { e: 1 }); izYoz(sub, key); } });
  }
  function initCards(root = document) {
    $$('.mcard', root).forEach(c => {
      const id = c.dataset.id;
      $$('.sub', c).forEach((s, i) => {
        if (s.dataset.ans) initSub(s, `m:${id}:${i}`);
        else {
          $$('[data-self]', s).forEach(b => b.addEventListener('click', () => { LS.set(`m:${id}:${i}`, b.dataset.self === 'ok' ? 'ok' : 'no'); b.parentNode.nextElementSibling?.remove(); b.parentNode.insertAdjacentHTML('afterend', `<div class="fbk ${b.dataset.self === 'ok' ? 'ok' : 'info'}">${A(b.dataset.self === 'ok' ? 'Belgilandi: javob mos.' : 'Belgilandi: qayta ko‘rib chiqasiz.')}</div>`); }));
          const ta = $('textarea', s), k = `mt:${id}:${i}`; if (ta) { ta.value = LS.get(k) || ''; ta.addEventListener('change', () => LS.set(k, ta.value)); }
        }
      });
      if ($$('.sub[data-ans]', c).length && $$('.sub[data-ans]', c).every((s, i) => LS.get(`m:${id}:${$$('.sub', c).indexOf(s)}`) === 'ok')) c.classList.add('solved');
      $$('[data-mode]', c).forEach(b => b.addEventListener('click', () => {
        $$('[data-mode]', c).forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        const learn = b.dataset.mode === 'learn';
        $$('ol.steps8', c).forEach(ol => {
          const d = ol.closest('details'); const lis = $$('li', ol);
          ol.querySelector('.nextstep')?.remove();
          if (!learn) { lis.forEach(li => li.hidden = false); if (d) d.open = false; return; }
          if (d) d.open = true; lis.forEach((li, i) => li.hidden = i > 0);
          const nb = document.createElement('button'); nb.type = 'button'; nb.className = 'secondary nextstep'; nb.textContent = A('Keyingi bosqich →');
          nb.onclick = () => { const h = lis.find(li => li.hidden); if (h) h.hidden = false; if (!lis.some(li => li.hidden)) nb.remove(); };
          ol.appendChild(nb);
        });
      }));
    });
  }

  // ================= Reja bandi: 7 qadam =================
  function initReja(r) {
    const rid = r.dataset.rid, tabs = $$('[role=tab]', r), panes = $$('.step-pane', r);
    let cur = 0;
    const go = i => {
      cur = Math.max(0, Math.min(tabs.length - 1, i));
      tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === cur ? 'true' : 'false'); t.tabIndex = j === cur ? 0 : -1; });
      panes.forEach((p, j) => p.hidden = j !== cur);
      const mx = Math.max(+(LS.get('st:' + rid) || -1), cur); LS.set('st:' + rid, mx); tabs.forEach((t, j) => t.classList.toggle('done', j < mx || (j === mx && mx === tabs.length - 1)));
      if (cur === 4) showTx();
    };
    const showTx = () => {
      const el = $('.tx-back', r), v = LS.get('tx:' + rid), right = +r.dataset.tx, opts = $$('.opt-list label > span', panes[1]).map(s => s.innerHTML);
      el.hidden = false;
      if (v == null) { el.innerHTML = A(`Taxmin saqlanmagan. To‘g‘ri javob: <b>${opts[right]}</b>. ${r.dataset.txe}`); return; }
      el.className = 'fbk tx-back ' + (+v === right ? 'ok' : 'no');
      el.innerHTML = A(`Sizning taxminingiz: <b>${opts[+v]}</b>. ${+v === right ? 'Taxmin tasdiqlandi!' : 'To‘g‘ri javob: <b>' + opts[right] + '</b>.'} ${r.dataset.txe}`);
    };
    tabs.forEach((t, i) => { t.addEventListener('click', () => go(i)); t.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { go(cur + 1); tabs[cur].focus(); } if (e.key === 'ArrowLeft') { go(cur - 1); tabs[cur].focus(); } }); });
    $$('[data-step]', r).forEach(b => b.addEventListener('click', () => go(cur + +b.dataset.step)));
    const saved = LS.get('tx:' + rid);
    if (saved != null) { const inp = $(`input[value="${saved}"]`, panes[1]); if (inp) inp.checked = true; }
    $('[data-save-tx]', r)?.addEventListener('click', () => {
      const sel = $('input:checked', panes[1]), fb = $('.fbk', panes[1]);
      if (!sel) { say(fb, 'no', 'Avval variantlardan birini tanlang.'); return; }
      LS.set('tx:' + rid, sel.value); say(fb, 'info', 'Taxmin saqlandi. Endi 3D modelda tekshiring — natija «Tushuntir» qadamida solishtiriladi.');
    });
    $$('[data-xato]', r).forEach(b => b.addEventListener('click', () => {
      const fb = b.parentNode.nextElementSibling, ok = (b.dataset.xato === '1') === (fb.dataset.right === '1');
      LS.set('xa:' + rid, ok ? 1 : 0);
      say(fb, ok ? 'ok' : 'no', (ok ? 'To‘g‘ri topdingiz. ' : 'Unday emas. ') + (fb.dataset.right === '1' ? 'Bu fikr to‘g‘ri. ' : 'Bu fikr noto‘g‘ri. ') + fb.dataset.why);
    }));
    const kz = $('textarea', panes[3]); if (kz) { kz.value = LS.get('kz:' + rid) || ''; kz.addEventListener('change', () => LS.set('kz:' + rid, kz.value)); }
    const ys = $('.sub', panes[6]); if (ys) initSub(ys, 'ya:' + rid);
    const mx = +(LS.get('st:' + rid) || -1); tabs.forEach((t, j) => t.classList.toggle('done', j < mx));
  }

  // ================= Test natijasini saqlash =================
  function initQuiz(qz) {
    const tid = qz.dataset.tid; if (!tid) return;
    $('[data-check]', qz)?.addEventListener('click', () => setTimeout(() => {
      const qs = $$('.q', qz), ok = $$('.q.right', qz).length; if ($$('input:checked', qz).length === qs.length) LS.set('quiz:' + tid, `${ok}/${qs.length}`);
    }, 0));
  }

  // ================= Masalalar filtri =================
  // «zichlik» va «ziçlik», «bosim» va «BOSIM» bir xil topiladi
  const oddiy = x => (window.YAF_ALIF ? YAF_ALIF.toOld(String(x)) : String(x)).toLowerCase().replace(/[‘’ʻ'`´]/g, '').replace(/ё/g, 'е').replace(/\s+/g, ' ').trim();
  function initFilter(f) {
    const cards = $$('.mlist .mcard'), cnt = $('.mcount'), K = ['q', 'bob', 'mavzu', 'bet', 'ref', 'src', 'daraja', 'holat', 'tur'];
    const P = new URLSearchParams(location.search);
    K.forEach(k => { if (P.get(k) && f.elements[k]) f.elements[k].value = P.get(k); });
    // daftar kartasi holati: barcha bandlari bajarilganmi
    const DF = new Map(); $$('.mk').forEach(c => { const m = c.dataset.mqk; DF.set(c, m); });
    const idN = $('#f9tuz') ? JSON.parse($('#f9tuz').textContent) : {};
    const tayyor = c => DF.has(c) ? ((idN[DF.get(c)] || [[], []])[0].every(b => LS.get('mq:' + b) === 'ok') && (idN[DF.get(c)] || [[], []])[1].every(b => LS.get('mqs:' + b) === 'ok')) : $$('.sub', c).every((x, i) => LS.get(`m:${c.dataset.id}:${i}`) === 'ok');
    const run = () => {
      const v = Object.fromEntries(K.map(k => [k, f.elements[k] ? f.elements[k].value.trim() : ''])), q = oddiy(v.q), ref = oddiy(v.ref);
      let n = 0;
      cards.forEach(c => {
        const d = c.dataset;
        const ok = (!v.bob || d.bob === v.bob) && (!v.mavzu || d.topic === v.mavzu) && (!v.bet || d.bet === v.bet) && (!v.src || d.src === v.src) && (!v.tur || d.tur === v.tur) && (!v.daraja || d.daraja === v.daraja)
          && (!v.holat || tayyor(c) === (v.holat === 'ok')) && (!ref || oddiy(d.ref).includes(ref) || d.id.toLowerCase().includes(ref))
          && (!q || oddiy(d.q).includes(q) || d.id.toLowerCase().includes(q) || oddiy(d.ref).includes(q) || (window.F7I && F7I.lang !== 'uz' && oddiy(c.textContent).includes(q)));
        c.hidden = !ok; if (ok) n++; c.classList.toggle('solved', tayyor(c));
      });
      cnt.textContent = A(`Topildi: ${n} ta topshiriq (jami ${cards.length})`);
      const u = new URLSearchParams(); K.forEach(k => { if (v[k]) u.set(k, v[k]); });
      history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : '') + location.hash);
    };
    f.addEventListener('input', run); f.addEventListener('change', run); addEventListener('f7:lang', run); run();
    if (location.hash) { const t = document.getElementById(location.hash.slice(1)); if (t) { t.hidden = false; t.scrollIntoView(); } }
  }

  // ================= Laboratoriya =================
  function download(name, text) {
    const b = new Blob(['﻿' + text], { type: 'text/csv;charset=utf-8' }), a = document.createElement('a');
    a.href = URL.createObjectURL(b); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  // = + @ bilan boshlangan katak jadval dasturida formula bo‘lib ketmasin
  const csvRow = r => r.map(x => { x = String(x ?? ''); if (/^[=+@]|^-(?![\d.,])/.test(x)) x = "'" + x; return /[",;\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }).join(',');
  const pick = v => Array.isArray(v) ? +(v[0] + Math.round(Math.random() * Math.round((v[1] - v[0]) / v[2])) * v[2]).toFixed(6) : v;

  function initLab(main) {
    const D = JSON.parse($('.labdata', main).textContent);
    const host = $('.v3', main), V = host._v, L3 = window.L3;
    if (!V) return;
    const sc = L3.S[D.sc];
    const demoBox = $('.lab-demo', main), selfBox = $('.lab-self', main), cap = $('.demo-cap', main), dn = $('.demo-n', main);
    // ---- Avval kuzataman ----
    let di = 0, timer = null, playing = false;
    const show = i => {
      di = Math.max(0, Math.min(D.demo.length - 1, i)); const [p, txt] = D.demo[di];
      V.set(Object.assign({}, D.p, { ochiq: 1 }, p)); if (sc.dyn) V.play();
      cap.innerHTML = A(`<b>${di + 1}-qadam.</b> ${txt}`); dn.textContent = `${di + 1} / ${D.demo.length}`;
      clearTimeout(timer); if (playing && di < D.demo.length - 1) timer = setTimeout(() => show(di + 1), Math.max(6000, txt.length * 70));
      if (di === D.demo.length - 1) LS.set('labdemo:' + D.id, '1');
    };
    $$('[data-demo]', main).forEach(b => b.addEventListener('click', () => {
      const a = b.dataset.demo;
      if (a === 'pause') { playing = false; clearTimeout(timer); V.pause(); }
      if (a === 'play') { playing = true; if (sc.dyn) V.play(); clearTimeout(timer); timer = setTimeout(() => show(di + 1), 4000); }
      if (a === 'prev') show(di - 1);
      if (a === 'again') { playing = true; show(0); }
    }));
    // ---- O'zim bajaraman ----
    let rows = [], eqTries = 0, eqScore = null;
    const tb = $('table.lt tbody', main);
    const colVal = (c, v) => c[0] === 'mat' && L3.MATS ? A(L3.MATS[v][0]) : (typeof v === 'number' ? L3.fmt(v, Math.abs(v) < 10 ? 2 : 1) : v);
    const truth = p => { const q = Object.assign({}, D.p, p, { ochiq: 0 }); if (sc.truth) return sc.truth(q); const keep = V.p; V.p = q; sc.reset && !sc.dyn && sc.reset(V); const m = sc.meas(V); V.p = keep; return m; };
    const build = () => {
      rows = D.rows.map(r => { const o = {}; for (const k in r) o[k] = pick(r[k]); return o; });
      tb.innerHTML = '';
      rows.forEach((r, i) => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${i + 1}</td>` + D.cols.map(c => c[3] === 'set' ? `<td>${colVal(c, r[c[0]])}</td>` : `<td data-k="${c[0]}"><input type="text" inputmode="decimal" aria-label="${A(c[1])}, ${i + 1}-qator"></td>`).join('')
          + `<td><button class="secondary" type="button" data-set>${A('O‘rnatish')}</button> <button class="primary" type="button" data-row>${A('Tekshirish')}</button></td>`;
        $('[data-set]', tr).onclick = () => { V.set(Object.assign({}, D.p, { ochiq: 0 }, r)); host.scrollIntoView({ behavior: 'smooth', block: 'center' }); };
        $('[data-row]', tr).onclick = () => checkRow(i, tr);
        tb.appendChild(tr);
      });
      $('.lxul', main).value = ''; scoreUpd();
    };
    const num = s => { const r = parseAnswer(s); return r.empty || r.bad ? NaN : r.v; };
    const checkRow = (i, tr) => {
      const r = rows[i], T = truth(r), vals = Object.assign({}, r);
      let res = {};
      D.cols.forEach(c => { if (c[3] === 'read') vals[c[0]] = num($(`td[data-k="${c[0]}"] input`, tr).value); });
      D.cols.forEach(c => {
        const td = $(`td[data-k="${c[0]}"]`, tr); if (!td) return;
        const inp = $('input', td), v = num(inp.value); td.querySelector('.why')?.remove();
        let ok = false, why = '';
        if (inp.value.trim() === '') why = 'Bo‘sh.';
        else if (isNaN(v)) why = 'Son emas.';
        else if (c[3] === 'read') {
          const t = T[c[0]]; ok = Math.abs(v - t) <= c[4];
          if (!ok) { const k = Math.log10(Math.abs(v / t)); why = isFinite(k) && Math.abs(k - Math.round(k)) < .02 && Math.round(k) ? 'Birlikka qarang: son 10, 100 yoki 1000 marta farq qilyapti.' : `Ko‘rsatishni qayta o‘qing (ruxsat ±${L3.fmt(c[4], 2)} ${c[2]}). «O‘rnatish»ni bosib, shkalaga yaqindan qarang.`; }
        } else if (c[3] === 'calc') {
          const keys = Object.keys(vals); let e;
          try { e = Function(...keys, `return (${c[4]});`)(...keys.map(k => vals[k])); } catch (err) { e = NaN; }
          ok = isFinite(e) && Math.abs(v - e) <= Math.abs(e) * .02 + 1e-9; vals[c[0]] = isFinite(v) ? v : e;
          if (!ok) why = isFinite(e) ? `Formula: ${c[1]}. O‘z o‘lchashlaringiz bilan ≈ ${L3.fmt(e, 3)} chiqishi kerak.` : 'Avval o‘lchash ustunlarini to‘ldiring.';
        }
        td.className = ok ? 'ok' : 'no'; res[c[0]] = ok;
        if (!ok) td.insertAdjacentHTML('beforeend', `<span class="why">${A(why)}</span>`);
      });
      tr._res = res; scoreUpd();
    };
    const scoreUpd = () => {
      const all = $$('tr', tb), cells = { read: [0, 0], calc: [0, 0], fill: [0, 0] };
      all.forEach(tr => D.cols.forEach(c => { if (c[3] === 'set') return; const ok = tr._res && tr._res[c[0]]; cells[c[3]][0] += ok ? 1 : 0; cells[c[3]][1]++; const inp = $(`td[data-k="${c[0]}"] input`, tr); cells.fill[0] += inp && inp.value.trim() ? 1 : 0; cells.fill[1]++; }));
      const g = ([a, b]) => b === 0 ? 2 : a === b ? 2 : a >= b / 2 ? 1 : 0;
      const x = $('.lxul', main).value.trim(), xs = x.length >= 40 && /\d|bog‘liq|bog'liq|ortadi|kamayadi|teng|proporsional/i.test(x) ? 2 : x.length >= 10 ? 1 : 0;
      const sc5 = [eqScore ?? 0, g(cells.read), g(cells.calc), g(cells.fill), xs];
      sc5.forEach((v, i) => { const e = $(`[data-r="${i}"]`, main); if (e) e.textContent = v; });
      $('[data-r="sum"]', main).textContent = sc5.reduce((a, b) => a + b, 0);
      return sc5;
    };
    $('.lxul', main).addEventListener('input', scoreUpd);
    $('[data-equip]', main).addEventListener('click', () => {
      eqTries++; const fb = $('.eqfb', main); let bad = 0; const notes = [];
      $$('.equip label', main).forEach((lb, i) => { const ch = $('input', lb).checked, need = D.equip[i][1]; lb.classList.remove('good', 'bad'); if (ch !== need) { bad++; lb.classList.add('bad'); notes.push(`${D.equip[i][0]}: ${need ? 'kerak — ' : 'kerak emas — '}${D.equip[i][2]}`); } else if (ch) lb.classList.add('good'); });
      if (eqScore == null) eqScore = bad === 0 ? 2 : bad <= 2 ? 1 : 0;
      say(fb, bad ? 'no' : 'ok', bad ? 'Tanlovda xato bor:<br>' + notes.join('<br>') : 'Jihozlar to‘g‘ri tanlandi. Endi jadval bo‘yicha o‘lchang.'); scoreUpd();
    });
    $('[data-help]', main).addEventListener('click', () => say($('.lhelp', main), 'info',
      D.cols.filter(c => c[3] !== 'set').map(c => c[3] === 'read' ? `<b>${c[1]}</b> — 3D modeldagi asbobdan o‘qing (ruxsat ±${L3.fmt(c[4], 2)} ${c[2]}).` : `<b>${c[1]}</b> — o‘z o‘lchashlaringizdan hisoblang: <code>${c[4]}</code>.`).join('<br>')));
    const result = () => ({ date: new Date().toISOString().slice(0, 16).replace('T', ' '), score: scoreUpd(), rows: $$('tr', tb).map((tr, i) => Object.assign({}, rows[i], Object.fromEntries(D.cols.filter(c => c[3] !== 'set').map(c => [c[0], $(`td[data-k="${c[0]}"] input`, tr).value])))), xulosa: $('.lxul', main).value });
    $('[data-labsave]', main).addEventListener('click', () => { const r = result(); let arr = []; try { arr = JSON.parse(LS.get('lab:' + D.id) || '[]'); } catch (e) { } arr.push(r); LS.set('lab:' + D.id, JSON.stringify(arr.slice(-10))); say($('.lsave', main), 'ok', `Saqlandi (${r.date}). Ball: ${r.score.reduce((a, b) => a + b, 0)}/10. Barcha urinishlar «Natijalarim» sahifasida.`); });
    $('[data-again]', main).addEventListener('click', () => { build(); say($('.lsave', main), 'info', 'Yangi variant: qatorlar shartlari o‘zgardi. Oldingi saqlangan natijalar o‘chmaydi.'); });
    $('[data-csv]', main).addEventListener('click', () => { const r = result(); const hd = ['№', ...D.cols.map(c => A(c[1]) + (c[2] ? ', ' + c[2] : ''))]; const lines = [csvRow([D.id]), csvRow(hd), ...r.rows.map((x, i) => csvRow([i + 1, ...D.cols.map(c => c[3] === 'set' ? colVal(c, x[c[0]]) : x[c[0]])]))]; lines.push(csvRow([A('Ball'), r.score.join('+'), r.score.reduce((a, b) => a + b, 0)])); download(D.id + '.csv', lines.join('\n')); });
    const mode = m => {
      $$('[data-labmode]', main).forEach(b => { if (b.closest('.lab-modes')) b.setAttribute('aria-pressed', b.dataset.labmode === m ? 'true' : 'false'); });
      demoBox.hidden = m !== 'demo'; selfBox.hidden = m !== 'self';
      if (m === 'demo') { playing = true; show(0); } else { playing = false; clearTimeout(timer); V.set(Object.assign({}, D.p, { ochiq: 0 })); }
    };
    $$('[data-labmode]', main).forEach(b => b.addEventListener('click', () => mode(b.dataset.labmode)));
    build(); playing = false; show(0);
  }

  // ================= Natijalarim =================
  function initNatija(box) {
    const I = JSON.parse($('#f7ids').textContent);
    let rowsCsv;
    const chiz = () => {
      rowsCsv = [['ID', 'Nomi', 'Ko‘rsatkich', 'Qiymat'].map(A)];
      const S = { q: 0, qm: 0, a: 0, am: 0, s: 0, sm: 0, b: 0, m: 0, y: 0 };
      const bir = (k, avto) => { // bitta bandning holati
        const ok = LS.get(k) === 'ok'; if (avto) { S.am++; if (ok) S.a++; const u = LS.json('u:' + k, null); if (u) { if (u.b) S.b++; if (mustaqil(u)) S.m++; if (u.y || u.e) S.y++; } } else { S.sm++; if (ok) S.s++; } return ok ? 1 : 0;
      };
      const jadval = I.topics.map(([id, n, title, file, rids]) => {
        const steps = rids.reduce((a, r) => a + Math.max(0, +(LS.get('st:' + r) ?? -1) + 1), 0), sMax = rids.length * 7, tx = rids.filter(r => LS.get('tx:' + r) != null).length;
        let a = 0, am = 0, o = 0, om = 0, da = 0, dam = 0, ds = 0, dsm = 0;
        I.probs.filter(p => p[1] === id).forEach(([pid, , t]) => [...t].forEach((c, i) => { const r = bir(`m:${pid}:${i}`, c === 'a'); if (c === 'a') { am++; a += r; } else { om++; o += r; } }));
        (I.daftar[id] || []).forEach(([, , tk, oz]) => { tk.forEach(b => { dam++; da += bir('mq:' + b, true); }); oz.forEach(b => { dsm++; ds += bir('mqs:' + b, false); }); });
        S.q += steps; S.qm += sMax; const q = LS.get('quiz:' + id) || '—', ol = LS.json('olch:' + id, []).length;
        const nom = A(`${n}. ${title}`);
        rowsCsv.push([id, nom, A('qadamlar'), `${steps}/${sMax}`], [id, '', A('taxminlar'), `${tx}/${rids.length}`], [id, '', A('test'), q], [id, '', A('masalalar: avtomatik tekshirilgan'), `${a}/${am}`], [id, '', A('masalalar: o‘zini baholash'), `${o}/${om}`], [id, '', A('daftar: avtomatik tekshirilgan'), `${da}/${dam}`], [id, '', A('daftar: o‘zini baholash'), `${ds}/${dsm}`], [id, '', A('model o‘lchovlari'), ol]);
        return `<tr><td><a href="${file}">${nom}</a></td><td>${sMax ? `<div class="bar" title="${steps}/${sMax}"><i style="width:${Math.round(steps / sMax * 100)}%"></i></div>${steps}/${sMax}` : '—'}</td><td>${rids.length ? `${tx}/${rids.length}` : '—'}</td><td>${id === 'F9-Z' ? '—' : q}</td><td>${a}/${am}</td><td>${o}/${om}</td><td>${da}/${dam}</td><td>${ds}/${dsm}</td><td>${ol}</td></tr>`;
      }).join('');
      let h = `<h2>${A('Mavzular')}</h2><div class="tw" tabindex="0" role="group" aria-label="${A('Jadval')}"><table class="t"><thead><tr>` + ['Mavzu', 'Bajarilgan qadamlar', 'Taxminlar', 'Test', 'Masalalar: tekshirilgan', 'Masalalar: o‘zini baholash', 'Daftar: tekshirilgan', 'Daftar: o‘zini baholash', 'O‘lchovlar'].map(x => `<th>${A(x)}</th>`).join('') + `</tr></thead><tbody>${jadval}</tbody></table></div><h2>${A('3D laboratoriya')}</h2><div class="tw" tabindex="0" role="group" aria-label="${A('Jadval')}"><table class="t"><thead><tr>` + ['Ish', 'Kuzatildi', 'Urinishlar', 'Eng yaxshi ball', 'Oxirgi sana'].map(x => `<th>${A(x)}</th>`).join('') + '</tr></thead><tbody>';
      I.labs.forEach(([id, title, file]) => {
        const arr = LS.json('lab:' + id, []), best = arr.length ? Math.max(...arr.map(r => r.score.reduce((a, b) => a + b, 0))) : '—';
        h += `<tr><td><a href="${file}">${id}. ${A(title)}</a></td><td>${LS.get('labdemo:' + id) ? A('ha') : '—'}</td><td>${arr.length}</td><td>${best}${arr.length ? '/10' : ''}</td><td>${arr.length ? arr[arr.length - 1].date : '—'}</td></tr>`;
        rowsCsv.push([id, A(title), A('eng yaxshi ball'), best], [id, '', A('urinishlar'), arr.length]);
      });
      h += '</tbody></table></div>';
      const U = [['Qadamlar', `${S.q}/${S.qm}`], ['Avtomatik tekshirilgan bandlar', `${S.a}/${S.am}`], ['O‘zini baholash: javobim mos', `${S.s}/${S.sm}`], ['Birinchi urinishda to‘g‘ri', S.b], ['Mustaqil bajarilgan', S.m], ['Yordam yoki yechim ochilgan', S.y]];
      U.forEach(([a, b]) => rowsCsv.push([A('Umumiy'), '', A(a), b]));
      box.innerHTML = `<dl class="umumiy">${U.map(([a, b]) => `<div><dt>${A(a)}</dt><dd>${b}</dd></div>`).join('')}</dl><p class="muted">${A('O‘zini baholash avtomatik tekshiruvdan alohida sanaladi. Erkin javoblar «o‘qituvchi tekshiruvi kutilmoqda» holatida.')}</p>` + h;
    };
    chiz(); addEventListener('f7:lang', chiz);
    $('[data-csvall]')?.addEventListener('click', () => download('natijalarim.csv', rowsCsv.map(csvRow).join('\n')));
    $('[data-wipe]')?.addEventListener('click', () => { if (confirm(A('Barcha natijalar o‘chirilsinmi?'))) { LS.keys().forEach(LS.del); location.reload(); } });
  }

  // ================= Sun’iy intellekt da’volarini baholash =================
  function initDv(li) {
    const fb = $('.fbk', li), k = 'dv:' + li.dataset.dv, right = li.dataset.right === '1', bs = $$('[data-dvj]', li);
    const kor = v => {
      const ok = (v === '1') === right; bs.forEach(b => b.setAttribute('aria-pressed', b.dataset.dvj === v));
      fb.hidden = false; fb.className = 'fbk ' + (ok ? 'ok' : 'no'); fb.innerHTML = `<b>${A(ok ? 'Qaroringiz to‘g‘ri.' : 'Qayta tekshiring.')}</b> ${A(right ? 'Bu da’vo to‘g‘ri.' : 'Bu da’voda xato bor.')} ${A(li.dataset.why)}`;
      if (window.F7I) F7I.math(fb);
    };
    if (LS.get(k)) kor(LS.get(k)); addEventListener('f7:lang', () => { if (LS.get(k)) kor(LS.get(k)); });
    bs.forEach(b => b.addEventListener('click', () => { LS.set(k, b.dataset.dvj); kor(b.dataset.dvj); }));
  }

  // ================= Model holatini saqlash =================
  function holat(h, V) {
    const k = 'mod:' + h.dataset.tid, s = LS.json(k, null);
    if (s) { const p = {}; V.ctlKeys.forEach(c => { if (typeof s[c] === 'number' && isFinite(s[c])) p[c] = s[c]; }); if (Object.keys(p).length) V.set(p); }
    V.on(e => { if (e === 'set') LS.set(k, JSON.stringify(Object.fromEntries(V.ctlKeys.map(c => [c, V.p[c]])))); });
  }

  // ================= Mashq rejimi: noma’lum kattalik yashirin =================
  function yashir(h, V) {
    let d = h.dataset.yashir; const oxir = d[0] === '!'; if (oxir) d = d.slice(1);
    const K = d.split(','), key = 'yash:' + (h.dataset.tid || h.dataset.yoz);
    const b = document.createElement('div'); b.className = 'yash'; h.querySelector('.v3-grid').after(b);
    const nomi = () => V.readings().find(r => r[0] === K[0]);
    const chiz = () => {
      const r = nomi(); if (!r) { b.hidden = true; return; }
      b.innerHTML = `<label>${A('Modelda yashirin')}: <b>${A(r[1].replace(/\s*=.*$/, ''))}</b><span class="yb"><input type="text" inputmode="decimal" autocomplete="off"><span>${window.F7I ? F7I.unit(r[3] || '') : r[3] || ''}</span></span></label><button class="primary" type="button">${A('Tekshirish')}</button><div class="fbk" hidden aria-live="polite"></div>`;
      $('button', b).onclick = tek; $('input', b).onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); tek(); } };
    };
    const yop = () => { V.yash = new Set(K); V.yopiq = true; const f = $('.fbk', b); if (f) f.hidden = true; V.yangila(); };
    const tek = () => {
      const r = nomi(), f = $('.fbk', b), x = $('input', b).value;
      if (oxir && !V.done && !(V.sc.f && V.sc.f(V) >= 1)) { say(f, 'info', 'Avval «Boshlash» tugmasi bilan jarayonni oxirigacha bajaring, keyin hisoblang.'); return; }
      if (typeof r[2] !== 'number' || !isFinite(r[2])) { V.yash = null; V.yopiq = false; V.yangila(); say(f, 'info', 'Bu holatda sonli javob yo‘q. Sababini model ko‘rsatkichlaridan o‘qing, keyin parametrni o‘zgartiring.'); return; }
      const p = parseAnswer(x), res = check(p.u || p.empty || p.bad ? x : `${x} ${r[3] || ''}`, [r[2], r[3] || ''], .03, false, /Δ/.test(r[1]));
      say(f, res.ok ? 'ok' : 'no', res.msg); if (res.skip) return;
      izla(key, { ok: res.ok }); if (res.ok) { LS.set('yashn:' + key, +(LS.get('yashn:' + key) || 0) + 1); V.yash = null; V.yopiq = false; V.yangila(); }
    };
    chiz(); yop();
    V.on(e => { if (e === 'set' || e === 'restart') { if (!V.yopiq) yop(); } });
    addEventListener('f7:lang', () => { const v = $('input', b)?.value; chiz(); if (v) $('input', b).value = v; });
  }

  // ================= O‘lchovlar jadvali va nuqtali grafik (mavzu va mashq uchun umumiy) =================
  function yozuv(h, V) {
    const key = 'olch:' + h.dataset.yoz, box = document.createElement('div'), fm = (v, dp) => typeof v === 'number' ? window.L3.fmt(v, dp ?? 2) : A(String(v)); box.className = 'yozuv'; h.appendChild(box);
    let R = LS.json(key, []), ox = null, oy = null; if (!Array.isArray(R)) R = [];
    const saqla = () => { LS.set(key, JSON.stringify(R)); $$('.v3[data-yoz="' + h.dataset.yoz + '"]').forEach(e => e._yoz && e._yoz()); };
    const sarlavha = r => A(r[1].replace(/\s*=.*$/, '')) + (r[3] ? ', ' + (window.F7I ? F7I.unit(r[3]) : r[3]) : '');
    const chiz = () => {
      R = LS.json(key, []); const S = {}; R.forEach((r, i) => (S[r.sc] = S[r.sc] || []).push([r, i]));
      let t = `<div class="ans-row"><button class="secondary" type="button" data-y="qosh">${A('O‘lchovni jadvalga yozish')}</button><button class="secondary" type="button" data-y="bosh">${A('Boshlang‘ich qiymatlar')}</button>${R.length ? `<button class="secondary" type="button" data-y="oxir">${A('Oxirgisini o‘chirish')}</button><button class="secondary" type="button" data-y="csv">CSV</button>` : ''}</div>`;
      for (const sc in S) {
        const q = S[sc], ust = q[0][0].r, bu = sc === V.key, T = window.L3.S[sc];
        t += (bu && Object.keys(S).length === 1 ? '' : `<p class="muted">${A(T ? T.title : sc)}</p>`) + `<div class="tw" tabindex="0" role="group" aria-label="${A('O‘lchovlar jadvali')}"><table class="t olch"><thead><tr><th>№</th>${ust.map(x => `<th>${sarlavha(x)}</th>`).join('')}${bu ? `<th>${A('Amal')}</th>` : ''}</tr></thead><tbody>`
          + q.map(([r, i], j) => `<tr><td>${j + 1}</td>${ust.map(u => { const c = r.r.find(x => x[0] === u[0]); return `<td>${c ? (c[2] === null ? '?' : fm(c[2], c[4])) : '—'}</td>`; }).join('')}${bu ? `<td><button type="button" class="secondary" data-yuk="${i}">${A('Modelga yuklash')}</button></td>` : ''}</tr>`).join('') + '</tbody></table></div>';
      }
      const q = (S[V.key] || []).map(x => x[0]), U = q.length ? q[0].r.filter(x => q.every(r => { const c = r.r.find(y => y[0] === x[0]); return c && typeof c[2] === 'number'; }) && new Set(q.map(r => r.r.find(y => y[0] === x[0])[2])).size > 1) : [];
      if (U.length > 1) {
        const ids = U.map(u => u[0]); if (!ids.includes(ox)) ox = ids[0]; if (!ids.includes(oy) || oy === ox) oy = ids.find(i => i !== ox);
        const sel = (n, v) => `<select data-o="${n}" aria-label="${A(n === 'x' ? 'Gorizontal o‘q' : 'Vertikal o‘q')}">${U.map(u => `<option value="${u[0]}"${u[0] === v ? ' selected' : ''}>${sarlavha(u)}</option>`).join('')}</select>`;
        const P = q.map(r => [ox, oy].map(k => r.r.find(y => y[0] === k)[2])), mx = Math.max(...P.map(p => p[0]), 0), nx = Math.min(...P.map(p => p[0]), 0), my = Math.max(...P.map(p => p[1]), 0), ny = Math.min(...P.map(p => p[1]), 0);
        const X = x => 52 + (x - nx) / ((mx - nx) || 1) * 330, Y = y => 196 - (y - ny) / ((my - ny) || 1) * 176, u = k => U.find(x => x[0] === k);
        t += `<div class="nuq"><p>${A('Jadvaldagi nuqtalar grafigi')}: ${sel('x', ox)} ${sel('y', oy)}</p><svg viewBox="0 0 400 226" role="img" aria-label="${A('Jadvaldagi nuqtalar grafigi')}: ${P.map(p => p.map(v => window.L3.fmt(v, 2)).join(' ; ')).join(' | ')}"><g stroke="currentColor" opacity=".35">${[0, .5, 1].map(f => `<path d="M52 ${196 - 176 * f}H382M${52 + 330 * f} 20V196"/>`).join('')}</g><g fill="currentColor" font-size="11">${[0, .5, 1].map(f => `<text x="48" y="${200 - 176 * f}" text-anchor="end">${fm(ny + (my - ny) * f, u(oy)[4])}</text><text x="${52 + 330 * f}" y="210" text-anchor="middle">${fm(nx + (mx - nx) * f, u(ox)[4])}</text>`).join('')}<text x="56" y="14">${sarlavha(u(oy))}</text><text x="382" y="223" text-anchor="end">${sarlavha(u(ox))}</text></g>${P.map(p => `<circle cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="4.5" fill="#0891b2" stroke="#fff"/>`).join('')}</svg></div>`;
      }
      box.innerHTML = t + `<p class="muted holat" role="status"></p>`;
    };
    const ayt = m => { $('.holat', box).textContent = A(m); };
    box.addEventListener('change', e => { const s = e.target.closest('[data-o]'); if (!s) return; if (s.dataset.o === 'x') { const o = ox; ox = s.value; if (oy === ox) oy = o; } else { const o = oy; oy = s.value; if (ox === oy) ox = o; } chiz(); $(`[data-o="${s.dataset.o}"]`, box)?.focus(); });
    box.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.yuk) { const r = R[+b.dataset.yuk]; V.set(r.p); h.scrollIntoView({ block: 'nearest' }); ayt('Bu qatordagi parametrlar modelga yuklandi.'); return; }
      const a = b.dataset.y;
      if (a === 'qosh') {
        if (R.length >= 30) { ayt('Jadvalda 30 ta o‘lchov bor. Avval eskisini o‘chiring.'); return; }
        const rs = V.readings().map(([k, l, v, u, dp]) => [k, l, V.yash && V.yash.has(k) ? null : typeof v === 'number' ? (isFinite(v) ? +v.toPrecision(7) : '—') : v, u || '', dp]);
        R.push({ sc: V.key, p: Object.assign({}, V.p), r: rs }); saqla(); ayt('O‘lchov jadvalga yozildi.');
      } else if (a === 'oxir') { R.pop(); saqla(); ayt('Oxirgi o‘lchov o‘chirildi.'); }
      else if (a === 'bosh') { V.set(Object.assign({}, V.p0)); ayt('Model boshlang‘ich qiymatlarga qaytdi.'); }
      else if (a === 'csv') { const q = R.filter(r => r.sc === V.key); if (q.length) download(h.dataset.yoz + '.csv', [csvRow(q[0].r.map(x => sarlavha(x))), ...q.map(r => csvRow(q[0].r.map(u => { const c = r.r.find(x => x[0] === u[0]); return c ? (c[2] === null ? '?' : typeof c[2] === 'number' ? fm(c[2], c[4]) : c[2]) : ''; })))].join('\n')); }
      $(`[data-y="${a}"]`, box)?.focus({ preventScroll: true });
    });
    h._yoz = chiz; addEventListener('f7:lang', chiz); chiz();
  }

  // ================= Zichlik moduli: faqat ochilganda yuklanadi =================
  function initZich(z) {
    const och = $('.zich-och', z), ich = $('.zich-ich', z), wrap = $('.m3d-wrap', z), tb = $('[data-m3d-tour]', z), full = $('a.btn', z), O = location.protocol === 'file:' ? '*' : location.origin;
    let fr = null, tayyor = false, sahna = 'hajm', yurish = false; const navbat = [];
    const til = () => (window.F7I ? F7I.lang : 'uz'), url = () => `model-zichlik.html?mode=${z.dataset.mode}&scene=${sahna}&lang=${til()}`;
    const ayt = m => { if (tayyor) fr.contentWindow.postMessage(m, O); else navbat.push(m); };
    const yozuvi = () => { $('span', tb).textContent = A(yurish ? 'Namoyishni to‘xtatish' : 'Ovozli namoyish'); tb.classList.toggle('on', yurish); full.href = url(); $$('[data-m3d-scene]', z).forEach(a => a.setAttribute('aria-current', a.dataset.m3dScene === sahna ? 'true' : 'false')); };
    const ochish = () => {
      ich.hidden = false; och.setAttribute('aria-expanded', 'true');
      if (!fr) { fr = document.createElement('iframe'); fr.className = 'm3d'; fr.title = A('Interaktiv model: zichlik (3D)'); fr.allow = 'fullscreen; autoplay'; fr.src = url(); wrap.appendChild(fr); }
    };
    och.addEventListener('click', () => { if (ich.hidden) ochish(); else { ich.hidden = true; och.setAttribute('aria-expanded', 'false'); if (tayyor) ayt({ m3d: 'stop' }); yurish = false; } yozuvi(); });
    $$('[data-m3d-scene]', z).forEach(a => a.addEventListener('click', e => { if (e.ctrlKey || e.metaKey || e.button) return; e.preventDefault(); sahna = a.dataset.m3dScene; ochish(); yurish = false; ayt({ m3d: 'scene', s: sahna }); yozuvi(); fr.scrollIntoView({ block: 'nearest' }); }));
    tb.addEventListener('click', () => { ochish(); yurish = !yurish; ayt({ m3d: yurish ? 'tour' : 'stop' }); yozuvi(); });
    addEventListener('message', e => {
      if (!fr || e.source !== fr.contentWindow || (location.protocol !== 'file:' && e.origin !== location.origin)) return;
      const d = e.data; if (!d || typeof d !== 'object') return;
      if (d.m3d === 'ready') { tayyor = true; navbat.splice(0).forEach(ayt); }
      else if (d.m3d === 'tourend') { yurish = false; yozuvi(); }
      else if (d.m3d === 'holat' && $$('[data-m3d-scene]', z).some(a => a.dataset.m3dScene === d.s)) { sahna = d.s; yozuvi(); }
    });
    addEventListener('f7:lang', () => { yozuvi(); if (fr) fr.title = A('Interaktiv model: zichlik (3D)'); }); yozuvi();
    if (location.hash === '#zichlik') { ochish(); z.scrollIntoView(); }
  }

  // Avvalgi havolalardagi bo‘lim nomlari yangi nomlarga o‘tkaziladi
  const ESKI_ID = { model: 'model3d', ushbu: 'maqsad', tayanch: 'tushuncha', hayot: 'tatbiq', maqsadlar: 'maqsad', tushunchalar: document.querySelector('main[data-mashq]') ? 'tushuncha' : 'kirish', laboratoriya: 'lab', baholash: 'davomi' };
  const eskiID = () => { const x = location.hash.slice(1); if (x && !document.getElementById(x) && ESKI_ID[x] && document.getElementById(ESKI_ID[x])) location.replace('#' + ESKI_ID[x]); };
  document.addEventListener('DOMContentLoaded', eskiID); addEventListener('hashchange', eskiID);

  // lab3d modellari tarjima lug'ati yuklangach chiziladi — laboratoriya shundan keyin ulanadi
  document.addEventListener('DOMContentLoaded', () => (window.F7I ? F7I.ready : Promise.resolve()).then(() => {
    $$('.reja').forEach(initReja);
    initCards();
    // mustaqil amaliy topshiriqlar (masalan, «O‘lchash noaniqligi» bo‘limida)
    $$('[data-saq]').forEach(e => { const k = 'sq:' + e.dataset.saq; e.value = LS.get(k) || ''; e.addEventListener('change', () => LS.set(k, e.value)); });
    $$('.doc-sec > .sub[data-ans]').forEach((s, i) => initSub(s, 'x:' + location.pathname.split('/').pop() + ':' + (s.closest('section')?.id || '') + ':' + i));
    $$('.quiz').forEach(initQuiz);
    $$('.dvl .dv').forEach(initDv); $$('.zich').forEach(initZich);
    const f = $('form.mfilter'); if (f) initFilter(f);
    const lm = $('main[data-lab]'); if (lm) initLab(lm);
    const nb = $('.natija'); if (nb) initNatija(nb);
    $$('.v3').forEach(h => { const V = h._v; if (!V) return; if (h.dataset.tid) holat(h, V); if (h.dataset.yashir) yashir(h, V); if (h.dataset.yoz) yozuv(h, V); });
    $$('[data-print]').forEach(b => b.addEventListener('click', () => window.print()));
  }));
})();
