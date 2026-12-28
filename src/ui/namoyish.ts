import { kochish, nuqtada, uzunlik, YOLLAR, type Nuqta } from '../physics/harakat.ts';
import type { KameraNomi, Korinish } from '../scene/korinish.ts';
/** Birinchi rejim: tizim tajribani o‘zi ko‘rsatadi va tushuntiradi. Har qadam sahnani to‘liq belgilaydi, shuning uchun istalgan qadamga o‘tish mumkin. */
export interface Qadam { sarlavha: string; matn: string; kam: KameraNomi; sek: number; chiz: (k: Korinish, p: number) => void; }
const Y = YOLLAR[1].nuqtalar, A = Y[0], B = Y[2], O: Nuqta = [0, 0], UCH: Nuqta[] = [...Y, [0, 0]];
const kes = (p: readonly Nuqta[], s: number): Nuqta[] => { const o: Nuqta[] = [p[0]]; let q = 0; for (let i = 1; i < p.length; i++) { const d = kochish(p[i - 1], p[i]).modul; if (q + d >= s) { o.push(nuqtada(p, s).r); break; } o.push(p[i]); q += d; } return o; };
export { kes };
/** O‘lchash paytida aravacha turadigan joy: nishonni to‘smasin, ekrani esa o‘qilsin. */
export const CHET: Nuqta = [1.55, -0.16];
/** Sahnaning bitta holati. */
function qoy(k: Korinish, h: { p?: readonly Nuqta[]; s?: number; A?: boolean; B?: Nuqta | null; O?: boolean; chetda?: boolean; ta?: number; st?: Nuqta | null; lupa?: boolean; reja?: boolean }) {
  const p = h.p ?? Y, s = h.s ?? 0, n = nuqtada(p, s); if (h.chetda) k.aravacha(CHET, 0, s); else k.aravacha(n.r, n.burchak, s); k.sekund(s / .2); k.iz(s > 0 ? kes(p, s) : null); k.reja(h.reja ? p : null); k.bosh(h.A ? A : null); k.oxir(h.B ?? null); k.oqlar(h.O ? O : null);
  k.ruletka(h.ta ? A : null, B, h.ta); k.strelka(h.st ? A : null, h.st ?? B); k.lupa(h.lupa ? B : null, Math.atan2(B[1] - A[1], B[0] - A[0]));
}
const L = uzunlik(Y), L3 = uzunlik(UCH);
export const QADAMLAR: Qadam[] = [
  { sarlavha: 'Jihozlar bilan tanishamiz', matn: 'Bu robot-aravacha. Uning o‘rtasida marker bor: u gilamda iz qoldiradi. Aravachaning o‘lchami yo‘lga nisbatan kichik, shuning uchun uni bitta nuqta deb olamiz. Bu nuqta marker uchi.', kam: 'jihoz', sek: 3, chiz: k => qoy(k, {}) },
  { sarlavha: 'Hodometr yo‘lni sanaydi', matn: 'Orqadagi ekran hodometrdir. U g‘ildirak necha marta aylanganini sanaydi va bosib o‘tilgan yo‘l s ni metrda ko‘rsatadi. Hozir unda nol turibdi.', kam: 'ekran', sek: 3, chiz: k => qoy(k, {}) },
  { sarlavha: 'Sanoq sistemasini quramiz', matn: 'Gilamga ikkita chizg‘ich qo‘yamiz: biri x o‘qi, ikkinchisi y o‘qi. Ular tutashgan joy sanoq boshi. Yonida soat turibdi. Sanoq jismi, koordinata o‘qlari va soat birga sanoq sistemasini hosil qiladi.', kam: 'oqlar', sek: 3, chiz: k => qoy(k, { O: true }) },
  { sarlavha: 'Boshlang‘ich nuqta', matn: 'Aravacha turgan joyga yashil bayroq qo‘yamiz. Bu A nuqta. Uning koordinatalari x = 0 va y = 0.', kam: 'bosh', sek: 3, chiz: k => qoy(k, { O: true, A: true }) },
  { sarlavha: 'Birinchi bo‘lak', matn: 'Aravacha x o‘qi bo‘ylab yurdi. Qizil iz uning trayektoriyasi. Hodometr 0,80 m ni ko‘rsatdi.', kam: 'umumiy', sek: 5, chiz: (k, p) => qoy(k, { O: true, A: true, reja: true, s: .8 * p }) },
  { sarlavha: 'Burilish va ikkinchi bo‘lak', matn: 'Endi u chapga burilib, yana 0,60 m yurdi. Hodometr bo‘laklarni qo‘shib boradi: 0,80 m + 0,60 m = 1,40 m. Bu bosib o‘tilgan yo‘l.', kam: 'umumiy', sek: 4.5, chiz: (k, p) => qoy(k, { O: true, A: true, reja: true, s: .8 + (L - .8) * p, B: p >= 1 ? B : null }) },
  { sarlavha: 'Ko‘chish vektori', matn: 'Harakat tugagan joyga qizil bayroq qo‘yamiz: bu B nuqta. A dan B ga to‘g‘ri yo‘nalgan yashil strelka ko‘chish vektoridir. U faqat boshlang‘ich va oxirgi nuqtaga bog‘liq.', kam: 'umumiy', sek: 2.5, chiz: (k, p) => qoy(k, { O: true, A: true, s: L, B, st: p > .02 ? [A[0] + (B[0] - A[0]) * p, A[1] + (B[1] - A[1]) * p] : null }) },
  { sarlavha: 'Ruletka bilan o‘lchaymiz', matn: 'Ruletkaning nol belgisini A nuqtaga qo‘yamiz va tasmani B nuqtagacha tortamiz. Aravachani chetga olib qo‘ydik, ekranidagi son saqlanadi. Lupada qizil nishon markazi qaysi chiziqqa to‘g‘ri kelganini o‘qiymiz: 1,00 m.', kam: 'umumiy', sek: 3.5, chiz: (k, p) => qoy(k, { O: true, A: true, s: L, B, chetda: true, ta: Math.max(.03, p), lupa: p >= 1 }) },
  { sarlavha: 'Hisob bilan tekshiramiz', matn: 'Ko‘chish proyeksiyalari 0,80 m va 0,60 m. Pifagor teoremasiga ko‘ra ko‘chish moduli 1,00 m. Ruletka ham shuni ko‘rsatdi. Yo‘l 1,40 m, ko‘chish moduli 1,00 m: ular teng emas.', kam: 'tepa', sek: 3, chiz: k => qoy(k, { O: true, A: true, s: L, B, st: B, chetda: true }) },
  { sarlavha: 'Aravacha boshlang‘ich nuqtaga qaytsa', matn: 'Aravacha to‘g‘ri A nuqtaga qaytdi. Hodometr 2,40 m ni ko‘rsatdi, chunki yo‘l kamaymaydi. Boshlang‘ich va oxirgi nuqta ustma-ust tushdi, demak ko‘chish nolga teng.', kam: 'umumiy', sek: 5, chiz: (k, p) => qoy(k, { p: UCH, O: true, A: true, s: L + (L3 - L) * p, B: p >= 1 ? O : B }) },
  { sarlavha: 'Endi navbat sizga', matn: 'Siz endi tajribani o‘zingiz bajarasiz: yo‘lni tanlaysiz, faraz yozasiz, hodometr va ruletkani o‘qiysiz, natijani jadvalga kiritasiz. Tizim javobni aytmaydi, faqat xatoni ko‘rsatadi.', kam: 'umumiy', sek: 2, chiz: k => qoy(k, { O: true }) },
];
