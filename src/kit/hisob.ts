/** Sahna ifodalari: matn → funksiya. Fizik holat (joy, tezlik, burchak) vaqt va parametrlardan shu yerda hisoblanadi. eval ishlatilmaydi. Burchaklar radianda. */
export type Muhit = Record<string, number>;
export type F = (m: Muhit) => number;
const FN: Record<string, (...a: number[]) => number> = { sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan2: Math.atan2, sqrt: Math.sqrt, abs: Math.abs, exp: Math.exp, floor: Math.floor, sign: Math.sign, min: Math.min, max: Math.max, mod: (a, b) => ((a % b) + b) % b, if: (a, b, c) => a > 0 ? b : c, sin2: a => Math.sin(a) ** 2, ln: Math.log };
const kesh = new Map<string, F>();
export function ifoda(x: number | string): F {
  if (typeof x === 'number') return () => x; const bor = kesh.get(x); if (bor) return bor;
  const T = x.match(/\d+\.?\d*(?:e-?\d+)?|\.\d+|[A-Za-z_ΔλρηνθφαβμωπφΦ][\wΔλρηνθφαβμωπφΦ]*|[-+*/^(),<>]/g) ?? []; let i = 0;
  if (T.join('') !== x.replace(/\s+/g, '')) throw new Error('Ifoda xato: ' + x);
  const qosh = (): F => { let l = kop(); while (T[i] === '+' || T[i] === '-' || T[i] === '<' || T[i] === '>') { const a = T[i++], p = l, r = kop(); l = a === '+' ? m => p(m) + r(m) : a === '-' ? m => p(m) - r(m) : a === '<' ? m => p(m) < r(m) ? 1 : 0 : m => p(m) > r(m) ? 1 : 0; } return l; };
  const kop = (): F => { let l = bir(); while (T[i] === '*' || T[i] === '/') { const a = T[i++], p = l, r = bir(); l = a === '*' ? m => p(m) * r(m) : m => p(m) / r(m); } return l; };
  const bir = (): F => { if (T[i] === '-') { i++; const q = bir(); return m => -q(m); } const l = atom(); if (T[i] === '^') { i++; const r = bir(); return m => Math.pow(l(m), r(m)); } return l; };
  const atom = (): F => { const t = T[i++]; if (t === undefined) throw new Error('Ifoda tugamagan: ' + x); if (t === '(') { const q = qosh(); if (T[i++] !== ')') throw new Error('Qavs: ' + x); return q; } if (/^[\d.]/.test(t)) { const v = Number(t); return () => v; } if (T[i] === '(' && FN[t]) { i++; const A: F[] = []; if (T[i] !== ')') do A.push(qosh()); while (T[i] === ',' && ++i); if (T[i++] !== ')') throw new Error('Qavs: ' + x); const f = FN[t]; return m => f(...A.map(a => a(m))); } if (t === 'pi' || t === 'π') return () => Math.PI; return m => { const v = m[t]; if (v === undefined) throw new Error(`Noma’lum «${t}»: ${x}`); return v; }; };
  const f = qosh(); if (i !== T.length) throw new Error('Ortiqcha yozuv: ' + x); kesh.set(x, f); return f;
}
/** Yorliq ichidagi {=ifoda|xona} ni son bilan almashtiradi. */
export const toldir = (s: string, m: Muhit): string => s.replace(/\{=([^}|]+)(?:\|(\d))?\}/g, (_, a: string, n?: string) => { const v = ifoda(a)(m), r = Math.abs(v) < .5 * 10 ** -Number(n ?? 1) ? 0 : v; return r.toFixed(Number(n ?? 1)).replace('.', ',').replace('-', '−'); });
/** Sahna muhiti: parametrlar, vaqt va ulardan ketma-ket hisoblanadigan kattaliklar. */
export function muhit(S: { T?: number | string; def?: [string, string][] }, par: Muhit, p: number): Muhit { const m: Muhit = { ...par, p }; m.T = S.T === undefined ? 1 : ifoda(S.T)(m); m.t = p * m.T; for (const [n, f] of S.def ?? []) m[n] = ifoda(f)(m); return m; }
