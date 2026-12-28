// Laboratoriya va mavzu sahifasini brauzerda sinaydi: node tools/sinov.cjs [2d|3d]   (playwright va Chrome kerak)
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright'), path = require('path'), fs = require('fs'), assert = require('assert');
const TUR = process.argv[2] || '2d', URL_ = 'file://' + path.resolve(__dirname, '..', 'mavzu-1-1.html') + (TUR === '2d' ? '?korinish=2d' : '') + '#model3d';
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), cx = await b.newContext({ viewport: { width: 1200, height: 860 }, acceptDownloads: true, offline: true }), p = await cx.newPage(), xato = [];
  p.on('pageerror', e => xato.push(e.message)); p.on('console', m => m.type() === 'error' && xato.push(m.text())); await p.goto(URL_); await p.waitForFunction(() => window.F9LAB, null, { timeout: 60000 });
  const c = s => p.locator('#lab11 ' + s).first().evaluate(e => e.click()), ayt = (n, x) => console.log(x ? 'O‘TDI ' : 'XATO  ', n) || assert(x, n), hol = f => p.evaluate(f);
  assert.equal(await hol(() => document.querySelector('#lab11').dataset.tayyor), TUR); await c('[data-a=ozim]'); ayt('ikkinchi rejim namoyishdan oldin yopiq', await hol(() => F9LAB.rejim === 'tizim'));
  await c('[data-a=ovoz]'); ayt('ovozni o‘chirish', await hol(() => F9LAB.N.ovoz === false)); await c('[data-a=nboshla]'); await hol(() => { for (let i = 0; i < 6000 && F9LAB.N.boshlandi; i++) F9LAB.qadam(.1); }); ayt('namoyish 11 qadamni o‘zi oxirigacha ko‘rsatib, boshlang‘ich holatga qaytdi', await hol(() => F9LAB.S.korildi && !F9LAB.N.boshlandi && F9LAB.N.i === 0 && F9LAB.N.p === 0));
  await c('[data-a=ozim]');
  const tajriba = async (yol, faraz, q, xatoQ) => {
    await p.locator(`#lab11 [name=l11yol][value=${yol}]`).check({ force: true }); if (yol === 'ozim') { for (const [x, y] of q.nuq) { await p.fill('#lab11 [data-nuq=x]', String(x)); await p.fill('#lab11 [data-nuq=y]', String(y)); await c('[data-a=qosh]'); } }
    await c('[data-a=yur]'); if (!faraz.oldin) { ayt(yol + ': farazsiz yurmaydi', await hol(() => F9LAB.O.b === 'reja')); faraz.oldin = 1; } await p.locator(`#lab11 [name=l11faraz][value=${faraz.k}]`).check(); await c('[data-a=yur]');
    if (yol === 'togri') { await hol(() => F9LAB.qadam(1)); await c('[data-a=opauza]'); const t = await hol(() => F9LAB.O.t); await p.waitForTimeout(400); ayt('pauzada vaqt to‘xtaydi', t === await hol(() => F9LAB.O.t)); await c('[data-a=opauza]'); }
    await hol(() => { for (let i = 0; i < 2000 && F9LAB.O.b === 'yurish'; i++) F9LAB.qadam(.1); }); await c('[data-a=tort]'); await hol(() => { for (let i = 0; i < 40; i++) F9LAB.qadam(.1); });
    const yoz = async v => { for (const k of ['ks', 'kd', 'kx', 'ky']) await p.fill(`#lab11 [data-kir=${k}]`, v[k]); await c('[data-a=yoz]'); }; if (xatoQ) { await yoz({ ...q, ...xatoQ }); ayt(yol + ': noto‘g‘ri o‘qish qabul qilinmaydi', await hol(() => F9LAB.O.b === 'olchash')); }
    await yoz(q); ayt(yol + ': to‘g‘ri o‘qish jadvalga yozildi', await hol(() => F9LAB.O.b === 'yozildi')); const n = await hol(() => F9LAB.S.qatorlar.length); await c('[data-a=yangi]'); return n;
  };
  await tajriba('togri', { k: 'teng' }, { ks: '1,20', kd: '1.20', kx: '120 cm', ky: '0' }); await tajriba('burchak', { k: 'katta', oldin: 1 }, { ks: '1,40', kd: '1,00', kx: '0,80', ky: '0,60' }, { kd: '90' }); await tajriba('aylana', { k: 'katta', oldin: 1 }, { ks: '2,51', kd: '0', kx: '1,00', ky: '0,20' });
  await tajriba('ozim', { k: 'katta', oldin: 1 }, { nuq: [[1.2, 0], [.8, 0]], ks: '1,60', kd: '0,80', kx: '0,80', ky: '0' }); ayt('o‘z yo‘li topshirig‘i (1,60 / 0,80) bajarildi', await hol(() => F9LAB.S.topshiriq === true));
  const [d] = await Promise.all([p.waitForEvent('download'), c('[data-a=csv]')]); const csv = fs.readFileSync(await d.path(), 'utf8'); ayt('CSV: 4 qator va sarlavha', csv.trim().split('\r\n').length === 5 && csv.includes('"1,40"')); if (process.env.CSV) fs.writeFileSync(process.env.CSV, csv);
  const qat = await hol(() => JSON.stringify(F9LAB.S.qatorlar)); if (process.env.RASM) { await p.locator('#lab11').screenshot({ path: process.env.RASM }); } await p.reload(); await p.waitForFunction(() => window.F9LAB, null, { timeout: 60000 }); ayt('sahifa qayta ochilganda jadval saqlangan', qat === await hol(() => JSON.stringify(F9LAB.S.qatorlar)));
  if (TUR === '2d') {
    // sahifadagi test va reja (masalalar: tools/sinov-topshiriq.cjs)
    await hol(() => document.querySelectorAll('.quiz .q').forEach(q => { q.querySelector(`input[value="${q.dataset.a}"]`).checked = true; })); await p.locator('.quiz [data-check]').click(); ayt('test natijasi 10/10', /10/.test(await p.locator('.quiz-result').innerText()));
    for (const k of [1, 2, 3]) { const r = p.locator(`#F9-1-1-R${k}`); await r.locator('[role=tab]').nth(1).click(); await r.locator('.opt-list input').nth(+(await r.getAttribute('data-tx'))).check(); await r.locator('[data-save-tx]').click(); await r.locator('[role=tab]').nth(4).click(); ayt(`${k}-band taxmini tekshirildi`, await r.locator('.tx-back.ok').count() === 1); await r.locator('[role=tab]').nth(6).click(); await r.locator('.step-pane').nth(6).locator('input').fill(['200 m', '39 m', '100 m'][k - 1]); await r.locator('.step-pane').nth(6).locator('[data-check-ans]').click(); ayt(`${k}-band yangi masala`, await r.locator('.step-pane').nth(6).locator('.fbk.ok').count() === 1); }
  }
  ayt('konsolda xato yo‘q: ' + xato.join(';'), xato.length === 0); await b.close();
})().catch(e => { console.error(String(e).slice(0, 600)); process.exit(1); });
