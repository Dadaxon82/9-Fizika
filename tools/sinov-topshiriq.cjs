// Mashq daftari va Masalalar sahifalarini brauzerda sinaydi: node tools/sinov-topshiriq.cjs [2d|3d] [til]   (playwright va Chrome kerak)
// Har topshiriq: ovozli shart oxirigacha, xato formula → izoh, tuzatish, ikkala savol, o‘xshash vaziyat, natijaning saqlanishi.
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright'), path = require('path'), assert = require('assert');
const TUR = process.argv[2] || '2d', TIL = process.argv[3] || 'uz', URL_ = f => 'file://' + path.resolve(process.env.PAPKA || path.join(__dirname, '..'), f) + `?lang=${TIL}` + (TUR === '2d' ? '&korinish=2d' : '');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required', '--mute-audio'] }), p = await b.newPage({ viewport: { width: 1200, height: 860 } }), xato = [];
  await p.addInitScript(() => { const o = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { this.playbackRate = 8; return o.call(this); }; });
  p.on('pageerror', e => xato.push(e.message)); p.on('console', m => { if (/Yozilgan ovoz/.test(m.text())) console.log('ESLATMA', m.text().slice(0, 200)); }); p.on('console', m => m.type() === 'error' && xato.push(m.text())); const ayt = (n, x) => { console.log(x ? 'O‘TDI ' : 'XATO  ', n); assert(x, n); }; p.setDefaultTimeout(60000);
  for (const f of ['mashq-1-1.html', 'masala-1-1.html']) {
    await p.goto(URL_(f)); await p.waitForFunction(() => window.F9TS); const T = await p.evaluate(f => F9T.t.filter(t => t.bet === f), f);
    for (const t of T) {
      const K = p.locator('#' + t.id), k = s => K.locator(s), bos = s => k(s).first().evaluate(e => e.click());
      // ovozli shart: yozuvni tezlashtirib, oxirigacha
      await K.evaluate(e => { window._sub = new Set(); const q = e.querySelector('.t-sub'); new MutationObserver(() => { const b = q.querySelector('b'); if (b) window._sub.add(b.textContent); }).observe(q, { childList: true, subtree: true }); }); await bos('[data-s=ting]'); await p.waitForFunction(() => window._sub.size > 0 && F9TS.Ovoz.holat && F9TS.Ovoz.holat.i >= 0, null, { timeout: 90000 }); const m = await p.evaluate(() => F9TS.Ovoz.holat.manba);
      let t0 = Date.now(); while (await p.evaluate(() => F9TS.Ovoz.bor) && Date.now() - t0 < 60000) await p.waitForTimeout(120); const sub = await p.evaluate(() => ({ size: window._sub.size }));
      ayt(`${t.id}: ovozli shart (${m}), subtitr ${sub.size}/${t.ovoz.length + 1}`, m === 'yozuv' && sub.size >= t.ovoz.length + 1 && await K.getAttribute('data-sahna') === TUR);
      const tek = () => bos('[data-a=tek]');
      if (t.sifat) {
        await tek(); ayt(t.id + ': javobsiz tekshiruv yo‘l-yo‘riq beradi', await k('.t-izoh').count() === 1); for (let i = 0; i < t.sifat.length; i++) await k(`[data-s="${i}"][value="${t.sifat[i][2]}"]`).check(); await k('[data-e=m]').fill('Jismning o‘lchami yurgan yo‘lidan ancha kichik'); await tek(); ayt(t.id + ': to‘liq javob qabul qilindi', await k('.t-xulosa .ok').count() === 1); continue;
      }
      for (let i = 0; i < t.nishon.length; i++) {
        const n = t.nishon[i], S = await p.evaluate(x => { const K = { km: 1000, m: 1, cm: .01, mm: .001, min: 60, s: 1, h: 3600 }; return Object.entries(x).map(([b, [v, u]]) => [b, String(v).replace('.', ','), u, String(+(v * (K[u] || 1)).toPrecision(12)).replace('.', ',')]); }, t.kad), qoy = (f, v) => k(`[data-f="${f}"]`).fill(v);
        if (t.nishon.length > 1) await bos(`[data-a=maqsad][data-i="${i}"]`); for (const [b, v, u, si] of S) { await qoy('bv:' + b, v); if (u) await qoy('bu:' + b, u); if (await k(`[data-f="si:${b}"]`).count()) await qoy('si:' + b, si); }
        await k('[data-f=topish]').selectOption(n.b); await qoy('formula', n.xato[0][0]); await tek(); ayt(`${t.id}/${n.b}: tipik xato «${n.xato[0][0]}» o‘z izohini oldi`, (await k('.t-izoh b').textContent()).length > 10 && await k('.t-q[data-q=formula] .t-h.no').count() === 1 && await k('.t-izoh').count() === 1);
        await bos('[data-a=yordam]'); ayt(`${t.id}/${n.b}: yordam`, await k('.t-yordam li').count() === 1);
        await qoy('formula', n.yechim[0]); await qoy('ifoda', n.yechim[1]); await qoy('qoyish', n.yechim[2]); await qoy('hisob', n.yechim[3]); await qoy('javob', n.yechim[4]); if (n.u) await qoy('javobBirlik', n.u); await bos(`[data-f=mano][value="${n.mano[2]}"]`); await qoy('xulosa', 'Natija harakat shartiga mos keladi'); await tek();
        ayt(`${t.id}/${n.b}: to‘g‘ri yechim qabul qilindi`, await k('.t-xulosa .ok').count() === 1);
      }
      await bos('[data-a=yangi]'); ayt(t.id + ': o‘xshash yangi vaziyat ochildi', await k('.t-yangi').count() === 1); await p.evaluate(() => F9TS.Ovoz.toxta());
    }
    ayt(f + ': faqat bitta 3D oyna ochiq', await p.evaluate(() => document.querySelectorAll('.t-karta.ochiq').length) === 1);
    await p.reload(); await p.waitForFunction(() => window.F9TS); ayt(f + ': natijalar saqlandi', (await p.locator('#natijalar tbody tr').count()) === 14 && await p.evaluate(f => F9T.t.filter(t => t.bet === f).every(t => localStorage.getItem('f9y:t:' + t.id)), f));
  }
  ayt('konsolda xato yo‘q: ' + xato.join(';'), xato.length === 0); await b.close();
})().catch(e => { console.error(String(e).slice(0, 700)); process.exit(1); });
