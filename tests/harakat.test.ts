// Kutilgan qiymatlar qo‘lda hisoblangan (Pifagor teoremasi, aylana uzunligi), modeldan olinmagan.
import test from 'node:test'; import assert from 'node:assert/strict';
import { YOLLAR, holat, kochish, koordinata, nuqtada, oqish, sonOqi, uzunlik, type Nuqta } from '../src/physics/harakat.ts';
const yaqin = (a: number, b: number, e = 1e-9) => assert.ok(Math.abs(a - b) <= e, `${a} ≠ ${b}`);
const Y = (id: string) => YOLLAR.find(y => y.id === id)!.nuqtalar;

test('tayyor yo‘llar: yo‘l va ko‘chish', () => {
  const kut: Record<string, [number, number, number]> = { togri: [1.2, 1.2, 1e-9], burchak: [1.4, 1.0, 1e-9], qaytish: [1.9, 0.5, 1e-9], aylana: [2.5132741, 0, 5e-5], yarim: [1.5707963, 1.0, 1e-5] };
  for (const [id, [s, d, e]] of Object.entries(kut)) { const p = Y(id); yaqin(uzunlik(p), s, e); yaqin(kochish(p[0], p[p.length - 1]).modul, d, 1e-8); }
});
test('burchakli yo‘l, v = 0,20 m/s: uchta payt', () => {
  const p = Y('burchak'); for (const [t, s, x, y] of [[0, 0, 0, 0], [2, .4, .4, 0], [5, 1, .8, .2], [7, 1.4, .8, .6]]) { const h = holat(p, .2, t); yaqin(h.s, s); yaqin(h.r[0], x); yaqin(h.r[1], y); }
});
test('chegara: yo‘l oxirida to‘xtaydi', () => { const h = holat(Y('burchak'), .2, 7.02); yaqin(h.t, 7); yaqin(h.s, 1.4); assert.equal(h.tugadi, true); assert.equal(holat(Y('burchak'), .2, 6.99).tugadi, false); });
test('nol tezlik: bo‘lish yo‘q, joyida turadi', () => { const h = holat(Y('togri'), 0, 100); yaqin(h.s, 0); assert.equal(h.tugadi, false); assert.ok(Number.isFinite(h.t)); });
test('qadam kattaligi natijani o‘zgartirmaydi (30, 60 va 144 kadr/s)', () => { for (const f of [30, 60, 144]) { let t = 0; for (let i = 0; i < 3 * f; i++) t += 1 / f; yaqin(holat(Y('aylana'), .3, t).s, .9, 1e-9); } });
test('yo‘l hech qachon ko‘chish modulidan kichik emas', () => { for (const y of YOLLAR) for (let i = 0; i <= 50; i++) { const s = uzunlik(y.nuqtalar) * i / 50; assert.ok(s + 1e-9 >= kochish(y.nuqtalar[0], nuqtada(y.nuqtalar, s).r).modul); } });
test('sanoq boshi ko‘chsa, koordinata o‘zgaradi, ko‘chish o‘zgarmaydi', () => {
  const a: Nuqta = [0, 0], b: Nuqta = [.8, .6], O: Nuqta = [1, .6]; const a2 = koordinata(a, O), b2 = koordinata(b, O); yaqin(b2[0], -.2); yaqin(b2[1], 0); const k = kochish(a2, b2); yaqin(k.dx, .8); yaqin(k.dy, .6); yaqin(k.modul, 1);
});
test('asbob ko‘rsatishi va noto‘g‘ri kiritish', () => {
  assert.equal(oqish(1.5707, .01), 1.57); assert.equal(oqish(.9996, .001), 1); assert.equal(sonOqi('1,40'), 1.4); assert.equal(sonOqi(' 140 sm'), 1.4); assert.equal(sonOqi('1.4 m'), 1.4); assert.equal(sonOqi('−0,2'), -.2);
  for (const x of ['', 'bir metr', '1,4,0', '1,4 kg']) assert.equal(sonOqi(x), null);
});
test('takror nuqtali yo‘l NaN bermaydi', () => { const h = nuqtada([[0, 0], [0, 0], [1, 0]], .5); yaqin(h.r[0], .5); assert.ok(Number.isFinite(nuqtada([[1, 1]], 3).burchak)); });
