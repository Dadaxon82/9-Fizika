import { MAYDON, YOLLAR, holat, kochish, koordinata, masofa, nuqtada, oqish, sonOqi, uzunlik, type Nuqta } from '../physics/harakat.ts';
import { vergul, type KameraNomi, type Korinish } from '../scene/korinish.ts';
import { sahna2D } from '../scene/sahna2d.ts';
import type { Model } from '../scene/sahna3d.ts';
import { CHET, QADAMLAR, kes } from './namoyish.ts';
import { Ovoz, type Manba } from './ovoz.ts';

interface F7I { t(s: string): string; lang: string; ready: Promise<unknown>; math?(e: HTMLElement): void }
declare global { interface Window { F7I?: F7I; F7V?: { say(s: string): Promise<string>; stop(): void; player?: unknown }; F9M?: Model; F9LAB?: unknown } }
const T = (s: string): string => window.F7I ? window.F7I.t(s) : s;
const son = (x: number, n = 2): string => window.F7I?.lang === 'en' ? vergul(x, n).replace(',', '.') : vergul(x, n);
const BIR = () => window.F7I?.lang === 'ru' ? { m: 'м', s: 'с', v: 'м/с' } : { m: 'm', s: 's', v: 'm/s' };
const KALIT = 'f9y:lab11';
const xot = { oqi(): Partial<Saqlangan> { try { return JSON.parse(localStorage.getItem(KALIT) || '{}') as Partial<Saqlangan>; } catch { return {}; } }, yoz(x: Saqlangan) { try { localStorage.setItem(KALIT, JSON.stringify(x)); } catch { /* xotira yopiq: sahifa ishlayveradi */ } } };

interface Qator { id: number; yol: string; v: number; t: number; s: number; d: number; x: number; y: number; bosh: number; faraz: string; urinish: number; }
interface Saqlangan { korildi: boolean; qatorlar: Qator[]; raqam: number; xulosa: string; mezon: boolean[]; javob: Record<string, string>; topshiriq: boolean; }
type Bosqich = 'reja' | 'yurish' | 'olchash' | 'yozildi';
const YOL_NOMI: Record<string, string> = { togri: 'To‘g‘ri chiziq', burchak: 'Burchakli yo‘l', qaytish: 'Borib qaytish', aylana: 'To‘liq aylana', yarim: 'Yarim aylana', ozim: 'O‘z yo‘lim' };
const BOSHLAR: { nom: string; O: Nuqta }[] = [{ nom: 'Gilam burchagida', O: [0, 0] }, { nom: 'Gilam o‘rtasida', O: [1, 0.6] }];
const FARAZ: [string, string][] = [['katta', 'yo‘l ko‘chish modulidan katta bo‘ladi'], ['teng', 'yo‘l ko‘chish moduliga teng bo‘ladi'], ['kichik', 'yo‘l ko‘chish modulidan kichik bo‘ladi']];
const SAVOL: { id: string; q: string; v: string[]; t: number; izoh: string }[] = [
  { id: 'x1', q: 'Yo‘l ko‘chish modulidan kichik bo‘la oladimi?', v: ['Ha, aylana bo‘ylab harakatda', 'Yo‘q, hech qachon', 'Ha, tezlik katta bo‘lsa'], t: 1, izoh: 'Grafikka qarang: birorta nuqta s = |Δr| chizig‘idan pastda yotmaydi.' },
  { id: 'x2', q: 'Qachon yo‘l va ko‘chish moduli teng chiqdi?', v: ['Aravacha bir yo‘nalishda to‘g‘ri chiziq bo‘ylab yurganda', 'Aravacha boshlang‘ich nuqtaga qaytganda', 'Sanoq boshi o‘zgartirilganda'], t: 0, izoh: 'Jadvalda s va |Δr| ustunlarini to‘g‘ri chiziq hamda qaytish qatorlarida solishtiring.' },
  { id: 'x3', q: 'Sanoq boshi boshqa joyga ko‘chirilsa, nima o‘zgaradi?', v: ['Bosib o‘tilgan yo‘l', 'Ko‘chish moduli', 'Faqat nuqtalarning koordinatalari'], t: 2, izoh: 'Bir xil yo‘lni ikki xil sanoq boshi bilan takrorlab, x va y ustunlarini s va |Δr| bilan solishtiring.' },
];
const MEZON = ['Farazim va o‘zgartirgan kattaligim aniq yozilgan', 'Har o‘lchovda son, birlik va aniqlik bor', 'Bog‘lanishni jadval yoki grafik bilan ko‘rsatdim', 'Farazimni baholadim va tajriba cheklovini yozdim'];

