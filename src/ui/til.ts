export type U3 = readonly [string, string, string];
declare global { interface Window { YAF_ALIF?: { toNew(s: string): string } } }
export const til = (): 'uz' | 'ru' | 'en' => { const l = window.F7I?.lang; return l === 'ru' || l === 'en' ? l : 'uz'; };
/** Uch tilli matn. O‘zbekcha matn sahifadagi yangi alifboda ko‘rsatiladi. */
export const m3 = (u: U3): string => { const l = til(); return l === 'ru' ? u[1] : l === 'en' ? u[2] : window.YAF_ALIF ? window.YAF_ALIF.toNew(u[0]) : u[0]; };
export const L = (uz: string, ru: string, en: string): string => m3([uz, ru, en]);
const RU: [RegExp, string][] = ([['kWh', 'кВт·ч'], ['MWh', 'МВт·ч'], ['GWh', 'ГВт·ч'], ['TWh', 'ТВт·ч'], ['kW', 'кВт'], ['MW', 'МВт'], ['GW', 'ГВт'], ['mW', 'мВт'], ['W', 'Вт'], ['kJ', 'кДж'], ['MJ', 'МДж'], ['GJ', 'ГДж'], ['J', 'Дж'], ['kPa', 'кПа'], ['MPa', 'МПа'], ['Pa', 'Па'], ['kHz', 'кГц'], ['MHz', 'МГц'], ['GHz', 'ГГц'], ['THz', 'ТГц'], ['Hz', 'Гц'], ['kN', 'кН'], ['mN', 'мН'], ['N', 'Н'], ['MeV', 'МэВ'], ['eV', 'эВ'], ['kg', 'кг'], ['mg', 'мг'], ['km', 'км'], ['cm', 'см'], ['mm', 'мм'], ['nm', 'нм'], ['μm', 'мкм'], ['min', 'мин'], ['ms', 'мс'], ['dptr', 'дптр'], ['Gbit', 'Гбит'], ['Mbit', 'Мбит'], ['bit', 'бит'], ['mSv', 'мЗв'], ['μSv', 'мкЗв'], ['kBq', 'кБк'], ['MBq', 'МБк'], ['Bq', 'Бк'], ['kishi', 'чел.'], ['px', 'пикс.'], ['ml', 'мл'], ['l', 'л'], ['m', 'м'], ['s', 'с'], ['g', 'г'], ['t', 'т'], ['h', 'ч'], ['d', 'сут.'], ['y', 'год']] as [string, string][]).map(([a, b]) => [new RegExp(`(?<![A-Za-zА-Яа-яμ])${a}(?![A-Za-zА-Яа-я])`, 'g'), b]);
/** Birlik yozuvi shu tilda: km/h → uz km/soat, ru км/ч, en km/h. */
export const birlik = (u: string): string => { const l = til(); if (l === 'ru') { let t = u; for (const [a, b] of RU) t = t.replace(a, b); return t; } return l === 'en' ? u.replace(/^kishi$/, 'people').replace(/^d$/, 'days').replace(/\/y$/, '/year').replace(/^y$/, 'years').replace('dptr', 'D') : u.replace(/\bh\b/g, 'soat').replace('kWh', 'kW·soat').replace('MWh', 'MW·soat').replace(/^d$/, 'kun').replace(/^y$/, 'yil').replace(/\/y$/, '/yil'); };
const QOIDA = /(\d) ((?:k|c|m|d|n|μ|M|G|T)?(?:m|s|g|W|J|N|Pa|Hz|eV|bit|Sv|Bq|Wh)|min|h|t|l|ml|kWh|kishi|px|dptr|d|y|km\/h|(?:[a-zA-Z·]+\/[a-zA-Z·()²³°]+))([²³]?)(?![\p{L}])/gu;
/** Son va birlikli yorliq: 2,8 m → 2,8 м yoki 2.8 m. */
export const yorliq = (s: string): string => til() === 'en' ? s.replace(/(\d),(\d)/g, '$1.$2').replace(QOIDA, (_, a: string, b: string, c: string) => `${a} ${birlik(b + c)}`) : (til() === 'ru' ? (x: string) => x : (x: string) => m3([x, x, x]))(s.replace(QOIDA, (_, a: string, b: string, c: string) => `${a} ${birlik(b + c)}`));
/** Sahna yozuvi: «uz¦ru¦en» ko‘rinishida uch tilda berilishi ham mumkin. */
export const yorliqN = (s: string): string => { if (s.includes('¦')) { const q = s.split('¦'); return yorliq(q[{ uz: 0, ru: 1, en: 2 }[til()]] ?? q[0]); } const y = yorliq(s); return til() === 'en' ? y.replace('Qo‘qon', 'Kokand').replace('Farg‘ona', 'Fergana') : til() === 'ru' ? y.replace('Qo‘qon', 'Коканд').replace('Farg‘ona', 'Фергана') : y; };
export const son = (s: string): string => til() === 'en' ? s.replace(',', '.') : s;
export const xavfsiz = (s: string): string => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
/** x1 → x₁ */
export const bel = (b: string): string => b.replace(/(\D)(\d)$/, '$1<sub>$2</sub>');
