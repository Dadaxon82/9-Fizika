/** Hamma mashq va masala: namuna yechim o‘tadi, yozilgan har tipik xato aynan o‘z izohini beradi, o‘xshash vaziyat ham yechiladi. */
import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { hisobla, sonYoz, tekshir, type Masala, type Yozuv } from '../src/masala/tekshir.ts'; import { koef } from '../src/math/birlik.ts'; import { SAHNA } from '../src/masala/sahnalar.ts';
const W: { F9T?: any } = {}; new Function('window', readFileSync('js/topshiriq-1-1.data.js', 'utf8'))(W); const D = W.F9T;
const masala = (t: any, yangi: boolean): Masala => { const o = yangi ? t.yangi[0] : {}; return { id: t.id, berilgan: Object.entries<any>(t.kad).map(([b, [v, u]]) => { const z = o[b]; return { b, v: Array.isArray(z) ? z[0] : z ?? v, u: Array.isArray(z) ? z[1] : u }; }), belgilar: [...Object.keys(t.kad), ...Object.keys(t.bosh)], model: { erkin: Object.keys(t.kad), bog: t.bog }, nishon: t.nishon.map((n: any) => ({ b: n.b, u: n.u, mano: n.mano[2], xato: n.xato.map((x: any, i: number) => ({ ifoda: x[0], kod: 'x' + i })) })) }; };
const vergul = (x: number) => String(x).replace('.', ',');
for (const t of D.t) test(`${t.id}. ${t.nom[0]}`, () => {
  assert.ok(SAHNA[t.id], 'sahna yo‘q'); assert.ok(t.ovoz.length >= 3); if (t.sifat) return;
  for (const yangi of [false, true]) { const M = masala(t, yangi), A = hisobla(M); t.nishon.forEach((n: any, k: number) => {
    const b = n.b, si = A[b], ber: Yozuv['berilgan'] = {}, s: Yozuv['si'] = {}; for (const g of M.berilgan) { ber[g.b] = { v: vergul(g.v), u: g.u }; if (g.u) s[g.b] = vergul(Number((g.v * koef(g.u)).toPrecision(12))); }
    const u = n.u ? koef(n.u) : 1, y: Yozuv = { berilgan: ber, si: s, topish: b, formula: n.yechim[0], ifoda: n.yechim[1], qoyish: yangi ? sonYoz(si, 6) : n.yechim[2], hisob: yangi ? sonYoz(si, 4) : n.yechim[3], javob: yangi ? sonYoz(si / u, 4) : n.yechim[4], javobBirlik: n.u, mano: String(n.mano[2]), xulosa: 'Natija harakat shartiga mos keladi' };
    const N = tekshir(M, y, k), x = N.find(q => q.holat === 'xato'); assert.equal(x && `${x.qadam}:${x.kod}`, undefined, `${t.id}/${b}${yangi ? ' yangi' : ''}: ${JSON.stringify(x)}`);
    if (!yangi) { assert.ok(Math.abs(Number(n.yechim[4].replace(',', '.')) * u / si - 1) < .01); n.xato.forEach(([f]: [string], i: number) => { const z = tekshir(M, { ...y, formula: f, ifoda: '' }, k).find(q => q.holat === 'xato'); assert.equal(z?.kod, 'x' + i, `${t.id}/${b}: ${f} → ${z?.kod}`); }); assert.equal(n.mano[1].length, 3); assert.equal(n.yordam.length, 3); }
  }); }
});
test('ovozli shart yakuniy javobni aytmaydi', () => { for (const t of D.t) for (const n of t.nishon) for (const [m] of t.ovoz) assert.ok(!new RegExp(`(^|[^\\d,])${n.yechim[4]}( ${n.u})?([^\\d,]|$)`).test(m[0]) || n.yechim[4].length < 2, `${t.id}: ${m[0]}`); });
