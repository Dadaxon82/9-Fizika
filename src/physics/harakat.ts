/** 1.1-mavzu fizik modeli: moddiy nuqtaning berilgan trayektoriya bo‘ylab tekis harakati.
 *  Birliklar: metr va sekund. Chizish kodi bu faylga bog‘liq emas; barcha asboblar shu hisobdan ko‘rsatish oladi.
 *  Farazlar: aravacha moddiy nuqta (marker uchi), tezlik moduli o‘zgarmas, burilishda to‘xtash va sirpanish yo‘q. */
export type Nuqta = readonly [number, number];
export interface Yol { id: string; nuqtalar: Nuqta[]; }

export const masofa = (a: Nuqta, b: Nuqta): number => Math.hypot(b[0] - a[0], b[1] - a[1]);

/** Siniq chiziq uzunligi. */
export function uzunlik(p: readonly Nuqta[]): number { let s = 0; for (let i = 1; i < p.length; i++) s += masofa(p[i - 1], p[i]); return s; }

/** Aylana yoyi: markaz, radius, boshlang‘ich burchak va burilish (radian). Vatarlar soni n – uzunlik xatosi ~ (Δφ)²/24. */
export function yoy(m: Nuqta, r: number, f0: number, df: number, n = 360): Nuqta[] { return Array.from({ length: n + 1 }, (_, i) => { const f = f0 + df * i / n; return [m[0] + r * Math.cos(f), m[1] + r * Math.sin(f)] as Nuqta; }); }

/** Boshidan s metr yurilgandagi nuqta va harakat yo‘nalishi. */
export function nuqtada(p: readonly Nuqta[], s: number): { r: Nuqta; burchak: number } {
  if (p.length < 2) return { r: p[0] ?? [0, 0], burchak: 0 };
  let q = Math.max(0, s), son = 1;
  for (let i = 1; i < p.length; i++) { const d = masofa(p[i - 1], p[i]); if (d === 0) continue; son = i; if (q <= d) { const k = q / d, a = p[i - 1], b = p[i]; return { r: [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k], burchak: Math.atan2(b[1] - a[1], b[0] - a[0]) }; } q -= d; }
  const a = p[son - 1], b = p[son]; return { r: p[p.length - 1], burchak: Math.atan2(b[1] - a[1], b[0] - a[0]) };
}

export interface Holat { t: number; s: number; r: Nuqta; burchak: number; tugadi: boolean; }
/** t paytdagi holat: s = v·t, lekin yo‘l uzunligidan oshmaydi. v ≤ 0 bo‘lsa, aravacha turadi (bo‘lish bajarilmaydi). */
export function holat(p: readonly Nuqta[], v: number, t: number): Holat {
  const L = uzunlik(p); if (!(v > 0) || L === 0) return { t: Math.max(0, t), s: 0, ...nuqtada(p, 0), tugadi: false };
  const T = L / v, tt = Math.min(Math.max(0, t), T), s = tt >= T ? L : v * tt; return { t: tt, s, ...nuqtada(p, s), tugadi: tt >= T };
}

export interface Kochish { dx: number; dy: number; modul: number; }
/** Ko‘chish vektori: boshlang‘ich nuqtadan oxirgi nuqtaga. */
export const kochish = (a: Nuqta, b: Nuqta): Kochish => ({ dx: b[0] - a[0], dy: b[1] - a[1], modul: masofa(a, b) });

/** Koordinata tanlangan sanoq boshiga nisbatan. */
export const koordinata = (r: Nuqta, bosh: Nuqta): Nuqta => [r[0] - bosh[0], r[1] - bosh[1]];

/** Asbob ko‘rsatishi: bo‘lim qiymatigacha yaxlitlash. */
export const oqish = (x: number, bolim: number): number => { const v = Math.round(x / bolim) * bolim; return Math.round(v * 1e6) / 1e6; };

/** O‘quvchi yozgan sonni o‘qiydi: vergul va nuqta, «m» yoki «sm» birligi. Xato kiritilsa null. */
export function sonOqi(x: string): number | null {
  const m = /^\s*([+−-]?\d+(?:[.,]\d+)?)\s*(m|м|sm|cm|см|dm|дм)?\s*$/i.exec(x); if (!m) return null;
  const n = Number(m[1].replace("−", "-").replace(",", ".")), b = (m[2] ?? "m").toLowerCase(); return b === "m" || b === "м" ? n : b === "dm" || b === "дм" ? n / 10 : n / 100;
}

const tekisla = (p: Nuqta[]): Nuqta[] => p.map(([x, y]) => [Math.round(x * 1e9) / 1e9, Math.round(y * 1e9) / 1e9] as Nuqta); // aylana oxiri boshiga aniq tushsin
/** Tayyor yo‘llar. A nuqta – yo‘l boshi. */
export const YOLLAR: Yol[] = [
  { id: "togri", nuqtalar: [[0, 0], [1.2, 0]] },
  { id: "burchak", nuqtalar: [[0, 0], [0.8, 0], [0.8, 0.6]] },
  { id: "qaytish", nuqtalar: [[0.2, 0.3], [1.4, 0.3], [0.7, 0.3]] },
  { id: "aylana", nuqtalar: tekisla(yoy([1.0, 0.6], 0.4, -Math.PI / 2, 2 * Math.PI)) },
  { id: "yarim", nuqtalar: tekisla(yoy([1.0, 0.4], 0.5, Math.PI, -Math.PI)) },
];
export const MAYDON = { x0: 0, y0: 0, x1: 2, y1: 1.2, qadam: 0.1 } as const;
