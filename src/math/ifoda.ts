/** Xavfsiz matematik tahlil: matn → daraxt (AST) → qiymat yoki MathML. Hech qayerda eval ishlatilmaydi. */
import { birlikTop } from './birlik.ts';
export type Ifoda =
  | { t: 'son'; v: number; m: string; b?: string }
  | { t: 'belgi'; n: string }
  | { t: 'amal'; a: '+' | '-' | '*' | '/' | '^'; l: Ifoda; r: Ifoda }
  | { t: 'minus'; x: Ifoda }
  | { t: 'fn'; n: 'sqrt' | 'abs' | 'sin' | 'cos' | 'tan' | 'asin' | 'acos'; x: Ifoda };
export class IfodaXato extends Error { kod: 'sintaksis' | 'belgi' | 'bosh'; joy: string; constructor(kod: 'sintaksis' | 'belgi' | 'bosh', joy = '') { super(kod + ' ' + joy); this.kod = kod; this.joy = joy; } }
const PAST: Record<string, string> = { '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', 'ₓ': 'x' }, USTI: Record<string, string> = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
/** Belgining yagona yozuvi: x₁, x_1, x1 → x1; Δr⃗, dr emas, aynan Δr. */
export const belgiNorm = (s: string): string => s.replace(/⃗/g, '').replace(/[₀-₉ₓ]/g, c => PAST[c] ?? c).replace(/_/g, '').replace(/∆/g, 'Δ');
interface Tok { k: 'son' | 'belgi' | 'op' | 'fn'; s: string; v?: number; b?: string }
const FN: Record<string, 'sqrt' | 'sin' | 'cos' | 'tan' | 'asin' | 'acos'> = { arcsin: 'asin', asin: 'asin', arccos: 'acos', acos: 'acos', sqrt: 'sqrt', '√': 'sqrt', sin: 'sin', cos: 'cos', tan: 'tan', tg: 'tan' };
/** belgilar – shu masalada ruxsat etilgan harflar; birlik=true bo‘lsa sondan keyingi harflar birlik deb o‘qiladi. */
function tokenlar(matn: string, belgilar: readonly string[], birlik: boolean): Tok[] {
  let s = belgiNorm(matn).replace(/[−–—]/g, '-').replace(/[·×∙⋅*]/g, '*').replace(/[÷:]/g, '/').replace(/[\[{]/g, '(').replace(/[\]}]/g, ')'); const o: Tok[] = [], B = [...belgilar.map(belgiNorm), 'π'].sort((a, b) => b.length - a.length); s = s.replace(/[²³⁴¹⁰⁵⁶⁷⁸⁹⁻]+/g, m => '^' + [...m].map(c => USTI[c]).join(''));
  while ((s = s.replace(/^\s+/, ''))) {
    let m = /^\d+(?:[  ](?=\d{3}(?!\d))\d{3})*(?:[.,]\d+)?|^[.,]\d+/.exec(s);
    if (m) { const v = Number(m[0].replace(/[  ]/g, '').replace(',', '.')); s = s.slice(m[0].length); const t: Tok = { k: 'son', s: m[0], v }; if (birlik) { const u = birlikTop(s); if (u) { t.b = u.nom; s = s.slice(u.uzunlik); } } o.push(t); continue; }
    if (/^[-+*/^()|]/.test(s)) { o.push({ k: 'op', s: s[0] }); s = s.slice(1); continue; }
    const f = Object.keys(FN).find(n => s.toLowerCase().startsWith(n)); if (f && !B.some(b => b.length > f.length && s.startsWith(b))) { o.push({ k: 'fn', s: FN[f] }); s = s.slice(f.length); continue; }
    if (/^pi\b/i.test(s)) { o.push({ k: 'belgi', s: 'π' }); s = s.slice(2); continue; }
    const b = B.find(b => s.startsWith(b)); if (b) { o.push({ k: 'belgi', s: b }); s = s.slice(b.length); continue; }
    m = /^[\p{L}\d]+/u.exec(s); throw new IfodaXato('belgi', m ? m[0] : s[0]);
  }
  return o;
}
export function tahlil(matn: string, belgilar: readonly string[] = [], birlik = false): Ifoda {
  const T = tokenlar(matn, belgilar, birlik); if (!T.length) throw new IfodaXato('bosh'); let i = 0, modul = 0; const bor = (s: string) => T[i]?.k === 'op' && T[i].s === s, xato = (): never => { throw new IfodaXato('sintaksis', T[i]?.s ?? ''); };
  const qosh = (): Ifoda => { let l = kop(); while (bor('+') || bor('-')) { const a = T[i++].s as '+' | '-'; l = { t: 'amal', a, l, r: kop() }; } return l; };
  const boshlaydi = (): boolean => { const t = T[i]; return !!t && (t.k !== 'op' || t.s === '(' || (t.s === '|' && modul === 0)); };
  const kop = (): Ifoda => { let l = bir(); for (;;) { if (bor('*') || bor('/')) { const a = T[i++].s as '*' | '/'; l = { t: 'amal', a, l, r: bir() }; } else if (boshlaydi()) l = { t: 'amal', a: '*', l, r: dar() }; else return l; } };
  const bir = (): Ifoda => { if (bor('-')) { i++; return { t: 'minus', x: bir() }; } if (bor('+')) { i++; return bir(); } return dar(); };
  const dar = (): Ifoda => { const l = atom(); if (bor('^')) { i++; return { t: 'amal', a: '^', l, r: bir() }; } return l; };
  const atom = (): Ifoda => { const t = T[i]; if (!t) return xato(); i++;
    if (t.k === 'son') return { t: 'son', v: t.v!, m: t.s, ...(t.b ? { b: t.b } : {}) }; if (t.k === 'belgi') return { t: 'belgi', n: t.s };
    if (t.k === 'fn') return { t: 'fn', n: t.s as 'sqrt', x: atom() };
    if (t.s === '(') { const m0 = modul; modul = 0; const x = qosh(); if (!bor(')')) return xato(); i++; modul = m0; return x; }
    if (t.s === '|') { modul++; const x = qosh(); if (!bor('|')) return xato(); i++; modul--; return { t: 'fn', n: 'abs', x }; }
    i--; return xato(); };
  const x = qosh(); if (i < T.length) xato(); return x;
}
/** birlikli son SI ga o‘tkazib olinadi. */
export function qiymat(x: Ifoda, M: Readonly<Record<string, number>> = {}, koef: (b: string) => number = () => 1): number {
  switch (x.t) {
    case 'son': return x.v * (x.b ? koef(x.b) : 1); case 'belgi': return x.n === 'π' ? Math.PI : M[x.n] ?? NaN; case 'minus': return -qiymat(x.x, M, koef);
    case 'fn': { const v = qiymat(x.x, M, koef); return x.n === 'sqrt' ? Math.sqrt(v) : x.n === 'abs' ? Math.abs(v) : x.n === 'asin' || x.n === 'acos' ? Math[x.n](v) * 180 / Math.PI : Math[x.n](v * Math.PI / 180); }
    case 'amal': { const l = qiymat(x.l, M, koef), r = qiymat(x.r, M, koef); return x.a === '+' ? l + r : x.a === '-' ? l - r : x.a === '*' ? l * r : x.a === '/' ? (r === 0 ? NaN : l / r) : Math.pow(l, r); }
  }
}
export function kez(x: Ifoda, f: (n: Ifoda) => void): void { f(x); if (x.t === 'amal') { kez(x.l, f); kez(x.r, f); } else if (x.t === 'minus' || x.t === 'fn') kez(x.x, f); }
export const belgilari = (x: Ifoda): string[] => { const o = new Set<string>(); kez(x, n => { if (n.t === 'belgi' && n.n !== 'π') o.add(n.n); }); return [...o]; };
export const sonlari = (x: Ifoda): { v: number; m: string; b?: string }[] => { const o: { v: number; m: string; b?: string }[] = []; kez(x, n => { if (n.t === 'son') o.push(n); }); return o; };

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
/** Belgini chiroyli yozish: x1 → x₁. */
export function belgiMl(n: string): string { const m = /^(Δ?[^\d]+)(\d)$/.exec(n); const a = (m ? m[1] : n), mi = `<mi>${esc(a)}</mi>`; return m ? `<msub>${mi}<mn>${m[2]}</mn></msub>` : mi; }
const daraja = (x: Ifoda): number => x.t === 'amal' ? (x.a === '+' || x.a === '-' ? 1 : x.a === '^' ? 3 : 2) : x.t === 'minus' ? 1 : 4;
export function mathml(x: Ifoda): string {
  const q = (y: Ifoda, d: number) => daraja(y) < d ? `<mrow><mo>(</mo>${mathml(y)}<mo>)</mo></mrow>` : mathml(y);
  switch (x.t) {
    case 'son': return `<mn>${esc(x.m)}</mn>${x.b ? `<mspace width="0.2em"/><mtext>${esc(x.b)}</mtext>` : ''}`; case 'belgi': return belgiMl(x.n); case 'minus': return `<mrow><mo>−</mo>${q(x.x, 2)}</mrow>`;
    case 'fn': return x.n === 'sqrt' ? `<msqrt>${mathml(x.x)}</msqrt>` : x.n === 'abs' ? `<mrow><mo>|</mo>${mathml(x.x)}<mo>|</mo></mrow>` : `<mrow><mi>${x.n === 'asin' ? 'arcsin' : x.n === 'acos' ? 'arccos' : x.n}</mi>${q(x.x, 4)}</mrow>`;
    case 'amal': if (x.a === '/') return `<mfrac>${mathml(x.l)}${mathml(x.r)}</mfrac>`; if (x.a === '^') return `<msup>${q(x.l, 4)}${mathml(x.r)}</msup>`; { const p = x.a === '*' ? 2 : 1; return `<mrow>${q(x.l, p)}<mo>${x.a === '*' ? '·' : x.a === '-' ? '−' : '+'}</mo>${q(x.r, x.a === '+' ? 1 : p + (x.a === '-' ? 1 : 0))}</mrow>`; }
  }
}
