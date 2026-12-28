import type { Nuqta } from '../physics/harakat.ts';
export type KameraNomi = 'umumiy' | 'tepa' | 'jihoz' | 'ekran' | 'oqlar' | 'ruletka' | 'bosh';
/** 3D sahna va 2D zaxira ko‘rinish uchun umumiy shartnoma: ikkalasi ham bir xil fizik holatni chizadi. */
export interface Korinish {
  readonly tur: '3d' | '2d';
  aravacha(r: Nuqta, burchak: number, s: number): void;
  reja(p: readonly Nuqta[] | null): void;
  iz(p: readonly Nuqta[] | null): void;
  bosh(r: Nuqta | null): void;
  oxir(r: Nuqta | null): void;
  oqlar(O: Nuqta | null): void;
  /** Tasma A dan B tomonga cho‘ziladi; ulush 0…1 – cho‘zilish animatsiyasi. */
  ruletka(a: Nuqta | null, b?: Nuqta, ulush?: number): void;
  strelka(a: Nuqta | null, b?: Nuqta): void;
  sekund(t: number): void;
  kamera(nom: KameraNomi, birdan?: boolean): void;
  lupa(r: Nuqta | null, burchak?: number): void;
  bosildi: ((r: Nuqta) => void) | null;
  yangila(): void;
  tugat(): void;
}
/** O‘nli vergul: ekran va asboblardagi yozuv. */
export const vergul = (x: number, n = 2): string => x.toFixed(n).replace('.', ',').replace('-', '−');
/** Ruletka tasmasining 0,5 m li bo‘lagi: 1 mm bo‘lim, har santimetrda raqam. Shkala qirrasi yuqorida. */
export function tasmaChiz(bolak: number, px = 5): HTMLCanvasElement {
  const c = document.createElement('canvas'); c.width = 500 * px; c.height = 19 * px; const g = c.getContext('2d')!; g.fillStyle = '#f6c60d'; g.fillRect(0, 0, c.width, c.height); g.fillStyle = '#16181a'; g.fillRect(0, 0, c.width, px * .35);
  for (let mm = 0; mm <= 500; mm++) { const h = mm % 10 === 0 ? 8 : mm % 5 === 0 ? 5.6 : 3.8; g.fillRect(mm * px - px * .11, 0, px * (mm % 10 === 0 ? .3 : .2), h * px); }
  g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  for (let sm = 0; sm <= 50; sm++) { const n = bolak * 50 + sm, x = sm * 10 * px; if (n === 0) continue; const m = n % 100 === 0; g.fillStyle = n % 10 === 0 ? '#c3121b' : '#16181a'; g.font = `700 ${(m ? 7.4 : n >= 100 ? 5 : 6) * px}px "JetBrains Mono", ui-monospace, monospace`; g.fillText(m ? `${n / 100}m` : String(n), x, 15.6 * px); }
  return c;
}
