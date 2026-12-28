import type { N3 } from '../masala/sahnalar.ts';
export type E = number | string;
export type E3 = [E, E, E];
export interface Ob { tur: string; j?: E3; b?: E; e?: E; w?: E; rang?: string; mat?: string; op?: number; kor?: E; [k: string]: unknown }
/** Sahna tavsifi: joy, fizik vaqt T, animatsiya davomiyligi sek, parametrlar, hosila kattaliklar va jismlar. 3D va 2D ko‘rinish shu bitta tavsifdan chiziladi. */
export interface KitSahna { joy: string; T?: E; sek: number; par: Record<string, number>; def?: [string, string][]; ob: Ob[]; kam: [N3, N3]; kam2?: [N3, N3]; kam3?: [N3, N3]; kuzat?: E3; /** 1 – umumiy kamera kuzatilayotgan jism bilan birga siljiydi */ hamroh?: number; joyO?: Record<string, number | string>; nur?: number }
