/* Fizika 9 (7-Fizika asosida) — umumiy til va ovoz moduli (barcha sahifalar va 3D model oynalari uchun bitta).
   1) Til: UZ / RU / EN. Sahifa matni js/til/<guruh>.<til>.js dan, skript matnlari js/til/ui.<til>.js dan olinadi.
      Til almashganda sahifa qayta yuklanmaydi: javoblar, kiritilgan matnlar va o'qilayotgan joy saqlanadi.
      Til localStorage («f7-lang») da va ?lang=ru havolasida saqlanadi; 3D oynalarga postMessage bilan uzatiladi.
   2) Ovoz: o'sha tildagi qurilma ovozi (speechSynthesis), u bo'lmasa — tushunarli xabar. Boshqa til ovozi bilan o'qilmaydi.
   3) Pleyer: Tinglash / Слушать / Listen — play, pauza, to'xtatish, oldingi/keyingi xatboshi, tezlik 0,75–1,5×,
      vaqt, o'qilayotgan xatboshi ajratiladi, bosilgan xatboshidan boshlanadi. Bir vaqtda faqat bitta ovoz. */
(() => {
  'use strict';
  const D = document, H = D.documentElement, W = window;
  const $ = (s, r = D) => r.querySelector(s), $$ = (s, r = D) => [...r.querySelectorAll(s)];
  const LANGS = ['uz', 'ru', 'en'], HTML_LANG = { uz: 'uz-Latn', ru: 'ru', en: 'en' }, BCP = { uz: 'uz', ru: 'ru', en: 'en' };
  const PAGE = (location.pathname.split('/').pop() || 'index.html').replace(/\.html?$/i, '') || 'index';
  const DGROUP = (m => (m ? (m[1] === '1-1' ? 'bob1' : 'm' + m[1]) : 'umumiy'))(PAGE.match(/^(?:mavzu|mashq|masala)-(\d-\d+)$/)); // gen/tarjima.py: guruh()
  const VER = (($('script[src*="js/f7.js"]') || {}).src || '').match(/v=(\w+)/)?.[1] || '';
  const q = u => u + (VER ? '?v=' + VER : '');
  const store = { get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } } };
  const reduced = () => W.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  let LANG = LANGS.includes(H.dataset.lang) ? H.dataset.lang : 'uz';
  const AL = W.YAF_ALIF || { toNew: s => s, toOld: s => s };

  // Yozuv: yangi (ö, ğ, ş, ç) yoki amaldagi (o‘, g‘, sh, ch) harflar. Faqat o‘zbekcha matnga ta’sir qiladi; formula, birlik va kod o‘zgarmaydi
  const eski = () => H.classList.contains('alif-old');
  const uzb = s => (eski() ? AL.toOld(s) : AL.toNew(s));
  const matnUz = s => (eski() ? String(s).replace(/(<[^>]*>|\\\(.*?\\\)|\$\$.*?\$\$)|[^<\\$]+|./gs, (m, k) => (k ? m : AL.toOld(m))) : s);
  const fnv = s => { let h = 0x811c9dc5; for (const b of new TextEncoder().encode(s)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
  const jcache = {};
  const getJSON = u => jcache[u] || (jcache[u] = Promise.resolve(null)); // MP3 ovoz fayllari yo‘q: har doim qurilma ovozi
  // Lug‘atlar <script> bilan yuklanadi: file:// dan ochilganda ham ishlaydi
  const loadDict = n => jcache['d:' + n] || (jcache['d:' + n] = new Promise(res => {
    const e = D.createElement('script'); e.src = q(`js/til/${n}.js`); e.onload = () => res((W.F9D || {})[n] || null); e.onerror = () => res(null); D.head.appendChild(e);
  }));

  /* ================= Skript matnlari (ui) ================= */
  // Sonlar: «7,3», «10 000», «−2» → {#}; matnli o'rinlar: {*}. Tarjimada {1}, {2}… — tartib raqami bilan.
  const NUM = /[-−]?\d{1,3}(?:[  ]\d{3})+(?:[.,]\d+)?|[-−]?\d+(?:[.,]\d+)?/g;
  let UI = { exact: new Map(), pats: [] };
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function compile(uz, tr) {
    const parts = uz.split(/(\{#\}|\{\*\})/);
    const re = new RegExp('^' + parts.map(p => (p === '{#}' ? '(' + NUM.source + ')' : p === '{*}' ? '([\\s\\S]+?)' : esc(p))).join('') + '$');
    return { re, tr, kinds: parts.filter(p => p === '{#}' || p === '{*}') };
  }
  function numFmt(s, lang = LANG) {
    s = String(s);
    return lang === 'en' ? s.replace(/(\d),(\d)/g, '$1.$2') : s.replace(/(\d)\.(\d)/g, '$1,$2');
  }
  function fill(tr, caps, kinds) {
    let i = 0;
    const val = (n) => { const c = caps[n], k = kinds[n]; return c == null ? '' : k === '{#}' ? numFmt(c) : t(c); };
    return tr.replace(/\{(\d+)\}|\{#\}|\{\*\}/g, (m, n) => val(n ? +n - 1 : i++));
  }
  const MISSING = new Set();
  let DONE = new Set(); // shu tildagi tayyor matnlar: qayta tarjima qilinmaydi, «yetishmaydi» deb sanalmaydi
  // Faqat belgi, son va birlikdan iborat matn: ruscha birliklar kirillda, inglizchada o‘nli nuqta
  const RUB = { kPa: 'кПа', MPa: 'МПа', GPa: 'ГПа', Pa: 'Па', kJ: 'кДж', MJ: 'МДж', J: 'Дж', kW: 'кВт', W: 'Вт', kN: 'кН', mN: 'мН', N: 'Н', K: 'К', mol: 'моль', kg: 'кг', mg: 'мг', g: 'г', km: 'км', cm: 'см', mm: 'мм', nm: 'нм', 'µm': 'мкм', m: 'м', ml: 'мл', l: 'л', 'µs': 'мкс', s: 'с', h: 'ч', min: 'мин', dptr: 'дптр', rad: 'рад' };
  const TK = Object.keys(RUB).sort((a, b) => b.length - a.length).join('|'), IFODA = `\\(?(?:${TK})(?:[²³⁻¹]*[·/]\\(?(?:${TK}))*[²³⁻¹]*\\)?`;
  const YAKKA = new RegExp(`^(?:1/)?${IFODA}$`), ICHIDA = new RegExp(`((?:\\d|[⁰¹²³⁴⁵⁶⁷⁸⁹])\\s?|, )(${IFODA})(?![\\p{L}₀-₉])`, 'gu'), TKR = new RegExp(`(?<![\\p{L}])(?:${TK})(?![\\p{L}])`, 'gu');
  function olchov(s) {
    if (/^[A-Zghms]$/.test(s)) return s; // yakka harf – kattalik belgisi; birlik bo‘lsa, F7I.unit() chaqiriladi
    if (/\p{L}{4,}/u.test(s.replace(/const|dptr/g, ''))) return null;
    if (LANG === 'en') return /\d,\d/.test(s) ? numFmt(s) : s;
    const o = u => u.replace(TKR, x => RUB[x]);
    return YAKKA.test(s) ? o(s) : s.replace(ICHIDA, (m, a, u) => a + o(u));
  }
  function t(s) {
    s = String(s ?? '');
    if (LANG === 'uz' || !s.trim()) return uzb(s);
    const ex = UI.exact.get(s); if (ex != null) return ex;
    const nums = []; const s2 = s.replace(NUM, m => { nums.push(m); return '{#}'; });
    if (nums.length) { const e2 = UI.exact.get(s2); if (e2 != null) { let i = 0; return e2.replace(/\{(\d+)\}|\{#\}/g, (m, n) => numFmt(nums[n ? +n - 1 : i++])); } }
    for (const p of UI.pats) { const m = s.match(p.re); if (m) return fill(p.tr, m.slice(1), p.kinds); }
    const b = olchov(s); if (b !== null && !/ ta\b|[‘’]|\bOy\b/.test(s)) return b;
    if (!DONE.has(s.trim()) && /[^\W\d_]{3,}/.test(s.replace(/<[^>]+>/g, ''))) MISSING.add(s);
    return s; // tarjima qilingan matn ham shu yerdan o‘tadi: unga yozuv qoidasi qo‘llanmaydi
  }
  async function loadUI(lang) {
    if (lang === 'uz') { UI = { exact: new Map(), pats: [] }; return; }
    const tr = await loadDict('ui.' + lang), ex = new Map(), pats = [];
    (tr || []).forEach(([uz, v]) => { if (/\{\*\}/.test(uz)) pats.push(compile(uz, v)); else ex.set(uz, v); });
    UI = { exact: ex, pats };
    ex.forEach(v => DONE.add(v.trim()));
    MISSING.clear(); // lug‘at yuklanguncha chaqirilganlar hisobga olinmaydi
  }

  /* ================= Sahifa matni ================= */
  const ORIG = new Map(), ORIGA = new Map();
  function capture(root = D) {
    $$('[data-i]', root).forEach(el => { if (!ORIG.has(el)) ORIG.set(el, el.tagName === 'TITLE' ? el.textContent : el.innerHTML); });
    $$('[data-ia]', root).forEach(el => {
      if (ORIGA.has(el)) return;
      const o = {}; el.dataset.ia.split(' ').forEach(p => { const [a] = p.split(':'); o[a] = el.getAttribute(a); }); ORIGA.set(el, o);
    });
  }
  const MATH = { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false };
  function renderMath(el) { if (W.renderMathInElement && /\\\(|\$\$/.test(el.innerHTML)) try { renderMathInElement(el, MATH); } catch (e) { } }
  const uzb2 = s => (eski() ? AL.toOld(s) : s);
  let PDICT = {}, coverage = 1;
  function applyPage(dict) {
    let n = 0, hit = 0;
    ORIG.forEach((uz, el) => {
      const k = el.dataset.i; n++;
      let v = LANG === 'uz' ? matnUz(uz) : dict[k];
      if (v == null) v = matnUz(uz); else hit++;
      if (LANG !== 'uz' && dict[k] == null) el.lang = 'uz-Latn'; else el.removeAttribute('lang'); // WCAG 3.1.2: tarjimasiz bo‘lak tili
      if (el.tagName === 'TITLE') { if (el.textContent !== v) el.textContent = v; return; }
      if (el._f7 === v || (el._f7 === undefined && v === uz)) return;
      el.innerHTML = v; el._f7 = v; renderMath(el);
    });
    ORIGA.forEach((o, el) => el.dataset.ia.split(' ').forEach(p => {
      const [a, k] = p.split(':'); const v = LANG === 'uz' ? uzb2(o[a]) : (dict[k] ?? uzb2(o[a]));
      if (el.getAttribute(a) !== v) el.setAttribute(a, v);
    }));
    coverage = n ? hit / n : 1; sigdir();
  }
  // Rasm ichidagi yozuv (ko‘pincha uzunroq tarjima) sig‘masa: chetdan chiqqan yoki qo‘shnisiga tegib qolgan yozuv biroz kichraytiriladi
  function sigdir() {
    $$('main svg').forEach(s => {
      const T = $$('text', s); if (!T.some(t => t.dataset.i || t.querySelector('[data-i]'))) return;
      T.forEach(t => { t.style.fontSize = ''; });
      const B = s.getBoundingClientRect(), pd = parseFloat(getComputedStyle(s).paddingLeft) || 0, S = { left: B.left + pd, right: B.right - pd }; if (B.width < 80) return;
      for (let q = 0; q < 7; q++) {
        const R = T.map(t => t.getBoundingClientRect()), X = new Set();
        R.forEach((a, i) => {
          if (!a.width) return; if (a.left < S.left || a.right > S.right) X.add(i);
          for (let j = i + 1; j < R.length; j++) { const c = R[j]; if (Math.min(a.right, c.right) - Math.max(a.left, c.left) > 2 && Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top) > 5) { X.add(i); X.add(j); } }
        });
        if (!X.size) break; X.forEach(i => { T[i].style.fontSize = parseFloat(getComputedStyle(T[i]).fontSize) * .93 + 'px'; });
      }
    });
  }
  D.addEventListener('toggle', sigdir, true); if (D.fonts) { D.fonts.ready.then(sigdir); D.fonts.addEventListener('loadingdone', sigdir); } // kirill harflari shrifti keyinroq yuklanadi
  function notice() {
    let b = $('.f7-notice');
    const need = LANG !== 'uz' && coverage < 0.95 && $('main');
    if (!need) { if (b) b.hidden = true; return; }
    if (!b) { b = D.createElement('div'); b.className = 'f7-notice'; b.setAttribute('role', 'status'); $('main').prepend(b); }
    b.hidden = false;
    b.textContent = t('Bu sahifa hali to‘liq tarjima qilinmagan: tarjima qilinmagan qismlar o‘zbekcha ko‘rsatiladi.');
  }

  /* ================= Tilni almashtirish ================= */
  function setButtons() {
    $$('.lang-switch button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === LANG)));
  }
  async function setLang(lang, opts = {}) {
    if (!LANGS.includes(lang)) lang = 'uz';
    const changed = lang !== LANG; LANG = lang;
    H.dataset.lang = lang; H.lang = HTML_LANG[lang]; store.set('f9-lang', lang);
    const u = new URL(location.href);
    if (u.searchParams.has('lang') || opts.url) { if (lang === 'uz') u.searchParams.delete('lang'); else u.searchParams.set('lang', lang); history.replaceState(history.state, '', u); }
    setButtons();
    if (changed || opts.first) V.onLang();
    const [, dict] = await Promise.all([loadUI(lang), lang === 'uz' ? null : loadDict(`${DGROUP}.${lang}`)]);
    if (lang !== LANG) return;
    PDICT = dict || {};
    DONE = new Set(Object.values(PDICT).map(v => String(v).trim())); UI.exact.forEach(v => DONE.add(v.trim()));
    applyPage(PDICT);
    notice();
    H.classList.remove('i18n-wait');
    $$('iframe').forEach(f => { try { f.contentWindow && f.contentWindow.postMessage({ f7lang: lang }, ORIGIN); } catch (e) { } });
    if (changed || opts.first) W.dispatchEvent(new CustomEvent('f7:lang', { detail: lang }));
    V.label();
  }
  const ORIGIN = location.origin === 'null' ? '*' : location.origin;

  /* ================= Ovoz ================= */
  const ICON = {
    prev: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h2v14H6zM20 5v14L9 12z"/></svg>',
    next: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16 5h2v14h-2zM4 5v14l11-7z"/></svg>',
    play: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
    pause: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',
    stop: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2"/></svg>',
  };
  /* ================= Formula va birliklarni og‘zaki shaklga o‘tkazish ================= */
  const SOZ = {
    uz: { eq: 'teng', pl: 'plyus', mi: 'minus', mul: 'ko‘paytirilgan', div: 'bo‘lingan', sqrt: 'kvadrat ildiz ostida', sq: 'kvadrat', cu: 'kub', pow: 'darajasi', apx: 'taxminan', lt: 'kichik', gt: 'katta', le: 'kichik yoki teng', ge: 'katta yoki teng', to: 'dan', deg: 'gradus', pm: 'plyus minus', D: 'delta' },
    ru: { eq: 'равно', pl: 'плюс', mi: 'минус', mul: 'умножить на', div: 'делить на', sqrt: 'корень квадратный из', sq: 'в квадрате', cu: 'в кубе', pow: 'в степени', apx: 'приблизительно', lt: 'меньше', gt: 'больше', le: 'меньше или равно', ge: 'больше или равно', to: 'переходит в', deg: 'градусов', pm: 'плюс минус', D: 'дельта' },
    en: { eq: 'equals', pl: 'plus', mi: 'minus', mul: 'times', div: 'over', sqrt: 'square root of', sq: 'squared', cu: 'cubed', pow: 'to the power', apx: 'approximately', lt: 'is less than', gt: 'is greater than', le: 'is at most', ge: 'is at least', to: 'to', deg: 'degrees', pm: 'plus or minus', D: 'delta' },
  };
  const YUNON = { rho: ['ro', 'ро', 'rho'], nu: ['nyu', 'ню', 'nu'], eta: ['eta', 'эта', 'eta'], sigma: ['sigma', 'сигма', 'sigma'], varepsilon: ['epsilon', 'эпсилон', 'epsilon'], varphi: ['fi', 'фи', 'phi'], alpha: ['alfa', 'альфа', 'alpha'], beta: ['beta', 'бета', 'beta'], gamma: ['gamma', 'гамма', 'gamma'], lambda: ['lambda', 'лямбда', 'lambda'], omega: ['omega', 'омега', 'omega'], theta: ['teta', 'тета', 'theta'], pi: ['pi', 'пи', 'pi'], mu: ['myu', 'мю', 'mu'], Gamma: ['gamma', 'гамма', 'gamma'], Phi: ['fi', 'фи', 'phi'] };
  const YUNICODE = { 'ρ': 'rho', 'ν': 'nu', 'η': 'eta', 'σ': 'sigma', 'ε': 'varepsilon', 'φ': 'varphi', 'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'λ': 'lambda', 'ω': 'omega', 'θ': 'theta', 'π': 'pi', 'µ': 'mu', 'μ': 'mu' };
  const BUTUN = { 'ρ=m/V': ['Zichlik massaning hajmga nisbatiga teng.', 'Плотность равна отношению массы к объёму.', 'Density equals mass divided by volume.'] };
  const BIRL = {
    'kg/m³': ['kilogramm taqsim metr kub', 'килограммов на кубический метр', 'kilograms per cubic metre'], 'g/cm³': ['gramm taqsim santimetr kub', 'граммов на кубический сантиметр', 'grams per cubic centimetre'], 'g/m³': ['gramm taqsim metr kub', 'граммов на кубический метр', 'grams per cubic metre'], 'm/s²': ['metr taqsim sekund kvadrat', 'метров на секунду в квадрате', 'metres per second squared'], 'm/s': ['metr sekundiga', 'метров в секунду', 'metres per second'], 'km/h': ['kilometr soatiga', 'километров в час', 'kilometres per hour'], 'N/m': ['nyuton taqsim metr', 'ньютонов на метр', 'newtons per metre'],
    'kPa': ['kilopaskal', 'килопаскалей', 'kilopascals'], 'MPa': ['megapaskal', 'мегапаскалей', 'megapascals'], 'GPa': ['gigapaskal', 'гигапаскалей', 'gigapascals'], 'Pa': ['paskal', 'паскалей', 'pascals'], 'kJ': ['kilojoul', 'килоджоулей', 'kilojoules'], 'MJ': ['megajoul', 'мегаджоулей', 'megajoules'], 'J': ['joul', 'джоулей', 'joules'], 'kW': ['kilovatt', 'киловатт', 'kilowatts'], 'W': ['vatt', 'ватт', 'watts'], '°C': ['gradus Selsiy', 'градусов Цельсия', 'degrees Celsius'], '°': ['gradus', 'градусов', 'degrees'], 'K': ['kelvin', 'кельвинов', 'kelvins'], 'mol': ['mol', 'моль', 'moles'], 'kg': ['kilogramm', 'килограммов', 'kilograms'], 'g': ['gramm', 'граммов', 'grams'], 'm³': ['metr kub', 'кубических метров', 'cubic metres'], 'cm³': ['santimetr kub', 'кубических сантиметров', 'cubic centimetres'], 'm²': ['metr kvadrat', 'квадратных метров', 'square metres'], 'cm²': ['santimetr kvadrat', 'квадратных сантиметров', 'square centimetres'], 'mm': ['millimetr', 'миллиметров', 'millimetres'], 'cm': ['santimetr', 'сантиметров', 'centimetres'], 'km': ['kilometr', 'километров', 'kilometres'], 'nm': ['nanometr', 'нанометров', 'nanometres'], 'm': ['metr', 'метров', 'metres'], 'ml': ['millilitr', 'миллилитров', 'millilitres'], 'l': ['litr', 'литров', 'litres'], 'N': ['nyuton', 'ньютонов', 'newtons'], 's': ['sekund', 'секунд', 'seconds'], 'dptr': ['dioptriya', 'диоптрий', 'dioptres'], '%': ['foiz', 'процентов', 'percent'],
  };
  const RUSB = { 'кг/м³': 'kg/m³', 'г/см³': 'g/cm³', 'г/м³': 'g/m³', 'м/с²': 'm/s²', 'м/с': 'm/s', 'км/ч': 'km/h', 'Н/м': 'N/m', 'кПа': 'kPa', 'МПа': 'MPa', 'ГПа': 'GPa', 'Па': 'Pa', 'кДж': 'kJ', 'МДж': 'MJ', 'Дж': 'J', 'кВт': 'kW', 'Вт': 'W', 'моль': 'mol', 'кг': 'kg', 'г': 'g', 'м³': 'm³', 'см³': 'cm³', 'м²': 'm²', 'см²': 'cm²', 'мм': 'mm', 'см': 'cm', 'км': 'km', 'нм': 'nm', 'м': 'm', 'мл': 'ml', 'л': 'l', 'Н': 'N', 'с': 's', 'дптр': 'dptr' };
  const BRE = new RegExp('(\\d)[\\s\\u00a0]?(' + [...Object.keys(BIRL), ...Object.keys(RUSB)].sort((a, b) => b.length - a.length).map(x => x.replace(/\//g, '\\/')).join('|') + ')(?![\\p{L}\\d²³/·])', 'gu');
  function formula(tex, l = LANG) {
    const w = SOZ[l], n = LANGS.indexOf(l);
    let s = tex.replace(/\\[,;!: ]|~|\\left|\\right|\\displaystyle/g, ' ').replace(/\{,\}/g, l === 'en' ? '.' : ',').replace(/\\(?:text|mathrm|operatorname)\{([^{}]*)\}/g, ' $1 ');
    for (let i = 0; i < 6; i++) s = s.replace(/\\d?t?frac\{([^{}]*)\}\{([^{}]*)\}/g, (m, a, b) => ` ${a} ${w.div} ${b} `).replace(/\\sqrt(?:\[(\d)\])?\{([^{}]*)\}/g, (m, k, a) => l === 'uz' ? ` ${a} ${w.sqrt} ` : ` ${w.sqrt} ${a} `).replace(/_\{([^{}]*)\}/g, ' $1 ').replace(/\^\{([^{}]*)\}/g, (m, a) => POW(a));
    function POW(a) { a = a.trim(); return a === '2' ? ` ${w.sq} ` : a === '3' ? ` ${w.cu} ` : /circ/.test(a) ? ` ${w.deg} ` : ` ${w.pow} ${a} `; }
    s = s.replace(/_(\w)/g, ' $1 ').replace(/\^\\circ/g, ` ${w.deg} `).replace(/\^(\w)/g, (m, a) => POW(a)).replace(/\\(?:bar|vec|overline|hat|tilde)\s*\{?([^{}\\]|\\\w+)\}?/g, '$1');
    s = s.replace(/\\(cdot|times)(?![a-z])/g, ` ${w.mul} `).replace(/\\approx/g, ` ${w.apx} `).replace(/\\(leq?|leqslant)(?![a-z])/g, ` ${w.le} `).replace(/\\(geq?|geqslant)(?![a-z])/g, ` ${w.ge} `).replace(/\\lt|</g, ` ${w.lt} `).replace(/\\gt|>/g, ` ${w.gt} `).replace(/\\(to|rightarrow|Rightarrow)(?![a-z])/g, ` ${w.to} `).replace(/\\pm/g, ` ${w.pm} `).replace(/\\Delta/g, ` ${w.D} `).replace(/\\%/g, ` ${BIRL['%'][n]} `);
    s = s.replace(/\\([a-zA-Z]+)/g, (m, a) => (YUNON[a] ? ` ${YUNON[a][n]} ` : /^(sin|cos|tan|ln|log)$/.test(a) ? ` ${{ sin: ['sinus', 'синус', 'sine'], cos: ['kosinus', 'косинус', 'cosine'], tan: ['tangens', 'тангенс', 'tangent'], ln: ['natural logarifm', 'натуральный логарифм', 'natural log'], log: ['logarifm', 'логарифм', 'log'] }[a][n]} ` : ' '));
    return belgi(s, l).replace(/[{}\\]/g, ' ').replace(/=/g, ` ${w.eq} `).replace(/\+/g, ` ${w.pl} `).replace(/[-−]/g, ` ${w.mi} `).replace(/\//g, ` ${w.div} `).replace(/[·×]/g, ` ${w.mul} `).replace(/\s+/g, ' ').trim();
  }
  const belgi = (s, l) => s.replace(/[ρνησεφαβγλωθπµμ]/g, c => ` ${YUNON[YUNICODE[c]][LANGS.indexOf(l)]} `).replace(/Δ/g, ` ${SOZ[l].D} `);
  function og(matn, l = LANG) { // oddiy matn: birliklar, belgilar va matn ichidagi tengliklar
    const n = LANGS.indexOf(l), k = matn.replace(/\s/g, '').replace(/\.$/, ''); if (BUTUN[k]) return BUTUN[k][n];
    return belgi(matn.replace(BRE, (m, d, u) => `${d} ${BIRL[RUSB[u] || u][n]}`), l).replace(/10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g, (m, e) => `10 ${SOZ[l].pow} ` + [...e].map(c => (c === '⁻' ? SOZ[l].mi + ' ' : '⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c))).join('')).replace(/[₀-₉]/g, c => ' ' + '₀₁₂₃₄₅₆₇₈₉'.indexOf(c)).replace(/≈/g, ` ${SOZ[l].apx} `).replace(/\s=\s/g, ` ${SOZ[l].eq} `).replace(/[·×](?=\s?[\d(])/g, ` ${SOZ[l].mul} `).replace(/\s+/g, ' ').trim();
  }
  function nutq(el) {
    const c = el.cloneNode(true); $$('.katex-display', c).forEach(k => { const i = $('.katex', k); if (i) k.replaceWith(i); });
    $$('.katex', c).forEach(k => { const a = $('annotation', k); k.replaceWith(` ${a ? formula(a.textContent) : ''} `); });
    $$('.v3,.ans-row,button,input,textarea,select,svg,.sr', c).forEach(k => k.remove());
    return og(c.textContent);
  }
  const RATES = [0.75, 1, 1.25, 1.5];
  const synth = W.speechSynthesis;
  const V = {
    blocks: [], i: 0, state: 'idle', audio: null, bar: null, chip: null, sid: 0, rate: +(store.get('f9-rate') || 1) || 1,
    man: {}, script: {},
    audioEl() { if (!this.audio) { this.audio = new Audio(); this.audio.preload = 'none'; this.audio.addEventListener('timeupdate', () => this.time()); } return this.audio; },
    manifest(page = PAGE, lang = LANG) { const k = page + '/' + lang; return this.man[k] || (this.man[k] = getJSON(`audio/${page}/${lang}/manifest.json`).then(j => (j && j.items) || {})); },
    voiceText(page = PAGE, lang = LANG) { const k = page + '/' + lang; return this.script[k] || (this.script[k] = getJSON(`voice/${page}.${lang}.json`).then(j => j || {})); },
    collect() { this.blocks = $$('[data-v]'); return this.blocks; },
    readable(el) {
      if (LANG !== 'uz' && el.lang === 'uz-Latn') return false; // tarjimasiz bo‘lak boshqa til ovozida o‘qilmaydi
      if (el.closest('details:not([open])') && !el.closest('summary')) return false;
      const h = el.closest('[hidden]'); if (h && !(h.matches('.step-pane') && !h.parentElement.closest('[hidden]'))) return false;
      if (!el.closest('.step-pane[hidden]') && el.getClientRects().length === 0) return false;
      return true;
    },
    // Boshqa barcha ovozlarni (shu oynada va boshqa oynalarda) to'xtatadi
    exclusive() { this.halt(); try { if (W.parent !== W) W.parent.postMessage({ f7v: 'start' }, ORIGIN); $$('iframe').forEach(f => f.contentWindow && f.contentWindow.postMessage({ f7v: 'stop' }, ORIGIN)); } catch (e) { } },
    halt() { this.sid++; if (this.audio) this.audio.pause(); if (synth) synth.cancel(); },
    // Bitta matnni o'qiydi: avval MP3, bo'lmasa o'sha tildagi qurilma ovozi. Natija: 'end' | 'stop' | 'none'
    async speak(id, fallbackText, page = PAGE) {
      const sid = this.sid, lang = LANG;
      const man = await this.manifest(page, lang); if (sid !== this.sid) return 'stop';
      const it = man[id];
      if (it) {
        const a = this.audioEl(); a.src = q(it.f || `audio/${page}/${lang}/${id}.mp3`); a.playbackRate = this.rate;
        const r = await new Promise(res => {
          const done = v => { clearInterval(h); a.onended = a.onerror = null; res(v); };
          const h = setInterval(() => { if (sid !== this.sid) done('stop'); }, 150);
          a.onended = () => done('end'); a.onerror = () => done('err');
          const p = a.play(); if (p && p.catch) p.catch(() => done('err'));
        });
        if (r !== 'err') return r;
      }
      const vt = (await this.voiceText(page, lang))[id] || fallbackText;
      return this.synthSay(lang === 'uz' ? AL.toOld(vt || '') : vt, sid, lang); // ovozlar amaldagi (o‘, sh) yozuvni biladi
    },
    voiceFor(lang) {
      const vs = synth ? synth.getVoices() : [];
      return vs.filter(v => v.lang.toLowerCase().replace('_', '-').split('-')[0] === BCP[lang]).sort((a, b) => (/Natural|Neural|Online/i.test(b.name) - /Natural|Neural|Online/i.test(a.name)))[0] || null;
    },
    async synthSay(text, sid, lang) {
      if (!text) return 'none';
      if (synth && !synth.getVoices().length) await new Promise(r => { const h = () => r(); synth.addEventListener('voiceschanged', h, { once: true }); setTimeout(r, 1200); });
      const v = this.voiceFor(lang);
      if (!v) { if (this._warn !== lang) { this._warn = lang; this.msg(t('Qurilmada shu tildagi ovoz yo‘q. Matnni o‘qib chiqing yoki boshqa brauzerda (masalan, Microsoft Edge) oching.')); } return 'none'; }
      return new Promise(res => {
        const u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = this.rate;
        const guard = setTimeout(() => res('end'), 20000 + text.length * 150);
        const chk = setInterval(() => { if (sid !== this.sid) { clearInterval(chk); clearTimeout(guard); synth.cancel(); res('stop'); } }, 150);
        u.onend = u.onerror = () => { clearInterval(chk); clearTimeout(guard); res('end'); };
        synth.speak(u);
      });
    },
    msg(s) {
      let tEl = $('.yaf-toast'); if (!tEl) { tEl = D.createElement('div'); tEl.className = 'yaf-toast'; tEl.setAttribute('role', 'status'); D.body.appendChild(tEl); }
      tEl.textContent = s; tEl.hidden = false; clearTimeout(tEl._h); tEl._h = setTimeout(() => { tEl.hidden = true; }, 8000);
    },
    // ---------- Sahifa pleyeri ----------
    ensureBar() {
      if (this.bar) return this.bar;
      const b = D.createElement('div'); b.className = 'yaf-player f7-player'; b.setAttribute('role', 'region'); b.hidden = true;
      b.innerHTML = `<button type="button" data-p="prev">${ICON.prev}</button><button type="button" data-p="toggle" class="main">${ICON.play}</button>`
        + `<button type="button" data-p="next">${ICON.next}</button><button type="button" data-p="stop">${ICON.stop}</button>`
        + `<label class="rate"><span class="sr"></span><select data-p="rate">${RATES.map(r => `<option value="${r}">${numFmt(String(r).replace('.', ','))}×</option>`).join('')}</select></label>`
        + `<span class="info"><b class="pos" aria-live="off"></b><span class="tm"></span><span class="hint"></span></span>`;
      b.addEventListener('click', e => {
        const k = e.target.closest('button[data-p]')?.dataset.p; if (!k) return;
        if (k === 'toggle') this.state === 'playing' ? this.pause() : this.play();
        else if (k === 'prev') this.jump(this.i - 1, -1);
        else if (k === 'next') this.jump(this.i + 1, 1);
        else if (k === 'stop') this.stop();
      });
      const sel = $('select', b); sel.value = String(this.rate);
      sel.addEventListener('change', () => { this.rate = +sel.value; store.set('f9-rate', this.rate); if (this.audio) this.audio.playbackRate = this.rate; });
      D.body.appendChild(b); this.bar = b; this.label(); return b;
    },
    label() {
      const b = this.bar;
      const L = [['prev', 'Oldingi xatboshi'], ['next', 'Keyingi xatboshi'], ['stop', 'To‘xtatish'], ['toggle', this.state === 'playing' ? 'Pauza' : 'Tinglash']];
      if (b) {
        b.setAttribute('aria-label', t('Ovozli o‘qish boshqaruvi'));
        L.forEach(([k, s]) => { const e = $(`[data-p="${k}"]`, b); e.title = t(s); e.setAttribute('aria-label', t(s)); });
        $('.rate .sr', b).textContent = t('Tezlik'); $('select', b).setAttribute('aria-label', t('O‘qish tezligi'));
        $('.hint', b).textContent = t('Qurilma ovozi. Istalgan xatboshini bosing — o‘sha joydan o‘qiladi.');
        $$('option', b).forEach(o => { o.textContent = numFmt(String(o.value).replace('.', ',')) + '×'; });
      }
      $$('[data-f7-listen]').forEach(btn => {
        const sp = $('span', btn); if (sp) sp.textContent = t(this.state === 'playing' ? 'Pauza' : this.state === 'paused' ? 'Davom etish' : 'Tinglash');
        btn.setAttribute('aria-label', t(this.state === 'playing' ? 'Pauza' : 'Mavzuni ovozli tinglash'));
        btn.classList.toggle('on', this.state === 'playing');
      });
      if (this.chip) $('span', this.chip).textContent = t('Shu yerdan o‘qish');
    },
    fmtT(s) { s = Math.max(0, Math.round(s || 0)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; },
    time() { if (!this.bar) return; const a = this.audio; $('.tm', this.bar).textContent = a && a.src && isFinite(a.duration) ? `${this.fmtT(a.currentTime)} / ${this.fmtT(a.duration)}` : ''; },
    update() {
      const b = this.ensureBar(); b.hidden = this.state === 'idle';
      $('[data-p="toggle"]', b).innerHTML = this.state === 'playing' ? ICON.pause : ICON.play;
      $('.pos', b).textContent = this.blocks.length ? `${Math.min(this.i + 1, this.blocks.length)} / ${this.blocks.length}` : '';
      D.body.classList.toggle('has-player', this.state !== 'idle'); this.label(); this.time();
    },
    mark(el) {
      $$('.reading').forEach(e => e.classList.remove('reading'));
      if (!el) return;
      const pane = el.closest('.step-pane[hidden]');
      if (pane) { const tab = D.getElementById(pane.getAttribute('aria-labelledby')); if (tab) tab.click(); }
      el.classList.add('reading'); el.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' });
    },
    next(from, dir = 1) { let i = from; while (i >= 0 && i < this.blocks.length && !this.readable(this.blocks[i])) i += dir; return i; },
    async play() {
      if (!this.blocks.length) this.collect();
      if (!this.blocks.length) return;
      W.dispatchEvent(new Event('f7:player')); this.exclusive(); const sid = this.sid;
      this.i = this.next(Math.max(0, Math.min(this.i, this.blocks.length - 1)));
      this.state = 'playing'; this.update();
      while (this.i >= 0 && this.i < this.blocks.length) {
        if (sid !== this.sid) return;
        const el = this.blocks[this.i]; this.mark(el); this.update();
        const r = await this.speak(el.dataset.v, nutq(el));
        if (sid !== this.sid) return;
        if (r === 'none') { this.pause(); return; }
        if (r === 'err') { this.pause(); return; }
        await new Promise(res => setTimeout(res, 250));
        if (sid !== this.sid) return;
        this.i = this.next(this.i + 1);
      }
      this.stop();
    },
    pause() { this.halt(); this.state = 'paused'; this.update(); },
    stop() { this.halt(); this.state = 'idle'; this.i = 0; this.mark(null); this.update(); },
    jump(i, dir = 1) {
      if (!this.blocks.length) this.collect();
      const j = this.next(Math.max(0, Math.min(i, this.blocks.length - 1)), dir); if (j < 0 || j >= this.blocks.length) return;
      this.i = j;
      if (this.state === 'playing') this.play(); else { this.state = 'paused'; this.mark(this.blocks[j]); this.update(); }
    },
    // til almashsa: joriy ovoz to'xtaydi, o'sha xatboshi yangi tilda boshlashga tayyor turadi
    onLang() { if (this.state === 'playing') { this.halt(); this.state = 'paused'; } this.update(); },
    init() {
      $$('[data-f7-listen]').forEach(btn => btn.addEventListener('click', () => {
        if (this.state === 'playing') this.pause(); else { if (this.state === 'idle') { this.collect(); this.i = 0; } this.play(); }
      }));
      if (!$('[data-v]')) return;
      const chip = D.createElement('button'); chip.type = 'button'; chip.className = 'yaf-here'; chip.hidden = true;
      chip.innerHTML = `${ICON.play}<span></span>`; D.body.appendChild(chip); this.chip = chip; this.label();
      let target = null;
      D.addEventListener('click', e => {
        if (e.target.closest('.yaf-here,.yaf-player')) return;
        chip.hidden = true;
        if (e.target.closest('a,button,input,select,label,summary,textarea,canvas,iframe,[role=tab],.v3')) return;
        if (String(W.getSelection?.() || '').length > 2) return;
        const el = e.target.closest('[data-v]'); if (!el) return;
        target = el;
        if (this.state !== 'idle') { this.collect(); this.jump(this.blocks.indexOf(el)); return; }
        const r = el.getBoundingClientRect();
        chip.style.top = `${W.scrollY + r.top - 40}px`;
        chip.style.left = `${Math.max(8, Math.min(W.scrollX + r.left, W.scrollX + H.clientWidth - 200))}px`;
        chip.hidden = false;
      });
      chip.addEventListener('click', () => { chip.hidden = true; if (!target) return; this.collect(); this.i = this.blocks.indexOf(target); this.play(); });
      W.addEventListener('keydown', e => { if (e.key === 'Escape' && this.state !== 'idle') this.stop(); });
    },
  };
  W.addEventListener('message', e => {
    const d = e.data; if (!d || typeof d !== 'object' || (location.origin !== 'null' && e.origin !== location.origin)) return;
    if (e.source !== W.parent && !$$('iframe').some(f => f.contentWindow === e.source)) return;
    if (d.f7v === 'stop') { V.halt(); if (V.state === 'playing') { V.state = 'paused'; V.update(); } W.dispatchEvent(new Event('f7:voice')); }
    if (d.f7v === 'start' && e.source !== W) { V.halt(); if (V.state === 'playing') { V.state = 'paused'; V.update(); } $$('iframe').forEach(f => { if (f.contentWindow !== e.source) try { f.contentWindow.postMessage({ f7v: 'stop' }, ORIGIN); } catch (x) { } }); }
    if (d.f7lang && LANGS.includes(d.f7lang) && d.f7lang !== LANG) setLang(d.f7lang);
  });
  W.addEventListener('pagehide', () => V.halt());

  /* ================= Ochiq API ================= */
  let readyRes; const ready = new Promise(r => { readyRes = r; });
  W.F7I = {
    t, fnv, numFmt, ready, get lang() { return LANG; }, setLang, missing: MISSING, page: PAGE, capture: el => { capture(el); applyPage(PDICT); },
    // birliklar: RU da см, мл, м …; UZ va EN da cm, ml, m
    unit: u => (LANG === 'ru' && RUB[u]) || t(u), math: renderMath,
  };
  W.F7V = {
    // 3D namoyish uchun: uz — o'zbekcha manba matni (kalit shundan), page — audio qaysi sahifada
    say: (uz, page = PAGE) => { V.exclusive(); const s = t(uz); return V.speak('v' + fnv(uz), og(s.replace(/<[^>]+>/g, '')), page); }, formula, og,
    stop: () => V.halt(), player: V,
  };
  // alifbo.js dagi A() endi tarjimani ham qiladi (eski chaqiruvlar o'zgarmaydi)
  if (W.YAF_ALIF) W.YAF_ALIF.A = s => t(s);

  $$('.lang-switch button').forEach(b => b.addEventListener('click', () => { if (b.dataset.lang !== LANG) setLang(b.dataset.lang); }));
  const start = () => { capture(); V.init(); setLang(LANG, { first: true }).then(() => readyRes(LANG)); };
  setTimeout(() => H.classList.remove('i18n-wait'), 2500);
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', start); else start();
})();
