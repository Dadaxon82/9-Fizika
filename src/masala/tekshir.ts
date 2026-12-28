/** Yechimni bosqichma-bosqich tekshirish. Ekrandan mustaqil: kirish – o‘quvchi yozuvi, chiqish – har bosqich holati va birinchi muhim xato. */
import { belgilari, belgiNorm, IfodaXato, qiymat, sonlari, tahlil, type Ifoda } from '../math/ifoda.ts';
import { BIRLIK, birlikNorm, koef, koef as koefA, siBirlik as siA } from '../math/birlik.ts';
export interface Kattalik { b: string; v: number; u: string }
/** Fizik model: erkin kattaliklar va ulardan kelib chiqadigan bog‘lanishlar (tartib bilan). Shu bog‘lanishlarda bajariladigan har qanday tenglama to‘g‘ri usul hisoblanadi. */
export interface Model { erkin: string[]; bog: [string, string][] }
export interface Nishon { b: string; u: string; xato?: { ifoda: string; kod: string }[]; mano: number; tol?: number }
export interface Masala { id: string; berilgan: Kattalik[]; belgilar: string[]; model: Model; nishon: Nishon[]; asos?: string[] }
export const QADAMLAR = ['berilgan', 'topish', 'si', 'formula', 'ifoda', 'qoyish', 'hisob', 'javob', 'xulosa'] as const;
export type QadamNomi = typeof QADAMLAR[number];
export interface Yozuv { berilgan: Record<string, { v: string; u: string }>; si: Record<string, string>; topish: string; formula: string; ifoda: string; qoyish: string; hisob: string; javob: string; javobBirlik: string; mano: string; xulosa: string }
export type Holat = 'ok' | 'xato' | 'kutadi';
/** kod – izoh matni va ovozining nomi; d – izohga qo‘yiladigan qiymatlar. */
export interface Natija { qadam: QadamNomi; holat: Holat; kod?: string; d?: Record<string, string> }
/** Mutlaq chegara: odatda 1e-9 (yaxlitlash shovqini uchun), atom o‘lchamidagi masalalarda esa faqat nisbiy farq hisobga olinadi. */
let pol = 1e-9;
const polTanla = (A: Record<string, number>): void => { pol = Object.values(A).some(x => x !== 0 && Math.abs(x) < 1e-7) ? 1e-60 : 1e-9; };
const yaqin = (a: number, b: number, t: number) => Number.isFinite(a) && Number.isFinite(b) && Math.abs(a - b) <= Math.max(pol, t * Math.max(Math.abs(a), Math.abs(b)));
/** Oddiy son yoki standart ko‘rinishdagi son: 3·10^8, 6,3e-7. */
export const sonOqi = (s: string): number => { const t = s.trim().replace(/(\d)\s*[eE]\s*([-−–+]?\d+)$/, '$1·10^($2)'); if (!t) return NaN; try { const x = tahlil(t); return belgilari(x).length || !/^[-−–+]?[\d\s .,]+$|^[-−–+]?(?:[\d .,]+\s*[·*×x]\s*)?10\s*(?:\^\s*\(?\s*[-−–+]?\d+\s*\)?|[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$/.test(t) ? NaN : qiymat(x); } catch { return NaN; } };
export const sonYoz = (x: number, n = 4): string => { const a = Math.abs(x); if (a && (a >= 1e7 || a < 1e-4)) { const d = Math.floor(Math.log10(a) + 1e-9); return `${sonYoz(x / 10 ** d, n)}·10${[...String(d)].map(c => c === '-' ? '⁻' : '⁰¹²³⁴⁵⁶⁷⁸⁹'[Number(c)]).join('')}`; } const r = Number(x.toPrecision(n)); return String(Math.abs(r) < 1e-12 ? 0 : r).replace('.', ',').replace('-', '−'); };
const tartib = (M: Model, e: Record<string, number>, B: readonly string[]) => { const o = { ...e }; for (const [n, f] of M.bog) o[belgiNorm(n)] = qiymat(tahlil(f, B), o); return o; };
/** Berilganlardan (SI) hamma kattaliklarni hisoblaydi. */
export const hisobla = (m: Masala): Record<string, number> => tartib(m.model, Object.fromEntries(m.berilgan.map(k => [belgiNorm(k.b), k.v * koef(k.u, m.asos)])), m.belgilar);
/** Belgi qaysi erkin kattaliklarga bog‘liq. */
const ildizlar = (m: Masala, n: string): string[] => { if (m.model.erkin.some(e => belgiNorm(e) === n)) return [n]; const q = m.model.bog.find(([b]) => belgiNorm(b) === n); return q ? belgilari(tahlil(q[1], m.belgilar)).flatMap(x => ildizlar(m, x)) : []; };
/** Takrorlanadigan tasodifiy holatlar: tenglama bittasida emas, hammasida bajarilishi kerak. faqat berilsa, qolgan kattaliklar masaladagi qiymatida turadi. */
function* holatlar(m: Masala, faqat?: ReadonlySet<string>): Generator<Record<string, number>> { let z = 7; const r = () => (z = (z * 16807) % 2147483647) / 2147483647, A = hisobla(m); for (let i = 0; i < 6; i++) { let h: Record<string, number> = A; for (let u = 0; u < 40; u++) { const e: Record<string, number> = {}, d = 1 / (1 + u * .5); for (const n0 of m.model.erkin) { const n = belgiNorm(n0), k = 1 + (.55 + 1.3 * r() - 1) * d; e[n] = !faqat || faqat.has(n) ? A[n] * k : A[n]; } h = tartib(m.model, e, m.belgilar); if (Object.values(h).every(Number.isFinite)) break; } yield h; } }
/** Tenglama modelda ayniyatmi? */
export function bajariladi(m: Masala, l: Ifoda, r: Ifoda, nb = ''): boolean { polTanla(hisobla(m)); const B = [...belgilari(l), ...belgilari(r)].filter(n => n !== nb); if (nb && !B.length) return false; const f = nb ? new Set(B.flatMap(n => ildizlar(m, n))) : undefined; for (const h of holatlar(m, f)) if (!yaqin(qiymat(l, h), qiymat(r, h), 2e-3)) return false; return true; }
/** Noma’lumga bog‘liq bo‘lmagan (har doim bajariladigan) yozuv, masalan Δr = Δr. */
const bosh = (m: Masala, l: Ifoda, r: Ifoda, nb: string): boolean => { for (const h of holatlar(m)) { const o = { ...h, [nb]: h[nb] * 1.37 + 1 }; if (!yaqin(qiymat(l, o), qiymat(r, o), 1e-6)) return false; } return true; };
export const tenglama = (s: string, B: readonly string[]): Ifoda[] => s.split('=').map(q => tahlil(q, B));
export function tekshir(m: Masala, y: Yozuv, k = 0): Natija[] {
  const koef = (u: string) => koefA(u, m.asos), siBirlik = (u: string) => siA(u, m.asos), N = m.nishon[k], nb = belgiNorm(N.b), O: Natija[] = [], B = m.belgilar, A = hisobla(m), javob = A[nb], tol = N.tol ?? .01, ok = (qadam: QadamNomi) => { O.push({ qadam, holat: 'ok' }); }, xa = (qadam: QadamNomi, kod: string, d: Record<string, string> = {}) => { O.push({ qadam, holat: 'xato', kod, d }); };
  polTanla(A);
  // 1. Berilgan
  { let e: [string, Record<string, string>] | null = null; for (const g of m.berilgan) { const w = y.berilgan[g.b] ?? { v: '', u: '' }, v = sonOqi(w.v), u = birlikNorm(w.u, g.u); if (!w.v.trim()) e ??= ['b_bosh', { b: g.b }]; else if (g.u && !w.u.trim()) e ??= ['b_birlik', { b: g.b }]; else if (g.u && (!u || BIRLIK[u].tur !== BIRLIK[g.u].tur)) e ??= ['b_birlik', { b: g.b }]; else if (!yaqin(v * (u ? koef(u) : 1), g.v * koef(g.u), 1e-6)) e ??= ['b_son', { b: g.b, y: w.v.trim() + (w.u ? ' ' + w.u.trim() : '') }]; } if (e) xa('berilgan', ...e); else ok('berilgan'); }
  // 2. Topish kerak
  if (!y.topish) xa('topish', 't_bosh'); else if (belgiNorm(y.topish) !== nb) xa('topish', 't_xato', { b: y.topish }); else ok('topish');
  // 3. SI
  { let e: [string, Record<string, string>] | null = null; for (const g of m.berilgan) { if (!g.u) continue; const s = y.si[g.b] ?? '', v = sonOqi(s), t = g.v * koef(g.u); if (koef(g.u) === 1 && !s.trim()) continue; if (!s.trim()) e ??= ['s_bosh', { b: g.b }]; else if (!yaqin(v, t, 1e-6)) e ??= [yaqin(v, g.v, 1e-6) ? 's_otmagan' : 's_xato', { b: g.b, a: `${sonYoz(g.v, 7)} ${g.u}`, k: `1 ${g.u} = ${sonYoz(koef(g.u), 6)} ${siBirlik(g.u)}` }]; } if (e) xa('si', ...e); else ok('si'); }
  const oqi = (qadam: QadamNomi, s: string): Ifoda[] | null => { if (!s.trim()) { xa(qadam, qadam === 'formula' ? 'f_bosh' : qadam === 'ifoda' ? 'i_bosh' : 'q_bosh'); return null; } try { return qadam === 'qoyish' ? s.split(/=|≈/).map(q => tahlil(q, B, true)) : tenglama(s, B); } catch (e) { if (e instanceof IfodaXato) xa(qadam, e.kod === 'belgi' ? 'p_belgi' : 'p_sintaksis', { j: e.joy }); else throw e; return null; } };
  const ishora = (T: Ifoda[]): string | null => { for (const x of N.xato ?? []) { const [p, q] = tenglama(x.ifoda, B); for (let i = 1; i < T.length; i++) { let hammasi = true; for (const h of holatlar(m)) { const o = { ...h, [nb]: NaN }; const f = p.t === 'belgi' && p.n === nb ? qiymat(q, h) : NaN; o[nb] = f; if (!yaqin(qiymat(T[i - 1], o), qiymat(T[i], o), 2e-3)) { hammasi = false; break; } } if (hammasi) return x.kod; } } return null; };
  // 4. Formula
  let ajratilgan = false; const F = oqi('formula', y.formula);
  if (F) { const bor = new Set(F.flatMap(belgilari)); if (F.length < 2) xa('formula', 'f_tenglik'); else if (!bor.has(nb)) xa('formula', 'f_nomalum', { b: N.b }); else if (F.slice(1).every((r, i) => bajariladi(m, F[i], r, nb)) && !F.slice(1).every(r => bosh(m, F[0], r, nb))) { ok('formula'); ajratilgan = F[0].t === 'belgi' && F[0].n === nb && !F.slice(1).some(r => belgilari(r).includes(nb)); } else xa('formula', (F.slice(1).every(r => bosh(m, F[0], r, nb)) ? null : ishora(F)) ?? (F.flatMap(belgilari).some(n => n !== nb) ? 'f_xato' : 'f_son')); }
  // 5. Noma’lumni ifodalash
  if (!y.ifoda.trim() && ajratilgan) ok('ifoda');
  else { const I = oqi('ifoda', y.ifoda); if (I) { const x = I.length === 1 ? [{ t: 'belgi', n: nb } as Ifoda, I[0]] : I; if (!(x[0].t === 'belgi' && x[0].n === nb) || x.slice(1).some(r => belgilari(r).includes(nb))) xa('ifoda', 'i_ajrat', { b: N.b }); else if (x.slice(1).every(r => bajariladi(m, x[0], r, nb))) ok('ifoda'); else xa('ifoda', ishora(x) ?? 'i_xato'); } }
  // 6. Sonlarni qo‘yish. Birliksiz sonlar SI da yoki bir xil birlikda bo‘lishi mumkin
  const u1 = new Set(m.berilgan.filter(g => g.u).map(g => g.u)), umum = u1.size === 1 ? koef([...u1][0]) : 1; let qiy = NaN, mas = 1; const Q = oqi('qoyish', y.qoyish.replace(/^\s*\|?[^=\d(√]*\|?\s*=/, ''));
  if (Q) { const q = Q[0], S = sonlari(q), birlikli = S.some(s => s.b), v = qiymat(q, A, koef); qiy = v; if (!birlikli && umum !== 1 && yaqin(v * umum, javob, tol)) mas = umum;
    const D = m.berilgan.flatMap(g => [g.v, g.v * koef(g.u)]).map(Math.abs), begona = S.find(s => ![...D, 1, 2, 3, 4, .5, .25, 3.14, 3.1416, 3.142, 10, 100, 180, 360, 9.8, 9.81].some(d => yaqin(s.v, d, 1e-6)));
    if (belgilari(q).length) xa('qoyish', 'q_harf'); else if (yaqin(v * mas, javob, tol)) ok('qoyish'); else if (begona) xa('qoyish', 'q_son', { s: begona.m }); else xa('qoyish', 'q_amal'); }
  // 7. Hisoblash: o‘quvchining o‘z ifodasi qiymati bilan solishtiriladi
  { const h = sonOqi(y.hisob); if (!y.hisob.trim()) xa('hisob', 'h_bosh'); else if (Number.isNaN(h)) xa('hisob', 'h_son'); else if (Number.isFinite(qiy) ? yaqin(h, qiy, tol) || (mas === 1 && [1000, .01, .1].some(c => yaqin(h * c, qiy, tol) && sonlari(Q![0]).filter(s => s.b).every(s => koef(s.b!) === c) && sonlari(Q![0]).some(s => s.b))) : yaqin(h, javob, tol)) ok('hisob'); else xa('hisob', 'h_xato', { i: y.qoyish.trim(), h: y.hisob.trim() }); }
  // 8. Javob va birlik
  { const v = sonOqi(y.javob), u = birlikNorm(y.javobBirlik, N.u), t = N.u ? BIRLIK[N.u].tur : 'son'; if (!y.javob.trim()) xa('javob', 'j_bosh'); else if (N.u && !y.javobBirlik.trim()) xa('javob', 'j_birliksiz'); else if (N.u ? !u || BIRLIK[u].tur !== t : !!y.javobBirlik.trim()) xa('javob', N.u ? 'j_birlik' : 'j_ortiqcha'); else if (yaqin(v * (u ? koef(u) : 1), javob, tol)) ok('javob'); else if (u && [1000, 100, 10, .001, .01, .1].some(c => yaqin(v * koef(u) * c, javob, tol))) xa('javob', 'j_nol', { b: u }); else if (yaqin(-v * (u ? koef(u) : 1), javob, tol)) xa('javob', 'j_ishora'); else xa('javob', 'j_son'); }
  // 9. Xulosa va fizik ma’no
  if (y.mano === '') xa('xulosa', 'x_tanla'); else if (Number(y.mano) !== N.mano) xa('xulosa', 'x_mano'); else if (y.xulosa.trim().split(/\s+/).filter(Boolean).length < 4) xa('xulosa', 'x_yoz'); else ok('xulosa');
  // Birinchi muhim xatodan keyingi bog‘liq xatolar mustaqil xato hisoblanmaydi
  const i = O.findIndex(o => o.holat === 'xato'); return O.map((o, j) => i >= 0 && j > i && o.holat === 'xato' ? { qadam: o.qadam, holat: 'kutadi' } : o);
}