export async function boshla(ildiz: HTMLElement): Promise<void> {
  if (window.F7I) await window.F7I.ready;
  ildiz.innerHTML = '<div class="l11-tablar" role="tablist"></div><div class="l11-ish"><div class="l11-sahna"><div class="l11-chiz"></div><div class="l11-kam"></div><p class="l11-xabar" role="status" hidden></p><div class="l11-yozuv" aria-live="polite"></div></div><div class="l11-panel"></div></div><div class="l11-ost"></div>';
  const $ = <E extends HTMLElement>(s: string): E => ildiz.querySelector<E>(s)!;
  const tab = $('.l11-tablar'), sah = $('.l11-sahna'), chizJoy = $('.l11-chiz'), yozuv = $('.l11-yozuv'), kamJoy = $('.l11-kam'), xabar = $('.l11-xabar'), panel = $('.l11-panel'), ost = $('.l11-ost');
  const S: Saqlangan = { korildi: false, qatorlar: [], raqam: 1, xulosa: '', mezon: [false, false, false, false], javob: {}, topshiriq: false, ...xot.oqi() }; const saqla = () => xot.yoz(S);
  let rejim: 'tizim' | 'ozim' = 'tizim', K: Korinish;
  xabar.hidden = false; xabar.textContent = T('3D laboratoriya yuklanmoqda…');
  try { if (new URLSearchParams(location.search).get('korinish') === '2d') throw new Error('2D tanlangan'); if (!window.F9M) throw new Error('Model fayli yuklanmadi'); const { sahna3D } = await import('../scene/sahna3d.ts'); K = await sahna3D(chizJoy, window.F9M); xabar.hidden = true; }
  catch (e) { chizJoy.innerHTML = ''; K = sahna2D(chizJoy); xabar.textContent = T('3D ko‘rinish bu qurilmada ochilmadi. Tajribaning ustdan ko‘rinishi ishlayapti: hisob va asboblar o‘sha-o‘sha.'); console.warn('3D ochilmadi:', e); }

  // ---------- 1-rejim: tizim ko‘rsatadi ----------
  const N = { i: 0, p: 0, yur: false, kut: 0, ovoz: true, boshlandi: false, manba: null as Manba | null };
  const qadamQoy = (i: number, yur: boolean) => { N.i = Math.max(0, Math.min(QADAMLAR.length - 1, i)); N.p = 0; N.yur = yur; N.kut = 0; const q = QADAMLAR[N.i]; q.chiz(K, 0); K.kamera(q.kam); if (yur) gapir(); else jim(); if (N.i === QADAMLAR.length - 1 && !S.korildi) { S.korildi = true; saqla(); } hammasi(); };
  /** Qadam matni ovozda. Sahna keyingi qadamga faqat ovoz ham, harakat ham tugaganda o‘tadi. */
  let gapiryapti = false, ozimToxtatdim = false, ovozTili = '';
  const jim = () => { ozimToxtatdim = true; Ovoz.toxta(); ozimToxtatdim = false; gapiryapti = false; };
  const gapir = () => {
    jim(); N.manba = null; if (!N.ovoz) return; gapiryapti = true; const i = N.i; ovozTili = window.F7I?.lang ?? '';
    Ovoz.oyna('lab', [T(QADAMLAR[i].matn)], { bosh: (_, m) => { N.manba = m; if (rejim === 'tizim') yozuvQoy(); }, oxir: () => { if (N.i === i) gapiryapti = false; }, toxtadi: () => { gapiryapti = false; if (!ozimToxtatdim && N.yur && ovozTili === (window.F7I?.lang ?? '')) { N.yur = false; hammasi(); } } }, i);
  };
  const oqishVaqti = (s: string) => 2 + s.split(/\s+/).length / 2.6;
  function namoyishQadam(dt: number) { const q = QADAMLAR[N.i]; if (N.p < 1) { N.p = Math.min(1, N.p + dt / q.sek); q.chiz(K, N.p); if (q.kam === 'umumiy') K.yangila(); } N.kut += dt; const vaqt = oqishVaqti(T(q.matn)); if (N.p >= 1 && (N.ovoz ? !gapiryapti : N.kut >= vaqt)) { if (N.i < QADAMLAR.length - 1) qadamQoy(N.i + 1, true); else { N.yur = false; N.boshlandi = false; qoyBosh(); hammasi(); } } }
  /** Namoyishdan keyin laboratoriya boshlang‘ich holatga qaytadi: aravacha A nuqtada, asboblar yig‘ilgan. */
  const qoyBosh = () => { jim(); N.i = 0; N.p = 0; QADAMLAR[0].chiz(K, 0); K.oqlar([0, 0]); K.kamera('umumiy'); };

  // ---------- 2-rejim: o‘zim bajaraman ----------
  const O = { yol: 'burchak', ozim: [[0, 0]] as Nuqta[], v: .2, bosh: 0, faraz: '', b: 'reja' as Bosqich, t: 0, yur: false, ruletka: 0, tort: false, ks: '', kd: '', kx: '', ky: '', fb: '', urinish: 0, lupa: false };
  const nuqtalar = (): Nuqta[] => O.yol === 'ozim' ? O.ozim : YOLLAR.find(y => y.id === O.yol)!.nuqtalar;
  const oxirgi = (): Nuqta => { const p = nuqtalar(); return p[p.length - 1]; };
  function ozChiz() {
    const p = nuqtalar(), h = O.b === 'reja' ? { ...nuqtada(p, 0), s: 0, t: 0 } : holat(p, O.v, O.t), tugadi = O.b === 'olchash' || O.b === 'yozildi'; if (tugadi && (O.ruletka > 0 || O.b === 'yozildi')) K.aravacha(CHET, 0, h.s); else K.aravacha(h.r, h.burchak, h.s); K.sekund(h.t); K.reja(tugadi ? null : p); K.iz(h.s > 0 ? kes(p, h.s) : null); K.bosh(p[0]); K.oxir(tugadi ? oxirgi() : null); K.oqlar(BOSHLAR[O.bosh].O);
    const b = oxirgi(), f = Math.atan2(b[1] - p[0][1], b[0] - p[0][0]); K.ruletka(tugadi && O.ruletka > 0 ? p[0] : null, b, O.ruletka); K.strelka(O.b === 'yozildi' ? p[0] : null, b); K.lupa(tugadi && O.ruletka >= 1 && O.b === 'olchash' && masofa(p[0], b) > .001 ? b : null, f);
  }
  const yangiTajriba = () => { Object.assign(O, { b: 'reja', t: 0, yur: false, ruletka: 0, tort: false, ks: '', kd: '', kx: '', ky: '', fb: '', faraz: '', urinish: 0 }); K.kamera(O.yol === 'ozim' ? 'tepa' : 'umumiy'); ozChiz(); hammasi(); };
  function boshlaYur() { if (!O.faraz) { O.fb = 'Avval farazingizni tanlang.'; hammasi(); return; } if (nuqtalar().length < 2) { O.fb = 'Avval gilamda kamida ikkita nuqta belgilang.'; hammasi(); return; } O.fb = ''; O.b = 'yurish'; O.yur = true; K.kamera('umumiy'); hammasi(); }
  function yozish() {
    const p = nuqtalar(), Ob = BOSHLAR[O.bosh].O, xq = koordinata(oxirgi(), Ob), h = [['ks', 'Yo‘l s', oqish(uzunlik(p), .01), .011], ['kd', 'Ko‘chish moduli |Δr|', oqish(kochish(p[0], oxirgi()).modul, .001), .0051], ['kx', 'B nuqtaning x koordinatasi', xq[0], .0101], ['ky', 'B nuqtaning y koordinatasi', xq[1], .0101]] as [('ks' | 'kd' | 'kx' | 'ky'), string, number, number][];
    const x: string[] = [], q: number[] = []; const YOR: Record<string, string> = { ks: 'Hodometr ekranini yana o‘qing. «Ekran» tugmasi kamerani yaqinlashtiradi.', kd: 'Lupada B nishonining markazi qaysi chiziqda turganini o‘qing. Santimetrni metrga aylantirishni unutmang.', kx: 'Koordinatani tanlangan sanoq boshidan o‘lchang. Sanoq boshidan chapda bo‘lsa, x manfiy.', ky: 'Koordinatani tanlangan sanoq boshidan o‘lchang. Sanoq boshidan pastda bo‘lsa, y manfiy.' };
    for (const [k, n, v, e] of h) { const y = sonOqi(O[k]); if (y === null) { x.push(`<b>${T(n)}:</b> ${T('son yozing, masalan 1,25 yoki 125 cm.')}`); continue; } q.push(y); if (Math.abs(y - v) > e + 1e-9) x.push(`<b>${T(n)}:</b> ${T(YOR[k])}`); }
    O.urinish++; if (x.length) { O.fb = x.join('<br>'); hammasi(); ildiz.querySelector<HTMLElement>('.l11-fb')?.focus(); return; }
    S.qatorlar.push({ id: S.raqam++, yol: O.yol, v: O.v, t: holat(p, O.v, 1e9).t, s: q[0], d: q[1], x: q[2], y: q[3], bosh: O.bosh, faraz: O.faraz, urinish: O.urinish }); if (O.yol === 'ozim' && Math.abs(uzunlik(p) - 1.6) < 1e-6 && Math.abs(kochish(p[0], oxirgi()).modul - .8) < 1e-6) S.topshiriq = true;
    saqla(); O.b = 'yozildi'; O.fb = ''; ozChiz(); hammasi();
  }

  // ---------- Chizish ----------
  const tug = (a: string, s: string, cls = '', q = '') => `<button type="button" class="l11-t ${cls}" data-a="${a}" ${q}>${T(s)}</button>`;
  function tablar() { tab.innerHTML = `<button type="button" role="tab" aria-selected="${rejim === 'tizim'}" data-a="tizim"><b>1</b> ${T('Tizim ko‘rsatadi')}</button><button type="button" role="tab" aria-selected="${rejim === 'ozim'}" data-a="ozim" ${S.korildi ? '' : 'aria-disabled="true"'}><b>2</b> ${T('O‘zim bajaraman')}${S.korildi ? '' : ' 🔒'}</button><span class="l11-izoh">${S.korildi ? '' : T('Ikkinchi rejim namoyish oxirigacha ko‘rilgach ochiladi.')}</span>`; }
  function kameralar() { const k: [KameraNomi, string][] = [['umumiy', 'Umumiy'], ['tepa', 'Tepadan'], ['ekran', 'Ekran']]; kamJoy.innerHTML = (K.tur === '3d' ? k.map(([a, s]) => tug('kam', s, 'kichik', `data-k="${a}"`)).join('') : '') + `<button type="button" class="l11-t kichik" data-a="toliq" aria-label="${T('To‘liq ekran')}" title="${T('To‘liq ekran')}">⛶</button>`; }
  function yozuvQoy() { const q = QADAMLAR[N.i], b = N.ovoz && N.manba && N.manba !== 'yozuv' ? ` <small>(${T(N.manba === 'qurilma' ? 'qurilma ovozi' : 'ovozsiz, faqat matn')})</small>` : ''; yozuv.hidden = !N.boshlandi; yozuv.innerHTML = `<b>${T(q.sarlavha)}</b><span>${T(q.matn)}${b}</span>`; }
  function panelTizim() {
    yozuvQoy();
    panel.innerHTML = `<h3>${T('Avval diqqat bilan kuzating')}</h3><p>${T('Tizim tajribani boshidan oxirigacha o‘zi bajaradi va har qadamni tushuntiradi. Istalgan joyda to‘xtatib, orqaga qaytishingiz mumkin.')}</p>`
      + `<div class="l11-qator">${N.boshlandi ? tug('oldin', '← Oldingi', '', N.i ? '' : 'disabled') + tug('pauza', N.yur ? '❚❚ Pauza' : '▶ Davom', 'asosiy') + tug('keyin', 'Keyingi →', '', N.i < QADAMLAR.length - 1 ? '' : 'disabled') + tug('toxta', '■ To‘xtatish') : tug('nboshla', '▶ Namoyishni boshlash', 'asosiy')}</div><label class="l11-tek"><input type="checkbox" data-a="ovoz" ${N.ovoz ? 'checked' : ''}> ${T('Matnni ovoz bilan o‘qish')}</label>`
      + `<ol class="l11-qadam">${QADAMLAR.map((x, i) => `<li><button type="button" data-a="qadam" data-i="${i}" ${i === N.i && N.boshlandi ? 'aria-current="step"' : ''} ${i <= N.i || S.korildi ? '' : 'disabled'}>${T(x.sarlavha)}</button></li>`).join('')}</ol>` + (S.korildi ? `<div class="l11-qator">${tug('ozim', 'O‘zim bajaraman →', 'asosiy')}</div>` : '');
  }
  const kirit = (k: 'ks' | 'kd' | 'kx' | 'ky', s: string) => `<label>${T(s)}<input type="text" inputmode="decimal" autocomplete="off" data-kir="${k}" value="${O[k].replace(/["<&]/g, '')}" ${O.b === 'yozildi' ? 'disabled' : ''}></label>`;
  function panelOzim() {
    yozuv.hidden = true; const r = O.b === 'reja', p = nuqtalar(), u = BIR(), nolku = masofa(p[0], oxirgi()) < .001 && p.length > 1;
    const bos = ['Reja', 'Harakat', 'O‘lchash', 'Natija'], bi = { reja: 0, yurish: 1, olchash: 2, yozildi: 3 }[O.b]; let h = `<ol class="l11-bosqich">${bos.map((x, i) => `<li ${i === bi ? 'aria-current="step"' : ''} class="${i < bi ? 'bor' : ''}">${T(x)}</li>`).join('')}</ol>`;
    if (r) h += `<fieldset><legend>${T('1. Yo‘lni tanlang')}</legend><div class="l11-yollar">${Object.entries(YOL_NOMI).map(([k, s]) => `<label><input type="radio" name="l11yol" value="${k}" ${O.yol === k ? 'checked' : ''}><span>${T(s)}</span></label>`).join('')}</div>${O.yol === 'ozim' ? `<p class="l11-kich">${T('Gilamni bosing: har bosish 10 cm katak tuguniga yangi nuqta qo‘yadi. Topshiriq: yo‘l 1,60 m, ko‘chish moduli 0,80 m bo‘lsin.')}</p><div class="l11-qator"><span class="l11-kich">${T('Nuqtalar soni:')} ${O.ozim.length}</span>${tug('qaytar', 'Oxirgisini o‘chirish', 'kichik', O.ozim.length > 1 ? '' : 'disabled')}</div><div class="l11-nuq">${(['x', 'y'] as const).map(a => `<label>${a}, ${u.m}<input type="number" min="0" max="${a === 'x' ? 2 : 1.2}" step="0.1" data-nuq="${a}" value="0"></label>`).join('')}${tug('qosh', 'Nuqta qo‘shish', 'kichik')}</div>` : ''}</fieldset>`
      + `<fieldset><legend>${T('2. Sharoit')}</legend><label class="l11-sur">${T('Tezlik')}: <output>${son(O.v)} ${u.v}</output><input type="range" min="0.05" max="0.5" step="0.05" value="${O.v}" data-v></label><label>${T('Sanoq boshi')}<select data-bosh>${BOSHLAR.map((b, i) => `<option value="${i}" ${i === O.bosh ? 'selected' : ''}>${T(b.nom)}</option>`).join('')}</select></label></fieldset>`
      + `<fieldset><legend>${T('3. Farazim')}</legend><p class="l11-kich">${T('Shu harakatda…')}</p>${FARAZ.map(([k, s]) => `<label class="l11-tek"><input type="radio" name="l11faraz" value="${k}" ${O.faraz === k ? 'checked' : ''}> ${T(s)}</label>`).join('')}</fieldset><div class="l11-qator">${tug('yur', '▶ Aravachani yurgizish', 'asosiy')}</div>`;
    if (O.b === 'yurish') h += `<p>${T('Aravacha yurmoqda. Hodometr va soatni kuzating, kerak bo‘lsa to‘xtatib qarang.')}</p><div class="l11-qator">${tug('opauza', O.yur ? '❚❚ Pauza' : '▶ Davom', 'asosiy')}${tug('yangi', '↺ Qayta boshlash')}</div>`;
    if (O.b === 'olchash') h += `<p>${O.ruletka ? nolku ? T('A va B nuqtalar ustma-ust tushdi, tasmani tortishga joy yo‘q. Bu holda ko‘chish moduli qancha?') : T('Lupada qizil nishon markazi turgan chiziqni o‘qing. Tasmadagi sonlar santimetrda.') : T('Aravacha to‘xtadi. Yo‘lni hodometrdan o‘qing, ko‘chish modulini ruletka bilan o‘lchang.')}</p><div class="l11-qator">${tug('kam', 'Hodometrni ko‘rish', '', 'data-k="ekran"')}${tug('tort', 'Ruletkani A dan B ga tortish', O.ruletka ? '' : 'asosiy', O.ruletka ? 'disabled' : '')}</div>`;
    if (O.b === 'olchash' || O.b === 'yozildi') h += `<div class="l11-kir">${kirit('ks', `Yo‘l s, m`)}${kirit('kd', 'Ko‘chish moduli |Δr|, m')}${kirit('kx', 'B nuqta: x, m')}${kirit('ky', 'B nuqta: y, m')}</div>`;
    if (O.b === 'olchash') h += `<div class="l11-qator">${tug('yoz', 'Tekshirish va jadvalga yozish', 'asosiy')}${tug('yangi', '↺ Qayta boshlash')}</div>`;
    if (O.b === 'yozildi') { const q = S.qatorlar[S.qatorlar.length - 1], f = Math.abs(q.s - q.d) < .006 ? 'teng' : q.s > q.d ? 'katta' : 'kichik'; h += `<div class="l11-fb ok" role="status"><b>${T('O‘lchov jadvalga yozildi.')}</b> ${f === q.faraz ? T('Farazingiz tasdiqlandi.') : T('Farazingiz tasdiqlanmadi. Sababini xulosada tushuntiring.')}${O.yol === 'ozim' && S.topshiriq ? ' ' + T('Topshiriq bajarildi: yo‘l 1,60 m, ko‘chish moduli 0,80 m.') : ''}</div><div class="l11-qator">${tug('yangi', 'Yangi tajriba', 'asosiy')}</div>`; }
    if (O.fb) h += `<div class="l11-fb" role="alert" tabindex="-1">${O.fb.startsWith('<') ? O.fb : T(O.fb)}</div>`; panel.innerHTML = h;
  }
  function grafik(): string {
    const W = 420, H = 300, a = 52, b = 40, M = 2.6, X = (v: number) => a + v / M * (W - a - 14), Yy = (v: number) => H - b - v / M * (H - b - 14), u = BIR(); let g = '';
    for (let i = 0; i <= 5; i++) { const v = i * .5; g += `<path d="M${X(v)} ${Yy(0)}V14M${X(0)} ${Yy(v)}H${W - 14}" class="tor"/><text x="${X(v)}" y="${H - b + 17}" text-anchor="middle">${son(v, 1)}</text><text x="${a - 7}" y="${Yy(v) + 4}" text-anchor="end">${son(v, 1)}</text>`; }
    const s = S.qatorlar.map(q => `<g class="nuq"><circle cx="${X(Math.min(M, q.d))}" cy="${Yy(Math.min(M, q.s))}" r="6"/><text x="${X(Math.min(M, q.d)) + 9}" y="${Yy(Math.min(M, q.s)) - 7}">${q.id}</text></g>`).join('');
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${T('Yo‘lning ko‘chish moduliga bog‘liqligi grafigi. Sonlar jadvalda berilgan.')}">${g}<path d="M${X(0)} ${Yy(0)}L${X(2.5)} ${Yy(2.5)}" class="chegara"/><text x="${X(1.62)}" y="${Yy(1.38)}" class="ch">s = |Δr|</text>${s}<text x="${(W + a) / 2}" y="${H - 5}" text-anchor="middle" class="oq">|Δr|, ${u.m}</text><text x="14" y="${H / 2 - 12}" text-anchor="middle" transform="rotate(-90 14 ${H / 2 - 12})" class="oq">s, ${u.m}</text></svg>`;
  }
  function ball(): [number, string][] {
    const q = S.qatorlar, tur = new Set(q.map(x => x.yol)).size, bir = q.filter(x => x.urinish === 1).length, sav = SAVOL.filter(x => S.javob[x.id] === String(x.t)).length, m = S.mezon.filter(Boolean).length, uz = S.xulosa.trim().split(/\s+/).filter(Boolean).length;
    return [[q.length ? tur >= 3 ? 2 : 1 : 0, 'Kamida uch xil yo‘lni tanlab, har biriga faraz yozing.'], [q.length ? bir * 2 >= q.length ? 2 : 1 : 0, 'Ko‘rsatkichni birinchi urinishda to‘g‘ri o‘qishga harakat qiling: lupani va hodometrni ikki marta tekshiring.'], [sav === 3 ? 2 : sav ? 1 : 0, 'Uchala savolga jadval yoki grafikdan dalil topib javob bering.'], [uz >= 15 && m === 4 ? 2 : uz >= 5 ? 1 : 0, 'Xulosani kamida ikki gapda yozing va to‘rt mezon bilan tekshiring.']];
  }
  function ostki() {
    ost.hidden = rejim === 'tizim'; if (ost.hidden) return; const u = BIR(), tur = new Set(S.qatorlar.map(x => x.yol)).size, MZ = ['Faraz va reja', 'O‘lchash', 'Tahlil', 'Xulosa'];
    ost.innerHTML = `<h3>${T('O‘lchov jadvali')}</h3><div class="tw" tabindex="0" role="group" aria-label="${T('Jadval')}"><table class="t l11-jad"><thead><tr><th>№</th><th>${T('Yo‘l shakli')}</th><th>v, ${u.v}</th><th>t, ${u.s}</th><th>s, ${u.m}</th><th>|Δr|, ${u.m}</th><th>${T('Sanoq boshi')}</th><th>x<sub>B</sub>, ${u.m}</th><th>y<sub>B</sub>, ${u.m}</th></tr></thead><tbody>${S.qatorlar.map(q => `<tr><td>${q.id}</td><td>${T(YOL_NOMI[q.yol])}</td><td>${son(q.v)}</td><td>${son(q.t, 1)}</td><td>${son(q.s)}</td><td>${son(q.d, 3)}</td><td>${T(BOSHLAR[q.bosh].nom)}</td><td>${son(q.x)}</td><td>${son(q.y)}</td></tr>`).join('') || `<tr><td colspan="9">${T('Hali o‘lchov yo‘q. Kamida uch xil yo‘lni sinang.')}</td></tr>`}</tbody></table></div><p class="l11-kich">${T('v va t qiymatlarini tizim yozadi, qolganini siz o‘qigansiz. Model ideal: takror o‘lchovda bir xil natija chiqadi. Haqiqiy tajribada natijalar biroz farq qiladi.')}</p>`
      + `<div class="l11-qator">${tug('csv', 'CSV faylga saqlash', '', S.qatorlar.length ? '' : 'disabled')}${tug('ochir', 'Oxirgi qatorni o‘chirish', '', S.qatorlar.length ? '' : 'disabled')}</div>`
      + `<div class="l11-ikki"><div><h3>${T('Grafik')}</h3>${grafik()}<p class="l11-kich">${T('Nuqta yonidagi son jadval qatorining raqami.')}</p></div><div><h3>${T('Xulosa chiqaring')}</h3>${tur < 3 ? `<p>${T('Xulosa savollari uch xil yo‘l o‘lchangach ochiladi. Hozircha:')} ${tur}/3</p>` : SAVOL.map(q => { const j = S.javob[q.id]; return `<fieldset><legend>${T(q.q)}</legend>${q.v.map((x, i) => `<label class="l11-tek"><input type="radio" name="${q.id}" data-sav="${q.id}" value="${i}" ${j === String(i) ? 'checked' : ''}> ${T(x)}</label>`).join('')}${j ? `<div class="l11-fb ${j === String(q.t) ? 'ok' : ''}" role="status">${j === String(q.t) ? T('To‘g‘ri.') : T('Dalilga qarang.')} ${T(q.izoh)}</div>` : ''}</fieldset>`; }).join('') + `<label>${T('Xulosam: farazim, dalilim va tajribaning cheklovi')}<textarea rows="4" data-xul>${S.xulosa.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</textarea></label><fieldset><legend>${T('O‘zimni tekshiraman')}</legend>${MEZON.map((x, i) => `<label class="l11-tek"><input type="checkbox" data-mez="${i}" ${S.mezon[i] ? 'checked' : ''}> ${T(x)}</label>`).join('')}</fieldset>`}</div></div>`
      + `<h3>${T('Tadqiqot bahosi')}</h3><div class="l11-ball"></div>`; ballar(MZ);
  }
  function ballar(MZ = ['Faraz va reja', 'O‘lchash', 'Tahlil', 'Xulosa']) { const j = ost.querySelector<HTMLElement>('.l11-ball'); if (!j) return; const b = ball(), jami = b.reduce((a, x) => a + x[0], 0); j.innerHTML = `<p><b>${jami}/8</b> ${T('ball. Bu dastlabki baho: yozma xulosani o‘qituvchi tekshiradi.')}</p><ul>${b.map(([n, y], i) => `<li><b>${T(MZ[i])}: ${n}/2.</b> ${n < 2 ? T(y) : '✓'}</li>`).join('')}</ul>`; }
  function hammasi() { const f = document.activeElement as HTMLElement | null, a = f && ildiz.contains(f) ? f.dataset.a : undefined; tablar(); kameralar(); if (rejim === 'tizim') panelTizim(); else panelOzim(); ostki(); if (a && !ildiz.contains(document.activeElement)) (ildiz.querySelector<HTMLElement>(`[data-a="${a}"]:not([disabled])`) ?? ildiz.querySelector<HTMLElement>('.l11-panel [data-a]:not([disabled])'))?.focus({ preventScroll: true }); }
  function rejimQoy(r: typeof rejim) { if (r === rejim) return; if (r === 'ozim' && !S.korildi) { xabar.hidden = false; xabar.textContent = T('Avval namoyishni oxirigacha ko‘ring: shunda jihozlar bilan qanday ishlashni bilib olasiz.'); setTimeout(() => { xabar.hidden = true; }, 5000); return; } jim(); N.yur = false; N.boshlandi = false; rejim = r; if (r === 'ozim') yangiTajriba(); else qoyBosh(); hammasi(); }

  const csv = () => { const q = (x: string | number) => `"${String(x).replace(/"/g, '""')}"`, bosh = ['№', T('Yo‘l shakli'), 'v, m/s', 't, s', 's, m', '|Δr|, m', T('Sanoq boshi'), 'xB, m', 'yB, m']; const m = '\ufeff' + [bosh, ...S.qatorlar.map(r => [r.id, T(YOL_NOMI[r.yol]), son(r.v), son(r.t, 1), son(r.s), son(r.d, 3), T(BOSHLAR[r.bosh].nom), son(r.x), son(r.y)])].map(r => r.map(q).join(';')).join('\r\n'); const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([m], { type: 'text/csv;charset=utf-8' })); a.download = 'laboratoriya-1-1.csv'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); void navigator.clipboard?.writeText(m).then(() => { xabar.hidden = false; xabar.textContent = T('Jadval nusxasi xotiraga ham olindi. Fayl yuklanmasa, uni Excelga joylang.'); setTimeout(() => { xabar.hidden = true; }, 6000); }, () => undefined); };
  const toliq = () => { if (document.fullscreenElement) { void document.exitFullscreen(); return; } if (ildiz.classList.contains('l11-keng')) { ildiz.classList.remove('l11-keng'); return; } const f = ildiz.requestFullscreen?.bind(ildiz); if (f) f().catch(() => ildiz.classList.add('l11-keng')); else ildiz.classList.add('l11-keng'); };
  const nuqtaQosh = (r: Nuqta) => { const q: Nuqta = [Math.round(Math.max(MAYDON.x0, Math.min(MAYDON.x1, r[0])) * 10) / 10, Math.round(Math.max(MAYDON.y0, Math.min(MAYDON.y1, r[1])) * 10) / 10], o = O.ozim[O.ozim.length - 1]; if (O.ozim.length >= 12 || (o && masofa(o, q) < .05)) return; O.ozim = [...O.ozim, q]; O.fb = ''; ozChiz(); hammasi(); };
  K.bosildi = r => { if (rejim === 'ozim' && O.yol === 'ozim' && O.b === 'reja') nuqtaQosh(r); };
  ildiz.addEventListener('click', e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-a]'); if (!b || b.hasAttribute('disabled')) return; const a = b.dataset.a!;
    if (a === 'tizim' || a === 'ozim') rejimQoy(a); else if (a === 'nboshla') { N.boshlandi = true; qadamQoy(0, true); sah.scrollIntoView({ block: 'nearest' }); } else if (a === 'oldin') qadamQoy(N.i - 1, N.yur); else if (a === 'keyin') qadamQoy(N.i + 1, N.yur); else if (a === 'qadam') { N.boshlandi = true; qadamQoy(Number(b.dataset.i), true); }
    else if (a === 'pauza') { N.yur = !N.yur; if (N.yur) { if (gapiryapti) Ovoz.pauza(false); else if (!N.kut) gapir(); } else if (gapiryapti) Ovoz.pauza(true); hammasi(); }
    else if (a === 'toxta') { N.yur = false; N.boshlandi = false; qoyBosh(); hammasi(); }
    else if (a === 'kam') K.kamera(b.dataset.k as KameraNomi); else if (a === 'toliq') toliq(); else if (a === 'yur') boshlaYur(); else if (a === 'opauza') { O.yur = !O.yur; hammasi(); } else if (a === 'yangi') yangiTajriba(); else if (a === 'tort') { O.ruletka = .02; O.tort = true; K.kamera('umumiy'); hammasi(); } else if (a === 'yoz') yozish();
    else if (a === 'qaytar') { O.ozim = O.ozim.slice(0, -1); ozChiz(); hammasi(); } else if (a === 'qosh') { const v = (k: string) => Number(panel.querySelector<HTMLInputElement>(`[data-nuq="${k}"]`)?.value ?? 0); nuqtaQosh([v('x'), v('y')]); } else if (a === 'csv') csv(); else if (a === 'ochir') { S.qatorlar.pop(); saqla(); ostki(); }
  });
  ildiz.addEventListener('input', e => { const t = e.target as HTMLInputElement; if (t.dataset.kir) O[t.dataset.kir as 'ks'] = t.value; else if ('v' in t.dataset) { O.v = Number(t.value); const o = t.parentElement!.querySelector('output'); if (o) o.textContent = `${son(O.v)} ${BIR().v}`; } else if ('xul' in t.dataset) { S.xulosa = t.value; saqla(); ballar(); } });
  ildiz.addEventListener('change', e => { const t = e.target as HTMLInputElement; if (t.name === 'l11yol') { O.yol = t.value; O.fb = ''; K.kamera(O.yol === 'ozim' ? 'tepa' : 'umumiy'); ozChiz(); hammasi(); ildiz.querySelector<HTMLElement>(`[name=l11yol][value=${t.value}]`)?.focus(); } else if (t.name === 'l11faraz') { O.faraz = t.value; O.fb = ''; } else if ('bosh' in t.dataset) { O.bosh = Number(t.value); ozChiz(); } else if (t.dataset.a === 'ovoz') { N.ovoz = t.checked; if (!N.ovoz) jim(); else if (N.yur) gapir(); } else if (t.dataset.sav) { S.javob[t.dataset.sav] = t.value; saqla(); ostki(); ildiz.querySelector<HTMLElement>(`[data-sav=${t.dataset.sav}][value="${t.value}"]`)?.focus(); } else if (t.dataset.mez) { S.mezon[Number(t.dataset.mez)] = t.checked; saqla(); ballar(); } });
  ildiz.addEventListener('keydown', e => { if (e.key === 'Escape') ildiz.classList.remove('l11-keng'); if (e.key === 'Enter' && (e.target as HTMLElement).dataset.kir) yozish(); });
  addEventListener('f7:lang', () => { if (N.boshlandi && rejim === 'tizim') { N.p = 0; N.kut = 0; if (N.yur) gapir(); else jim(); } if (K.tur === '2d') xabar.textContent = T('3D ko‘rinish bu qurilmada ochilmadi. Tajribaning ustdan ko‘rinishi ishlayapti: hisob va asboblar o‘sha-o‘sha.'); hammasi(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && (N.yur || O.yur)) { if (N.yur) { N.yur = false; jim(); } O.yur = false; hammasi(); } });

  // Yagona vaqt sikli: fizik holat faqat tajriba vaqtiga bog‘liq
  let old = 0; const qadam = (dt: number) => {
    if (rejim === 'tizim') { if (N.yur) namoyishQadam(dt); return; }
    if (O.b === 'yurish' && O.yur) { O.t += dt; const h = holat(nuqtalar(), O.v, O.t); if (h.tugadi) { O.t = h.t; O.b = 'olchash'; O.yur = false; ozChiz(); hammasi(); } else ozChiz(); }
    if (O.tort) { O.ruletka = Math.min(1, O.ruletka + dt / 1.8); if (O.ruletka >= 1) { O.tort = false; hammasi(); } ozChiz(); }
  };
  const sikl = (t: number) => { requestAnimationFrame(sikl); const dt = Math.min(.1, (t - old) / 1000); old = t; if (old && dt > 0) qadam(dt); }; requestAnimationFrame(t => { old = t; requestAnimationFrame(sikl); });
  window.F9LAB = { K, O, N, S, qadam, qadamQoy, ozChiz, get rejim() { return rejim; } }; // avtomatik sinovlar uchun
  QADAMLAR[0].chiz(K, 0); K.oqlar([0, 0]); K.kamera('umumiy', true); hammasi(); ildiz.dataset.tayyor = K.tur;
}
