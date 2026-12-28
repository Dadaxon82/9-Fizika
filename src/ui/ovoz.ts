/** Bitta faol ovoz. Avval tayyor yozuv (js/ovoz/…), u ochilmasa qurilma ovozi, u ham bo‘lmasa vaqt bo‘yicha subtitr. */
import { skript } from '../masala/sahna.ts';
import { til } from './til.ts';
declare global { interface Window { F9OV?: Record<string, { m: string; c: [number, number][] }> } }
export type Manba = 'yozuv' | 'qurilma' | 'matn';
export interface Tinglovchi { bosh(i: number, manba: Manba): void; ulush?(i: number, p: number): void; oxir(): void; toxtadi?(): void }
let joriy: Seans | null = null, sath = 1;
const oqish = (s: string) => 1.6 + s.split(/\s+/).length / 2.5;
class Seans {
  a: HTMLAudioElement | null = null; url = ''; tirik = true; yur = true; i = -1; t = 0; old = 0; manba: Manba = 'matn'; c: [number, number][] = []; gap = false; kut = false;
  constructor(readonly kalit: string, readonly matn: string[], readonly T: Tinglovchi, readonly bosh: number, readonly son: number) { }
  async boshla() {
    try { if (!this.kalit) throw new Error('bu izoh yozilmagan'); const k = `${this.kalit}.${til()}`; await skript(`js/ovoz/${k}.js?v=${document.documentElement.dataset.v ?? '1'}`); const d = window.F9OV?.[k]; if (!d || d.c.length < this.bosh + this.son) throw new Error('ovoz yo‘q: ' + k); if (!this.tirik) return; const b = atob(d.m), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); this.url = URL.createObjectURL(new Blob([u], { type: 'audio/mpeg' })); this.c = d.c; const a = this.a = new Audio(this.url); a.volume = sath; await new Promise<void>((ha, yoq) => { a.oncanplay = () => ha(); a.onerror = () => yoq(new Error('ovoz fayli ochilmadi')); setTimeout(() => yoq(new Error('ovoz kechikdi')), 15000); a.load(); }); if (!this.tirik) return; a.currentTime = this.c[this.bosh][0]; if (this.yur) await a.play(); this.manba = 'yozuv'; a.onended = () => this.tugadi(); a.onerror = () => { this.manba = 'matn'; this.a = null; }; }
    catch (e) { if (!this.tirik) return; console.warn('Yozilgan ovoz ishlamadi:', e); this.a = null; this.manba = window.F7V && 'speechSynthesis' in window && speechSynthesis.getVoices().some(v => v.lang.toLowerCase().startsWith(til())) ? 'qurilma' : 'matn'; }
    this.qadam(0); this.old = performance.now(); const s = (t: number) => { if (!this.tirik) return; requestAnimationFrame(s); const dt = Math.min(.25, (t - this.old) / 1000); this.old = t; if (dt > 0) this.vaqt(dt); }; requestAnimationFrame(s);
  }
  qadam(i: number) { this.i = i; this.t = 0; this.T.bosh(i, this.manba); if (this.manba === 'qurilma') { this.gap = true; void window.F7V!.say(this.matn[i]).then(() => { if (this.i === i) this.gap = false; }); } }
  vaqt(dt: number) {
    if (!this.yur || this.i < 0) return; const n = this.i + this.bosh;
    if (this.manba === 'yozuv' && this.a) { const x = this.a.currentTime, [b, e] = this.c[n]; this.T.ulush?.(this.i, Math.max(0, Math.min(1, (x - b) / (e - b)))); if (x >= e - .02) { if (this.i + 1 < this.son) this.qadam(this.i + 1); else this.tugadi(); } return; }
    this.t += dt; const q = oqish(this.matn[this.i]); this.T.ulush?.(this.i, Math.min(1, this.t / q)); if (this.t >= q && (!this.gap || this.t > 3 * q + 5)) { if (this.i + 1 < this.son) this.qadam(this.i + 1); else this.tugadi(); }
  }
  tugadi() { if (!this.tirik) return; this.T.ulush?.(this.son - 1, 1); this.och(); this.T.oxir(); }
  och() { this.tirik = false; const a = this.a; if (a) { a.onended = a.onerror = a.oncanplay = null; a.pause(); a.removeAttribute('src'); a.load(); } if (this.url) URL.revokeObjectURL(this.url); if (this.manba === 'qurilma') window.F7V?.stop(); if (joriy === this) joriy = null; }
}
export const Ovoz = {
  /** matn – shu tildagi jumlalar (subtitr). bosh/son – umumiy yozuvdagi bo‘lak. */
  oyna(kalit: string, matn: string[], T: Tinglovchi, bosh = 0): void { this.toxta(); const P = window.F7V?.player as { state?: string; pause(): void } | undefined; if (P?.state === 'playing') P.pause(); else window.F7V?.stop(); joriy = new Seans(kalit, matn, T, bosh, matn.length); void joriy.boshla(); },
  pauza(p: boolean): void { if (!joriy) return; joriy.yur = !p; if (joriy.a) { if (p) joriy.a.pause(); else void joriy.a.play(); } else if (joriy.manba === 'qurilma') { if (p) speechSynthesis.pause(); else speechSynthesis.resume(); } },
  toxta(): void { const j = joriy; if (j) { j.och(); j.T.toxtadi?.(); } }, get yuryapti() { return !!joriy && joriy.yur; }, get bor() { return !!joriy; }, get holat() { return joriy ? { i: joriy.i, manba: joriy.manba, t: joriy.a?.currentTime ?? joriy.t } : null; },
  sath(v: number) { sath = v; if (joriy?.a) joriy.a.volume = v; },
};
document.addEventListener('visibilitychange', () => { if (document.hidden && joriy) Ovoz.toxta(); });
addEventListener('f7:lang', () => Ovoz.toxta());
addEventListener('f7:player', () => Ovoz.toxta()); // sahifani o‘qish tugmasi bosildi: bitta ovoz qoladi
